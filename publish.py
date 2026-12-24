import os, sys, json, datetime, urllib.request, urllib.error

API = 'https://backend.composio.dev/api/v3.1'
KEY = os.environ.get('COMPOSIO_API_KEY', '').strip()
if '=' in KEY:
    KEY = KEY.split('=', 1)[1]
KEY = KEY.strip().strip('"').strip("'")
GH = os.environ.get('GITHUB_TOKEN', '')
REPO = os.environ.get('GITHUB_REPOSITORY', 'Anyno71/reels-minimocodigo')
OWNER, NAME = REPO.split('/')
SLOTS = {'0 18 * * *': 'noon', '30 2 * * *': 'evening', '0 4 * * *': 'night'}


def http(method, url, body=None, headers=None, timeout=60):
    data = json.dumps(body).encode() if body is not None else None
    h = {'Content-Type': 'application/json', 'User-Agent': 'reels-bot'}
    h.update(headers or {})
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            return r.status, r.read()
    except urllib.error.HTTPError as e:
        return e.code, e.read()


def composio(slug, args, acct):
    code, raw = http('POST', '%s/tools/execute/%s' % (API, slug), {'connected_account_id': acct, 'user_id': 'minimocodigo', 'entity_id': 'minimocodigo', 'arguments': args, 'version': 'latest'}, {'x-api-key': KEY}, 300)
    try:
        j = json.loads(raw)
    except Exception:
        raise RuntimeError('%s: respuesta no valida (%s) %r' % (slug, code, raw[:200]))
    if code >= 300 or j.get('successful') is False or j.get('error'):
        raise RuntimeError('%s: %s' % (slug, json.dumps(j)[:500]))
    return j.get('data', j)


def account(toolkit):
    code, raw = http('GET', API + '/connected_accounts?limit=100', headers={'x-api-key': KEY})
    if code >= 300:
        raise RuntimeError('No pude leer las cuentas conectadas (%s): %r' % (code, raw[:200]))
    for a in json.loads(raw).get('items', []):
        tk = (a.get('toolkit') or {}).get('slug') or a.get('toolkit_slug')
        if tk == toolkit and str(a.get('status')).upper() == 'ACTIVE':
            return a['id']
    raise RuntimeError('No hay una cuenta activa de %s en Composio' % toolkit)


def find(o, key):
    if isinstance(o, dict):
        if key in o and isinstance(o[key], (str, int)):
            return str(o[key])
        for v in o.values():
            r = find(v, key)
            if r:
                return r
    elif isinstance(o, list):
        for v in o:
            r = find(v, key)
            if r:
                return r


def issue(title, body):
    print(title, body)
    if GH:
        http('POST', 'https://api.github.com/repos/%s/issues' % REPO, {'title': title, 'body': body, 'assignees': [OWNER]},
             {'Authorization': 'Bearer ' + GH, 'Accept': 'application/vnd.github+json'})


TARGETS = {'noon': (12, 0), 'evening': (20, 30), 'night': (22, 0)}


def pick_slot():
    """Elige el video que toca (hora El Salvador). Si todavia falta, espera al minuto exacto; si ya paso, lo publica de inmediato."""
    import time
    now = datetime.datetime.utcnow() - datetime.timedelta(hours=6)
    queue = json.load(open('queue.json'))
    pub = json.load(open('published.json'))
    today = now.date().isoformat()
    cands = []
    for slot, (hh, mm) in TARGETS.items():
        target = now.replace(hour=hh, minute=mm, second=0, microsecond=0)
        if ('%s_%s' % (today, slot)) in pub:
            continue
        if not any(q['date'] == today and q['slot'] == slot for q in queue):
            continue
        wait = (target - now).total_seconds()
        if -8 * 3600 <= wait <= 95 * 60:
            cands.append((wait, slot))
    if not cands:
        return None, None
    wait, slot = min(cands)
    if wait > 0:
        print('Esperando %d segundos hasta la hora exacta de %s' % (wait, slot))
        time.sleep(wait)
    return slot, today


def main():
    slot = os.environ.get('INPUT_SLOT')
    dry = os.environ.get('INPUT_DRY_RUN', 'false') == 'true'
    if slot:
        date = os.environ.get('INPUT_DATE') or (datetime.datetime.utcnow() - datetime.timedelta(hours=6)).date().isoformat()
    else:
        slot, date = pick_slot()
        if not slot:
            print('Nada pendiente por publicar en este momento.')
            return
    queue = json.load(open('queue.json'))
    pub = json.load(open('published.json'))
    item = next((q for q in queue if q['date'] == date and q['slot'] == slot), None)
    if not item:
        issue('No hay video en cola para %s (%s)' % (date, slot), 'Agrega el video a queue.json para que se publique.')
        return
    key = '%s_%s' % (date, slot)
    if key in pub and not dry:
        print('Ya estaba publicado', key)
        return
    try:
        if not KEY:
            raise RuntimeError('Falta el secreto COMPOSIO_API_KEY en el repositorio')
        url = 'https://%s.github.io/%s/%s' % (OWNER.lower(), NAME, item['file'])
        import time
        ok = False
        for _ in range(40):
            code, _b = http('HEAD', url)
            if code == 200:
                ok = True
                break
            time.sleep(15)
        if not ok:
            raise RuntimeError('El video no esta disponible en %s' % url)
        ig = account('instagram')
        trial = bool(item.get('trial'))
        args = {'ig_user_id': 'me', 'video_url': url, 'media_type': 'REELS', 'caption': item['caption'],
                'share_to_feed': not trial}
        if trial:
            args['trial_params'] = {'graduation_strategy': 'SS_PERFORMANCE'}
        note = ''
        try:
            cid = find(composio('INSTAGRAM_POST_IG_USER_MEDIA', args, ig), 'id')
        except Exception as e:
            if trial:
                note = 'Tu cuenta aun no cumple los requisitos de reels de prueba, asi que se publico como reel normal.'
                trial = False
                args.pop('trial_params', None)
                args['share_to_feed'] = True
                cid = find(composio('INSTAGRAM_POST_IG_USER_MEDIA', args, ig), 'id')
            else:
                raise
        if not cid:
            raise RuntimeError('Instagram no devolvio el id del contenedor')
        if dry:
            issue('Prueba correcta (sin publicar) %s %s' % (date, slot), 'Instagram acepto el video. Contenedor: %s' % cid)
            return
        mid = find(composio('INSTAGRAM_POST_IG_USER_MEDIA_PUBLISH', {'ig_user_id': 'me', 'creation_id': cid, 'max_wait_seconds': 240}, ig), 'id')
        link = ''
        try:
            link = find(composio('INSTAGRAM_GET_IG_MEDIA', {'ig_media_id': mid, 'fields': 'permalink'}, ig), 'permalink') or ''
        except Exception as e:
            print('sin enlace', e)
        pub[key] = {'media_id': mid, 'link': link, 'at': datetime.datetime.utcnow().isoformat() + 'Z', 'trial': trial}
        json.dump(pub, open('published.json', 'w'), indent=1)
        issue('Publicado: %s (%s %s)' % (item['title'], date, slot), '%s\n%s' % (('Reel de prueba (trial)' if trial else 'Reel normal') + ((' ' + note) if note else ''), link))
    except Exception as e:
        issue('Fallo la publicacion %s (%s)' % (date, slot), str(e)[:1500])
        sys.exit(1)


main()
