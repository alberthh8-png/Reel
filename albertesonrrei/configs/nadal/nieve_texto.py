"""Felicitación "BON NADAL" (Ford Auto Selecció, 10 dic 2026).

Sobre el vídeo realista generado (Seedance) pone:
  - nieve cayendo en 3 capas (lejos, medio, cerca desenfocada), en bucle perfecto;
  - copos que caen y se van juntando hasta formar el texto "BON NADAL" abajo;
  - el texto acaba relleno de nieve (con sombra suave para que se lea sobre la nieve);
  - el logo del concesionario (óvalo recortado del GIF original + "Auto Selecció" redibujado).

Uso: python3 nieve_texto.py ENTRADA.mp4 GIF_ORIGINAL.mp4 SALIDA.mp4
"""
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ENT, ORIG, SAL = sys.argv[1:4]
TEXTO = "BON NADAL"
FUENTE = "/usr/share/fonts/opentype/inter/InterDisplay-Black.otf"
FUENTE_LOGO = "/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf"
rng = np.random.default_rng(7)


def info(ruta):
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_frames",
                          "-show_entries", "stream=width,height,r_frame_rate,nb_read_frames",
                          "-of", "csv=p=0", ruta], capture_output=True, text=True).stdout.strip()
    w, h, fr, n = out.split(",")
    a, b = fr.split("/")
    return int(w), int(h), float(a) / float(b), int(n)


W, H, FPS, N = info(ENT)
T = N / FPS
K = H / 834  # escala de tamaños (todo se ajustó a 834 px de alto)
LARGO = T >= 7  # en vídeos de 8 s el texto se forma algo más despacio
print(f"{W}x{H} {FPS:.2f} fps, {N} fotogramas, {T:.2f} s")

# ---------- texto: máscara ----------
tam = int(H * 0.17)
f = ImageFont.truetype(FUENTE, tam)
while f.getlength(TEXTO) > W * 0.84:
    tam -= 2
    f = ImageFont.truetype(FUENTE, tam)
mask_img = Image.new("L", (W, H), 0)
d = ImageDraw.Draw(mask_img)
bb = d.textbbox((0, 0), TEXTO, font=f)
tw, th = bb[2] - bb[0], bb[3] - bb[1]
x0 = (W - tw) // 2 - bb[0]
y0 = int(H * 0.935) - th - bb[1]
d.text((x0, y0), TEXTO, font=f, fill=255)
mask = np.asarray(mask_img, np.float32) / 255
_r = np.asarray(Image.fromarray((rng.random((H, W)) * 255).astype(np.uint8))
                .filter(ImageFilter.GaussianBlur(1.6)), np.float32) / 255
_m = np.asarray(mask_img.filter(ImageFilter.GaussianBlur(2.2)), np.float32) / 255
mask_nieve = np.clip((_m + (_r - 0.5) * 1.1 - 0.5) * 5 + 0.5, 0, 1)  # borde de nieve irregular
ty0, ty1 = y0 + bb[1], y0 + bb[3]

# relleno de nieve: blanco con grano, arriba más brillante y abajo azulado
yy = np.arange(H, dtype=np.float32)[:, None]
grad = np.clip((yy - ty0) / max(1, ty1 - ty0), 0, 1)
def _ruido(r):
    n = np.asarray(Image.fromarray((rng.random((H, W)) * 255).astype(np.uint8))
                   .filter(ImageFilter.GaussianBlur(r)), np.float32)
    return (n - n.mean()) / (n.std() + 1e-6)


ruido = 0.6 * _ruido(1.0) + 0.4 * _ruido(3.5)
base = np.stack([250 - 38 * grad, 252 - 24 * grad, 255 - 8 * grad], -1)
relleno = base * (0.95 + 0.06 * ruido[..., None])
# borde superior con luz (como nieve acumulada encima de cada letra)
arriba = np.clip(mask - np.roll(mask, 3, axis=0), 0, 1)
relleno = np.clip(relleno + 25 * arriba[..., None], 0, 255)
# ---------- borde dorado con luces de Navidad ----------
B = max(3, int(tam * 0.055))  # grosor del borde
m8 = (mask > 0.5).astype(np.uint8) * 255
_k = lambda r: cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
dil = cv2.dilate(m8, _k(B)).astype(np.float32) / 255
borde = np.clip(cv2.GaussianBlur(dil, (0, 0), 0.8) - mask_nieve, 0, 1)
oro = np.stack([255 - 10 * grad, 222 - 70 * grad, 110 - 80 * grad], -1)
# un poco de relieve: la parte de arriba del borde más clara
oro = np.clip(oro + 30 * np.clip(dil - np.roll(dil, int(B * 0.6), 0), 0, 1)[..., None], 0, 255)
# ---------- luces en enredadera que se enroscan en las letras ----------
xs_m = np.nonzero(mask.max(0) > 0.5)[0]
xL, xR = xs_m[0] - B * 2, xs_m[-1] + B * 2
yc, hT = (ty0 + ty1) / 2, (ty1 - ty0)
LAMBDA = hT * 1.25
T_V0 = (3.0 if LARGO else 2.5) + 0.2  # empiezan a crecer cuando el texto ya es de nieve
DUR_V = 1.9
PASO = tam * 0.16


