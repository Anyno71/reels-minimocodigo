import math, random, os, json, subprocess, time, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from reel import W, H, FPS, SH, F, cl, eo, eb, seg, lerp, tw, rr, ctext, grad
SR = 44100
SHIFT = 70
SCENES = []; BG2 = []; N = 0

def _t(n): return np.arange(n) / SR
def _lp(x, k): return np.convolve(x, np.ones(k) / k, mode='same')
def s_whoosh():
    n = int(0.55 * SR); x = np.random.RandomState(1).randn(n); a = _lp(x, 260); b = _lp(x, 25); s = np.linspace(0, 1, n) ** 1.5
    y = a * (1 - s) + b * s; y /= (np.abs(y).max() + 1e-9); return (y * np.sin(np.pi * np.linspace(0, 1, n)) ** 1.6 * 0.8).astype(np.float32)
def s_pop():
    n = int(0.14 * SR); t = _t(n); f = 700 - 450 * (t / 0.14); return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 32) * 0.9).astype(np.float32)
def s_hit():
    n = int(1.0 * SR); t = _t(n); f = 38 + 60 * np.exp(-t * 9); y = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 3.2)
    nz = _lp(np.random.RandomState(2).randn(n), 12) * np.exp(-t * 35) * 1.5; return (np.tanh((y + nz) * 1.6) * 0.9).astype(np.float32)
def s_riser():
    dur = 1.6; n = int(dur * SR); t = _t(n); k = t / dur; nz = _lp(np.random.RandomState(3).randn(n), 22) * k ** 2 * 1.2
    f = 250 + 1500 * k ** 2; return ((nz + np.sin(2 * np.pi * np.cumsum(f) / SR) * k ** 2 * 0.4) * 0.7).astype(np.float32)
def s_glitch():
    n = int(0.35 * SR); y = np.zeros(n); r = np.random.RandomState(4); sn = int(0.025 * SR)
    for i in range(0, n - sn, sn):
        if r.rand() < 0.75:
            f = r.uniform(80, 2400); t = _t(sn); w = np.sign(np.sin(2 * np.pi * f * t)) if r.rand() < 0.5 else r.randn(sn) * 0.6
            y[i:i + sn] = w * r.uniform(0.2, 0.5)
    return (y * 0.6).astype(np.float32)
def s_buzz():
    n = int(0.5 * SR); t = _t(n); y = (np.sign(np.sin(2 * np.pi * 110 * t)) + np.sign(np.sin(2 * np.pi * 117 * t))) * 0.5
    return (y * (np.sin(2 * np.pi * 22 * t) > 0) * np.exp(-t * 4) * 0.5).astype(np.float32)
def s_tick():
    n = int(0.04 * SR); t = _t(n); return ((np.random.RandomState(5).randn(n) * 0.5 + np.sin(2 * np.pi * 2200 * t)) * np.exp(-t * 220) * 0.6).astype(np.float32)
def s_notify():
    n = int(0.7 * SR); t = _t(n); y = np.sin(2 * np.pi * 880 * t) * np.exp(-t * 8); t2 = np.clip(t - 0.13, 0, None)
    return ((y + np.sin(2 * np.pi * 1320 * t2) * np.exp(-t2 * 8) * (t > 0.13)) * 0.45).astype(np.float32)
def s_ring():
    n = int(1.3 * SR); t = _t(n); y = (np.sin(2 * np.pi * 440 * t) + np.sin(2 * np.pi * 480 * t)) * 0.5
    return (y * ((t % 0.65) < 0.4) * 0.5).astype(np.float32)
def s_heart():
    n = int(0.9 * SR); t = _t(n); y = np.sin(2 * np.pi * 58 * t) * np.exp(-t * 16); t2 = np.clip(t - 0.28, 0, None)
    y = y + 0.7 * np.sin(2 * np.pi * 52 * t2) * np.exp(-t2 * 16) * (t > 0.28); return (np.tanh(y * 1.8) * 0.9).astype(np.float32)
def s_sting():
    n = int(2.4 * SR); t = _t(n); e = np.minimum(t / 1.0, 1) * np.exp(-np.clip(t - 1.0, 0, None) * 1.6)
    y = sum(np.sin(2 * np.pi * f * t + i) for i, f in enumerate([110, 116.5, 165, 174.6])) / 4; return (y * e * 0.7).astype(np.float32)
def s_fail():
    n = int(0.6 * SR); t = _t(n); f = 420 - 150 * (t / 0.6); return (np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.exp(-t * 5) * 0.3).astype(np.float32)
def s_alarm():
    n = int(0.8 * SR); t = _t(n); f = np.where((t % 0.4) < 0.2, 740, 520); return (np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.25 * np.exp(-t * 1.5)).astype(np.float32)
SFX = {'whoosh': (s_whoosh, 0.55), 'pop': (s_pop, 0.7), 'hit': (s_hit, 0.95), 'riser': (s_riser, 0.6), 'glitch': (s_glitch, 0.5), 'buzz': (s_buzz, 0.5),
       'tick': (s_tick, 0.3), 'notify': (s_notify, 0.5), 'ring': (s_ring, 0.45), 'heartbeat': (s_heart, 0.8), 'sting': (s_sting, 0.55), 'fail': (s_fail, 0.5), 'alarm': (s_alarm, 0.4)}
