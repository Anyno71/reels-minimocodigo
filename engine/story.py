import math, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from reel import W, H, FPS, SH, F, cl, eo, eb, seg, lerp, tw, rr, ctext, grad
import reel_tpl as rt

MONO = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
_fm = {}
def FM(sz):
    if sz not in _fm: _fm[sz] = ImageFont.truetype(MONO, sz)
    return _fm[sz]
BGS = [((18, 16, 40), (60, 24, 70)), ((10, 14, 40), (24, 40, 90)), ((20, 14, 40), (70, 20, 60)), ((50, 10, 20), (110, 20, 30)),
       ((40, 12, 24), (80, 16, 30)), ((16, 22, 44), (30, 48, 90)), ((14, 14, 36), (34, 26, 80)), ((10, 16, 30), (18, 40, 70)),
       ((30, 10, 26), (80, 14, 40)), ((6, 4, 12), (30, 6, 18)), ((30, 16, 70), (100, 30, 110))]
def bgc(si, y):
    c1, c2 = BGS[si]; k = cl(y / H)
    return tuple(int(lerp(c1[i], c2[i], k)) for i in range(3))

def caps_story(d, words, t, sd):
    a, b, cur = rt.chunk_info(words, t, sd); f = F(60); lines, sp = rt._lines(d, words, a, b, f)
    for li, ln in enumerate(lines):
        lw = sum(tw(d, words[k], f) for k in ln) + sp * (len(ln) - 1); x = W / 2 - lw / 2; y = 190 + li * 80
        for k in ln:
            col = (255, 222, 64) if k == cur else ((255, 255, 255) if k < cur else (165, 172, 208))
            d.text((x + 3, y + 3), words[k], font=f, fill=SH); d.text((x, y), words[k], font=f, fill=col); x += tw(d, words[k], f) + sp

_TH = [random.Random(7).random() for _ in range(18 * 14)]
def a1(d, t, sd):
    rr(d, (110, 470, 610, 560), 24, (255, 196, 60)); ctext(d, 360, 487, 'TIENDA ONLINE', F(44), (60, 30, 10))
    for i in range(10): d.rectangle((90 + i * 54, 570, 144 + i * 54, 640), fill=(235, 70, 90) if i % 2 == 0 else (250, 250, 252))
    rr(d, (110, 640, 610, 1000), 16, (246, 238, 226))
    rr(d, (160, 690, 370, 950), 14, (120, 190, 235)); rr(d, (410, 690, 560, 1000), 14, (150, 95, 60)); d.ellipse((530, 850, 546, 866), fill=(255, 222, 64))
    for k in range(3): rr(d, (180 + k * 60, 860, 225 + k * 60, 930), 8, (255, 120 + k * 45, 80))
    n = int(200 * eo(seg(t, 0.2, 0.7 * sd)))
    rr(d, (160, 1020, 560, 1130), 22, (20, 20, 50)); ctext(d, 360, 1030, 'PEDIDOS HOY', F(24), (160, 170, 220)); ctext(d, 360, 1058, str(n), F(52), (80, 235, 150))
    pr = seg(t, 0.72 * sd, sd)
    if pr > 0:
        for gy in range(14):
            for gx in range(18):
                if _TH[gy * 18 + gx] < pr:
                    x = 70 + gx * 34; y = 440 + gy * 50
                    d.rectangle((x, y, x + 34, y + 50), fill=bgc(0, y + 25))