def tira(fase, retraso, semilla):
    r = np.random.default_rng(semilla)
    x = np.arange(xL, xR, 1.5, dtype=np.float32)
    u = 2 * np.pi * (x - xL) / LAMBDA + fase
    y = yc + 0.6 * hT * np.sin(u) + 0.06 * hT * np.sin(0.37 * u + r.uniform(0, 6))
    delante = np.cos(u) > 0  # mitad de cada vuelta por delante de las letras, mitad por detrás
    arco = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(y)))]
    nb = int(arco[-1] / PASO)
    ib = np.searchsorted(arco, (np.arange(nb) + 0.5) * PASO)
    nh = int(arco[-1] / (PASO * 0.55))
    ih = np.searchsorted(arco, (np.arange(nh) + 0.25) * PASO * 0.55)
    return dict(x=x, y=y, delante=delante, ib=ib, ih=ih, retraso=retraso,
                fase_b=r.uniform(0, 2 * np.pi, nb), lado=r.choice([-1, 1], nh))


TIRAS = [tira(0.0, 0.0, 1), tira(np.pi, 0.3, 2)]
HOJA = (30, 78, 40)
CABLE = (28, 52, 30)
# sprite de una bombilla: centro casi blanco y halo cálido
R = int(B * 3)
_yy, _xx = np.mgrid[-R:R + 1, -R:R + 1].astype(np.float32)
_d = np.hypot(_xx, _yy)
nucleo = np.clip((B * 0.62 - _d) / 1.2 + 0.5, 0, 1)
halo = np.exp(-(_d / (B * 1.1)) ** 2)
SPR = (nucleo[..., None] * np.array([255, 248, 215], np.float32)
       + halo[..., None] * np.array([255, 185, 60], np.float32) * 0.5)
print(sum(len(tr["ib"]) for tr in TIRAS), "bombillas")


def pinta_tiras(fr, t):
    """Cable verde con hojas + bombillas; lo de detrás queda tapado por las letras."""
    tapa = 1 - np.clip(dil * 1.2, 0, 1)
    for tr in TIRAS:
        p_ = np.clip((t - T_V0 - tr["retraso"]) / DUR_V, 0, 1)
        if p_ <= 0:
            continue
        p_ = 1 - (1 - p_) ** 2
        n = int(len(tr["x"]) * p_)
        for capa_delante in (False, True):
            cap = Image.new("L", (W, H), 0)
            dc = ImageDraw.Draw(cap)
            sel = tr["delante"][:n] == capa_delante
            pts = list(zip(tr["x"][:n], tr["y"][:n]))
            # cable, por tramos según vaya por delante o por detrás
            k = 0
            while k < n - 1:
                if sel[k]:
                    m = k
                    while m < n - 1 and sel[m]:
                        m += 1
                    dc.line(pts[k:m + 1], fill=255, width=max(2, int(B * 0.45)))
                    k = m
                k += 1
            # hojitas
            for h, ld in zip(tr["ih"], tr["lado"]):
                if h >= n or tr["delante"][h] != capa_delante:
                    continue
                hx, hy = tr["x"][h], tr["y"][h]
                rr = B * 0.75
                dc.ellipse((hx - rr * 0.6, hy + ld * rr * 0.6 - rr * 0.35, hx + rr * 0.6, hy + ld * rr * 0.6 + rr * 0.35), fill=255)
            a = np.asarray(cap.filter(ImageFilter.GaussianBlur(0.7)), np.float32) / 255
            if not capa_delante:
                a = a * tapa * 0.85
            col = np.array(HOJA if capa_delante else CABLE, np.float32)
            fr = fr * (1 - a[..., None]) + col * a[..., None]
        # bombillas: se encienden con un destello al pasar la punta y luego parpadean suave
        luz = np.zeros_like(fr)
        for b, fb in zip(tr["ib"], tr["fase_b"]):
            if b >= n:
                continue
            t_enc = T_V0 + tr["retraso"] + DUR_V * (1 - np.sqrt(1 - b / len(tr["x"])))
            dt = t - t_enc
            bv = 0.65 + 0.35 * np.sin(2 * np.pi * 0.9 * t + fb) + 0.6 * np.exp(-max(dt, 0) / 0.12)
            bx, by = int(round(tr["x"][b])), int(round(tr["y"][b]))
            if not tr["delante"][b] and dil[min(H - 1, max(0, by)), min(W - 1, max(0, bx))] > 0.3:
                continue
            y0_, y1_, x0_, x1_ = by - R, by + R + 1, bx - R, bx + R + 1
            sy0, sx0 = max(0, -y0_), max(0, -x0_)
            sy1 = SPR.shape[0] - max(0, y1_ - H)
            sx1 = SPR.shape[1] - max(0, x1_ - W)
            luz[max(0, y0_):min(H, y1_), max(0, x0_):min(W, x1_)] += SPR[sy0:sy1, sx0:sx1] * bv
        fr = fr + luz * (1 - fr / 330)
    return fr


