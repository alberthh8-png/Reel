#!/usr/bin/env python3
"""Alerta de seguidor: el coche naranja derrapa con la matricula. Sin NOMBRE deja la placa en blanco (el nombre lo pone Twitch con el CSS que se imprime en nombre.css).
Uso: python .../seguidor_coche.py coche_dep.mp4 pista.json salida.webm [NOMBRE|""] [GG|SUB]"""
import json, subprocess, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
from comun import croma, verde, webm
V, PI, SAL = sys.argv[1:4]; NOM = sys.argv[4] if len(sys.argv) > 4 else ""; BAN = sys.argv[5] if len(sys.argv) > 5 else "GG"; d = json.load(open(PI)); ES = {int(k): np.float32(v) for k, v in d["esquinas"].items()}
X, Y, CW, CH = 150, 130, 1536, 864; W, H = 960, 540; E = W/CW          # recorte: acerca el coche para que la placa se lea
def placa(n):
    w, h = 1200, 280; im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); q = ImageDraw.Draw(im); q.rounded_rectangle((0, 0, w-1, h-1), 40, fill=(12, 11, 20, 255)); g = np.linspace(250, 205, h-32).astype(np.uint8)
    f = Image.fromarray(np.dstack([np.repeat(g[:, None], w-32, 1)]*3+[np.full((h-32, w-32), 255, np.uint8)])); m = Image.new("L", f.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w-33, h-33), 28, fill=255); im.paste(f, (16, 16), m); q.rounded_rectangle((30, 30, w-31, h-31), 20, outline=(30, 28, 44), width=6)
    q.rounded_rectangle((16, 16, 150, h-17), 26, fill=(106, 27, 214)); q.rectangle((110, 16, 150, h-17), fill=(106, 27, 214)); F = lambda z: ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", z)
    q.regular_polygon((83, 92, 42), 5, fill=(255, 201, 40)); q.text((83, 200), BAN, font=F(56 if len(BAN) < 3 else 46), fill="white", anchor="mm")
    if n:
        z = 200
        while True:
            fu = ImageFont.truetype("C:/Windows/Fonts/bahnschrift.ttf", z); fu.set_variation_by_axes([700, 100])
            if q.textlength(n, font=fu) < w-230: break
            z -= 6
        q.text(((150+w-20)/2, h/2+4), n, font=fu, fill=(18, 16, 28), anchor="mm")
    return np.array(im)
P = placa(NOM); src = np.float32([[0, 0], [P.shape[1], 0], [P.shape[1], P.shape[0]], [0, P.shape[0]]]); rgb = P[..., :3].astype(np.float32)*(P[..., 3:]/255.)
v = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", V, "-vf", f"crop={CW}:{CH}:{X}:{Y},scale={W}:{H}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout, np.uint8).reshape(-1, H, W, 3); G = np.median(np.stack([verde(v[k]) for k in range(0, len(v), 20)]), 0); ks = sorted(ES); n = len(v)
# retoques de los dos coches realistas, en el fotograma de referencia: (placa, zona que se borra)
RET = {"sup2": ((878, 563, 1168, 631), (905, 485, 1152, 506)), "ley3": ((875, 608, 1165, 676), (996, 724, 1044, 752))}; CU = next((c for c in RET if c in V), None); caja = lambda a, b, c, d: np.float32([[a, b], [c, b], [c, d], [a, d]])
def retoca(x, k):
    """Borra manchas que parecian letras o marcas. Al azul, ademas, le aclara la pintura, que tiraba a morado."""
    x = x.copy()
    if k in ES: pl, z = map(lambda q: caja(*q), RET[CU]); M = cv2.getPerspectiveTransform(pl, ES[k]); q = (cv2.perspectiveTransform(z[None], M)[0]-[X, Y])*E; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(np.rint(q))], 255); x = cv2.inpaint(x, m, 3, cv2.INPAINT_TELEA)
    if CU != "sup2": return x
    h = cv2.cvtColor(x, cv2.COLOR_RGB2HSV).astype(np.float32); p = np.clip((h[..., 1]-60)/60, 0, 1)*((h[..., 0] > 106) & (h[..., 0] < 142)); h[..., 0] -= 11*p; h[..., 2] = np.minimum(255, h[..., 2]*(1+.45*p)); return cv2.cvtColor(h.astype(np.uint8), cv2.COLOR_HSV2RGB)
def uno(k):
    c = croma(retoca(v[k], k) if CU else v[k], G)
    if k in ES:
        M = cv2.getPerspectiveTransform(src, ((ES[k]-[X, Y])*E).astype(np.float32)); a = cv2.warpPerspective(P[..., 3].astype(np.float32)/255, M, (W, H), flags=cv2.INTER_AREA); r = cv2.warpPerspective(rgb, M, (W, H), flags=cv2.INTER_AREA); a *= min(1, (k-ks[0])/4, (ks[-1]-k)/3); a = a[..., None]
        t = min(1, (k-ks[0])/4, (ks[-1]-k)/3); c = np.dstack([c[..., :3]*(1-a)+r*t*.96, np.maximum(c[..., 3], a[..., 0]*255)]).clip(0, 255).astype(np.uint8)
    q = min(1, (n-1-k)/8)
    if q < 1: c = c.copy(); c[..., 3] = (c[..., 3]*q).astype(np.uint8)
    return c
print(round(webm((uno(k) for k in range(n)), SAL, 25, V, crf=34), 2), "MB")
# CSS para que el nombre siga a la placa (en % del video): centro, giro y tamano cada 0,16 s
if not NOM:
    pas = []; w0 = np.linalg.norm(ES[60][1]-ES[60][0])
    for k in ks[::4]+[ks[-1]]:
        q = ES[k]; c = ((q.mean(0)-[X, Y])/[CW, CH]*100); u = q[1]-q[0]; pas.append(f"  {k/n*100:.2f}% {{ left: {c[0]:.2f}%; top: {c[1]:.2f}%; transform: translate(-50%, -50%) rotate({np.degrees(np.arctan2(u[1], u[0])):.2f}deg) scale({np.linalg.norm(u)/w0:.3f}); }}")
    open(SAL.rsplit(".", 1)[0]+"_nombre.css", "w").write("@keyframes matricula {\n"+"\n".join(pas)+"\n}\n"); print("ancho de la placa en 1280:", round(w0*1280/CW))
