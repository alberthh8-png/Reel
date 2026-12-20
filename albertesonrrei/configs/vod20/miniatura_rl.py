"""Miniatura del largo de Rocket League (20 dic): el golazo con explosión naranja (t=401) y su cabeza ("¡uf!", t=1733)
saliendo de su coche rojo, sin texto, con el logo de Rocket arriba a la izquierda. Se ejecuta en el directorio de trabajo
con f_401.png (fotograma 1080p del directo) y cab.png (recortar_cabeza.py c_1733.png cab.png 90,0,303,213).
"""
import sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

LOGO = sys.argv[1] if len(sys.argv) > 1 else "logos/rocket_league.png"
X0, Y0, X1, Y1 = 520, 210, 1620, 829         # fuera el chat, la cámara, el marcador y el turbo
fr = Image.open("f_401.png").convert("RGB").crop((X0, Y0, X1, Y1)).resize((1280, 720), Image.LANCZOS)
k = 1280 / (X1 - X0)

# --- su cabeza saliendo del coche ---
cab = Image.open("cab.png").convert("RGBA")
H = 205
cab = cab.resize((int(cab.width * H / cab.height), H), Image.LANCZOS).rotate(-5, expand=True, resample=Image.BICUBIC)
rgb = np.asarray(cab.convert("RGB"), np.float32)
a = np.asarray(cab.split()[3], np.float32) / 255
rgb[..., 0] *= 1.08; rgb[..., 2] *= 0.9                       # luz cálida de la explosión
rgb = np.clip(rgb * 1.06, 0, 255)
rampa = np.clip((np.arange(a.shape[0])[:, None] - a.shape[0] * 0.82) / (a.shape[0] * 0.18), 0, 1)
a = a * (1 - rampa * 0.9)                                      # el cuello se funde con el coche
al = Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(2))
face = Image.fromarray(rgb.astype(np.uint8))
cx, top_coche = (965 - X0) * k, (690 - Y0) * k
x, y = int(cx - face.width / 2), int(top_coche - face.height * 0.92)
sh = al.filter(ImageFilter.GaussianBlur(12)).point(lambda q: int(q * 0.4))
fr.paste((25, 5, 0), (x + 6, y + 10), sh)
fr.paste(face, (x, y), al)

# --- revelado ---
fr = fr.filter(ImageFilter.UnsharpMask(radius=2.2, percent=130, threshold=2))
arr = np.asarray(fr, np.float32) / 255
arr = np.clip(arr * 1.02, 0, 1) ** 0.95
lum = arr.mean(-1, keepdims=True)
arr = np.clip(lum + (arr - lum) * 1.25, 0, 1)
img = ImageEnhance.Contrast(Image.fromarray((arr * 255).astype(np.uint8))).enhance(1.15)
br = img.point(lambda v: max(0, v - 215) * 2).filter(ImageFilter.GaussianBlur(25))
img = Image.fromarray(np.clip(np.asarray(img, np.int16) + np.asarray(br, np.int16) // 2, 0, 255).astype(np.uint8))
v = Image.new("L", (1280, 720), 0); ImageDraw.Draw(v).ellipse((-260, -200, 1540, 920), fill=255)
img = Image.composite(img, ImageEnhance.Brightness(img).enhance(0.6), v.filter(ImageFilter.GaussianBlur(140)))
img.save("miniatura_rl_sin_logo.jpg", quality=94)

# --- logo arriba a la izquierda (~190 px de alto, sombra suave) ---
logo = Image.open(LOGO).convert("RGBA")
logo = logo.resize((int(logo.width * 150 / logo.height), 150), Image.LANCZOS)
sombra = Image.new("RGBA", (logo.width + 60, logo.height + 60), (0, 0, 0, 0))
sombra.paste((0, 0, 0, 170), (30, 30), logo.split()[3])
sombra = sombra.filter(ImageFilter.GaussianBlur(10))
img = img.convert("RGBA")
img.alpha_composite(sombra, (10, 12))
img.alpha_composite(logo, (32, 30))
img.convert("RGB").save("miniatura_rl.jpg", quality=94)
print("ok")
