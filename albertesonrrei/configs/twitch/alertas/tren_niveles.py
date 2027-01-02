#!/usr/bin/env python3
"""Tren del hype en 5 niveles, mas pequeno (se ve entero) y con mas fiesta cada vez.
1 tren sencillo · 2 bolas, altavoces y luces · 3 con publico delante · 4 DJ y gente bailando encima · 5 todo eso y fuegos artificiales
Uso: python .../tren_niveles.py preparar CARPETA            (una vez: recorta los videos verdes)
     python .../tren_niveles.py NIVEL CARPETA salida.webm  (CARPETA con fiesta_v1.npy, fiesta_v2.npy, publico.npy, fuegos.npy, mu1-5.mp3, s_tren.wav, s_publico.wav, fuegos.mp4)"""
import math, subprocess, sys
from pathlib import Path
import cv2, numpy as np
from comun import croma, en_paralelo, leer, verde, webm
W, H, FPS, V, E = 960, 540, 30, 24.33, .47                     # V = px que avanza el tren por fotograma; E = tamano del tren
MW = int(W/E); MA = (MW-W)//2; VIA = 384; YV = 446              # VIA = altura de las vias en el video; YV = en la pantalla
COL = np.float32([[255, 47, 158], [0, 225, 255], [255, 184, 31], [168, 85, 255], [255, 255, 255], [255, 80, 60]])
def preparar(C):
    for n, f in (("fiesta_v1", "tren_fiesta2.mp4"), ("fiesta_v2", "tren_tope.mp4"), ("publico", "publico.mp4")):
        v = leer(C/f, W, H, 25); G = np.median(np.stack([verde(v[k]) for k in range(0, len(v), 20)]), 0); o = np.stack([croma(x, G) for x in v])
        if n == "fiesta_v2":                                     # el banderin de cola traia azul y rojo cruzados: el azul pasa a rosa
            for x in o: z = x[80:146, :, :3]; h = cv2.cvtColor(z, cv2.COLOR_RGB2HSV); m = (h[..., 0] > 98) & (h[..., 0] < 128) & (h[..., 1] > 95); h[..., 0][m] = 160; x[80:146, :, :3] = np.where(m[..., None], cv2.cvtColor(h, cv2.COLOR_HSV2RGB), z)
        np.save(C/f"{n}.npy", o); print(n, o.shape)
    v = leer(C/"fuegos.mp4", W, H, 25).astype(np.float32); a = np.clip((v.max(3)-14)/225, 0, 1); np.save(C/"fuegos.npy", np.dstack([v.reshape(-1, W, 3)/np.maximum(a.reshape(-1, W), .05)[..., None], a.reshape(-1, W)*255]).clip(0, 255).astype(np.uint8).reshape(-1, H, W, 4)); print("fuegos", v.shape)
def encima(b, f): a = f[..., 3:]+b[..., 3:]*(1-f[..., 3:]); return np.dstack([(f[..., :3]*f[..., 3:]+b[..., :3]*b[..., 3:]*(1-f[..., 3:]))/np.maximum(a, 1e-4), a])
def capa(x): x = x.astype(np.float32); x[..., 3] /= 255; return x
if __name__ != "__main__" or sys.argv[1] != "preparar":
    NI, C = int(sys.argv[1]), Path(sys.argv[2]); T = np.load(C/("fiesta_v2.npy" if NI > 3 else "fiesta_v1.npy"), mmap_mode="r"); NT = len(T); PU = np.load(C/"publico.npy", mmap_mode="r") if NI > 2 else None; FU = np.load(C/"fuegos.npy", mmap_mode="r") if NI > 4 else None
    K0, K1 = -int((MA+190)/V)-1, NT+int(MA/V)+1; N = K1-K0; DUR = N/FPS; XW = np.arange(MW)-MA; via = np.array(T[NT-1][VIA:VIA+28]); via = np.concatenate([via[:, MA-1::-1], via, via[:, :-MA-3:-1]], 1)[:, :MW]
    rg = np.random.default_rng(7); NC, NR, NF = [14, 45, 85, 140, 210][NI-1], [0, 18, 34, 54, 84][NI-1], [0, 2, 3, 5, 7][NI-1]; BPM = 136 if NI == 5 else 132
    cf = dict(x=rg.uniform(0, W, NC), y=rg.uniform(-H, H, NC), v=rg.uniform(90, 190, NC), a=rg.uniform(0, 6.28, NC), g=rg.uniform(-6, 6, NC), z=rg.uniform(4, 8, NC), c=COL[rg.integers(0, 6, NC)]); rf = dict(a=rg.uniform(0, 6.28, NR), r=rg.uniform(.15, 1.1, NR), z=rg.uniform(2, 5, NR), c=COL[rg.integers(0, 5, NR)], v=rg.uniform(.35, .7, NR))
def tren(k):
    """Tren entero: en los lados, donde el video no llega, usa el fotograma en el que ese trozo si se veia."""
    n = np.zeros(MW, int); iz, de = XW < 0, XW >= W; n[iz] = np.ceil((30-XW[iz])/V); n[de] = np.floor((W-31-XW[de])/V); q = np.clip(k+n, 0, NT-1); x = np.rint(XW+V*(q-k)).astype(int); ok = (x >= 0) & (x < W); m = np.zeros((VIA, MW, 4), np.uint8)
    for j in np.unique(q[ok]): s = ok & (q == j); m[:, s] = T[j][:VIA][:, x[s]]
    if NI == 1: m[:172, :, 3] = 0; m[172:181, :, 3] = (m[172:181, :, 3]*np.linspace(0, 1, 9)[:, None]).astype(np.uint8)
    if NI > 3: m[:60, :, 3] = (m[:60, :, 3]*np.linspace(0, 1, 60)[:, None]**1.3).astype(np.uint8)      # el humo se deshace, sin corte recto
    return np.concatenate([m, via], 0)
