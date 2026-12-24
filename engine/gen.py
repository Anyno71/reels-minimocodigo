import math, random
import numpy as np
from PIL import Image, ImageDraw
from reel import W, H, FPS, SH, F, cl, eo, eb, seg, lerp, tw, rr, ctext, grad
import reel_tpl as rt
import story as st
from reel_tpl import OL, person, label, keyic, star

# ---------- iconos ----------
def ic(d, kind, cx, cy, s, col=(255, 255, 255), acc=(80, 120, 255)):
    """icono plano centrado en cx,cy; s = medio ancho"""
    L = max(3, int(s * 0.07)); k = s / 100.0; X = lambda v: cx + v * k; Y = lambda v: cy + v * k
    B = lambda a, b, c, e: (X(a), Y(b), X(c), Y(e))
    if kind == 'phone':
        rr(d, B(-48, -90, 48, 90), 22 * k, col, OL, L); rr(d, B(-38, -68, 38, 62), 8 * k, acc, OL, 2); d.ellipse(B(-8, 68, 8, 84), fill=OL)
    elif kind == 'laptop':
        rr(d, B(-80, -62, 80, 38), 10 * k, col, OL, L); rr(d, B(-68, -50, 68, 28), 4 * k, acc, OL, 2); rr(d, B(-100, 38, 100, 56), 8 * k, col, OL, L)
    elif kind == 'wifi':
        for r, a in ((80, 1), (54, 1), (28, 1)): d.arc((X(-r), Y(-r + 30), X(r), Y(r + 30)), 220, 320, fill=acc if a else col, width=int(14 * k) + 2)
        d.ellipse(B(-11, 52, 11, 74), fill=acc, outline=OL, width=2)
    elif kind in ('lock', 'unlock'):
        sh = (-30, -86, 30, -10) if kind == 'lock' else (-2, -92, 58, -20)
        d.arc(B(*sh), 180, 360, fill=OL, width=int(16 * k) + 3); d.line([(X(sh[0]), Y(-48)), (X(sh[0]), Y(-24))], fill=OL, width=int(16 * k) + 3) if kind == 'lock' else None
        d.line([(X(sh[2]), Y(-48)), (X(sh[2]), Y(-24))], fill=OL, width=int(16 * k) + 3) if kind == 'lock' else None
        rr(d, B(-56, -26, 56, 68), 14 * k, acc, OL, L); d.ellipse(B(-9, 2, 9, 20), fill=OL); d.rectangle(B(-4, 14, 4, 40), fill=OL)
    elif kind == 'key':
        keyic(d, X(-34), Y(0), 2.2 * k, acc)
    elif kind == 'cloud':
        for (a, b, r) in ((-40, 12, 38), (0, -8, 50), (44, 14, 36)): d.ellipse(B(a - r, b - r, a + r, b + r), fill=col, outline=OL, width=L)
        d.rectangle(B(-44, 8, 46, 48), fill=col); d.line([(X(-40), Y(50)), (X(46), Y(50))], fill=OL, width=L)
        d.ellipse(B(-70, 20, -6, 52), fill=col); d.ellipse(B(10, 20, 80, 52), fill=col)
    elif kind == 'server':
        for i in range(3):
            y0 = -86 + i * 60; rr(d, B(-70, y0, 70, y0 + 48), 10 * k, col, OL, L); d.ellipse(B(40, y0 + 16, 56, y0 + 32), fill=(90, 220, 130) if i != 1 else (255, 90, 90))
            d.line([(X(-52), Y(y0 + 24)), (X(8), Y(y0 + 24))], fill=OL, width=3)
    elif kind == 'shield':
        d.polygon([(X(-62), Y(-70)), (X(62), Y(-70)), (X(62), Y(10)), (X(0), Y(86)), (X(-62), Y(10))], fill=acc, outline=OL)
        d.line([(X(-62), Y(-70)), (X(62), Y(-70)), (X(62), Y(10)), (X(0), Y(86)), (X(-62), Y(10)), (X(-62), Y(-70))], fill=OL, width=L)
        d.line([(X(-26), Y(2)), (X(-6), Y(28)), (X(30), Y(-22))], fill=(255, 255, 255), width=int(16 * k) + 3)
    elif kind == 'warn':
        d.polygon([(X(0), Y(-86)), (X(88), Y(66)), (X(-88), Y(66))], fill=(255, 205, 60), outline=OL)
        d.line([(X(0), Y(-86)), (X(88), Y(66)), (X(-88), Y(66)), (X(0), Y(-86))], fill=OL, width=L)
        d.rectangle(B(-7, -36, 7, 20), fill=OL); d.ellipse(B(-8, 30, 8, 46), fill=OL)
    elif kind == 'mail':
        rr(d, B(-86, -56, 86, 56), 12 * k, col, OL, L); d.line([(X(-84), Y(-50)), (X(0), Y(14)), (X(84), Y(-50))], fill=OL, width=L)
    elif kind == 'coin':
        d.ellipse(B(-70, -70, 70, 70), fill=(255, 205, 60), outline=OL, width=L); d.ellipse(B(-48, -48, 48, 48), outline=(210, 150, 20), width=4)
        ctext(d, cx, cy - 36 * k, '$', F(max(10, int(80 * k))), OL)
    elif kind == 'game':
        rr(d, B(-92, -44, 92, 52), 40 * k, acc, OL, L); d.rectangle(B(-60, -8, -28, 4), fill=col); d.rectangle(B(-50, -20, -38, 16), fill=col)
        d.ellipse(B(34, -22, 54, -2), fill=(255, 90, 90)); d.ellipse(B(54, 0, 74, 20), fill=(90, 220, 130))
    elif kind == 'camera':
        rr(d, B(-86, -40, 86, 58), 16 * k, col, OL, L); rr(d, B(-40, -62, 20, -36), 6 * k, col, OL, L)
        d.ellipse(B(-38, -24, 38, 52), fill=acc, outline=OL, width=L); d.ellipse(B(-14, 0, 14, 28), fill=(255, 255, 255)); d.ellipse(B(54, -26, 70, -10), fill=(255, 80, 80))
    elif kind == 'bug':
        d.ellipse(B(-46, -40, 46, 70), fill=(80, 200, 120), outline=OL, width=L); d.ellipse(B(-30, -76, 30, -26), fill=(80, 200, 120), outline=OL, width=L)
        for sy in (-10, 20, 50):
            d.line([(X(-46), Y(sy)), (X(-80), Y(sy - 14))], fill=OL, width=L); d.line([(X(46), Y(sy)), (X(80), Y(sy - 14))], fill=OL, width=L)
        d.ellipse(B(-16, -56, -6, -46), fill=OL); d.ellipse(B(6, -56, 16, -46), fill=OL)
    elif kind == 'qr':
        rr(d, B(-86, -86, 86, 86), 10 * k, (255, 255, 255), OL, L); rnd = random.Random(5)
        for i in range(9):
            for j in range(9):
                if (i < 3 and j < 3) or (i > 5 and j < 3) or (i < 3 and j > 5): continue
                if rnd.random() < 0.5: d.rectangle(B(-70 + i * 16, -70 + j * 16, -56 + i * 16, -56 + j * 16), fill=OL)
        for (a, b) in ((-70, -70), (22, -70), (-70, 22)):
            d.rectangle(B(a, b, a + 48, b + 48), fill=OL); d.rectangle(B(a + 8, b + 8, a + 40, b + 40), fill=(255, 255, 255)); d.rectangle(B(a + 16, b + 16, a + 32, b + 32), fill=OL)
    elif kind == 'globe':
        d.ellipse(B(-80, -80, 80, 80), fill=acc, outline=OL, width=L); d.ellipse(B(-36, -80, 36, 80), outline=(255, 255, 255), width=3)
        d.line([(X(-80), Y(0)), (X(80), Y(0))], fill=(255, 255, 255), width=3); d.arc(B(-80, -40, 80, 40), 0, 360, fill=(255, 255, 255), width=3)
    elif kind == 'folder':
        rr(d, B(-86, -50, 86, 62), 12 * k, (255, 200, 80), OL, L); rr(d, B(-86, -68, -10, -36), 10 * k, (255, 200, 80), OL, L)
    elif kind == 'bolt':
        d.polygon([(X(14), Y(-90)), (X(-48), Y(10)), (X(-6), Y(10)), (X(-20), Y(90)), (X(50), Y(-22)), (X(6), Y(-22))], fill=(255, 215, 60), outline=OL)
    elif kind == 'user':
        d.ellipse(B(-34, -80, 34, -12), fill=col, outline=OL, width=L); rr(d, B(-62, 4, 62, 84), 30 * k, acc, OL, L)
    elif kind == 'gear':
        for a in range(0, 360, 45):
            x, y = X(math.cos(math.radians(a)) * 66), Y(math.sin(math.radians(a)) * 66); d.ellipse((x - 16 * k, y - 16 * k, x + 16 * k, y + 16 * k), fill=col, outline=OL, width=3)
        d.ellipse(B(-60, -60, 60, 60), fill=col, outline=OL, width=L); d.ellipse(B(-24, -24, 24, 24), fill=acc, outline=OL, width=L)
    elif kind == 'magnifier':
        d.ellipse(B(-70, -70, 28, 28), fill=(210, 235, 255), outline=OL, width=L); d.line([(X(24), Y(24)), (X(76), Y(76))], fill=OL, width=int(22 * k) + 4)
    elif kind == 'battery':
        rr(d, B(-76, -42, 66, 42), 10 * k, col, OL, L); rr(d, B(66, -16, 84, 16), 4 * k, OL); d.rectangle(B(-62, -28, -30, 28), fill=(255, 90, 90))
    elif kind == 'chip':
        rr(d, B(-52, -52, 52, 52), 8 * k, (50, 56, 90), OL, L)
        for i in range(4):
            o = -36 + i * 24; d.line([(X(o), Y(-52)), (X(o), Y(-76))], fill=OL, width=5); d.line([(X(o), Y(52)), (X(o), Y(76))], fill=OL, width=5)
            d.line([(X(-52), Y(o)), (X(-76), Y(o))], fill=OL, width=5); d.line([(X(52), Y(o)), (X(76), Y(o))], fill=OL, width=5)
        rr(d, B(-22, -22, 22, 22), 4 * k, acc)
    elif kind == 'clock':
        d.ellipse(B(-80, -80, 80, 80), fill=col, outline=OL, width=L); d.line([(cx, cy), (cx, Y(-54))], fill=OL, width=L); d.line([(cx, cy), (X(38), Y(10))], fill=OL, width=L)
    elif kind == 'x':
        d.line([(X(-60), Y(-60)), (X(60), Y(60))], fill=(235, 60, 70), width=int(24 * k) + 3); d.line([(X(60), Y(-60)), (X(-60), Y(60))], fill=(235, 60, 70), width=int(24 * k) + 3)
    elif kind == 'check':
        d.ellipse(B(-80, -80, 80, 80), fill=(60, 200, 120), outline=OL, width=L); d.line([(X(-36), Y(0)), (X(-8), Y(30)), (X(40), Y(-28))], fill=(255, 255, 255), width=int(20 * k) + 3)

