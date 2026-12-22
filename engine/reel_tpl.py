import math, random, os, json, subprocess, time, wave, urllib.request
import numpy as np
from PIL import Image, ImageDraw
from reel import W, H, FPS, SH, F, cl, eo, eb, seg, lerp, tw, rr, ctext, grad
import reel2

OL = (20, 16, 30)

def chunk_info(words, t, sd):
    n = len(words); wts = [len(w) + 1 + (4 if w[-1] in ',.:…?!' else 0) for w in words]; tot = sum(wts)
    st = []; acc = 0
    for w in wts: st.append(sd * acc / tot); acc += w
    st.append(sd + 99); cur = n - 1
    for i in range(n):
        if t < st[i + 1]: cur = i; break
    chunks = []; i = 0
    while i < n:
        j = i
        while j < n and j - i < 3:
            j += 1
            if words[j - 1][-1] in ',.:…?!': break
        if n - j == 1: j = n
        chunks.append((i, j)); i = j
    a, b = chunks[-1]
    for (x, y) in chunks:
        if x <= cur < y: a, b = x, y; break
    return a, b, cur

def _lines(d, words, a, b, f):
    sp = tw(d, ' ', f); idx = list(range(a, b))
    total = sum(tw(d, words[k], f) for k in idx) + sp * (len(idx) - 1); lines = [idx]
    if total > W - 80 and len(idx) > 1:
        m = (len(idx) + 1) // 2; lines = [idx[:m], idx[m:]]
    return lines, sp

def caps_t2(d, words, t, sd):
    a, b, cur = chunk_info(words, t, sd); f = F(52); lines, sp = _lines(d, words, a, b, f)
    for li, ln in enumerate(lines):
        lw = sum(tw(d, words[k], f) for k in ln) + sp * (len(ln) - 1); x = W / 2 - lw / 2; y = 190 + li * 74
        for k in ln:
            w = tw(d, words[k], f)
            d.text((x + 2, y + 2), words[k], font=f, fill=(10, 30, 70))
            if k == cur:
                d.text((x, y), words[k], font=f, fill=(255, 255, 255))
                bx0, by0, bx1, by1 = x - 10, y + 4, x + w + 10, y + 68
                rr(d, (bx0, by0, bx1, by1), 10, None, (255, 255, 255), 3)
                for (px, py) in [(bx0, by0), (bx1, by0), (bx0, by1), (bx1, by1)]:
                    d.ellipse((px - 6, py - 6, px + 6, py + 6), fill=(255, 255, 255), outline=(60, 110, 200), width=2)
            else:
                d.text((x, y), words[k], font=f, fill=(215, 226, 248) if k < cur else (170, 192, 228))
            x += w + sp

def caps_t3(d, words, t, sd):
    a, b, cur = chunk_info(words, t, sd)
    for fs in (64, 56, 48, 42, 36):
        f = F(fs); lines, sp = _lines(d, words, a, b, f)
        if max(sum(tw(d, words[k], f) for k in ln) + sp * (len(ln) - 1) for ln in lines) <= W - 50: break
    for li, ln in enumerate(lines):
        lw = sum(tw(d, words[k], f) for k in ln) + sp * (len(ln) - 1); x = W / 2 - lw / 2; y = 890 + li * (fs + 20)
        for k in ln:
            d.text((x, y), words[k], font=f, fill=(255, 222, 64) if k == cur else (255, 255, 255), stroke_width=8, stroke_fill=OL)
            x += tw(d, words[k], f) + sp

def brand(d, y=384):
    f = F(24); s = '@minimocodigo'; w = tw(d, s, f); x = W - 34 - w - 40; c = (255, 255, 255)
    rr(d, (x, y, x + 28, y + 28), 8, None, c, 3); d.ellipse((x + 8, y + 8, x + 20, y + 20), outline=c, width=3); d.text((x + 38, y - 2), s, font=f, fill=c)

SEA = 700
PROF = [(480, 700), (560, 760), (700, 880), (900, 960), (1300, 990), (1700, 985), (2000, 950), (2200, 860), (2320, 760), (2400, 700)]
CP = [(440, 696), (500, 704)] + [(x, y - 7) for x, y in PROF[1:-1]] + [(2380, 700), (2470, 690)]
def _plen(pts):
    L = [0.0]
    for i in range(1, len(pts)): L.append(L[-1] + math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]))
    return L
CPL = _plen(CP)
def cpos(s, dy=0):
    q = s * CPL[-1]
    for i in range(1, len(CP)):
        if q <= CPL[i]:
            f = (q - CPL[i - 1]) / max(1e-6, CPL[i] - CPL[i - 1]); return (lerp(CP[i - 1][0], CP[i][0], f), lerp(CP[i - 1][1], CP[i][1], f) + dy)
    return (CP[-1][0], CP[-1][1] + dy)
EXTRA = [(-16, (236, 72, 160)), (-32, (90, 230, 150)), (-48, (255, 150, 60)), (-64, (170, 120, 255))]
_BUB = [(random.Random(k).uniform(520, 2300), random.Random(k + 99).uniform(730, 960), random.Random(k + 7).uniform(2, 4)) for k in range(40)]

def quads(d, tr, top, base, cols):
    for i in range(len(top) - 1):
        d.polygon([tr(*top[i]), tr(*top[i + 1]), tr(top[i + 1][0], base), tr(top[i][0], base)], fill=cols[i % len(cols)])