def a2(d, t, sd):
    d.ellipse((500, 380, 620, 500), fill=(255, 236, 170)); d.ellipse((530, 365, 650, 485), fill=bgc(1, 430))
    for k, (x, y) in enumerate([(120, 420), (220, 470), (330, 400), (420, 460), (160, 530)]):
        r = 3 + int(2 * (0.5 + 0.5 * math.sin(t * 3 + k))); d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255))
    rr(d, (70, 900, 650, 1010), 18, (110, 70, 50)); rr(d, (90, 810, 630, 920), 22, (220, 230, 250))
    rr(d, (110, 770, 250, 850), 30, (250, 250, 255)); d.ellipse((135, 755, 235, 855), fill=(240, 190, 150))
    d.arc((150, 790, 185, 815), 20, 160, fill=(60, 40, 30), width=4); d.arc((190, 790, 225, 815), 20, 160, fill=(60, 40, 30), width=4)
    rr(d, (255, 800, 630, 920), 26, (60, 170, 160))
    for k in range(3): d.line((300 + k * 100, 815, 300 + k * 100, 915), fill=(45, 140, 135), width=5)
    rr(d, (560, 800, 650, 905), 10, (90, 60, 45)); rr(d, (578, 700, 632, 800), 10, (30, 30, 60)); rr(d, (584, 710, 626, 790), 6, (70, 90, 140))
    for k, (s, ch) in enumerate([(40, 'z'), (54, 'Z'), (70, 'Z')]):
        yy = 740 - k * 70 - ((t * 35 + k * 30) % 40); ctext(d, 300 + k * 46, yy, ch, F(s), (210, 220, 255))
def a3(d, t, sd):
    sh = int(7 * math.sin(t * 55)) if (t % 1.2) < 0.5 else 0
    x0, y0, x1, y1 = 160 + sh, 450, 560 + sh, 1110
    rr(d, (x0 + 8, y0 + 12, x1 + 8, y1 + 12), 48, SH); rr(d, (x0, y0, x1, y1), 48, (36, 38, 60)); rr(d, (x0 + 14, y0 + 16, x1 - 14, y1 - 16), 36, (14, 16, 34))
    ctext(d, (x0 + x1) // 2, y0 + 56, '3:07', F(78), (255, 255, 255)); ctext(d, (x0 + x1) // 2, y0 + 150, 'madrugada', F(26), (160, 170, 210))
    notes = [('Pedido fallido', 'Pago no procesado'), ('Cliente molesto', '¿Dónde está mi pedido?'), ('Tu web no carga', 'Sitio no disponible')]
    for i, (a, b) in enumerate(notes):
        s = (0.18 + 0.25 * i) * sd; p = eb(seg(t, s, s + 0.15 * sd)); xo = int((1 - p) * 420); y = y0 + 210 + i * 140
        rr(d, (x0 + 26 + xo, y, x1 - 26 + xo, y + 120), 22, (250, 250, 255)); d.ellipse((x0 + 42 + xo, y + 34, x0 + 86 + xo, y + 78), fill=(235, 70, 90))
        d.text((x0 + 100 + xo, y + 20), a, font=F(24), fill=(30, 30, 50)); d.text((x0 + 100 + xo, y + 62), b, font=F(19), fill=(90, 94, 120))
def a4(d, t, sd):
    sh = int(10 * math.sin(t * 50) * math.exp(-t * 2)); x0, y0, x1, y1 = 70 + sh, 470, 650 + sh, 960
    rr(d, (x0 + 8, y0 + 12, x1 + 8, y1 + 12), 30, SH); rr(d, (x0, y0, x1, y1), 30, (250, 246, 246))
    rr(d, (x0, y0, x1, y0 + 80), 30, (235, 222, 225)); d.rectangle((x0, y0 + 45, x1, y0 + 80), fill=(235, 222, 225))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]): d.ellipse((x0 + 28 + i * 36, y0 + 28, x0 + 50 + i * 36, y0 + 50), fill=c)
    rr(d, (x0 + 24, y0 + 104, x1 - 24, y0 + 168), 32, (255, 255, 255), (230, 150, 160), 3); d.text((x0 + 52, y0 + 118), 'mitienda.com', font=F(30), fill=(40, 44, 70))
    cx = (x0 + x1) // 2
    if t < 0.05 + 0.6 * sd: d.arc((cx - 50, y0 + 260, cx + 50, y0 + 360), t * 300, t * 300 + 260, fill=(120, 130, 170), width=12)
    else:
        pulse = 0.5 + 0.5 * math.sin(t * 10)
        ctext(d, cx, y0 + 175, '500', F(170), (int(200 + 55 * pulse), 50, 70)); ctext(d, cx, y0 + 395, 'Error interno del servidor', F(28), (60, 40, 50))
