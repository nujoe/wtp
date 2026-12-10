import ipaddress
import secrets

from flask import abort, current_app, request, session


def require_editor():
    try:
        local = ipaddress.ip_address(request.remote_addr or '').is_loopback
    except ValueError:
        local = False
    if not current_app.config['LOCAL_EDITING'] or not local:
        abort(403, description='현재 편집 기능은 이 컴퓨터에서만 사용할 수 있습니다.')
    if request.headers.get('Sec-Fetch-Site') == 'cross-site':
        abort(403, description='다른 사이트에서 편집에 접근할 수 없습니다.')
    origin = request.headers.get('Origin')
    if origin is not None and origin != request.host_url.rstrip('/'):
        abort(403, description='동일한 출처에서만 편집할 수 있습니다.')
    if request.method not in ('GET', 'HEAD', 'OPTIONS'):
        expected = session.get('csrf_token', '')
        supplied = request.headers.get('X-CSRF-Token', '')
        if not expected or not secrets.compare_digest(expected, supplied):
            abort(403, description='편집 세션을 새로 열어주세요. CSRF 토큰이 일치하지 않습니다.')


def csrf_token():
    if 'csrf_token' not in session:
        session['csrf_token'] = secrets.token_urlsafe(32)
    return session['csrf_token']
