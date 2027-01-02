#!/usr/bin/env python3
"""Pega una matricula en blanco al coche naranja siguiendo su movimiento. Guarda las esquinas por fotograma para que el nombre (texto de Twitch) se mueva igual.
Uso: python .../matricula.py coche_dep.mp4 pista.json dep|bes|azul|morado [inicio fin]   -> luego video_verde usa placa()"""
import json, subprocess, sys
import cv2, numpy as np
REF = 60                                                    # fotograma de referencia, coche de espaldas
CO = {"dep": ((925, 607, 1225, 677), (440, 735, 650, 1500)), "bes": ((880, 661, 1190, 733), (440, 760, 560, 1530)), "sup": ((655, 613, 929, 677), (440, 720, 380, 1230)), "azul": ((878, 563, 1168, 631), (440, 760, 560, 1500)), "morado": ((875, 608, 1165, 676), (440, 790, 530, 1510)), "ley": ((785, 670, 1130, 750), (440, 780, 400, 1530))}   # placa (x0, y0, x1, y1) y zona que se sigue (y0, y1, x0, x1), en el fotograma de referencia a 1920x1080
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
def seguir_cadena(v, co, ini, fin):
    """Para coches con pocos puntos fijos: busca puntos nuevos en cada fotograma y encadena los movimientos entre ini y fin."""
    fr = leer(v); y0, y1, x0, x1 = CO[co][1]; zona = np.float32([[x0, y0], [x1, y0], [x1, y1], [x0, y1]]); H = {REF: np.eye(3)}; cal = {REF: 1.0}
    for paso, tope in ((1, fin), (-1, ini)):
        k = REF
        while k != tope:
            m = np.zeros((1080, 1920), np.uint8); z = (np.c_[zona, np.ones(4)]@H[k][:2].T); cv2.fillPoly(m, [np.int32(z)], 255); p = cv2.goodFeaturesToTrack(fr[k], 400, .006, 8, mask=m); q, a, _ = cv2.calcOpticalFlowPyrLK(fr[k], fr[k+paso], p, None, winSize=(41, 41), maxLevel=4); w, b, _ = cv2.calcOpticalFlowPyrLK(fr[k+paso], fr[k], q, None, winSize=(41, 41), maxLevel=4)
            ok = (a[:, 0] == 1) & (b[:, 0] == 1) & (np.abs(p-w).max(2)[:, 0] < 1); M, inl = cv2.estimateAffine2D(p[ok], q[ok], ransacReprojThreshold=2.5)
            if M is None or ok.sum() < 12: break
            H[k+paso] = np.vstack([M, [0, 0, 1]])@H[k]; cal[k+paso] = float(inl.mean()); k += paso
    return len(fr), H, cal
if __name__ == "__main__":
    co = sys.argv[3]; a, b, c, d = CO[co][0]; PL = np.float32([[a, b], [c, b], [c, d], [a, d]]); n, H, cal = seguir(sys.argv[1], co) if len(sys.argv) < 6 else seguir_cadena(sys.argv[1], co, int(sys.argv[4]), int(sys.argv[5])); ks = sorted(H); A = np.stack([H[k][:2] for k in ks]); L = 2       # suavizado corto
    S = np.stack([A[max(0, i-L):i+L+1].mean(0) for i in range(len(A))]); es = {k: (np.c_[PL, np.ones(4)]@S[i].T).tolist() for i, k in enumerate(ks)}
    json.dump({"fps": 25, "n": n, "esquinas": es}, open(sys.argv[2], "w")); print("fotogramas", n, "seguidos", ks[0], "-", ks[-1], "| calidad minima", round(min(cal.values()), 2))