sombra = np.asarray(Image.fromarray((dil * 255).astype(np.uint8))
                    .filter(ImageFilter.GaussianBlur(H * 0.012)), np.float32) / 255
sombra = np.roll(np.roll(sombra, int(H * 0.006), 0), int(H * 0.004), 1)

# franja oscura abajo para que el texto blanco se lea sobre la nieve
oscuro = np.clip((yy / H - 0.62) / 0.38, 0, 1) ** 1.6 * 0.42

# ---------- copos que forman el texto ----------
ys, xs = np.nonzero(mask > 0.5)
NT = 5200
sel = rng.choice(len(xs), NT, replace=False)
tx, ty = xs[sel].astype(np.float32), ys[sel].astype(np.float32)
# llegan de izquierda a derecha con mucho desorden (como si la nieve "escribiera")
VIAJE = 1.3
orden = (tx - tx.min()) / (tx.max() - tx.min())
t_lleg = (1.2 + 3.0 * (0.45 * orden + 0.55 * rng.random(NT))) if LARGO else (1.0 + 2.5 * (0.45 * orden + 0.55 * rng.random(NT)))
t_ap = np.maximum(t_lleg - VIAJE - rng.uniform(0.4, 1.8, NT), rng.uniform(0.0, 1.2, NT))
vy = H * rng.uniform(0.09, 0.17, NT)
viento = W * rng.uniform(0.005, 0.03, NT)
dx = rng.normal(0, W * 0.14, NT)
caida = H * rng.uniform(0.12, 0.3, NT)
fase = rng.uniform(0, 2 * np.pi, NT)
amp = rng.uniform(3, 10, NT) * K
r_t = rng.uniform(0.9, 2.0, NT) * K
a_t = rng.uniform(0.55, 1.0, NT)


def copos_texto(t):
    tt = t - t_lleg
    fx = tx + dx + viento * tt + amp * np.sin(1.7 * t + fase)
    fy = ty - caida + vy * tt
    s = np.clip((t - (t_lleg - VIAJE)) / VIAJE, 0, 1)
    s = s * s * (3 - 2 * s)
    x = fx * (1 - s) + tx * s + 0.6 * np.sin(5 * t + fase) * (s >= 1)
    y = fy * (1 - s) + ty * s
    a = np.clip((t - t_ap) / 0.7, 0, 1)
    return x, y, s, a


# ---------- nieve de ambiente (bucle perfecto de T segundos) ----------
def capa(n, rmin, rmax, k, amin, amax):
    return dict(x=rng.uniform(0, W, n), y=rng.uniform(0, H + 40, n),
                r=rng.uniform(rmin, rmax, n) * K, k=k, a=rng.uniform(amin, amax, n),
                fase=rng.uniform(0, 2 * np.pi, n), fase2=rng.uniform(0, 2 * np.pi, n),
                amp=rng.uniform(4, 22, n) * K, j=rng.integers(1, 3, n), j2=rng.integers(3, 6, n))


# lejos (muchos, pequeños, tenues), medio, y cerca (pocos, grandes y desenfocados)
CAPAS = [capa(340, 0.6, 1.2, 1, 0.3, 0.7), capa(120, 1.3, 2.3, 2, 0.5, 0.9), capa(16, 4.0, 7.0, 3, 0.35, 0.6)]


def pinta_capa(c, t, draw):
    # movimiento irregular (dos balanceos) y estela de movimiento según la velocidad
    y = (c["y"] + c["k"] * (H + 40) * t / T) % (H + 40) - 20
    x = (c["x"] + c["amp"] * np.sin(2 * np.pi * c["j"] * t / T + c["fase"])
         + 0.35 * c["amp"] * np.sin(2 * np.pi * c["j2"] * t / T + c["fase2"]))
    estela = c["k"] * (H + 40) / T / (2 * FPS)
    for xi, yi, ri, ai in zip(x, y, c["r"], c["a"]):
        draw.ellipse((xi - ri, yi - ri - estela / 2, xi + ri, yi + ri + estela / 2), fill=int(255 * ai))


