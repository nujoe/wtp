from pathlib import Path
import sqlite3

import click
from flask import current_app, g
from flask.cli import with_appcontext


def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(current_app.config['DATABASE'], timeout=5)
        g.db.row_factory = sqlite3.Row
        g.db.execute('PRAGMA foreign_keys = ON')
    return g.db


def close_db(error=None):
    connection = g.pop('db', None)
    if connection is not None:
        connection.close()


@click.command('init-db')
@with_appcontext
def init_db_command():
    """Initialize schema once; never drop existing content."""
    Path(current_app.config['DATABASE']).parent.mkdir(parents=True, exist_ok=True)
    connection = get_db()
    version = connection.execute('PRAGMA user_version').fetchone()[0]
    if version == 0:
        connection.executescript(Path(__file__).with_name('schema.sql').read_text())
    elif version != 1:
        raise click.ClickException(f'지원하지 않는 DB 버전: {version}. 데이터는 변경하지 않았습니다.')
    click.echo('DB 준비 완료 (schema version 1, 기존 데이터 보존).')


def init_app(app):
    app.teardown_appcontext(close_db)
    app.cli.add_command(init_db_command)
