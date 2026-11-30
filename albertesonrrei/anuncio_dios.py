#!/usr/bin/env python3
"""Anuncio de directo "modo dios": su cara grande y semitransparente fundida en el cielo del fondo,
"EN DIRECTO" grande y los horarios en pequeño abajo con el Twitch.
Uso: python3 albertesonrrei/anuncio_dios.py fondo.png cabeza.png salida.jpg 23:00 16:00 17:00 19:00"""
import os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anuncio_directo import F_BOLD, texto_brillo  # noqa: E402
from marco_cam import TWITCH, glitch  # noqa: E402

W, H = 1080, 1920
fondo, cabeza, salida, h_es, h_mx, h_co, h_ar = sys.argv[1:8]

src = Image.open(fondo).convert("RGB")
s = max(W / src.width, H / src.height)
im = src.resize((int(src.width * s), int(src.height * s)), Image.LANCZOS)
im = im.crop(((im.width - W) // 2, 0, (im.width - W) // 2 + W, H)).convert("RGBA")

# cara: grande, cálida, con brillo; se funde con el cielo (bordes muy suaves y transparencia que baja hacia abajo)
cab = Image.open(cabeza).convert("RGBA")
cw = 470          # en las esquinas de arriba, entre las nubes; la de la derecha en espejo (se miran)
cab = cab.resize((cw, int(cab.height * cw / cab.width)), Image.LANCZOS)
# margen transparente para que el difuminado de los bordes no choque con el borde de la imagen
P = 120
tmp = Image.new("RGBA", (cab.width + 2 * P, cab.height + 2 * P), (0, 0, 0, 0))
tmp.paste(cab, (P, P))
cab = tmp
rgb = ImageEnhance.Brightness(cab.convert("RGB")).enhance(1.12)
rgb = ImageEnhance.Contrast(rgb).enhance(0.92)
r, g, b = rgb.split()
rgb = Image.merge("RGB", (r.point(lambda v: min(255, int(v * 1.07))), g.point(lambda v: min(255, int(v * 1.0))),
                          b.point(lambda v: int(v * 0.9))))
a = np.asarray(cab.getchannel("A")).astype(float) / 255
a = np.asarray(Image.fromarray((a * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(24))).astype(float) / 255
yy = np.linspace(0, 1, a.shape[0])[:, None]
a = a * np.clip((0.74 - yy) / 0.22, 0, 1) * 0.7   # muy difuminada y se funde antes de la barbilla
cab = Image.merge("RGBA", (*rgb.split(), Image.fromarray((a * 255).astype(np.uint8))))
def poner(capa, cx, cy):
    """Resplandor dorado suave detrás y la cara encima."""
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gl = Image.new("L", (W, H), 0)
    ImageDraw.Draw(gl).ellipse((cx + P - 40, cy + P - 20, cx + P + cw + 40, cy + P + 420), fill=120)
    glow.paste((255, 200, 140, 255), (0, 0, W, H))
    glow.putalpha(gl.filter(ImageFilter.GaussianBlur(70)))
    im.alpha_composite(glow)
    im.alpha_composite(capa, (cx, cy))


poner(cab, 20 - P, 20 - P)                                                  # izquierda: mira a la derecha
poner(cab.transpose(Image.FLIP_LEFT_RIGHT), W - 20 - cw - P, 20 - P)       # derecha, en espejo: mira a la izquierda

# oscurecer la parte de abajo para el texto
sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(sombra)
for y in range(1150, H):
    d.line([(0, y), (W, y)], fill=(8, 4, 22, int(230 * min(1, (y - 1150) / 420))))
im.alpha_composite(sombra)

t = texto_brillo("EN DIRECTO", 170)
if t.width > W - 30:
    t = t.resize((W - 30, int(t.height * (W - 30) / t.width)), Image.LANCZOS)
im.alpha_composite(t, ((W - t.width) // 2, 1390))

# horarios en pequeño
f1 = ImageFont.truetype(F_BOLD, 34)
d = ImageDraw.Draw(im)
for i, linea in enumerate((f"ESPAÑA {h_es}  ·  MÉXICO {h_mx}", f"COLOMBIA {h_co}  ·  ARGENTINA {h_ar}")):
    d.text((W // 2, 1612 + i * 46), linea, font=f1, fill=(235, 240, 255), anchor="mm",
           stroke_width=3, stroke_fill=(10, 6, 28))

pie_h = 84
ft = ImageFont.truetype(F_BOLD, 40)
txt = "twitch.tv/albertesonrrei"
pw = pie_h + int(ft.getlength(txt)) + 60
pie = Image.new("RGBA", (pw, pie_h), (0, 0, 0, 0))
ImageDraw.Draw(pie).rounded_rectangle((0, 0, pw - 1, pie_h - 1), radius=pie_h // 2, fill=TWITCH + (255,),
                                      outline=(255, 255, 255, 230), width=3)
gg = glitch(int(pie_h * 0.6))
pie.alpha_composite(gg, (int(pie_h * 0.3), (pie_h - gg.height) // 2 + 2))
ImageDraw.Draw(pie).text((int(pie_h * 1.05), pie_h // 2), txt, font=ft, fill="white", anchor="lm")
im.alpha_composite(pie, ((W - pw) // 2, 1745))
im.convert("RGB").save(salida, quality=93)
print(salida)