# ---------- logo del concesionario ----------
o = subprocess.run(["ffmpeg", "-v", "error", "-ss", "3.2", "-i", ORIG, "-frames:v", "1",
                    "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
og = Image.frombytes("RGB", (488, 360), o)
ov = og.crop((370, 3, 471, 42))  # óvalo de Ford
esc = (W * 0.2) / ov.width
ov = ov.resize((int(ov.width * esc), int(ov.height * esc)), Image.LANCZOS)
ov = ov.filter(ImageFilter.UnsharpMask(2, 120, 2))
m_ov = Image.new("L", ov.size, 0)
ImageDraw.Draw(m_ov).ellipse((3, 3, ov.width - 4, ov.height - 4), fill=255)
m_ov = m_ov.filter(ImageFilter.GaussianBlur(1.2))
logo = Image.new("RGBA", (int(W * 0.26), int(ov.height * 1.75)), (0, 0, 0, 0))
logo.paste(ov, ((logo.width - ov.width) // 2, 0), m_ov)
fl = ImageFont.truetype(FUENTE_LOGO, int(ov.height * 0.42))
dl = ImageDraw.Draw(logo)
txt = "Auto Selecció"
dl.text(((logo.width - fl.getlength(txt)) / 2, ov.height * 1.12), txt, font=fl,
        fill=(255, 255, 255, 255), stroke_width=0)
sombra_logo = Image.new("RGBA", logo.size, (0, 0, 0, 0))
sombra_logo.putalpha(logo.getchannel("A").filter(ImageFilter.GaussianBlur(4)).point(lambda v: v * 0.45))
logo_pos = (W - logo.width - int(W * 0.025), int(H * 0.03))

# ---------- render ----------
dec = subprocess.Popen(["ffmpeg", "-v", "error", "-i", ENT, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                       stdout=subprocess.PIPE)
enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                        "-s", f"{W}x{H}", "-r", f"{FPS}", "-i", "-", "-c:v", "libx264", "-crf", "16",
                        "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", SAL],
                       stdin=subprocess.PIPE)
for i in range(N):
    buf = dec.stdout.read(W * H * 3)
    if len(buf) < W * H * 3:
        break
    t = i / FPS
    fr = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32)

    # franja oscura abajo (entra con el texto)
    a_osc = np.clip((t - 0.8) / 1.5, 0, 1)
    fr *= 1 - oscuro[..., None] * a_osc

    # texto: sombra + relleno de nieve que aparece cuando ya han llegado los copos
    a_rel = np.clip((t - (3.0 if LARGO else 2.5)) / 1.6, 0, 1) ** 1.3
    if a_rel > 0:
        fr *= 1 - (sombra * 0.55 * a_rel)[..., None]
        m = (mask_nieve * a_rel * 0.96)[..., None]
        fr = fr * (1 - m) + relleno * m
        mb = (borde * a_rel)[..., None]
        fr = fr * (1 - mb) + oro * mb
    fr = pinta_tiras(fr, t)

    # copos: ambiente lejos/medio + copos del texto (nítidos) y cercanos (desenfocados)
    capa_n = Image.new("L", (W, H), 0)
    dn = ImageDraw.Draw(capa_n)
    pinta_capa(CAPAS[0], t, dn)
    pinta_capa(CAPAS[1], t, dn)
    x, y, s, ap = copos_texto(t)
    vis = (y > -10) & (ap > 0)
    for xi, yi, ri, si, ai, at in zip(x[vis], y[vis], r_t[vis], s[vis], ap[vis], a_t[vis]):
        rr = ri * (1 - 0.3 * si)
        dn.ellipse((xi - rr, yi - rr, xi + rr, yi + rr), fill=int(255 * ai * at * (1 - 0.45 * a_rel * (si >= 1))))
    capa_n = capa_n.filter(ImageFilter.GaussianBlur(0.6 * K))
    capa_c = Image.new("L", (W, H), 0)
    pinta_capa(CAPAS[2], t, ImageDraw.Draw(capa_c))
    capa_c = capa_c.filter(ImageFilter.GaussianBlur(2.8 * K))
    a = np.maximum(np.asarray(capa_n, np.float32), np.asarray(capa_c, np.float32)) / 255
    fr = fr * (1 - a[..., None]) + np.array([242, 245, 250], np.float32) * a[..., None]

    img = Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8))
    # logo: entra suave entre 0,4 y 1,2 s
    a_logo = float(np.clip((t - 0.4) / 0.8, 0, 1))
    if a_logo > 0:
        for capa_l in (sombra_logo, logo):
            c = capa_l.copy()
            c.putalpha(c.getchannel("A").point(lambda v: int(v * a_logo)))
            img.paste(c, logo_pos, c)
    enc.stdin.write(img.tobytes())
enc.stdin.close()
enc.wait()
dec.wait()
print("hecho", SAL)