def world(d, t, cx, cy, z, o):
    tr = lambda x, y: ((x - cx) * z + 360, (y - cy) * z + 760)
    pr = lambda x, y, f: ((x - cx) * z * f + 360, (y - cy) * z + 760)
    sx, sy = pr(1500, 170, 0.25); r = int(70 * cl(z, 0.6, 1.3))
    for k, c in ((3, (255, 246, 200)), (2, (255, 238, 165)), (1, (255, 228, 120))):
        rad = int(r * (1 + k * 0.45)); d.ellipse((sx - rad, sy - rad, sx + rad, sy + rad), fill=c)
    for (a, pk, b, hh) in [(-200, 300, 800, 180), (500, 1100, 1700, 220), (1500, 2100, 2700, 160), (2400, 3000, 3600, 200)]:
        A = pr(a, SEA, 0.6); Pk = pr(pk, SEA - hh, 0.6); B = pr(b, SEA, 0.6); M = pr(pk, SEA, 0.6)
        d.polygon([A, Pk, M], fill=(150, 172, 222)); d.polygon([M, Pk, B], fill=(122, 146, 204))
    for (x, y, s) in [(700, 330, 1.0), (1500, 260, 1.3), (2300, 340, 0.9), (1100, 420, 0.8)]:
        px, py = pr(x + t * 6, y, 0.5); R = 40 * s * cl(z, 0.5, 1.4)
        for (a, b2, c2, d2) in [(-1.2, -0.5, 1.2, 0.5), (-0.5, -0.9, 0.6, 0.2), (0.3, -0.6, 1.3, 0.2)]:
            d.ellipse((px + a * R, py + b2 * R, px + c2 * R, py + d2 * R), fill=(255, 255, 255))
    for k in range(16):
        y0 = 700 + k * 20; c = tuple(int(lerp(a, b, k / 15)) for a, b in zip((46, 140, 225), (8, 40, 110)))
        d.rectangle((*tr(480, y0), *tr(2400, y0 + 21)), fill=c)
    quads(d, tr, PROF, 5000, [(96, 84, 104), (82, 72, 94)])
    TL = [(-900, 620), (-300, 610), (100, 640), (380, 690), (480, 700)]; quads(d, tr, TL, 5000, [(150, 104, 72), (132, 90, 62)])
    for i in range(len(TL) - 1): d.polygon([tr(*TL[i]), tr(*TL[i + 1]), tr(TL[i + 1][0], TL[i + 1][1] + 26), tr(TL[i][0], TL[i][1] + 26)], fill=(92, 170, 80) if i % 2 == 0 else (80, 155, 72))
    TR = [(2400, 700), (2500, 690), (2800, 650), (3400, 620)]; quads(d, tr, TR, 5000, [(150, 104, 72), (132, 90, 62)])
    for i in range(len(TR) - 1): d.polygon([tr(*TR[i]), tr(*TR[i + 1]), tr(TR[i + 1][0], TR[i + 1][1] + 26), tr(TR[i][0], TR[i][1] + 26)], fill=(92, 170, 80))
    for (x0, x1, top, col) in [(-160, -90, 545, (235, 120, 90)), (-60, 20, 560, (250, 205, 90)), (60, 140, 580, (120, 190, 235))]:
        d.rectangle((*tr(x0, top), *tr(x1, 625 + (x0 + 160) * 0.05)), fill=col); d.polygon([tr(x0 - 10, top), tr((x0 + x1) / 2, top - 45), tr(x1 + 10, top)], fill=(170, 70, 70))
    d.rectangle((*tr(395, 640), *tr(470, 695)), fill=(205, 80, 70)); d.polygon([tr(388, 640), tr(432, 610), tr(478, 640)], fill=(120, 50, 50))
    d.rectangle((*tr(2470, 560), *tr(2780, 690)), fill=(70, 80, 110)); d.rectangle((*tr(2470, 548), *tr(2780, 562)), fill=(50, 58, 86))
    for i in range(5):
        for j in range(12):
            c = [(80, 240, 150), (80, 170, 255), (40, 50, 80), (255, 200, 80), (40, 50, 80)][(i * 7 + j * 3 + int(t * 5)) % 5]
            x, y = tr(2490 + j * 24, 585 + i * 20); rd = max(2, int(5 * z)); d.ellipse((x - rd, y - rd, x + rd, y + rd), fill=c)
    d.line([tr(2700, 548), tr(2700, 500)], fill=(60, 60, 80), width=max(2, int(4 * z)))
    ax, ay = tr(2700, 495); rd = max(3, int(7 * z)); d.ellipse((ax - rd, ay - rd, ax + rd, ay + rd), fill=(255, 70, 70) if int(t * 3) % 2 == 0 else (120, 40, 40))
    cuts = o.get('cut'); gx = o.get('gx', 1460)
    def draw_cable(dy, col, glow):
        pts = [(x, y + dy) for x, y in CP]
        if cuts: parts = [[p for p in pts if p[0] <= gx - 35], [p for p in pts if p[0] >= gx + 35]]
        else: parts = [pts]
        for pp in parts:
            if len(pp) > 1:
                d.line([tr(*p) for p in pp], fill=(30, 30, 50), width=max(3, int(9 * z))); d.line([tr(*p) for p in pp], fill=col, width=max(2, int(5 * z)))
        for k in range(6):
            s = (t * 0.18 + k / 6) % 1
            if cuts and cpos(s)[0] > gx - 35: continue
            px, py = tr(*cpos(s, dy)); rd = max(3, int(7 * z)); d.ellipse((px - rd * 1.8, py - rd * 1.8, px + rd * 1.8, py + rd * 1.8), fill=glow); d.ellipse((px - rd, py - rd, px + rd, py + rd), fill=(235, 255, 255))
    for k in range(int(o.get('multi', 0))): draw_cable(EXTRA[k][0], EXTRA[k][1], tuple(int(c * 0.5) for c in EXTRA[k][1]))
    draw_cable(0, (255, 196, 64), (60, 150, 190))
    for (bx, by, br) in _BUB:
        yy = by - ((t * 22 + bx * 0.37) % 230); x, y = tr(bx, yy)
        if yy > 704: rd = max(1, int(br * z)); d.ellipse((x - rd, y - rd, x + rd, y + rd), outline=(175, 220, 255), width=1)
    pts = [tr(x, 700 + 5 * math.sin(t * 2 + x * 0.02)) for x in range(480, 2401, 40)]; d.line(pts, fill=(200, 235, 255), width=max(2, int(3 * z)))
    if 'ship' in o:
        sx_ = o['ship']; y0 = 700 + 4 * math.sin(t * 2)
        d.polygon([tr(sx_ - 120, y0 - 30), tr(sx_ + 120, y0 - 30), tr(sx_ + 80, y0 + 25), tr(sx_ - 80, y0 + 25)], fill=(200, 60, 60))
        d.rectangle((*tr(sx_ - 118, y0 - 30), *tr(sx_ + 118, y0 - 18)), fill=(245, 245, 250)); d.rectangle((*tr(sx_ - 50, y0 - 82), *tr(sx_ + 40, y0 - 30)), fill=(245, 245, 250))
        d.rectangle((*tr(sx_ - 38, y0 - 70), *tr(sx_ - 10, y0 - 48)), fill=(90, 150, 220)); d.rectangle((*tr(sx_ + 8, y0 - 112), *tr(sx_ + 28, y0 - 82)), fill=(250, 205, 70))
        p = o.get('anchor', 0)
        if p > 0:
            ay_ = lerp(y0 + 10, 982, p); ax_ = sx_ + 60; d.line([tr(ax_, y0 + 10), tr(ax_, ay_)], fill=(40, 40, 60), width=max(2, int(4 * z)))
            a1 = tr(ax_, ay_); ww = max(2, int(5 * z)); u = z * 22
            d.line([a1, (a1[0], a1[1] + u * 1.5)], fill=(30, 30, 50), width=ww); d.line([(a1[0] - u, a1[1] + u), (a1[0] + u, a1[1] + u)], fill=(30, 30, 50), width=ww)
            d.arc((a1[0] - u, a1[1], a1[0] + u, a1[1] + u * 2.4), 20, 160, fill=(30, 30, 50), width=ww)
    return tr