def s_music(dur):
    n = int(dur * SR); t = _t(n)
    y = 0.5 * np.sin(2 * np.pi * 55 * t) + 0.3 * np.sin(2 * np.pi * 82.41 * t + 0.8 * np.sin(2 * np.pi * 0.13 * t)) + 0.15 * np.sin(2 * np.pi * 110 * t)
    beat = 60 / 92; notes = [220, 261.63, 329.63, 440, 329.63, 261.63, 392, 329.63]
    for k in range(int(dur / (beat / 2))):
        i0 = int(k * beat / 2 * SR); L = int(0.35 * SR)
        if i0 + L > n: break
        tt = _t(L); y[i0:i0 + L] += 0.16 * np.sin(2 * np.pi * notes[k % 8] * tt) * np.exp(-tt * 9) * (0.6 if k % 2 else 1)
    for k in range(int(dur / beat)):
        i0 = int(k * beat * SR); L = int(0.25 * SR)
        if i0 + L > n: break
        tt = _t(L); y[i0:i0 + L] += 0.35 * np.sin(2 * np.pi * 48 * tt) * np.exp(-tt * 14)
    return (y * np.minimum(1, np.minimum(t / 1.0, (dur - t) / 2.0)) * 0.15).astype(np.float32)

_vig = {}
def VIG(s):
    if s not in _vig:
        y, x = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((x - W / 2) / (W / 2)) ** 2 + ((y - H / 2) / (H / 2)) ** 2) / 1.414
        _vig[s] = (1 - s * r ** 2.2)[:, :, None].astype(np.float32)
    return _vig[s]

def post(im, si, t, dur, sd, g):
    sc = SCENES[si]; z = 1.0 + sc.get('kb', 0.04) * seg(t, 0, dur); sx = sy = 0.0; flash = 0.0; gl = False
    for name, fr in sc['sfx']:
        dt = t - (0.05 + fr * sd)
        if name == 'hit' and 0 <= dt < 1.0:
            z += 0.07 * math.exp(-dt * 9); a = 18 * math.exp(-dt * 6); sx += a * math.sin(t * 83); sy += a * math.cos(t * 71); flash = max(flash, 0.4 * math.exp(-dt * 10))
        elif name == 'glitch' and 0 <= dt < 0.35: gl = True
        elif name == 'buzz' and 0 <= dt < 0.45: sx += 6 * math.sin(t * 130)
    if t < 0.18: k = 1 - t / 0.18; z += 0.09 * k; flash = max(flash, 0.45 * k)
    if z > 1.001 or abs(sx) > 0.5 or abs(sy) > 0.5:
        nw, nh = int(W * z), int(H * z); im = im.resize((nw, nh), Image.BILINEAR)
        ox = (nw - W) // 2 - int(sx); oy = (nh - H) // 2 - int(sy); im = im.crop((ox, oy, ox + W, oy + H))
    base = grad(*BG2[si]); base.paste(im, (0, -SHIFT)); arr = np.array(base); arr[H - SHIFT:] = arr[H - SHIFT - 1]
    if gl:
        r = random.Random(int(t * FPS) + si * 977)
        for _ in range(7):
            y0 = r.randrange(0, H - 80); h = r.randrange(12, 70); arr[y0:y0 + h] = np.roll(arr[y0:y0 + h], r.randrange(-45, 46), axis=1)
        arr[:, :, 0] = np.roll(arr[:, :, 0], 10, axis=1); arr[:, :, 2] = np.roll(arr[:, :, 2], -10, axis=1)
    f = arr.astype(np.float32) * VIG(sc.get('vig', 0.35))
    if flash > 0.01: f += (255 - f) * flash
    fo = sc.get('fo', 0)
    if fo and t > dur - fo: f *= max(0.0, (dur - t) / fo)
    f[0:8, :int(W * g)] = (255, 222, 64)
    return Image.fromarray(np.clip(f, 0, 255).astype(np.uint8))

def plan(sds):
    durs = [0.05 + sds[i] + SCENES[i]['pad'] for i in range(N)]; cum = [0.0]
    for x in durs: cum.append(cum[-1] + x)
    fr = [int(round(cum[i + 1] * FPS)) - int(round(cum[i] * FPS)) for i in range(N)]
    return durs, cum, fr

def build_mix(clips, sds, cum, path):
    total = cum[-1]; n = int((total + 0.5) * SR); mix = np.zeros(n, np.float32)
    for i, c in enumerate(clips):
        s = int((cum[i] + 0.05) * SR); L = min(len(c), n - s); mix[s:s + L] += c[:L]
    cache = {}
    for i, sc in enumerate(SCENES):
        for name, fr in sc['sfx']:
            if name not in cache: cache[name] = SFX[name][0]() * SFX[name][1]
            x = cache[name]; s = int((cum[i] + 0.05 + fr * sds[i]) * SR)
            if s >= n: continue
            L = min(len(x), n - s); mix[s:s + L] += x[:L]
    mix += s_music(total + 0.5)[:n]
    pk = float(np.abs(mix).max())
    if pk > 0.95: mix *= 0.95 / pk
    w = wave.open(path, 'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype('<i2').tobytes()); w.close()
    return total