def a5(d, t, sd):
    rr(d, (88, 482, 648, 892), 28, SH); rr(d, (80, 470, 640, 880), 28, (246, 248, 253)); ctext(d, 360, 488, 'ventas por hora', F(28), (90, 96, 130))
    pts = [(120, 570), (190, 550), (260, 580), (330, 560), (390, 610), (430, 700), (480, 760), (540, 810), (600, 840)]
    pr = seg(t, 0.08 * sd, 0.9 * sd); k = pr * (len(pts) - 1); i = int(k); vis = list(pts[:i + 1])
    if i < len(pts) - 1:
        f = k - i; a, b = pts[i], pts[i + 1]; vis.append((lerp(a[0], b[0], f), lerp(a[1], b[1], f)))
    if len(vis) > 1: d.line(vis, fill=(235, 70, 90), width=10, joint='curve')
    ex, ey = vis[-1]; d.ellipse((ex - 14, ey - 14, ex + 14, ey + 14), fill=(235, 70, 90))
    n = int(3480 * eo(pr)); ctext(d, 360, 925, '-$' + format(n, ','), F(90), (255, 90, 110), SH); ctext(d, 360, 1045, 'en ventas perdidas', F(32), (255, 255, 255))
def a6(d, t, sd):
    for i, s in enumerate(['Hosting', 'Dominio', 'Pagos']):
        y = 490 + i * 170; st = (0.12 + 0.25 * i) * sd
        p = eb(seg(t, st - 0.1 * sd, st + 0.1 * sd)); xo = int((1 - p) * -700)
        rr(d, (80 + xo + 8, y + 10, 640 + xo + 8, y + 130), 30, SH); rr(d, (80 + xo, y, 640 + xo, y + 120), 30, (246, 248, 253))
        d.text((120 + xo, y + 26), s, font=F(48), fill=(30, 34, 60))
        c = eb(seg(t, st + 0.1 * sd, st + 0.2 * sd))
        if c > 0.05:
            r = int(34 * c); cx, cy = 580 + xo, y + 60
            d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(60, 200, 120))
            if c > 0.5: d.line([(cx - 14, cy), (cx - 4, cy + 12), (cx + 16, cy - 12)], fill=(255, 255, 255), width=7)
    q = eb(seg(t, 0.82 * sd, 0.95 * sd))
    if q > 0.05: ctext(d, 360, 1000, '?', F(int(150 * q) + 1), (255, 222, 64), SH)
def a7(d, t, sd):
    rr(d, (178, 462, 558, 1122), 48, SH); rr(d, (170, 450, 550, 1110), 48, (26, 28, 52))
    ctext(d, 360, 490, '3:12 AM', F(40), (180, 190, 230)); miss = t > 0.05 + 0.72 * sd
    for k in range(3):
        u = ((t * 70 + k * 35) % 105) / 105; r = 80 + int(105 * u)
        c = (30, 30, 50) if miss else (int(20 + 60 * (1 - u)), int(20 + 100 * (1 - u)), int(20 + 235 * (1 - u)))
        d.ellipse((360 - r, 650 - r, 360 + r, 650 + r), outline=c, width=4)
    r = int(70 * (1 + 0.04 * math.sin(t * 12))); d.ellipse((360 - r, 650 - r, 360 + r, 650 + r), fill=(80, 120, 255)); ctext(d, 360, 605, 'P', F(84), (255, 255, 255))
    ctext(d, 360, 780, 'Programador', F(44), (255, 255, 255))
    if not miss: ctext(d, 360, 845, 'Llamando' + '.' * (1 + int(t * 3) % 3), F(32), (170, 180, 220))
    else: ctext(d, 360, 845, 'Sin respuesta', F(34), (255, 90, 110))
    d.ellipse((314, 960, 406, 1052), fill=(235, 70, 90)); rr(d, (334, 998, 386, 1014), 8, (255, 255, 255))
CODE = ['function cargarTienda() {', '  const pedidos = obtener();', '  mostrarProductos(pedidos);', '  validarPagos(cliente);', '  guardarCarrito(sesion);',
        '  actualizarStock();', '  enviarCorreo(factura);', '  registrarVenta(total);', '  limpiarCache();', '  cerrarSesion(token);', '}']
