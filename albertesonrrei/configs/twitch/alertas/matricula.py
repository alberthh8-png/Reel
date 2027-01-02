#!/usr/bin/env python3
"""Pega una matricula en blanco al coche naranja siguiendo su movimiento. Guarda las esquinas por fotograma para que el nombre (texto de Twitch) se mueva igual.
Uso: python .../matricula.py coche_dep.mp4 pista.json dep|bes|azul|ley   -> luego video_verde usa placa()"""
import json, subprocess, sys
import cv2, numpy as np
REF = 60                                                    # fotograma de referencia, coche de espaldas
CO = {"dep": ((925, 607, 1225, 677), (440, 735, 650, 1500)), "bes": ((880, 661, 1190, 733), (440, 760, 560, 1530)), "sup": ((655, 613, 929, 677), (440, 720, 380, 1230)), "azul": ((878, 563, 1168, 631), (440, 760, 560, 1500)), "ley": ((785, 670, 1130, 750), (440, 780, 400, 1530))}   # placa (x0, y0, x1, y1) y zona que se sigue (y0, y1, x0, x1), en el fotograma de referencia a 1920x1080
def leer(v):
    d = subprocess.run(["ffmpeg", "-v", "error", "-i", v, "-f", "rawvideo", "-pix_fmt", "gray", "-"], capture_output=True, check=True).stdout; return np.frombuffer(d, np.uint8).reshape(-1, 1080, 1920)
def seguir(v, co):
    y0, y1, x0, x1 = CO[co][1]
    fr = leer(v); n = len(fr); m = np.zeros((1080, 1920), np.uint8); m[y0:y1, x0:x1] = 255; p0 = cv2.goodFeaturesToTrack(fr[REF], 260, .01, 9, mask=m); H = {REF: np.eye(3)}; cal = {REF: 1.0}
    for paso in (1, -1):
        p = p0.copy(); base = p0.copy(); k = REF
        while 0 <= k+paso < n:
            q, st, _ = cv2.calcOpticalFlowPyrLK(fr[k], fr[k+paso], p, None, winSize=(31, 31), maxLevel=4); r, s2, _ = cv2.calcOpticalFlowPyrLK(fr[k+paso], fr[k], q, None, winSize=(31, 31), maxLevel=4)
            ok = (st[:, 0] == 1) & (s2[:, 0] == 1) & (np.abs(p-r).max(2)[:, 0] < 1.2); p, base = q[ok], base[ok]; k += paso
            if len(p) < 14: break
            M, inl = cv2.estimateAffine2D(base, p, ransacReprojThreshold=5)
            if M is None or inl.mean() < .45: break
            H[k] = np.vstack([M, [0, 0, 1]]); cal[k] = float(inl.mean())
    return n, H, cal
if __name__ == "__main__":
    co = sys.argv[3]; a, b, c, d = CO[co][0]; PL = np.float32([[a, b], [c, b], [c, d], [a, d]]); n, H, cal = seguir(sys.argv[1], co); ks = sorted(H); A = np.stack([H[k][:2] for k in ks]); L = 2       # suavizado corto
    S = np.stack([A[max(0, i-L):i+L+1].mean(0) for i in range(len(A))]); es = {k: (np.c_[PL, np.ones(4)]@S[i].T).tolist() for i, k in enumerate(ks)}
    json.dump({"fps": 25, "n": n, "esquinas": es}, open(sys.argv[2], "w")); print("fotogramas", n, "seguidos", ks[0], "-", ks[-1], "| calidad minima", round(min(cal.values()), 2))
