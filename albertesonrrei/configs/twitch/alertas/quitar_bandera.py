#!/usr/bin/env python3
"""El tren de fiesta salio con dos banderines con cruz (parecian banderas reales): los tapa con un banderin liso. Uso: python .../quitar_bandera.py tren.mp4 salida.mp4"""
import subprocess, sys
import cv2, numpy as np
V, S = sys.argv[1:3]; c = cv2.VideoCapture(V); fr = []
while True:
    ok, f = c.read()
    if not ok: break
    fr.append(f)
P = []
for k, f in enumerate(fr):
    h = cv2.cvtColor(f[150:330], cv2.COLOR_BGR2HSV); m = (((h[..., 0] < 8) | (h[..., 0] > 172)) & (h[..., 1] > 150) & (h[..., 2] > 90)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); n, _, st, _ = cv2.connectedComponentsWithStats(m)
    b = [st[i] for i in range(1, n) if 500 < st[i][4] < 1500 and 30 <= st[i][2] <= 52 and 30 <= st[i][3] <= 55]
    if b: q = max(b, key=lambda z: z[4]); P.append((k, q[0]+q[2], q[1]+150))
P = np.array(P); corte = np.argmax(np.diff(P[:, 0]))+1; G = [P[:corte], P[corte:]]; print([(g[0].tolist(), g[-1].tolist()) for g in G])
for g in G:
    a, b = np.polyfit(g[:, 0], g[:, 1], 1); r = np.abs(a*g[:, 0]+b-g[:, 1]); print("px por fotograma", round(a, 1), "error", r.max().round(1)); y = float(np.median(g[:, 2])); z = dict(zip(g[:, 0].tolist(), g[:, 1].tolist()))
    for k in range(len(fr)):
        x = z.get(k, a*k+b)
        if -5 < x < 1920+190:
            t = np.linspace(0, 1, 24); on = 5*np.sin(t*5+k*.55)*t; ar = np.stack([x-2-t*132, y-7+t*23+on], 1); ab = np.stack([x-2-t*132, y+68-t*3+on+t*9], 1); p = np.vstack([ar, ab[::-1]]); m = np.zeros(fr[k].shape[:2], np.uint8); cv2.fillPoly(m, [np.int32(p*8)], 255, cv2.LINE_AA, 3)
            u = np.clip((x-np.arange(1920))/132, 0, 1); som = .86+.14*np.sin(u*5+k*.55); col = np.float32([150, 50, 255])*(1-u[:, None])+np.float32([255, 90, 168])*u[:, None]; al = m[..., None]/255.; fr[k] = (fr[k]*(1-al)+(col*som[:, None])[None]*al).astype(np.uint8)
q = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "25", "-i", "-", "-i", V, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast", "-crf", "12", "-pix_fmt", "yuv444p", "-c:a", "copy", S], stdin=subprocess.PIPE)
for f in fr: q.stdin.write(f.tobytes())
q.stdin.close(); print("ok", q.wait() == 0, len(fr))
