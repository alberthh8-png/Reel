#!/usr/bin/env python3
"""Pasa un video con fondo verde a WebM transparente con sonido. Uso: python .../video_verde.py entrada.mp4 salida.webm [sonido.wav] [apagar=segundos finales de fundido]"""
import subprocess, sys
import numpy as np
from comun import croma, leer, verde, webm
ent, sal = sys.argv[1:3]; son = next((x for x in sys.argv[3:] if "=" not in x), ent); op = dict(x.split("=") for x in sys.argv[3:] if "=" in x); W, H, FPS = 960, 540, 25
fr = leer(ent, W, H, FPS); G = np.median(np.stack([verde(fr[k]) for k in range(0, len(fr), 20)]), 0); n = len(fr); fu = float(op.get("apagar", .35))*FPS
def uno(k):
    p = croma(fr[k], G); q = min(1, (n-1-k)/fu) if fu else 1
    if q < 1: p[..., 3] = (p[..., 3]*q).astype(np.uint8)
    return p
print(sal.split("/")[-1], round(webm((uno(k) for k in range(n)), sal, FPS, son, crf=36, vol=float(op.get("vol", 1))), 2), "MB")