def cam(t, sd, a, b):
    p = eo(seg(t, 0, sd * 1.05)); return tuple(lerp(a[i], b[i], p) for i in range(3))
def label(d, x, y, text, p, col=(16, 28, 64), fs=28):
    if p < 0.05: return
    f = F(fs); w = (tw(d, text, f) + 40) * min(1, p); h = 54 * min(1, p)
    rr(d, (x - w / 2, y - h / 2, x + w / 2, y + h / 2), 16, col, (255, 255, 255), 3)
    if p > 0.8: ctext(d, x, y - fs * 0.78, text, f, (255, 255, 255))
    d.ellipse((x - 7, y + h / 2 + 4, x + 7, y + h / 2 + 18), fill=(255, 255, 255))
def satellite(d, x, y, s):
    rr(d, (x - 18 * s, y - 18 * s, x + 18 * s, y + 18 * s), 6, (220, 225, 235), OL, 3)
    rr(d, (x - 68 * s, y - 12 * s, x - 24 * s, y + 12 * s), 3, (60, 110, 220), OL, 3); rr(d, (x + 24 * s, y - 12 * s, x + 68 * s, y + 12 * s), 3, (60, 110, 220), OL, 3)
    d.line((x, y - 18 * s, x, y - 34 * s), fill=OL, width=3); d.ellipse((x - 5 * s, y - 40 * s, x + 5 * s, y - 30 * s), fill=(255, 80, 80))
def icon(d, kind, x, y, s, p):
    r = s * cl(p, 0, 1.2)
    if r < 6: return
    rr(d, (x - r, y - r, x + r, y + r), r * 0.3, (255, 255, 255), OL, 3)
    if kind == 'photo':
        d.polygon([(x - r * 0.6, y + r * 0.5), (x - r * 0.1, y - r * 0.15), (x + r * 0.25, y + r * 0.5)], fill=(80, 170, 110)); d.ellipse((x + r * 0.2, y - r * 0.55, x + r * 0.55, y - r * 0.2), fill=(255, 200, 60))
    elif kind == 'video': d.polygon([(x - r * 0.3, y - r * 0.5), (x - r * 0.3, y + r * 0.5), (x + r * 0.55, y)], fill=(230, 60, 70))
    else:
        rr(d, (x - r * 0.7, y - r * 0.32, x + r * 0.7, y + r * 0.38), r * 0.25, (60, 70, 120), OL, 2); d.line((x - r * 0.45, y, x - r * 0.15, y), fill=(255, 255, 255), width=3); d.line((x - r * 0.3, y - r * 0.15, x - r * 0.3, y + r * 0.15), fill=(255, 255, 255), width=3)
        d.ellipse((x + r * 0.15, y - r * 0.12, x + r * 0.3, y + r * 0.03), fill=(255, 90, 90)); d.ellipse((x + r * 0.35, y + 0, x + r * 0.5, y + r * 0.15), fill=(90, 220, 130))

def t2s1(d, t, sd):
    cx, cy, z = cam(t, sd, (1300, 780, 0.5), (1250, 810, 0.62)); tr = world(d, t, cx, cy, z, {})
    x, y = tr(1300, 985); label(d, x, y - 70, 'cable submarino', eb(seg(t, 0.5 * sd, 0.65 * sd)))
def t2s2(d, t, sd):
    cx, cy, z = cam(t, sd, (1000, 950, 1.4), (1500, 975, 1.9)); world(d, t, cx, cy, z, {})
    if t < 0.05 + 0.42 * sd:
        rr(d, (460, 455, 660, 595), 20, (255, 255, 255), OL, 4); satellite(d, 560, 535, 1.5)
        d.line((505, 480, 615, 580), fill=(235, 50, 60), width=12); d.line((615, 480, 505, 580), fill=(235, 50, 60), width=12)
    label(d, 360, 1010, 'grosor de una manguera', eb(seg(t, 0.55 * sd, 0.7 * sd)))
def t2s3(d, t, sd):
    cx, cy, z = cam(t, sd, (520, 790, 0.75), (1900, 860, 0.75)); world(d, t, cx, cy, z, {})
    label(d, 360, 560, 'miles de kilómetros', eb(seg(t, 0.45 * sd, 0.6 * sd)))
def t2s4(d, t, sd):
    cx, cy, z = cam(t, sd, (2600, 640, 1.1), (2600, 630, 1.15)); tr = world(d, t, cx, cy, z, {})
    x, y = tr(2625, 545); label(d, x, y - 50, 'centro de datos', eb(seg(t, 0.35 * sd, 0.5 * sd)))
def t2s5(d, t, sd):
    cx, cy, z = cam(t, sd, (2600, 640, 1.1), (2600, 600, 1.15)); tr = world(d, t, cx, cy, z, {})
    for k, (kind, bx, by) in enumerate([('photo', 2530, 520), ('video', 2625, 470), ('game', 2720, 520)]):
        st = (0.1 + 0.2 * k) * sd; p = eb(seg(t, st, st + 0.15 * sd)); fl = 70 * eo(seg(t, st, st + 0.3 * sd)) + 6 * math.sin(t * 3 + k)
        x, y = tr(bx, by - fl); icon(d, kind, x, y, 34 * z, p)
