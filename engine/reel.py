import math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont
W, H, FPS = 720, 1280, 30
FONT_PATH = os.environ.get('FONT_PATH', '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf')
SH = (8, 6, 26)
_fc = {}
def F(sz):
    if sz not in _fc: _fc[sz] = ImageFont.truetype(FONT_PATH, sz)
    return _fc[sz]
def cl(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(t): t = cl(t); return 1 - (1 - t) ** 3
def eb(t):
    t = cl(t); c1 = 1.70158; c3 = c1 + 1
    return 1 + c3 * (t - 1) ** 3 + c1 * (t - 1) ** 2
def seg(t, a, b): return cl((t - a) / (b - a))
def lerp(a, b, t): return a + (b - a) * t
def tw(d, s, f): return d.textlength(s, font=f)
def rr(d, box, r, fill=None, outline=None, width=1):
    x0, y0, x1, y1 = box
    if x1 - x0 < 2 or y1 - y0 < 2: return
    r = max(1, min(r, (x1 - x0) / 2, (y1 - y0) / 2))
    d.rounded_rectangle((x0, y0, x1, y1), r, fill=fill, outline=outline, width=width)
def ctext(d, x, y, s, f, fill, shadow=None):
    w = tw(d, s, f)
    if shadow: d.text((x - w / 2 + 3, y + 3), s, font=f, fill=shadow)
    d.text((x - w / 2, y), s, font=f, fill=fill)
_g = {}
def grad(c1, c2):
    k = (c1, c2)
    if k not in _g:
        t = np.linspace(0, 1, H)[:, None]
        a = np.zeros((H, W, 3), np.uint8)
        for i in range(3): a[:, :, i] = c1[i] * (1 - t) + c2[i] * t
        _g[k] = Image.fromarray(a)
    return _g[k].copy()