def card(d, cx, cy, s, kind, p, col=(255, 255, 255), acc=(80, 120, 255), bg=(255, 255, 255), flat=False):
    """tarjeta con icono; p = progreso de aparicion (rebote)"""
    r = s * cl(p, 0, 1.15)
    if r < 8: return
    if not flat: rr(d, (cx - r + 6, cy - r + 10, cx + r + 6, cy + r + 10), r * 0.28, SH)
    rr(d, (cx - r, cy - r, cx + r, cy + r), r * 0.28, bg, OL, 5); ic(d, kind, cx, cy, r * 0.62, col, acc)

def pill(d, cx, y, text, fs, fill, ink=(255, 255, 255), p=1.0, pad=36, outline=None):
    if p < 0.05: return
    f = F(max(10, int(fs * min(1, p)))); w = tw(d, text, f) + pad * 2; h = fs * 1.7 * min(1, p)
    rr(d, (cx - w / 2, y, cx + w / 2, y + h), h / 2, fill, outline, 4); ctext(d, cx, y + h / 2 - fs * 0.62, text, f, ink)

def wrap(d, text, f, maxw):
    out = []; cur = ''
    for w in text.split():
        t2 = (cur + ' ' + w).strip()
        if tw(d, t2, f) <= maxw: cur = t2
        else: out.append(cur); cur = w
    if cur: out.append(cur)
    return out