SUS = '  ejecutar(decodificar("a9f3c1e7"));'
def editor(d, x0, y0, x1, y1):
    rr(d, (x0 + 8, y0 + 12, x1 + 8, y1 + 12), 26, SH); rr(d, (x0, y0, x1, y1), 26, (24, 26, 40))
    rr(d, (x0, y0, x1, y0 + 60), 26, (40, 42, 62)); d.rectangle((x0, y0 + 30, x1, y0 + 60), fill=(40, 42, 62))
    for i, c in enumerate([(255, 95, 86), (255, 189, 46), (39, 201, 63)]): d.ellipse((x0 + 24 + i * 32, y0 + 20, x0 + 42 + i * 32, y0 + 38), fill=c)
    d.text((x0 + 170, y0 + 14), 'tienda.js', font=F(24), fill=(170, 176, 210))
def code_line(d, x, y, s, shown):
    f = FM(24); txt = s[:shown]; base = (190, 210, 255); kw = None
    for w in ('function', 'const'):
        if txt.strip().startswith(w): kw = w
    if kw:
        i = txt.index(kw); pre = txt[:i]; xx = x
        d.text((xx, y), pre, font=f, fill=base); xx += tw(d, pre, f)
        d.text((xx, y), kw, font=f, fill=(255, 121, 198)); xx += tw(d, kw, f)
        d.text((xx, y), txt[i + len(kw):], font=f, fill=base)
    else: d.text((x, y), txt, font=f, fill=base)
def a8(d, t, sd):
    x0, y0, x1, y1 = 60, 460, 660, 1080; editor(d, x0, y0, x1, y1)
    total = sum(len(s) for s in CODE); k = int(total * seg(t, 0.05 * sd, 0.85 * sd))
    for i, s in enumerate(CODE):
        y = y0 + 84 + i * 46; n = min(len(s), max(0, k)); k -= len(s)
        d.text((x0 + 24, y), str(i + 1), font=FM(22), fill=(90, 96, 130))
        if n > 0: code_line(d, x0 + 72, y, s, n)
def a9(d, t, sd):
    x0, y0, x1, y1 = 60, 460, 660, 1080; editor(d, x0, y0, x1, y1)
    lines = CODE[:5] + [SUS] + CODE[5:]
    for i, s in enumerate(lines):
        y = y0 + 84 + i * 42
        d.text((x0 + 24, y), str(i + 1), font=FM(22), fill=(90, 96, 130))
        if s == SUS:
            pulse = 0.5 + 0.5 * math.sin(t * 9); p = eb(seg(t, 0.15 * sd, 0.3 * sd))
            if p > 0.05:
                rr(d, (x0 + 8, y - 6, x1 - 8, y + 34), 10, (int(110 + 70 * pulse), 20, 45))
                rr(d, (x1 - 150, y - 44, x1 - 20, y - 10), 12, (235, 70, 90)); ctext(d, x1 - 85, y - 44, 'NUEVA', F(22), (255, 255, 255))
            d.text((x0 + 72, y), s, font=FM(24), fill=(255, 230, 235))
        else: code_line(d, x0 + 72, y, s, len(s))
def a10(d, t, sd):
    txt = 'ejecutar(decodificar("a9f3c1e7"));'; f = FM(30); w = tw(d, txt, f); flick = 0.6 + 0.4 * math.sin(t * 14) * math.sin(t * 5)
    for ox, oy in [(-3, 0), (3, 0), (0, -3), (0, 3)]: d.text((360 - w / 2 + ox, 700 + oy), txt, font=f, fill=(140, 20, 50))
    d.text((360 - w / 2, 700), txt, font=f, fill=(255, int(80 + 120 * flick), int(100 + 100 * flick)))
    q = eb(seg(t, 0.4 * sd, 0.9 * sd))
    if q > 0.05: ctext(d, 360, 790, '?', F(int(280 * q) + 1), (255, 222, 64), SH)