def t2s6(d, t, sd):
    cx, cy, z = cam(t, sd, (1400, 860, 0.95), (1420, 880, 1.0)); a = seg(t, 0.12 * sd, 0.55 * sd); cut = t > 0.05 + 0.55 * sd
    tr = world(d, t, cx, cy, z, {'ship': 1400, 'anchor': a * a, 'cut': cut, 'gx': 1460})
    if cut:
        k = t - (0.05 + 0.55 * sd); x, y = tr(1460, 982)
        if k < 0.5:
            for j in range(8):
                ang = j * math.pi / 4 + k * 3; ln = 50 * z * (0.5 + k * 3); d.line((x, y, x + math.cos(ang) * ln, y + math.sin(ang) * ln), fill=(255, 235, 120), width=5)
        label(d, 360, 540, '¡cable cortado!', eb(seg(k, 0, 0.15)), col=(170, 30, 40))
def t2s7(d, t, sd):
    cx, cy, z = cam(t, sd, (1300, 790, 0.55), (1500, 830, 0.6)); world(d, t, cx, cy, z, {'multi': 2})
    label(d, 360, 560, 'cables propios', eb(seg(t, 0.5 * sd, 0.65 * sd)))
def t2s8(d, t, sd):
    cx, cy, z = cam(t, sd, (1200, 900, 0.7), (1500, 900, 0.7)); world(d, t, cx, cy, z, {'multi': int(4 * seg(t, 0.1 * sd, 0.8 * sd))})
    label(d, 360, 560, 'más cables cada año', eb(seg(t, 0.3 * sd, 0.45 * sd)))
def t2s9(d, t, sd):
    cx, cy, z = cam(t, sd, (1300, 760, 0.5), (1300, 760, 0.55)); world(d, t, cx, cy, z, {'multi': 4})
    p = eb(seg(t, 0.3 * sd, 0.55 * sd))
    if p > 0.3: rr(d, (80, 1030, 640, 1115), 42, (235, 70, 90), (255, 255, 255), 4); ctext(d, 360, 1046, 'Seguir @minimocodigo', F(36), (255, 255, 255))

def star(d, x, y, r, fill):
    pts = []
    for k in range(10):
        a = math.radians(-90 + k * 36); rad = r if k % 2 == 0 else r * 0.45; pts.append((x + math.cos(a) * rad, y + math.sin(a) * rad))
    d.polygon(pts, fill=fill, outline=OL)
def keyic(d, x, y, s, col):
    d.ellipse((x - 14 * s, y - 14 * s, x + 14 * s, y + 14 * s), fill=col, outline=OL, width=3); d.ellipse((x - 5 * s, y - 5 * s, x + 5 * s, y + 5 * s), fill=OL)
    d.rectangle((x + 12 * s, y - 4 * s, x + 46 * s, y + 4 * s), fill=col, outline=OL, width=2); d.rectangle((x + 34 * s, y + 4 * s, x + 40 * s, y + 14 * s), fill=col, outline=OL, width=2)
    d.rectangle((x + 24 * s, y + 4 * s, x + 29 * s, y + 11 * s), fill=col, outline=OL, width=2)