def luces(t, e):
    w2, h2 = W//4, H//4; c = np.zeros((h2, w2, 3), np.float32); al = np.zeros((h2, w2), np.float32); p = .75+.45*math.exp(-5*((t*BPM/60) % 1))
    for k in range(NF): x0 = w2*(k+.5)/NF; an = math.pi/2+.6*math.sin(t*1.9+k*1.9); m = np.zeros((h2, w2), np.float32); cv2.fillPoly(m, [np.int32([[x0-1, -4], [x0+1, -4], [x0+math.cos(an+.085)*h2*1.3, math.sin(an)*h2*1.3], [x0+math.cos(an-.085)*h2*1.3, math.sin(an)*h2*1.3]])], .3*p); m *= np.linspace(1, .1, h2)[:, None].astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), 2.2); c += m[..., None]*COL[(k+int(t*BPM/120)) % 6]; al += m
    for k in range(NR): a = rf["a"][k]+t*rf["v"][k]; x, y = w2/2+math.cos(a)*rf["r"][k]*w2*.62, h2*.42+math.sin(a)*rf["r"][k]*h2*.75; m = np.zeros((h2, w2), np.float32); cv2.ellipse(m, (int(x*8), int(y*8)), (int(rf["z"][k]*9), int(rf["z"][k]*6)), 0, 0, 360, .45, -1, cv2.LINE_AA, 3); c += m[..., None]*rf["c"][k]; al += m
    g = cv2.GaussianBlur(al, (0, 0), 1.5); c = cv2.GaussianBlur(c, (0, 0), 1.5)/np.maximum(g, 1e-4)[..., None]; return np.dstack([cv2.resize(c, (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 255), cv2.resize(np.clip(g, 0, .42)*e, (W, H), interpolation=cv2.INTER_CUBIC).clip(0, 1)])
def confeti(t, e):
    im = np.zeros((H, W, 4), np.float32)
    for k in range(NC):
        y = (cf["y"][k]+cf["v"][k]*t+H) % (2*H)-40
        if -20 < y < H+20: x = cf["x"][k]+18*math.sin(t*2+k); a = cf["a"][k]+cf["g"][k]*t; z = cf["z"][k]; f = abs(math.cos(a*1.3))*.8+.2; u, q = np.array([math.cos(a)*z, math.sin(a)*z]), np.array([-math.sin(a)*z*.55*f, math.cos(a)*z*.55*f]); p = np.array([x, y]); cv2.fillPoly(im, [np.int32(np.stack([p-u-q, p+u-q, p+u+q, p-u+q])*8)], (*cf["c"][k].tolist(), float(e)), cv2.LINE_8, 3)
    return im
def uno(i):
    t = i/FPS; e = max(0, min(1, t/.4, (N-1-i)/12)); b = luces(t, e) if NF else np.zeros((H, W, 4), np.float32); j = min(177, int(t*25))
    if FU is not None: f = capa(np.array(FU[j])); f[..., 3] *= e; b = encima(b, f)
    z = tren(K0+i); pr = z.astype(np.float32); pr[..., :3] *= pr[..., 3:]/255; pr = cv2.resize(pr, (W, int(round(z.shape[0]*E))), interpolation=cv2.INTER_AREA); l = np.zeros((H, W, 4), np.float32); y0 = YV-int(VIA*E); l[y0:y0+pr.shape[0]] = np.dstack([pr[..., :3]/np.maximum(pr[..., 3:]/255, .004), pr[..., 3]/255])
    if NI > 1: l[..., :3] *= 1+[0, .06, .1, .14, .2][NI-1]*math.exp(-5*((t*BPM/60) % 1))
    l[YV-3:, :, 3] *= e; b = encima(b, l)
    if PU is not None: p = capa(np.array(PU[j])); g = np.zeros_like(p); d = [0, 0, 112, 100, 88][NI-1]+int((1-e)*60); g[d:] = p[:H-d]; b = encima(b, g)
    b = encima(b, confeti(t, e)); b[..., 3] *= 255; return b.clip(0, 255).astype(np.uint8)
def sonido(s):
    pub, fue = [0, 0, .28, .5, .7][NI-1], .55 if NI == 5 else 0; f = f"[0]volume=1[a];[1]atrim=start=1.1,asetpts=PTS-STARTPTS,volume={[.75, .6, .5, .42, .36][NI-1]}[b];[2]volume={pub}[c];[3:a]volume={fue}[d];[a][b][c][d]amix=inputs=4:duration=longest:normalize=0,atrim=0:{DUR:.2f},afade=t=out:st={DUR-.7:.2f}:d=0.7,loudnorm=I={[-20.5, -19, -17.5, -16.5, -15.5][NI-1]}:TP=-1.5:LRA=11,aresample=48000[o]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", C/f"mu{NI}.mp3", "-i", C/"s_tren.wav", "-i", C/"s_publico.wav", "-i", C/"fuegos.mp4", "-filter_complex", f, "-map", "[o]", "-ac", "2", s], check=True); return s
if __name__ == "__main__":
    if sys.argv[1] == "preparar": preparar(Path(sys.argv[2])); sys.exit()
    print("nivel", NI, round(webm(en_paralelo(uno, range(N)), sys.argv[3], FPS, sonido(str(C/f"son{NI}.wav")), crf=37), 2), "MB", round(DUR, 1), "s")