def a11(d, t, sd):
    p = eb(seg(t, 0, 0.3 * sd)); ctext(d, 360, 470, 'PARTE 2', F(int(130 * p) + 1), (255, 222, 64), SH)
    q = eb(seg(t, 0.2 * sd, 0.45 * sd)); ctext(d, 360, 660, 'MAÑANA', F(int(84 * q) + 1), (255, 255, 255), SH)
    sw = math.sin(t * 14) * 8 if t % 1.5 < 0.6 else 0; bx, by = 360 + sw, 930; c = (255, 222, 64)
    d.pieslice((bx - 70, by - 140, bx + 70, by), 180, 360, fill=c); d.rectangle((bx - 70, by - 70, bx + 70, by + 40), fill=c)
    d.rectangle((bx - 86, by + 40, bx + 86, by + 62), fill=c); d.ellipse((bx - 18, by + 62, bx + 18, by + 98), fill=c)
    z = eb(seg(t, 0.55 * sd, 0.8 * sd))
    if z > 0.3: rr(d, (90, 1050, 630, 1130), 40, (235, 70, 90)); ctext(d, 360, 1066, 'Seguir @minimocodigo', F(36), (255, 255, 255))

typ = [('tick', 0.1 + 0.75 * i / 17) for i in range(18)]
def S(i, art, cap, spoken, pad, sfx, **o): return rt.mk(art, cap, spoken, pad, sfx, BGS[i], caps_story, **o)
T1 = [
 S(0, a1, 'Esta tienda vendía 200 pedidos al día. Y una noche… desapareció de internet.', 'Esta tienda vendía doscientos pedidos al día. Y una noche... desapareció de internet.', 0.3, [('hit', 0.0), ('glitch', 0.72), ('hit', 0.9)], kb=0.05),
 S(1, a2, 'Su dueño, Marco, dormía tranquilo. La página funcionaba perfecto. O eso creía.', 'Su dueño, Marco, dormía tranquilo. La página funcionaba perfecto. O eso creía.', 0.35, [('whoosh', 0), ('pop', 0.35)]),
 S(2, a3, 'A las 3:07 de la madrugada, su celular empezó a vibrar. Clientes molestos. Pedidos que no entraban.', 'A las tres con siete de la madrugada, su celular empezó a vibrar. Clientes molestos. Pedidos que no entraban.', 0.35, [('whoosh', 0), ('buzz', 0.12), ('notify', 0.3), ('notify', 0.55), ('notify', 0.8)]),
 S(3, a4, 'Abrió la página y vio esto: Error 500.', 'Abrió la página y vio esto: error quinientos.', 0.4, [('whoosh', 0), ('hit', 0.6), ('buzz', 0.62), ('glitch', 0.62)]),
 S(4, a5, 'Cada minuto caído eran ventas perdidas. Dinero esfumándose en tiempo real.', 'Cada minuto caído eran ventas perdidas. Dinero esfumándose en tiempo real.', 0.3, [('riser', 0.0)]),
 S(5, a6, 'Revisó el hosting. El dominio. Los pagos. Todo parecía normal.', 'Revisó el hosting. El dominio. Los pagos. Todo parecía normal.', 0.35, [('whoosh', 0), ('pop', 0.27), ('pop', 0.5), ('pop', 0.74), ('pop', 0.9)]),
 S(6, a7, 'Llamó a su programador. Nadie contestó. Eran las 3:12 de la madrugada.', 'Llamó a su programador. Nadie contestó. Eran las tres y doce de la madrugada.', 0.4, [('whoosh', 0), ('ring', 0.05), ('fail', 0.72)]),
 S(7, a8, 'Entonces Marco abrió el código… y encontró algo que nadie había escrito.', 'Entonces Marco abrió el código... y encontró algo que nadie había escrito.', 0.35, [('whoosh', 0)] + typ),
 S(8, a9, 'Una línea extraña, escondida entre cientos. Y no estaba ahí ayer.', 'Una línea extraña, escondida entre cientos. Y no estaba ahí ayer.', 0.5, [('whoosh', 0), ('glitch', 0.3), ('hit', 0.32)], kb=0.09),
 S(9, a10, 'Lo que esa línea hacía… lo cambió todo.', 'Lo que esa línea hacía... lo cambió todo.', 1.3, [('heartbeat', 0.0), ('sting', 0.0), ('heartbeat', 0.45), ('glitch', 0.8)], kb=0.12, vig=0.8, fo=0.6),
 S(10, a11, 'Mañana te cuento qué escondía. Sigue @minimocodigo para no perderte la parte 2.', 'Mañana te cuento qué escondía. Sigue a mínimo código para no perderte la parte dos.', 1.0, [('whoosh', 0), ('pop', 0.3), ('pop', 0.5), ('notify', 0.62)]),
]
