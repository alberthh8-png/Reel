#!/usr/bin/env python3
"""Tren del hype de fiesta: el tren (video verde) + focos de discoteca, reflejos de bola y confeti por toda la pantalla. A mas nivel, mas fiesta.
Uso: python .../tren_fiesta.py tren.mp4 NIVEL(1-5) salida.webm"""
import math, sys
import cv2, numpy as np
from comun import croma, leer, verde, webm
V, N, SAL = sys.argv[1], int(sys.argv[2]), sys.argv[3]; W, H, FPS = 960, 540, 25; rg = np.random.default_rng(7)
COL = np.float32([[255, 47, 158], [0, 225, 255], [255, 184, 31], [168, 85, 255], [255, 255, 255], [255, 80, 60]])
v = leer(V, W, H, FPS); n = len(v); G = np.median(np.stack([verde(v[k]) for k in range(0, n, 20)]), 0); w2, h2 = W//4, H//4
NC, NR, NF = [45, 70, 100, 135, 180][N-1], [26, 36, 48, 60, 74][N-1], [2, 3, 4, 5, 6][N-1]
cf = dict(x=rg.uniform(0, W, NC), y=rg.uniform(-H, H, NC), v=rg.uniform(90, 190, NC), a=rg.uniform(0, 6.28, NC), g=rg.uniform(-6, 6, NC), z=rg.uniform(4.5, 9, NC), c=COL[rg.integers(0, 6, NC)]); rf = dict(a=rg.uniform(0, 6.28, NR), r=rg.uniform(.15, 1.1, NR), z=rg.uniform(2, 5.5, NR), c=COL[rg.integers(0, 5, NR)], v=rg.uniform(.35, .7, NR))
def encima(b, f):            # f sobre b, los dos RGBA float con alfa 0-1
    a = f[..., 3:]+b[..., 3:]*(1-f[..., 3:]); return np.dstack([(f[..., :3]*f[..., 3:]+b[..., :3]*b[..., 3:]*(1-f[..., 3:]))/np.maximum(a, 1e-4), a])
def luces(t, e):
    c = np.zeros((h2, w2, 3), np.float32); al = np.zeros((h2, w2), np.float32)
    for k in range(NF):      # focos que barren desde arriba
        x0 = w2*(k+.5)/NF; an = math.pi/2+.55*math.sin(t*1.5+k*1.9); p = np.int32([[x0-1, -4], [x0+1, -4], [x0+math.cos(an+.09)*h2*1.3, math.sin(an)*h2*1.3], [x0+math.cos(an-.09)*h2*1.3, math.sin(an)*h2*1.3]]); m = np.zeros((h2, w2), np.float32); cv2.fillPoly(m, [p], .30); m *= np.linspace(1, .12, h2)[:, None].astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), 2.2); c += m[..., None]*COL[(k+int(t*1.2)) % 6]; al += m
    for k in range(NR):      # reflejos de la bola
        a = rf["a"][k]+t*rf["v"][k]; x, y = w2/2+math.cos(a)*rf["r"][k]*w2*.62, h2*.42+math.sin(a)*rf["r"][k]*h2*.75; m = np.zeros((h2, w2), np.float32); cv2.ellipse(m, (int(x*8), int(y*8)), (int(rf["z"][k]*10), int(rf["z"][k]*7)), 0, 0, 360, .5, -1, cv2.LINE_AA, 3); c += m[..., None]*rf["c"][k]; al += m
    al2 = np.clip(al, 0, .46)*e; return np.dstack([cv2.resize(cv2.GaussianBlur(c/np.maximum(al, 1e-3)[..., None], (0, 0), .8), (W, H)), cv2.resize(cv2.GaussianBlur(al2, (0, 0), 1.0), (W, H))])
def confeti(t, e):
    im = np.zeros((H, W, 4), np.float32)
    for k in range(NC):
        y = (cf["y"][k]+cf["v"][k]*t+H) % (2*H)-40
        if -20 < y < H+20:
            x = cf["x"][k]+18*math.sin(t*2+k); a = cf["a"][k]+cf["g"][k]*t; z = cf["z"][k]; f = abs(math.cos(a*1.3))*.8+.2; u, q = np.array([math.cos(a)*z, math.sin(a)*z]), np.array([-math.sin(a)*z*.55*f, math.cos(a)*z*.55*f]); p = np.array([x, y]); cv2.fillPoly(im, [np.int32(np.stack([p-u-q, p+u-q, p+u+q, p-u+q])*8)], (*cf["c"][k].tolist(), float(e)), cv2.LINE_8, 3)
    return im
def uno(k):
    t = k/FPS; e = min(1, t/.5, (n-1-k)/12); e = max(0, e); b = luces(t, e); tr = croma(v[k], G).astype(np.float32); tr[..., 3] /= 255; b = encima(b, tr); b = encima(b, confeti(t, e)); b[..., 3] *= 255; return b.clip(0, 255).astype(np.uint8)
if __name__ == "__main__": print("nivel", N, round(webm((uno(k) for k in range(n)), SAL, FPS, V, crf=38), 2), "MB", round(n/FPS, 1), "s")
