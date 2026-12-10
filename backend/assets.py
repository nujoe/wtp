import hashlib
import mimetypes
from pathlib import Path
import struct
import subprocess

import click
from flask import abort, current_app, send_from_directory, url_for
from flask.cli import with_appcontext

from .db import get_db


def safe_file(filename):
    root = Path(current_app.config['ASSETS_DIR']).resolve()
    relative = Path(filename)
    if relative.is_absolute() or any(part.startswith('.') for part in relative.parts):
        return None
    path = root / relative
    if any(p.is_symlink() for p in (path, *path.parents) if p != root and root in p.parents):
        return None
    if not path.resolve().is_relative_to(root) or not path.is_file():
        return None
    return path


def dimensions(path, mime):
    """Read common raster headers; unknown dimensions stay unknown."""
    with path.open('rb') as stream:
        header = stream.read(24)
        if mime == 'image/png' and header[:8] == b'\x89PNG\r\n\x1a\n' and len(header) == 24:
            return struct.unpack('>II', header[16:24])
        if mime == 'image/gif' and len(header) >= 10:
            return struct.unpack('<HH', header[6:10])
        if mime == 'image/jpeg':
            stream.seek(2)
            while True:
                byte = stream.read(1)
                if not byte:
                    break
                if byte != b'\xff':
                    continue
                marker = stream.read(1)
                while marker == b'\xff':
                    marker = stream.read(1)
                if not marker or marker[0] in (0xDA, 0xD9):
                    break
                if marker[0] in (0, 1, *range(0xD0, 0xD9)):
                    continue
                length = stream.read(2)
                if len(length) != 2:
                    break
                size = int.from_bytes(length, 'big')
                if size < 2:
                    break
                if marker[0] in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                    data = stream.read(5)
                    if len(data) == 5:
                        height, width = struct.unpack('>HH', data[1:])
                        return width, height
                    break
                stream.seek(size - 2, 1)
    return None, None


def list_assets():
    result = []
    for row in get_db().execute('SELECT * FROM assets ORDER BY relative_path'):
        item = dict(row)
        item['format_mismatch'] = bool(item['format_mismatch'])
        item['url'] = url_for('asset', filename=item['relative_path'])
        result.append(item)
    return result


def serve_asset(filename):
    path = safe_file(filename)
    if path is None:
        abort(404)
    return send_from_directory(current_app.config['ASSETS_DIR'], filename)


@click.command('import-assets')
@with_appcontext
def import_assets_command():
    """Index image/video files without moving or renaming them."""
    root = Path(current_app.config['ASSETS_DIR']).resolve()
    records = []
    skipped = 0
    for candidate in sorted(root.rglob('*')):
        if not candidate.is_file():
            continue
        relative = candidate.relative_to(root).as_posix()
        path = safe_file(relative)
        if path is None:
            skipped += 1
            continue
        try:
            mime = subprocess.run(['file', '--brief', '--mime-type', str(path)], check=True,
                                  capture_output=True, text=True, timeout=120).stdout.strip()
        except (OSError, subprocess.SubprocessError) as error:
            raise click.ClickException(f'파일 형식 확인 실패: {relative}: {error}') from error
        if not mime.startswith(('image/', 'video/')):
            skipped += 1
            continue
        with path.open('rb') as stream:
            checksum = hashlib.file_digest(stream, 'sha256').hexdigest()
        width, height = dimensions(path, mime)
        declared = mimetypes.guess_type(relative)[0]
        if declared == 'image/x-icon':
            declared = 'image/vnd.microsoft.icon'
        records.append((relative, mime, width, height, checksum, int(declared is not None and declared != mime)))
    connection = get_db()
    with connection:
        connection.executemany('''INSERT INTO assets (relative_path,media_type,width,height,checksum,format_mismatch)
            VALUES (?,?,?,?,?,?) ON CONFLICT(relative_path) DO UPDATE SET
            media_type=excluded.media_type,width=excluded.width,height=excluded.height,
            checksum=excluded.checksum,format_mismatch=excluded.format_mismatch''', records)
    click.echo(f'에셋 {len(records)}개 등록/갱신, {skipped}개 제외. 원본 파일은 변경하지 않았습니다.')


def init_app(app):
    app.cli.add_command(import_assets_command)
