import os, sys, json, urllib.request, urllib.error

API = 'https://backend.composio.dev/api/v3'
KEY = os.environ.get('COMPOSIO_API_KEY', '').strip()
if '=' in KEY:
    KEY = KEY.split('=', 1)[1]
KEY = KEY.strip().strip('"').strip("'")
GH = os.environ.get('GITHUB_TOKEN', '')
REPO = os.environ.get('GITHUB_REPOSITORY', 'Anyno71/reels-minimocodigo')
OWNER = REPO.split('/')[0]


def http(method, url, body=None, headers=None):
    data = json.dumps(body).encode() if body is not None else None
    h = {'Content-Type': 'application/json', 'User-Agent': 'reels-bot'}
    h.update(headers or {})
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data=data, method=method, headers=h), timeout=60) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def call(method, path, body=None):
    code, raw = http(method, API + path, body, {'x-api-key': KEY})
    try:
        return code, json.loads(raw)
    except Exception:
        return code, {'raw': raw[:300].decode('utf-8', 'ignore')}


def issue(title, body):
    print(title, body)
    if GH:
        http('POST', 'https://api.github.com/repos/%s/issues' % REPO, {'title': title, 'body': body, 'assignees': [OWNER]},
             {'Authorization': 'Bearer ' + GH, 'Accept': 'application/vnd.github+json'})


def find(o, key):
    if isinstance(o, dict):
        if key in o and isinstance(o[key], str):
            return o[key]
        for v in o.values():
            r = find(v, key)
            if r:
                return r
    elif isinstance(o, list):
        for v in o:
            r = find(v, key)
            if r:
                return r


code, d = call('GET', '/connected_accounts?limit=100')
cuentas = [((a.get('toolkit') or {}).get('slug'), str(a.get('status'))) for a in d.get('items', [])] if code < 300 else []
print('cuentas', cuentas, code)
if code >= 300:
    issue('No pude leer tu cuenta de Composio', json.dumps(d)[:1200])
    sys.exit(1)
if ('instagram', 'ACTIVE') in cuentas:
    issue('Instagram ya esta conectado', 'Ya hay una cuenta de Instagram activa en este proyecto de Composio.')
    sys.exit(0)
code, d = call('GET', '/auth_configs?limit=100')
cfg = next((c for c in d.get('items', []) if (c.get('toolkit') or {}).get('slug') == 'instagram'), None) if code < 300 else None
if not cfg:
    code, d = call('POST', '/auth_configs', {'toolkit': {'slug': 'instagram'}, 'auth_config': {'type': 'use_composio_managed_auth'}})
    if code >= 300:
        issue('No pude crear la configuracion de Instagram', json.dumps(d)[:1500])
        sys.exit(1)
    cfg = d.get('auth_config') or d
acid = cfg.get('id') or find(cfg, 'id')
code, d = call('POST', '/connected_accounts/link', {'auth_config_id': acid, 'user_id': 'minimocodigo'})
link = find(d, 'redirect_url')
if code >= 300 or not link:
    issue('No pude crear el enlace para conectar Instagram', json.dumps(d)[:1500])
    sys.exit(1)
issue('Conecta Instagram (toca el enlace)', 'Abre este enlace, inicia sesion con la cuenta @minimocodigo y acepta los permisos:\n\n%s' % link)
