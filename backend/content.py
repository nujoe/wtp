from datetime import datetime, timezone
import re
import sqlite3

from werkzeug.exceptions import BadRequest, Conflict, NotFound

from .db import get_db


def list_works():
    return [dict(row) for row in get_db().execute('SELECT * FROM works ORDER BY sort_order, id')]


def get_work(work_id):
    connection = get_db()
    row = connection.execute('SELECT * FROM works WHERE id = ?', (work_id,)).fetchone()
    if row is None:
        raise NotFound('작품을 찾을 수 없습니다.')
    result = dict(row)
    result['blocks'] = [dict(b) for b in connection.execute(
        'SELECT * FROM blocks WHERE work_id = ? ORDER BY sort_order, id', (work_id,))]
    return result


def text_value(data, key, maximum, required=False):
    value = data.get(key, '')
    if not isinstance(value, str) or len(value) > maximum or (required and not value.strip()):
        raise BadRequest(f'{key}: 올바른 텍스트를 입력해주세요 (최대 {maximum}자).')
    return value


def integer(value, name, minimum=0):
    if type(value) is not int or not minimum <= value <= 2**31 - 1:
        raise BadRequest(f'{name}: {minimum} 이상의 정수가 필요합니다.')
    return value


def normalize(data, updating):
    allowed = {'id', 'slug', 'title', 'year', 'description', 'sort_order', 'version', 'updated_at', 'blocks'}
    if not isinstance(data, dict) or set(data) - allowed:
        raise BadRequest('작품 객체와 허용된 필드만 전달해주세요.')
    slug = text_value(data, 'slug', 120, True)
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', slug):
        raise BadRequest('slug에는 영문 소문자·숫자와 단어 사이 하이픈을 사용해주세요.')
    result = dict(slug=slug, title=text_value(data, 'title', 300, True).strip(),
                  year=text_value(data, 'year', 40), description=text_value(data, 'description', 30000),
                  sort_order=integer(data.get('sort_order', 0), 'sort_order'))
    result['version'] = integer(data.get('version'), 'version', 1) if updating else 1
    blocks = data.get('blocks')
    if not isinstance(blocks, list) or len(blocks) > 200:
        raise BadRequest('blocks에는 최대 200개의 콘텐츠 목록을 전달해주세요.')
    result['blocks'] = []
    seen = set()
    fields = {'id', 'work_id', 'kind', 'text', 'asset_id', 'caption', 'alt_text', 'print_asset_id', 'sort_order'}
    for index, block in enumerate(blocks):
        if not isinstance(block, dict) or set(block) - fields or block.get('kind') not in ('text', 'image', 'video'):
            raise BadRequest('블록은 text/image/video 중 하나여야 합니다.')
        item = {'kind': block['kind'], 'text': text_value(block, 'text', 100000),
                'caption': text_value(block, 'caption', 5000), 'alt_text': text_value(block, 'alt_text', 2000),
                'sort_order': index}
        for key in ('id', 'asset_id', 'print_asset_id'):
            item[key] = None if block.get(key) is None else integer(block[key], key, 1)
        if item['id'] is not None:
            if not updating or item['id'] in seen:
                raise BadRequest('기존 블록 ID는 수정 시 한 번만 사용할 수 있습니다.')
            seen.add(item['id'])
        if item['kind'] == 'text' and (item['asset_id'] or item['print_asset_id']):
            raise BadRequest('텍스트 블록에는 에셋을 지정할 수 없습니다.')
        if item['kind'] != 'text' and item['asset_id'] is None:
            raise BadRequest('이미지·영상 블록에는 에셋이 필요합니다.')
        result['blocks'].append(item)
    return result


def validate_references(connection, blocks, existing_ids):
    for block in blocks:
        if block['id'] is not None and block['id'] not in existing_ids:
            raise BadRequest('이 작품에 속하지 않는 블록입니다.')
        for key, prefix in (('asset_id', block['kind'] + '/'), ('print_asset_id', 'image/')):
            if block[key] is not None:
                asset = connection.execute('SELECT media_type FROM assets WHERE id = ?', (block[key],)).fetchone()
                if asset is None or not asset['media_type'].startswith(prefix):
                    raise BadRequest(f'{key}: 존재하는 {prefix} 형식의 에셋을 선택해주세요.')


def save_work(data, work_id=None):
    values = normalize(data, work_id is not None)
    connection = get_db()
    try:
        with connection:
            connection.execute('BEGIN IMMEDIATE')
            existing_ids = set()
            if work_id is not None:
                current = get_work(work_id)
                if current['version'] != values['version']:
                    raise Conflict('다른 편집 내용이 먼저 저장되었습니다. 현재 입력을 보관하고 최신 내용을 불러오세요.')
                existing_ids = {block['id'] for block in current['blocks']}
            validate_references(connection, values['blocks'], existing_ids)
            params = (values['slug'], values['title'], values['year'], values['description'],
                      values['sort_order'], datetime.now(timezone.utc).isoformat())
            if work_id is None:
                work_id = connection.execute(
                    'INSERT INTO works (slug,title,year,description,sort_order,updated_at) VALUES (?,?,?,?,?,?)', params).lastrowid
            else:
                connection.execute('UPDATE works SET slug=?,title=?,year=?,description=?,sort_order=?,updated_at=?,version=version+1 WHERE id=?',
                                   (*params, work_id))
            retained = set()
            for block in values['blocks']:
                params = tuple(block[key] for key in ('kind', 'text', 'asset_id', 'caption', 'alt_text', 'print_asset_id', 'sort_order'))
                if block['id'] is None:
                    connection.execute('INSERT INTO blocks (kind,text,asset_id,caption,alt_text,print_asset_id,sort_order,work_id) VALUES (?,?,?,?,?,?,?,?)',
                                       (*params, work_id))
                else:
                    retained.add(block['id'])
                    connection.execute('UPDATE blocks SET kind=?,text=?,asset_id=?,caption=?,alt_text=?,print_asset_id=?,sort_order=? WHERE id=? AND work_id=?',
                                       (*params, block['id'], work_id))
            for removed in existing_ids - retained:
                connection.execute('DELETE FROM blocks WHERE id=? AND work_id=?', (removed, work_id))
            result = get_work(work_id)
        return result
    except sqlite3.IntegrityError as error:
        raise Conflict('이미 사용 중인 slug이거나 데이터 참조가 충돌했습니다.') from error