# ---------- T1: suspenso (fondo oscuro, arte en y 440-1130) ----------
def k_icon(kind, title, sub=None, acc=(80, 120, 255), shake=False, tcol=(255, 255, 255)):
    def a(d, t, sd):
        p = eb(seg(t, 0.02, 0.3 * sd)); sh = int(8 * math.sin(t * 60)) if shake and t % 1.0 < 0.4 else 0
        card(d, 360 + sh, 680, 150, kind, p, acc=acc)
        q = eb(seg(t, 0.25 * sd, 0.5 * sd))
        if q > 0.05: ctext(d, 360, 880, title, F(int(58 * min(1, q)) + 1), tcol, SH)
        if sub and seg(t, 0.4 * sd, 0.6 * sd) > 0.05: ctext(d, 360, 965, sub, F(32), (170, 180, 220))
    return a

def k_phone(clock, notes, cap='madrugada'):
    def a(d, t, sd):
        sh = int(7 * math.sin(t * 55)) if (t % 1.2) < 0.5 else 0; x0, y0, x1, y1 = 160 + sh, 450, 560 + sh, 1110
        rr(d, (x0 + 8, y0 + 12, x1 + 8, y1 + 12), 48, SH); rr(d, (x0, y0, x1, y1), 48, (36, 38, 60)); rr(d, (x0 + 14, y0 + 16, x1 - 14, y1 - 16), 36, (14, 16, 34))
        ctext(d, (x0 + x1) // 2, y0 + 56, clock, F(78), (255, 255, 255)); ctext(d, (x0 + x1) // 2, y0 + 150, cap, F(26), (160, 170, 210))
        for i, (ti, bo) in enumerate(notes[:3]):
            s = (0.18 + 0.25 * i) * sd; p = eb(seg(t, s, s + 0.15 * sd)); xo = int((1 - p) * 420); y = y0 + 210 + i * 140
            rr(d, (x0 + 26 + xo, y, x1 - 26 + xo, y + 120), 22, (250, 250, 255)); d.ellipse((x0 + 42 + xo, y + 34, x0 + 86 + xo, y + 78), fill=(235, 70, 90))
            d.text((x0 + 100 + xo, y + 20), ti, font=F(24), fill=(30, 30, 50)); d.text((x0 + 100 + xo, y + 62), bo, font=F(19), fill=(90, 94, 120))
    return a

def k_code(lines, sus=None, fname='app.js', fs=24):
    L = list(lines); si = None
    if sus: si = min(len(L), max(1, len(L) // 2)); L = L[:si] + [sus] + L[si:]
    def a(d, t, sd):
        x0, y0, x1, y1 = 60, 460, 660, 1100; st.editor(d, x0, y0, x1, y1); d.text((x0 + 170, y0 + 14), fname, font=F(24), fill=(170, 176, 210))
        gap = 44 if len(L) < 12 else 38
        if not sus:
            total = sum(len(s) for s in L); k = int(total * seg(t, 0.05 * sd, 0.85 * sd))
            for i, s in enumerate(L):
                y = y0 + 84 + i * gap; n = min(len(s), max(0, k)); k -= len(s); d.text((x0 + 24, y), str(i + 1), font=st.FM(22), fill=(90, 96, 130))
                if n > 0: st.code_line(d, x0 + 72, y, s, n)
        else:
            for i, s in enumerate(L):
                y = y0 + 84 + i * gap; d.text((x0 + 24, y), str(i + 1), font=st.FM(22), fill=(90, 96, 130))
                if i == si:
                    pulse = 0.5 + 0.5 * math.sin(t * 9); p = eb(seg(t, 0.15 * sd, 0.3 * sd))
                    if p > 0.05:
                        rr(d, (x0 + 8, y - 6, x1 - 8, y + 34), 10, (int(110 + 70 * pulse), 20, 45)); rr(d, (x1 - 150, y - 44, x1 - 20, y - 10), 12, (235, 70, 90)); ctext(d, x1 - 85, y - 44, 'NUEVA', F(22), (255, 255, 255))
                    d.text((x0 + 72, y), s, font=st.FM(24), fill=(255, 230, 235))
                else: st.code_line(d, x0 + 72, y, s, len(s))
    return a

def k_big(text, sub=None, col=(255, 222, 64), size=112, shake=False):
    def a(d, t, sd):
        parts = text.split('|'); p = eb(seg(t, 0, 0.3 * sd)); sh = int(9 * math.sin(t * 50) * math.exp(-t * 3)) if shake else 0
        for i, s in enumerate(parts):
            ctext(d, 360 + sh, 560 + i * (size + 20) - (len(parts) - 1) * 40, s, F(int(size * p) + 1), col, SH)
        if sub and seg(t, 0.35 * sd, 0.6 * sd) > 0.05: ctext(d, 360, 560 + len(parts) * (size + 20) + 5, sub, F(40), (255, 255, 255), SH)
    return a

def k_count(lab, a0, a1, pre='', suf='', col=(255, 90, 110), sub=None):
    def a(d, t, sd):
        n = int(a0 + (a1 - a0) * eo(seg(t, 0.05, 0.85 * sd))); ctext(d, 360, 560, lab, F(36), (200, 208, 240), SH)
        ctext(d, 360, 640, pre + format(n, ',') + suf, F(110 if len(str(a1)) < 6 else 90), col, SH)
        if sub: ctext(d, 360, 800, sub, F(36), (255, 255, 255))
        bw = int(500 * eo(seg(t, 0.05, 0.85 * sd))); rr(d, (110, 900, 610, 940), 20, (40, 40, 80)); rr(d, (110, 900, 110 + max(bw, 1), 940), 20, col)
    return a

def k_chain(items, marks=None, qmark=True):
    def a(d, t, sd):
        n = len(items); gap = 170 if n <= 3 else 130
        for i, s in enumerate(items):
            y = 480 + i * gap; stt = (0.1 + 0.8 * i / max(n, 1) * 0.8) * sd; p = eb(seg(t, stt - 0.1 * sd, stt + 0.1 * sd)); xo = int((1 - p) * -700)
            rr(d, (80 + xo + 8, y + 10, 640 + xo + 8, y + 120 + 10), 30, SH); rr(d, (80 + xo, y, 640 + xo, y + 110), 30, (246, 248, 253)); fz = 44
            while tw(d, s, F(fz)) > 400 and fz > 24: fz -= 2
            d.text((120 + xo, y + 26 + (44 - fz) // 2), s, font=F(fz), fill=(30, 34, 60))
            c = eb(seg(t, stt + 0.1 * sd, stt + 0.2 * sd))
            if c > 0.05:
                bad = marks and marks[i] == 'x'; r = int(32 * c); cx, cy = 580 + xo, y + 55
                d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=(235, 70, 90) if bad else (60, 200, 120))
                if c > 0.5:
                    if bad: d.line([(cx - 12, cy - 12), (cx + 12, cy + 12)], fill=(255, 255, 255), width=7); d.line([(cx + 12, cy - 12), (cx - 12, cy + 12)], fill=(255, 255, 255), width=7)
                    else: d.line([(cx - 14, cy), (cx - 4, cy + 12), (cx + 16, cy - 12)], fill=(255, 255, 255), width=7)
        q = eb(seg(t, 0.85 * sd, 0.98 * sd))
        if qmark and q > 0.05: ctext(d, 360, 480 + n * gap + 10, '?', F(int(140 * q) + 1), (255, 222, 64), SH)
    return a

def k_chat(msgs, title='Chat'):
    def a(d, t, sd):
        x0, y0, x1, y1 = 70, 450, 650, 1110; rr(d, (x0 + 8, y0 + 12, x1 + 8, y1 + 12), 36, SH); rr(d, (x0, y0, x1, y1), 36, (24, 26, 46))
        rr(d, (x0, y0, x1, y0 + 70), 36, (44, 46, 76)); d.rectangle((x0, y0 + 36, x1, y0 + 70), fill=(44, 46, 76)); ctext(d, 360, y0 + 16, title, F(30), (220, 226, 255))
        y = y0 + 96; n = len(msgs)
        for i, (who, tx) in enumerate(msgs):
            stt = (0.08 + 0.78 * i / n) * sd; p = eb(seg(t, stt, stt + 0.12 * sd))
            if p < 0.05: continue
            f = F(26); lines = wrap(d, tx, f, 340); h = 22 + len(lines) * 34; w = max(tw(d, s, f) for s in lines) + 36
            bx = x0 + 20 if who == 0 else x1 - 20 - w; col = (70, 74, 110) if who == 0 else (80, 120, 255)
            rr(d, (bx, y, bx + w * min(1, p), y + h), 22, col)
            if p > 0.7:
                for j, s in enumerate(lines): d.text((bx + 18, y + 12 + j * 34), s, font=f, fill=(255, 255, 255))
            y += h + 16
    return a

def k_alert(title, body, kind='warn', col=(235, 70, 90)):
    def a(d, t, sd):
        sh = int(10 * math.sin(t * 50) * math.exp(-t * 2)); x0, y0, x1, y1 = 70 + sh, 480, 650 + sh, 980
        rr(d, (x0 + 8, y0 + 12, x1 + 8, y1 + 12), 30, SH); rr(d, (x0, y0, x1, y1), 30, (250, 246, 246)); rr(d, (x0, y0, x1, y0 + 90), 30, col); d.rectangle((x0, y0 + 50, x1, y0 + 90), fill=col)
        ctext(d, (x0 + x1) // 2, y0 + 22, title, F(38), (255, 255, 255)); p = eb(seg(t, 0.05, 0.3 * sd)); ic(d, kind, (x0 + x1) // 2, y0 + 250, 90 * p + 1)
        for j, s in enumerate(wrap(d, body, F(30), 500)[:3]): ctext(d, (x0 + x1) // 2, y0 + 370 + j * 42, s, F(30), (50, 44, 70))
    return a

def k_graph(lab, final, up=False):
    def a(d, t, sd):
        rr(d, (88, 482, 648, 892), 28, SH); rr(d, (80, 470, 640, 880), 28, (246, 248, 253)); ctext(d, 360, 488, lab, F(28), (90, 96, 130))
        pts = [(120, 760), (190, 740), (260, 700), (330, 680), (390, 620), (430, 590), (480, 560), (540, 540), (600, 520)] if up else [(120, 570), (190, 550), (260, 580), (330, 560), (390, 610), (430, 700), (480, 760), (540, 810), (600, 840)]
        pr = seg(t, 0.08 * sd, 0.9 * sd); k = pr * (len(pts) - 1); i = int(k); vis = list(pts[:i + 1]); c = (60, 200, 120) if up else (235, 70, 90)
        if i < len(pts) - 1: f = k - i; aa, bb = pts[i], pts[i + 1]; vis.append((lerp(aa[0], bb[0], f), lerp(aa[1], bb[1], f)))
        if len(vis) > 1: d.line(vis, fill=c, width=10, joint='curve')
        ex, ey = vis[-1]; d.ellipse((ex - 14, ey - 14, ex + 14, ey + 14), fill=c); ctext(d, 360, 925, final, F(84), c if not up else (90, 240, 150), SH)
    return a

def k_clock(time, sub=None, col=(255, 90, 110)):
    def a(d, t, sd):
        p = eb(seg(t, 0, 0.3 * sd)); card(d, 360, 660, 120, 'clock', p); ctext(d, 360, 820, time, F(int(110 * p) + 1), col, SH)
        if sub: ctext(d, 360, 960, sub, F(38), (200, 208, 240))
    return a

def k_pair(k1, l1, k2, l2, mid='arrow', acc=(80, 120, 255)):
    def a(d, t, sd):
        p1 = eb(seg(t, 0.02, 0.25 * sd)); p2 = eb(seg(t, 0.3 * sd, 0.55 * sd)); card(d, 190, 700, 100, k1, p1, acc=acc); card(d, 530, 700, 100, k2, p2, acc=(235, 70, 90))
        ctext(d, 190, 830, l1, F(32), (255, 255, 255), SH); ctext(d, 530, 830, l2, F(32), (255, 255, 255), SH)
        m = seg(t, 0.2 * sd, 0.5 * sd)
        if m > 0:
            x2 = 300 + 120 * m; d.line([(300, 700), (x2, 700)], fill=(255, 222, 64), width=10); d.polygon([(x2, 676), (x2 + 28, 700), (x2, 724)], fill=(255, 222, 64))
    return a

def k_end(l1='PARTE 2', l2='MAÑANA'):
    def a(d, t, sd):
        f1 = F(min(130, int(640 / (0.8 * len(l1))))); f2 = F(min(84, int(640 / (0.8 * len(l2)))))
        p = eb(seg(t, 0, 0.3 * sd)); ctext(d, 360, 470, l1, F(max(20, int(f1.size * p))), (255, 222, 64), SH); q = eb(seg(t, 0.2 * sd, 0.45 * sd)); ctext(d, 360, 660, l2, F(max(20, int(f2.size * q))), (255, 255, 255), SH)
        sw = math.sin(t * 14) * 8 if t % 1.5 < 0.6 else 0; bx, by = 360 + sw, 930; c = (255, 222, 64)
        d.pieslice((bx - 70, by - 140, bx + 70, by), 180, 360, fill=c); d.rectangle((bx - 70, by - 70, bx + 70, by + 40), fill=c); d.rectangle((bx - 86, by + 40, bx + 86, by + 62), fill=c); d.ellipse((bx - 18, by + 62, bx + 18, by + 98), fill=c)
        z = eb(seg(t, 0.55 * sd, 0.8 * sd))
        if z > 0.3: rr(d, (90, 1050, 630, 1130), 40, (235, 70, 90)); ctext(d, 360, 1066, 'Seguir @minimocodigo', F(36), (255, 255, 255))
    return a

# ---------- T2: explicativo (cielo, arte en y 450-1050) ----------
def land(d, t):
    for k, (x, y, w) in enumerate([(80, 440, 150), (520, 480, 110), (330, 410, 90)]):
        xx = (x + t * 14 * (1 + k * 0.3)) % 820 - 100; d.ellipse((xx, y, xx + w, y + w * 0.4), fill=(255, 255, 255)); d.ellipse((xx + w * 0.2, y - w * 0.15, xx + w * 0.7, y + w * 0.3), fill=(255, 255, 255))
    d.ellipse((-200, 1080, 520, 1500), fill=(110, 200, 120), outline=OL, width=5); d.ellipse((260, 1110, 1000, 1520), fill=(80, 180, 110), outline=OL, width=5)

def e_hero(kind, title, sub=None, acc=(60, 120, 230)):
    def a(d, t, sd):
        land(d, t); p = eb(seg(t, 0.02, 0.3 * sd)); bob = 8 * math.sin(t * 3); card(d, 360, 700 + bob, 170, kind, p, acc=acc)
        label(d, 360, 960, title, eb(seg(t, 0.3 * sd, 0.5 * sd)), fs=34)
        if sub: label(d, 360, 1030, sub, eb(seg(t, 0.55 * sd, 0.72 * sd)), col=(30, 90, 60), fs=28)
    return a

def e_flow(items, acc=(60, 120, 230)):
    def a(d, t, sd):
        land(d, t); n = len(items); xs = [360] if n == 1 else ([200, 520] if n == 2 else [110 + i * (500 / (n - 1)) for i in range(n)])
        for i in range(n - 1):
            m = seg(t, (0.15 + 0.7 * i / n) * sd, (0.15 + 0.7 * (i + 1) / n) * sd)
            if m > 0: x1 = xs[i] + 62; x2 = x1 + (xs[i + 1] - xs[i] - 124) * m; d.line([(x1, 700), (x2, 700)], fill=OL, width=9); d.polygon([(x2 - 4, 682), (x2 + 18, 700), (x2 - 4, 718)], fill=OL)
        for i, (k, lb) in enumerate(items):
            s = (0.05 + 0.7 * i / n) * sd; p = eb(seg(t, s, s + 0.15 * sd)); card(d, xs[i], 700, 62 if n > 3 else 76, k, p, acc=acc)
            label(d, xs[i], 830 + (i % 2) * 70, lb, eb(seg(t, s + 0.08 * sd, s + 0.2 * sd)), fs=24 if n > 3 else 28)
    return a

def e_num(big, unit, lab, col=(255, 255, 255)):
    def a(d, t, sd):
        land(d, t); p = eb(seg(t, 0.02, 0.3 * sd)); rr(d, (70, 520, 650, 900), 36, (22, 40, 90), (255, 255, 255), 6)
        ctext(d, 360, 560, big, F(int(150 * p) + 1), col, SH); ctext(d, 360, 740, unit, F(52), (255, 222, 64), SH)
        label(d, 360, 960, lab, eb(seg(t, 0.35 * sd, 0.55 * sd)), fs=32)
    return a

def e_vs(a1, a2, tag='VS'):
    def a(d, t, sd):
        land(d, t); p1 = eb(seg(t, 0.02, 0.25 * sd)); p2 = eb(seg(t, 0.3 * sd, 0.55 * sd))
        card(d, 175, 700, 120, a1[0], p1, acc=(60, 120, 230)); card(d, 545, 700, 120, a2[0], p2, acc=(235, 90, 70)); pill(d, 360, 670, tag, 34, (255, 222, 64), OL, eb(seg(t, 0.2 * sd, 0.4 * sd)), 22)
        label(d, 175, 880, a1[1], eb(seg(t, 0.1 * sd, 0.3 * sd)), fs=26); label(d, 545, 880, a2[1], eb(seg(t, 0.38 * sd, 0.58 * sd)), col=(120, 30, 40), fs=26)
    return a

def e_list(items, head=None):
    def a(d, t, sd):
        land(d, t); n = len(items); y0 = 500
        for i, (k, s) in enumerate(items):
            stt = (0.05 + 0.8 * i / n) * sd; p = eb(seg(t, stt, stt + 0.15 * sd)); xo = int((1 - p) * 700); y = y0 + i * 150
            rr(d, (60 + xo + 6, y + 8, 660 + xo + 6, y + 128), 26, SH); rr(d, (60 + xo, y, 660 + xo, y + 120), 26, (255, 255, 255), OL, 5)
            ic(d, k, 130 + xo, y + 60, 40); d.text((200 + xo, y + 36), s, font=F(34), fill=(30, 34, 60))
    return a

def e_cta(line='Más datos de tecnología cada día'):
    def a(d, t, sd):
        land(d, t); p = eb(seg(t, 0.05, 0.3 * sd)); card(d, 360, 690, 130, 'user', p, acc=(60, 120, 230)); label(d, 360, 900, line, eb(seg(t, 0.2 * sd, 0.4 * sd)), fs=30)
        q = eb(seg(t, 0.3 * sd, 0.55 * sd))
        if q > 0.3: rr(d, (80, 1030, 640, 1115), 42, (235, 70, 90), (255, 255, 255), 4); ctext(d, 360, 1046, 'Seguir @minimocodigo', F(36), (255, 255, 255))
    return a

# ---------- T3: personajes (arte en y 450-870, subtitulos abajo) ----------
EM = {'happy': ('dot', 'smile', False, False), 'worry': ('wide', 'flat', True, False), 'shock': ('wide', 'open', True, False), 'sad': ('sad', 'sad', False, True), 'think': ('half', 'flat', False, False), 'calm': ('dot', 'flat', False, False)}
def beto(d, cx, cy, s, emo, t, arms=None, look=0.0, body=(240, 130, 40)):
    e, m, sw, te = EM[emo]; person(d, cx, cy, s, body=body, eyes=e, mouth=m, acc=('headset',), arms=arms, look=look, sweat=sw, tear=te, t=t)
def villain(d, cx, cy, s, t):
    person(d, cx, cy, s, body=(60, 40, 90), eyes='dot', mouth='smile', hood=True, t=t)

def c_scene(prop=None, emo='happy', plabel=None, fx=None, bad=False, acc=(80, 120, 255), bub=None, hero_x=190, solo=False):
    def a(d, t, sd):
        villain_on = fx in ('steal', 'bad') or bad
        hx = 360 if solo else hero_x
        if not solo: pass
        wob = 6 * math.sin(t * 3); beto(d, hx, 585 + wob * 0.2, 0.82, emo, t, look=1 if (prop and not solo) else 0)
        if villain_on: villain(d, 540, 585, 0.8, t)
        if prop:
            p = eb(seg(t, 0.05, 0.28 * sd)); px, py = (540, 570) if not villain_on else (360, 540)
            if fx == 'steal': k = eo(seg(t, 0.35 * sd, 0.85 * sd)); px = lerp(300, 480, k); py = 540 - 40 * math.sin(k * math.pi)
            if solo: px, py = 560, 560
            sh = int(7 * math.sin(t * 60)) if fx == 'shake' and t % 1.0 < 0.5 else 0
            card(d, px + sh, py, 72, prop, p, acc=acc)
            if plabel and seg(t, 0.25 * sd, 0.45 * sd) > 0.05: label(d, px, py + 118, plabel, eb(seg(t, 0.25 * sd, 0.45 * sd)), fs=24)
            if fx == 'check' and seg(t, 0.4 * sd, 0.6 * sd) > 0: ic(d, 'check', px + 62, py - 62, 34 * eb(seg(t, 0.4 * sd, 0.55 * sd)))
            if fx == 'cross' and seg(t, 0.4 * sd, 0.6 * sd) > 0: ic(d, 'x', px + 62, py - 62, 30 * eb(seg(t, 0.4 * sd, 0.55 * sd)))
            if fx == 'notify':
                for j in range(3):
                    s0 = (0.2 + 0.2 * j) * sd; r = 16 * eb(seg(t, s0, s0 + 0.08 * sd)); d.ellipse((px + 40 + j * 30 - r, py - 100 - r, px + 40 + j * 30 + r, py - 100 + r), fill=(235, 70, 90), outline=OL, width=3)
        if bub and seg(t, 0.1 * sd, 0.3 * sd) > 0.05:
            f = F(28); ls = wrap(d, bub, f, 300); bw = max(tw(d, s, f) for s in ls) + 40; bh = 30 + 36 * len(ls); bx = 20; by = 495 - bh
            rr(d, (bx, by, bx + bw, by + bh), 20, (255, 255, 255), OL, 4)
            for j, s in enumerate(ls): d.text((bx + 20, by + 14 + j * 36), s, font=f, fill=(30, 30, 60))
    return a

def c_end(l1, l2):
    def a(d, t, sd):
        ctext(d, 360, 462, l1, F(70), (255, 255, 255), OL); ctext(d, 360, 546, l2, F(70), (255, 222, 64), OL)
        p = eb(seg(t, 0.05 * sd, 0.3 * sd)); beto(d, 360, 810, 0.85 * p + 0.01, 'happy', t, arms=[((430, 880), (530, 730))])
        z = eb(seg(t, 0.55 * sd, 0.8 * sd))
        if z > 0.3: rr(d, (90, 1030, 630, 1110), 40, (235, 70, 90), OL, 5); ctext(d, 360, 1046, 'Seguir @minimocodigo', F(36), (255, 255, 255))
    return a

# ---------- ensamblaje ----------
def caps_fit(d, words, t, sd):
    a, b, cur = rt.chunk_info(words, t, sd)
    for fs in (60, 54, 48, 42):
        f = F(fs); lines, sp = rt._lines(d, words, a, b, f)
        if max(sum(tw(d, words[k], f) for k in ln) + sp * (len(ln) - 1) for ln in lines) <= W - 50: break
    for li, ln in enumerate(lines):
        lw = sum(tw(d, words[k], f) for k in ln) + sp * (len(ln) - 1); x = W / 2 - lw / 2; y = 190 + li * (fs + 20)
        for k in ln:
            col = (255, 222, 64) if k == cur else ((255, 255, 255) if k < cur else (165, 172, 208))
            d.text((x + 3, y + 3), words[k], font=f, fill=SH); d.text((x, y), words[k], font=f, fill=col); x += tw(d, words[k], f) + sp
def mk1(art, cap, spoken, pad=0.35, sfx=(), bg=0, **o): return rt.mk(art, cap, spoken or cap, pad, list(sfx), st.BGS[bg % len(st.BGS)], caps_fit, **o)
def mk2(art, cap, spoken, pad=0.35, sfx=(), **o): return rt.mk(art, cap, spoken or cap, pad, list(sfx), rt.SKY, rt.caps_t2, kb=0.0, vig=0.15, topfade=True, **o)
BG3 = [((84, 58, 150), (60, 40, 120)), ((24, 28, 70), (14, 18, 50)), ((24, 140, 150), (16, 100, 120)), ((34, 20, 44), (16, 10, 26)), ((120, 40, 30), (70, 22, 22)), ((52, 64, 100), (34, 42, 72)), ((26, 120, 90), (16, 80, 62)), ((96, 50, 160), (52, 26, 110))]
def mk3(art, cap, spoken, pad=0.35, sfx=(), bg=0, **o): return rt.mk(art, cap, spoken or cap, pad, list(sfx), BG3[bg % len(BG3)], rt.caps_t3, kb=0.03, vig=0.3, **o)
