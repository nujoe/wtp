from pathlib import Path
import os
import secrets

from flask import Flask

from backend import assets, db, routes


def create_app(config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        DATABASE=str(Path(app.instance_path) / 'archive.sqlite3'),
        ASSETS_DIR=Path(__file__).resolve().parent / 'assets',
        LOCAL_EDITING=True,
        TRUSTED_HOSTS=['localhost', '127.0.0.1', '[::1]'],
        MAX_CONTENT_LENGTH=2 * 1024 * 1024,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE='Strict',
    )
    if config:
        app.config.update(config)
    if not app.config.get('SECRET_KEY'):
        Path(app.instance_path).mkdir(parents=True, exist_ok=True)
        key_path = Path(app.instance_path) / 'session.key'
        try:
            fd = os.open(key_path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
        except FileExistsError:
            pass
        else:
            with os.fdopen(fd, 'w') as stream:
                stream.write(secrets.token_hex(32))
        app.config['SECRET_KEY'] = key_path.read_text()
    db.init_app(app)
    assets.init_app(app)
    routes.init_app(app)
    return app


app = create_app()
