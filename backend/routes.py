import sqlite3

from flask import abort, jsonify, render_template, request
from werkzeug.exceptions import HTTPException

from . import assets, content
from .security import csrf_token, require_editor


def init_app(app):
    @app.before_request
    def protect_editor():
        if request.path == '/editor' or request.path.startswith('/api/editor/'):
            require_editor()

    @app.after_request
    def private_responses(response):
        if request.path.startswith(('/api/', '/editor')):
            response.headers['Cache-Control'] = 'no-store'
        response.headers['X-Content-Type-Options'] = 'nosniff'
        response.headers['X-Frame-Options'] = 'DENY'
        return response

    @app.errorhandler(HTTPException)
    def http_error(error):
        if request.path.startswith('/api/'):
            response = error.get_response()
            response.data = app.json.dumps({'error': error.description})
            response.content_type = 'application/json'
            return response
        return error

    @app.errorhandler(sqlite3.OperationalError)
    def database_error(error):
        app.logger.error('SQLite operation failed: %s', error)
        return jsonify(error='DB를 사용할 수 없습니다. init-db 실행 여부를 확인하고 잠시 후 다시 시도해주세요.'), 503

    @app.get('/')
    def index():
        return render_template('index.html')

    app.add_url_rule('/assets/<path:filename>', 'asset', assets.serve_asset)

    @app.get('/api/works')
    def works():
        return jsonify(works=content.list_works())

    @app.get('/api/works/<int:work_id>')
    def work(work_id):
        return jsonify(content.get_work(work_id))

    @app.get('/api/assets')
    def asset_list():
        return jsonify(assets=assets.list_assets())

    @app.get('/api/editor/session')
    def editor_session():
        return jsonify(csrf_token=csrf_token())

    @app.post('/api/editor/works')
    def create_work():
        return jsonify(content.save_work(request.get_json())), 201

    @app.put('/api/editor/works/<int:work_id>')
    def update_work(work_id):
        return jsonify(content.save_work(request.get_json(), work_id))

    @app.get('/editor')
    def editor():
        selected = None
        if 'work' in request.args:
            work_id = request.args.get('work', type=int)
            if work_id is None:
                abort(400, description='올바른 작품 ID가 필요합니다.')
            selected = content.get_work(work_id)
        return render_template('editor.html', works=content.list_works(), work=selected,
                               assets=assets.list_assets(), csrf_token=csrf_token())