def person(d, cx, cy, s=1.0, body=(220, 70, 60), eyes='dot', mouth='smile', acc=None, look=0.0, arms=None, hood=False, sweat=False, tear=False, t=0.0):
    lw = max(3, int(6 * s)); r = int(72 * s); skin = (255, 255, 255); top = cy + int(64 * s); I = lambda v: int(v * s)
    if hood: d.ellipse((cx - r - I(18), cy - r - I(18), cx + r + I(18), cy + r + I(18)), fill=body, outline=OL, width=lw)
    rr(d, (cx - I(85), top, cx + I(85), top + I(240)), I(46), body, OL, lw)
    for (a0, a1) in (arms or []):
        d.line([a0, a1], fill=OL, width=I(30)); d.line([a0, a1], fill=body, width=I(20)); h = I(15)
        d.ellipse((a1[0] - h, a1[1] - h, a1[0] + h, a1[1] + h), fill=skin, outline=OL, width=max(2, lw - 2))
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(28, 24, 40) if hood else skin, outline=OL, width=lw)
    ink = (255, 255, 255) if hood else OL; ey = cy - I(6); lo = int(look * 6 * s); e = I(8)
    for x in (cx - I(26), cx + I(26)):
        if eyes == 'dot': d.ellipse((x + lo - e, ey - e, x + lo + e, ey + e), fill=ink)
        elif eyes == 'half': d.pieslice((x + lo - e * 1.6, ey - e * 1.6, x + lo + e * 1.6, ey + e * 1.6), 0, 180, fill=ink)
        elif eyes == 'wide':
            d.ellipse((x - e * 1.8, ey - e * 1.8, x + e * 1.8, ey + e * 1.8), fill=(255, 255, 255), outline=OL, width=3); d.ellipse((x + lo - e * 0.7, ey - e * 0.7, x + lo + e * 0.7, ey + e * 0.7), fill=OL)
            d.line((x - e * 1.6, ey - e * 3.2, x + e * 1.6, ey - e * 3.2), fill=OL, width=max(2, lw // 2 + 1))
        elif eyes == 'sad': d.arc((x - e * 1.5, ey - e, x + e * 1.5, ey + e), 20, 160, fill=ink, width=lw)
    if not hood:
        if mouth == 'smile': d.arc((cx - I(24), cy + I(6), cx + I(24), cy + I(46)), 15, 165, fill=OL, width=lw)
        elif mouth == 'flat': d.line((cx - I(18), cy + I(30), cx + I(18), cy + I(30)), fill=OL, width=lw)
        elif mouth == 'open': d.ellipse((cx - I(20), cy + I(18), cx + I(20), cy + I(58)), fill=OL); d.ellipse((cx - I(12), cy + I(40), cx + I(12), cy + I(56)), fill=(220, 70, 90))
        elif mouth == 'sad': d.arc((cx - I(22), cy + I(30), cx + I(22), cy + I(66)), 200, 340, fill=OL, width=lw)
    if acc:
        if acc[0] == 'headset':
            c = (70, 70, 110); d.arc((cx - r - I(8), cy - r - I(8), cx + r + I(8), cy + r + I(8)), 200, 340, fill=c, width=I(12))
            for sx_ in (-1, 1): d.ellipse((cx + sx_ * r - I(16), cy - I(16), cx + sx_ * r + I(16), cy + I(16)), fill=c, outline=OL, width=3)
            d.line((cx + r, cy + I(6), cx + I(42), cy + I(42)), fill=c, width=I(6))
        elif acc[0] == 'cap': d.pieslice((cx - r, cy - r, cx + r, cy + r), 195, 345, fill=acc[1], outline=OL, width=lw)
        elif acc[0] == 'tuft': d.line([(cx, cy - r + 2), (cx - I(6), cy - r - I(26)), (cx + I(14), cy - r - I(34))], fill=(140, 80, 50), width=I(8))
    if sweat:
        x = cx + int(r * 0.72); y = cy - int(r * 0.55) + int((t * 30) % 18)
        d.polygon([(x, y - I(16)), (x - I(9), y + I(2)), (x + I(9), y + I(2))], fill=(120, 200, 255)); d.ellipse((x - I(9), y - I(4), x + I(9), y + I(14)), fill=(120, 200, 255))
    if tear:
        x = cx - I(26); y = cy + I(14) + int((t * 40) % 50 * s); d.ellipse((x - I(6), y - I(8), x + I(6), y + I(8)), fill=(120, 200, 255))

def t3s1(d, t, sd):
    rr(d, (30, 470, 190, 650), 14, (255, 200, 60), OL, 6); star(d, 110, 560, 48, (255, 255, 255))
    d.line((440, 612, 690, 612), fill=OL, width=10)
    for x in (470, 550, 630): d.rectangle((x - 14, 572, x + 14, 608), fill=(255, 205, 60), outline=OL, width=4); d.ellipse((x - 24, 554, x + 24, 582), fill=(255, 205, 60), outline=OL, width=4)
    d.rectangle((0, 1010, 720, 1280), fill=(48, 34, 88))
    te = 0.05 + 0.62 * sd; err = t > te; sh = int(8 * math.sin(t * 60) * math.exp(-(t - te) * 5)) if err else 0
    mx0, my0, mx1, my1 = 50 + sh, 560, 440 + sh, 860
    d.rectangle((mx0 + 170, my1, mx0 + 230, 930), fill=(60, 60, 80), outline=OL, width=5); rr(d, (mx0, my0, mx1, my1), 18, (40, 40, 70), OL, 8)
    sx0, sy0, sx1, sy1 = mx0 + 14, my0 + 14, mx1 - 14, my1 - 14
    if not err:
        d.rectangle((sx0, sy0, sx1, sy1), fill=(70, 170, 235)); d.rectangle((sx0, sy1 - 70, sx1, sy1), fill=(90, 190, 90))
        for (px, py) in [(sx0 + 120, sy1 - 130), (sx0 + 240, sy1 - 160)]: d.rectangle((px, py, px + 70, py + 16), fill=(150, 100, 60), outline=OL, width=3)
        for k in range(3): yy = sy0 + 120 + 8 * math.sin(t * 5 + k); d.ellipse((sx0 + 100 + k * 50, yy - 10, sx0 + 120 + k * 50, yy + 10), fill=(255, 210, 60), outline=OL, width=2)
        px = sx0 + 30 + (t * 50) % 250; py = sy1 - 104 - abs(math.sin(t * 4)) * 50; rr(d, (px, py, px + 34, py + 34), 6, (235, 70, 70), OL, 3); d.text((sx0 + 10, sy0 + 8), 'NIVEL 99', font=F(24), fill=(255, 255, 255))
        person(d, 580, 760, 0.95, body=(240, 130, 40), eyes='dot', mouth='smile', acc=('headset',), look=-1, t=t)
    else:
        d.rectangle((sx0, sy0, sx1, sy1), fill=(200, 36, 48)); ctext(d, (sx0 + sx1) // 2, sy0 + 80, 'ERROR', F(58), (255, 255, 255)); ctext(d, (sx0 + sx1) // 2, sy0 + 170, 'sesión cerrada', F(26), (255, 230, 230))
        person(d, 580, 760, 0.95, body=(240, 130, 40), eyes='wide', mouth='open', acc=('headset',), look=-1, sweat=True, t=t)
    d.rectangle((0, 930, 720, 1010), fill=(150, 100, 60), outline=OL, width=6)

def t3s2(d, t, sd):
    rr(d, (50, 470, 670, 900), 26, (235, 240, 252), OL, 8); rr(d, (110, 505, 610, 865), 22, (255, 255, 255), OL, 5); ctext(d, 360, 518, 'Iniciar sesión', F(34), (40, 44, 80))
    rr(d, (150, 585, 570, 640), 12, (238, 242, 252), (160, 170, 200), 3); d.text((170, 594), 'beto_pro', font=F(28), fill=(60, 64, 100))
    rr(d, (150, 660, 570, 715), 12, (238, 242, 252), (160, 170, 200), 3)
    for k in range(10): d.ellipse((172 + k * 26, 679, 188 + k * 26, 695), fill=(60, 64, 100))
    rr(d, (150, 735, 570, 790), 14, (60, 110, 230), OL, 4); ctext(d, 360, 745, 'Entrar', F(30), (255, 255, 255))
    te = 0.25 * sd
    if t > te:
        sh = int(9 * math.sin(t * 50) * math.exp(-(t - te) * 4)); rr(d, (120 + sh, 810, 600 + sh, 878), 14, (214, 48, 64), OL, 4); ctext(d, 360 + sh, 822, 'Contraseña incorrecta', F(30), (255, 255, 255))

def t3s3(d, t, sd):
    rr(d, (60, 470, 660, 850), 28, (255, 255, 255), OL, 7); rr(d, (60, 470, 660, 545), 28, (50, 90, 200), OL, 7); d.rectangle((64, 512, 656, 545), fill=(50, 90, 200))
    ctext(d, 380, 488, 'Soporte', F(32), (255, 255, 255)); d.ellipse((84, 486, 130, 532), fill=(255, 255, 255), outline=OL, width=4); d.arc((92, 494, 122, 524), 200, 340, fill=OL, width=4)
    p1 = eb(seg(t, 0.12 * sd, 0.24 * sd))
    if p1 > 0.05: rr(d, (250, 570 + (1 - p1) * 30, 640, 650 + (1 - p1) * 30), 20, (60, 120, 240), OL, 4); ctext(d, 445, 586 + (1 - p1) * 30, 'Hola, no puedo entrar', F(26), (255, 255, 255))
    if 0.32 * sd < t < 0.5 * sd:
        rr(d, (90, 680, 230, 740), 20, (232, 236, 246), OL, 4)
        for k in range(3): yy = 710 - 6 * abs(math.sin(t * 8 + k)); d.ellipse((120 + k * 36 - 7, yy - 7, 120 + k * 36 + 7, yy + 7), fill=(120, 126, 160))
    p2 = eb(seg(t, 0.5 * sd, 0.62 * sd))
    if p2 > 0.05:
        rr(d, (80, 680 + (1 - p2) * 30, 570, 785 + (1 - p2) * 30), 20, (232, 236, 246), OL, 4)
        ctext(d, 325, 688 + (1 - p2) * 30, 'Tu cuenta fue vaciada', F(28), (40, 44, 80)); ctext(d, 325, 730 + (1 - p2) * 30, 'desde otro país', F(28), (214, 48, 64))
    if t > 0.78 * sd: rr(d, (90, 796, 630, 846), 14, (214, 48, 64), OL, 4); ctext(d, 360, 797, '¡Cuenta vaciada!', F(30), (255, 255, 255))

def t3s4(d, t, sd):
    person(d, 360, 790, 0.9, body=(44, 40, 66), eyes='dot', mouth='flat', hood=True, t=t)
    for k, (name, box) in enumerate([('Juego', (50, 470, 230, 560)), ('Correo', (270, 470, 450, 560)), ('Tienda', (490, 470, 670, 560))]):
        on = t > (0.3 + 0.2 * k) * sd; bx = (box[0] + box[2]) // 2
        if on: d.line([(360, 705), (bx, 562)], fill=(214, 48, 64), width=6)
        rr(d, box, 14, (255, 226, 226) if on else (255, 255, 255), (214, 48, 64) if on else OL, 5); d.text((box[0] + 70, box[1] + 26), name, font=F(26), fill=(40, 40, 70))
        keyic(d, box[0] + 22, box[1] + 45, 0.7, (214, 48, 64) if on else (240, 190, 60))
    ctext(d, 360, 590, 'la misma clave', F(34), (255, 222, 64), OL)

def t3s5(d, t, sd):
    ctext(d, 360, 462, 'FILTRACIÓN', F(54), (255, 222, 64), OL)
    d.ellipse((250, 770, 470, 830), fill=(70, 100, 170)); d.rectangle((250, 610, 470, 800), fill=(70, 100, 170)); d.line((250, 610, 250, 800), fill=OL, width=6); d.line((470, 610, 470, 800), fill=OL, width=6)
    d.arc((250, 770, 470, 830), 0, 180, fill=OL, width=6)
    for yy in (680, 740): d.arc((250, yy - 30, 470, yy + 30), 0, 180, fill=OL, width=5)
    d.ellipse((250, 580, 470, 640), fill=(110, 140, 210), outline=OL, width=6)
    d.line([(360, 650), (345, 690), (372, 720), (350, 760)], fill=(230, 50, 60), width=7)
    for k in range(3): yy = 760 + (t * 120 + k * 40) % 110; d.ellipse((346 + k * 6 - 6, yy - 8, 346 + k * 6 + 6, yy + 8), fill=(230, 50, 60))
    for k in range(6):
        px = 360 + (k - 2.5) * 55 + 30 * math.sin(t * 2 + k); py = 560 - ((t * 90 + k * 60) % 220); a = math.sin(t * 3 + k) * 0.5
        pts = [(px + x * math.cos(a) - y * math.sin(a), py + x * math.sin(a) + y * math.cos(a)) for (x, y) in [(-20, -26), (20, -26), (20, 26), (-20, 26)]]
        d.polygon(pts, fill=(255, 255, 255), outline=OL); d.line([pts[0], pts[1]], fill=OL, width=3)
    d.rectangle((50, 730, 190, 880), fill=(240, 230, 210), outline=OL, width=5); d.rectangle((100, 800, 140, 880), fill=(150, 100, 60), outline=OL, width=4)
    for k in range(4): d.polygon([(40 + k * 40, 700), (80 + k * 40, 700), (84 + k * 40, 740), (44 + k * 40, 740)], fill=(235, 70, 90) if k % 2 == 0 else (255, 255, 255), outline=OL)
    ctext(d, 120, 662, 'tienda pequeña', F(24), (255, 255, 255), OL)
    for k in range(4): d.line((205 + k * 11, 790 - k * 18, 212 + k * 11, 783 - k * 18), fill=(255, 90, 90), width=6)
    d.polygon([(580, 520), (645, 630), (515, 630)], fill=(255, 205, 60), outline=OL); ctext(d, 580, 548, '!', F(64), OL)

def t3s6(d, t, sd):
    rr(d, (70, 470, 650, 850), 22, (28, 32, 60), OL, 7); ctext(d, 360, 476, 'INVENTARIO', F(28), (170, 180, 220))
    cols = [(250, 80, 90), (80, 200, 240), (255, 205, 60), (150, 100, 230), (90, 220, 130), (255, 140, 60), (240, 90, 200), (100, 160, 255)]; k = 0
    for j in range(2):
        for i in range(4):
            x = 100 + i * 135; y = 525 + j * 135; rr(d, (x, y, x + 115, y + 120), 14, (46, 52, 90), (90, 100, 150), 3); tg = (0.15 + 0.05 * k) * sd
            if t < tg: d.polygon([(x + 57, y + 20), (x + 95, y + 60), (x + 57, y + 100), (x + 20, y + 60)], fill=cols[k], outline=OL)
            elif t < tg + 0.25: rd = 20 + (t - tg) * 160; d.ellipse((x + 57 - rd, y + 60 - rd, x + 57 + rd, y + 60 + rd), outline=(210, 210, 235), width=4)
            k += 1
    if t > 0.7 * sd: ctext(d, 360, 800, 'Objetos raros: 0', F(34), (255, 100, 110))
    person(d, 120, 1060, 0.7, body=(240, 130, 40), eyes='sad', mouth='sad', acc=('headset',), tear=True, t=t)

def t3s7(d, t, sd):
    for k, (name, col) in enumerate([('Juego', (240, 180, 40)), ('Correo', (90, 200, 230)), ('Tienda', (230, 90, 170))]):
        p = eb(seg(t, (0.08 + 0.15 * k) * sd, (0.2 + 0.15 * k) * sd)); yo = int((1 - p) * -90); x = 40 + k * 215
        if p > 0.05: rr(d, (x, 470 + yo, x + 180, 545 + yo), 14, (255, 255, 255), OL, 5); keyic(d, x + 22, 508 + yo, 0.7, col); d.text((x + 70, 492 + yo), name, font=F(24), fill=(40, 40, 70))
    d.polygon([(100, 590), (220, 590), (220, 690), (160, 770), (100, 690)], fill=(60, 200, 120), outline=OL); d.line([(130, 680), (155, 710), (195, 645)], fill=(255, 255, 255), width=14)
    person(d, 500, 790, 0.9, body=(240, 130, 40), eyes='dot', mouth='smile', acc=('headset',), arms=[((423, 880), (350, 735))], look=-1, t=t)
    rr(d, (300, 600, 400, 745), 14, (30, 34, 60), OL, 6); rr(d, (310, 618, 390, 730), 8, (70, 200, 140))
    r = random.Random(int(t * 2) + 5); ctext(d, 350, 650, '%03d' % r.randint(0, 999), F(30), (255, 255, 255)); ctext(d, 350, 690, '%03d' % r.randint(0, 999), F(30), (255, 255, 255))

def t3s8(d, t, sd):
    ctext(d, 360, 462, '¿Misma clave', F(76), (255, 255, 255), OL); ctext(d, 360, 548, 'en todo?', F(76), (255, 222, 64), OL)
    p = eb(seg(t, 0.05 * sd, 0.3 * sd)); person(d, 360, 810, 0.85 * p + 0.01, body=(240, 130, 40), eyes='dot', mouth='smile', acc=('headset',), arms=[((430, 880), (530, 730))], t=t)
    z = eb(seg(t, 0.55 * sd, 0.8 * sd))
    if z > 0.3: rr(d, (90, 1030, 630, 1110), 40, (235, 70, 90), OL, 5); ctext(d, 360, 1046, 'Seguir @minimocodigo', F(36), (255, 255, 255))

SKY = ((46, 118, 222), (156, 206, 250))
def mk(art, cap, spoken, pad, sfx, bg, capfn, **o): return dict(art=art, cap=cap, spoken=spoken, pad=pad, sfx=sfx, words=cap.split(), bg=bg, capfn=capfn, **o)
T2 = [
 mk(t2s1, '¿Sabías que casi todo internet entre continentes viaja por el fondo del mar?', '¿Sabías que casi todo internet entre continentes viaja por el fondo del mar?', 0.3, [('whoosh', 0), ('pop', 0.5)], SKY, caps_t2, kb=0.0, vig=0.15, topfade=True),
 mk(t2s2, 'No es por satélite. Son cables del grosor de una manguera.', 'No es por satélite. Son cables del grosor de una manguera.', 0.35, [('whoosh', 0), ('fail', 0.3), ('pop', 0.55)], SKY, caps_t2, kb=0.0, vig=0.15, topfade=True),
 mk(t2s3, 'Salen de una playa y cruzan el océano durante miles de kilómetros.', 'Salen de una playa y cruzan el océano durante miles de kilómetros.', 0.35, [('riser', 0.0), ('pop', 0.45)], SKY, caps_t2, kb=0.0, vig=0.15, topfade=True),
 mk(t2s4, 'Y llegan a enormes edificios llamados centros de datos.', 'Y llegan a enormes edificios llamados centros de datos.', 0.35, [('whoosh', 0), ('pop', 0.4)], SKY, caps_t2, kb=0.0, vig=0.15, topfade=True),
 mk(t2s5, 'Ahí viven tus fotos, tus videos y tus juegos en línea.', 'Ahí viven tus fotos, tus videos y tus juegos en línea.', 0.35, [('pop', 0.2), ('pop', 0.4), ('pop', 0.6)], SKY, caps_t2, kb=0.0, vig=0.15, topfade=True),
 mk(t2s6, 'A veces el ancla de un barco corta un cable… y regiones enteras se quedan sin internet.', 'A veces el ancla de un barco corta un cable... y regiones enteras se quedan sin internet.', 0.4, [('whoosh', 0), ('hit', 0.55), ('glitch', 0.55), ('buzz', 0.58)], SKY, caps_t2, kb=0.0, vig=0.15, topfade=True),
 mk(t2s7, 'Por eso las grandes empresas tecnológicas tienden sus propios cables.', 'Por eso las grandes empresas tecnológicas tienden sus propios cables.', 0.35, [('whoosh', 0), ('pop', 0.5)], SKY, caps_t2, kb=0.0, vig=0.15, topfade=True),
 mk(t2s8, 'Y cada año se tienden más, porque cada vez usamos más internet.', 'Y cada año se tienden más, porque cada vez usamos más internet.', 0.35, [('pop', 0.2), ('pop', 0.4), ('pop', 0.6), ('pop', 0.8)], SKY, caps_t2, kb=0.0, vig=0.15, topfade=True),
 mk(t2s9, 'Sigue @minimocodigo para más datos de tecnología.', 'Sigue a mínimo código para más datos de tecnología.', 1.0, [('whoosh', 0), ('pop', 0.3), ('notify', 0.6)], SKY, caps_t2, kb=0.0, vig=0.15, topfade=True),
]
T3 = [
 mk(t3s1, 'Beto llevaba cinco años en la misma cuenta de su juego favorito. Tenía todo. Hasta que una mañana… ya no pudo entrar.', 'Beto llevaba cinco años en la misma cuenta de su juego favorito. Tenía todo. Hasta que una mañana... ya no pudo entrar.', 0.4, [('whoosh', 0), ('pop', 0.2), ('fail', 0.62), ('hit', 0.64)], ((84, 58, 150), (60, 40, 120)), caps_t3, kb=0.03, vig=0.3),
 mk(t3s2, 'Su contraseña no funcionaba. Y el correo de la cuenta había cambiado.', 'Su contraseña no funcionaba. Y el correo de la cuenta había cambiado.', 0.35, [('buzz', 0.25), ('pop', 0.5)], ((24, 28, 70), (14, 18, 50)), caps_t3, kb=0.03, vig=0.3),
 mk(t3s3, 'Escribió a soporte. Y la respuesta lo dejó helado: su cuenta había sido vaciada desde otro país.', 'Escribió a soporte. Y la respuesta lo dejó helado: su cuenta había sido vaciada desde otro país.', 0.4, [('notify', 0.15), ('notify', 0.5), ('hit', 0.8)], ((24, 140, 150), (16, 100, 120)), caps_t3, kb=0.03, vig=0.3),
 mk(t3s4, 'Alguien había entrado con su contraseña. La misma que usaba en todas partes.', 'Alguien había entrado con su contraseña. La misma que usaba en todas partes.', 0.35, [('whoosh', 0), ('glitch', 0.3), ('pop', 0.4), ('pop', 0.6), ('pop', 0.8)], ((34, 20, 44), (16, 10, 26)), caps_t3, kb=0.03, vig=0.5),
 mk(t3s5, 'Esa clave estaba en una tienda pequeña que sufrió una filtración de datos meses atrás.', 'Esa clave estaba en una tienda pequeña que sufrió una filtración de datos meses atrás.', 0.35, [('whoosh', 0), ('glitch', 0.3), ('alarm', 0.35)], ((120, 40, 30), (70, 22, 22)), caps_t3, kb=0.03, vig=0.4),
 mk(t3s6, 'Beto logró recuperar su cuenta… pero sus objetos raros ya no estaban.', 'Beto logró recuperar su cuenta... pero sus objetos raros ya no estaban.', 0.4, [('whoosh', 0), ('pop', 0.2), ('pop', 0.25), ('pop', 0.3), ('fail', 0.7)], ((52, 64, 100), (34, 42, 72)), caps_t3, kb=0.03, vig=0.3),
 mk(t3s7, 'Desde entonces usa una clave distinta para cada sitio y activó la verificación en dos pasos.', 'Desde entonces usa una clave distinta para cada sitio y activó la verificación en dos pasos.', 0.35, [('whoosh', 0), ('pop', 0.3), ('pop', 0.5), ('notify', 0.7)], ((26, 120, 90), (16, 80, 62)), caps_t3, kb=0.03, vig=0.3),
 mk(t3s8, '¿Y tú? ¿Tienes la misma clave en todo? Sigue @minimocodigo y cámbiala hoy.', '¿Y tú? ¿Tienes la misma clave en todo? Sigue a mínimo código y cámbiala hoy.', 1.0, [('whoosh', 0), ('pop', 0.3), ('notify', 0.6)], ((96, 50, 160), (52, 26, 110)), caps_t3, kb=0.03, vig=0.3),
]

def activate(spec):
    reel2.SCENES = spec; reel2.BG2 = [s['bg'] for s in spec]; reel2.N = len(spec)
def frame3(si, t, dur, sd, g):
    sc = reel2.SCENES[si]; im = grad(*sc['bg']); d = ImageDraw.Draw(im)
    sc['art'](d, t, sd)
    if sc.get('topfade'):
        a = np.asarray(im).astype(np.float32); y = np.arange(H, dtype=np.float32)[:, None, None]
        im = Image.fromarray((a * np.clip(0.52 + (y - 110) / 360.0 * 0.48, 0.52, 1.0)).astype(np.uint8)); d = ImageDraw.Draw(im)
    sc['capfn'](d, sc['words'], t - 0.05, sd); brand(d)
    return reel2.post(im, si, t, dur, sd, g)
def render3(si, out, ff, dur, sd, nfr, cum, g_total):
    p = subprocess.Popen([ff, '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', '%dx%d' % (W, H), '-r', str(FPS), '-i', '-',
                          '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '21', '-pix_fmt', 'yuv420p', '-an', out], stdin=subprocess.PIPE)
    for k in range(nfr):
        t = k / FPS; p.stdin.write(frame3(si, t, dur, sd, (cum[si] + t) / g_total).tobytes())
    p.stdin.close(); p.wait()
def _find(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k in ('s3url', 'url') and isinstance(v, str) and v.startswith('http'): return v
            r = _find(v)
            if r: return r
    elif isinstance(o, list):
        for v in o:
            r = _find(v)
            if r: return r
def _load_trim(wavp):
    w = wave.open(wavp); raw = w.readframes(w.getnframes()); w.close()
    x = np.frombuffer(raw, dtype='<i2').astype(np.float32) / 32768; idx = np.where(np.abs(x) > 0.02 * np.abs(x).max())[0]
    a = max(0, idx[0] - int(0.03 * 44100)); b = min(len(x), idx[-1] + int(0.12 * 44100)); x = x[a:b]; return x * (0.8 / np.abs(x).max())
def tts_stage(name, spec, run_tool, ff, voice='J3JSkWXJwqClE1dIxQM9', account='voces', folder='/mnt/files/reel'):
    activate(spec); clips = []
    for i, sc in enumerate(spec):
        res = err = None
        for _ in range(2):
            res, err = run_tool('ELEVENLABS_TEXT_TO_SPEECH', {'voice_id': voice, 'text': sc['spoken'], 'model_id': 'eleven_multilingual_v2',
                                'voice_settings': {'stability': 0.35, 'similarity_boost': 0.8, 'style': 0.3, 'use_speaker_boost': True}}, account=account)
            if not err: break
        if err: raise RuntimeError('TTS %s %d: %s' % (name, i, err))
        mp3 = '%s/%s_%d.mp3' % (folder, name, i); wavp = '%s/%s_%d.wav' % (folder, name, i); urllib.request.urlretrieve(_find(res), mp3)
        subprocess.run([ff, '-y', '-v', 'error', '-i', mp3, '-ar', '44100', '-ac', '1', wavp], check=True); clips.append(_load_trim(wavp))
    sds = [len(c) / 44100 for c in clips]; durs, cum, fr = reel2.plan(sds)
    total = reel2.build_mix(clips, sds, cum, '%s/%s_mix.wav' % (folder, name))
    json.dump(dict(sds=sds, durs=durs, cum=cum, fr=fr), open('%s/%s_plan.json' % (folder, name), 'w')); return sds, total, sum(fr)
def render_stage(name, spec, ff, budget=120, folder='/mnt/files/reel'):
    activate(spec); P = json.load(open('%s/%s_plan.json' % (folder, name))); t0 = time.time(); done = 0
    for si in range(len(spec)):
        out = '%s/%s_seg%d.mp4' % (folder, name, si)
        if os.path.exists(out): done += 1; continue
        if time.time() - t0 > budget: continue
        tmp = '%s/%s_tmp.mp4' % (folder, name); render3(si, tmp, ff, P['durs'][si], P['sds'][si], P['fr'][si], P['cum'], P['cum'][-1]); os.replace(tmp, out); done += 1
    return done
def finish(name, spec, ff, folder='/mnt/files/reel'):
    lst = '%s/%s_list.txt' % (folder, name); open(lst, 'w').write(''.join("file '%s/%s_seg%d.mp4'\n" % (folder, name, i) for i in range(len(spec))))
    final = '%s/%s_final.mp4' % (folder, name)
    subprocess.run([ff, '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', lst, '-i', '%s/%s_mix.wav' % (folder, name), '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', '-shortest', final], check=True); return final
