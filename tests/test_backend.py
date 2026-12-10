import base64
import copy
from pathlib import Path
import tempfile
import struct
import unittest

import app as app_module


PNG = base64.b64decode('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jRZkAAAAASUVORK5CYII=')


class BackendTest(unittest.TestCase):
    def setUp(self):
        self.assertTrue(callable(getattr(app_module, 'create_app', None)), 'App factory needed for isolated databases')
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        self.assets = self.root / 'assets'
        self.assets.mkdir()
        (self.assets / 'tree.png').write_bytes(PNG)
        (self.assets / 'wrong.jpg').write_bytes(PNG)
        (self.assets / 'manifest.json').write_text('{}')
        self.config = {'TESTING': True, 'SECRET_KEY': 'test-only',
                       'DATABASE': str(self.root / 'db.sqlite3'), 'ASSETS_DIR': self.assets}
        self.app = app_module.create_app(self.config)
        self.client = self.app.test_client()
        for command in ('init-db', 'import-assets'):
            result = self.app.test_cli_runner().invoke(args=[command])
            self.assertEqual(result.exit_code, 0, result.output)
        token = self.client.get('/api/editor/session').get_json()['csrf_token']
        self.headers = {'Origin': 'http://localhost', 'X-CSRF-Token': token}
        self.asset_id = self.client.get('/api/assets').get_json()['assets'][0]['id']

    def payload(self, slug='tree'):
        return {'slug': slug, 'title': '나무', 'year': '2026', 'description': '작품 소개', 'sort_order': 0,
                'blocks': [{'kind': 'text', 'text': '첫 문장 <원문>'},
                           {'kind': 'image', 'asset_id': self.asset_id, 'caption': '사진', 'alt_text': '나무'}]}

    def create(self, slug='tree'):
        response = self.client.post('/api/editor/works', json=self.payload(slug), headers=self.headers)
        self.assertEqual(response.status_code, 201, response.get_data(as_text=True))
        return response.get_json()

    def test_create_and_reload_after_restarting_app(self):
        saved = self.create()
        other = app_module.create_app(self.config).test_client()
        found = other.get(f"/api/works/{saved['id']}").get_json()
        self.assertEqual(found['title'], '나무')
        self.assertEqual([b['kind'] for b in found['blocks']], ['text', 'image'])
        self.assertEqual(found['blocks'][0]['text'], '첫 문장 <원문>')
        self.assertEqual(found['version'], 1)

    def test_reorder_preserves_block_ids_and_stale_save_does_not_overwrite(self):
        original = self.create()
        edit = copy.deepcopy(original)
        edit['blocks'].reverse()
        edit['title'] = '새 제목'
        url = f"/api/editor/works/{original['id']}"
        saved = self.client.put(url, json=edit, headers=self.headers)
        self.assertEqual(saved.status_code, 200)
        self.assertEqual(saved.get_json()['blocks'][0]['id'], original['blocks'][1]['id'])
        self.assertEqual(saved.get_json()['version'], 2)
        stale = self.client.put(url, json=original, headers=self.headers)
        self.assertEqual(stale.status_code, 409)
        found = self.client.get(f"/api/works/{original['id']}").get_json()
        self.assertEqual(found['title'], '새 제목')

    def test_invalid_reference_rolls_back_title_and_blocks(self):
        original = self.create()
        edit = copy.deepcopy(original)
        edit['title'] = '저장되면 안 됨'
        edit['blocks'][1]['asset_id'] = 999999
        response = self.client.put(f"/api/editor/works/{original['id']}", json=edit, headers=self.headers)
        self.assertEqual(response.status_code, 400)
        self.assertEqual(self.client.get(f"/api/works/{original['id']}").get_json(), original)

    def test_other_works_block_id_cannot_be_moved(self):
        first, second = self.create(), self.create('second')
        edit = copy.deepcopy(second)
        edit['blocks'][0]['id'] = first['blocks'][0]['id']
        self.assertEqual(self.client.put(f"/api/editor/works/{second['id']}", json=edit, headers=self.headers).status_code, 400)
        self.assertEqual(self.client.get(f"/api/works/{second['id']}").get_json(), second)

    def test_duplicate_slug_returns_conflict_and_preserves_work(self):
        self.create()
        self.assertEqual(self.client.post('/api/editor/works', json=self.payload(), headers=self.headers).status_code, 409)
        self.assertEqual(len(self.client.get('/api/works').get_json()['works']), 1)

    def test_invalid_payloads_are_rejected_without_inserts(self):
        for payload in ([], {}, {**self.payload(), 'title': '  '},
                        {**self.payload(), 'sort_order': True},
                        {**self.payload(), 'blocks': [{'kind': 'script'}]},
                        {**self.payload(), 'blocks': [{'kind': 'video', 'asset_id': self.asset_id}]},
                        {**self.payload(), 'blocks': [{'kind': 'text', 'text': ['not text']}]},
                        {**self.payload(), 'unknown': 'typo'}):
            with self.subTest(payload=payload):
                self.assertEqual(self.client.post('/api/editor/works', json=payload, headers=self.headers).status_code, 400)
        self.assertEqual(self.client.get('/api/works').get_json()['works'], [])

    def test_init_and_asset_reimport_are_non_destructive(self):
        original = self.create()
        before = self.client.get('/api/assets').get_json()
        for command in ('init-db', 'import-assets'):
            result = self.app.test_cli_runner().invoke(args=[command])
            self.assertEqual(result.exit_code, 0, result.output)
        self.assertEqual(before, self.client.get('/api/assets').get_json())
        self.assertEqual(self.client.get(f"/api/works/{original['id']}").get_json(), original)
        mismatch = next(a for a in before['assets'] if a['relative_path'] == 'wrong.jpg')
        self.assertEqual(mismatch['media_type'], 'image/png')
        self.assertTrue(mismatch['format_mismatch'])
        self.assertEqual((mismatch['width'], mismatch['height']), (1, 1))

    def test_outside_and_hidden_files_are_neither_imported_nor_served(self):
        (self.root / 'secret.png').write_bytes(PNG)
        (self.assets / 'escape.png').symlink_to(self.root / 'secret.png')
        (self.assets / '.hidden.png').write_bytes(PNG)
        self.app.test_cli_runner().invoke(args=['import-assets'])
        self.assertEqual(len(self.client.get('/api/assets').get_json()['assets']), 2)
        for path in ('escape.png', '../secret.png', '.hidden.png'):
            self.assertEqual(self.client.get('/assets/' + path).status_code, 404)
        response = self.client.get('/assets/tree.png')
        self.assertEqual(response.data, PNG)
        response.close()

    def test_icon_mime_alias_is_not_reported_as_wrong_file_format(self):
        icon = struct.pack('<HHH', 0, 1, 1) + struct.pack('<BBBBHHII', 1, 1, 0, 0, 1, 32, len(PNG), 22) + PNG
        (self.assets / 'favicon.ico').write_bytes(icon)
        result = self.app.test_cli_runner().invoke(args=['import-assets'])
        self.assertEqual(result.exit_code, 0, result.output)
        found = next(a for a in self.client.get('/api/assets').get_json()['assets'] if a['relative_path'] == 'favicon.ico')
        self.assertFalse(found['format_mismatch'])

    def test_editor_requires_local_peer_same_origin_and_csrf(self):
        url = '/api/editor/works'
        self.assertEqual(self.client.post(url, json=self.payload()).status_code, 403)
        bad_origin = {**self.headers, 'Origin': 'https://elsewhere.example'}
        self.assertEqual(self.client.post(url, json=self.payload(), headers=bad_origin).status_code, 403)
        remote = {'REMOTE_ADDR': '192.0.2.1'}
        self.assertEqual(self.client.get('/api/editor/session', environ_overrides=remote).status_code, 403)
        self.assertEqual(self.client.post(url, json=self.payload(), headers=self.headers, environ_overrides=remote).status_code, 403)
        self.assertEqual(self.client.get('/api/editor/session', base_url='http://evil.example').status_code, 400)
        other_client = self.app.test_client()
        self.assertEqual(other_client.post(url, json=self.payload(), headers=self.headers).status_code, 403)

    def test_editor_can_be_disabled_and_api_errors_are_json(self):
        self.app.config['LOCAL_EDITING'] = False
        self.assertEqual(self.client.get('/editor').status_code, 403)
        response = self.client.get('/api/works/999')
        self.assertEqual(response.status_code, 404)
        self.assertIn('error', response.get_json())

    def test_jinja_editor_renders_saved_values_as_text(self):
        saved = self.create()
        response = self.client.get('/editor', query_string={'work': saved['id']})
        self.assertEqual(response.status_code, 200)
        body = response.get_data(as_text=True)
        self.assertIn('나무', body)
        self.assertIn('&lt;원문&gt;', body)
        self.assertNotIn('첫 문장 <원문>', body)


if __name__ == '__main__':
    unittest.main()
