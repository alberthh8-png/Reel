#!/usr/bin/env python3
"""Historia vertical (1080x1920) para anunciar un vídeo nuevo de YouTube, con el estilo de su miniatura.

Fondo: la ilustración de la miniatura recortada en vertical alrededor de su cara (x_centro en la imagen original).
Encima: "NUEVO VÍDEO", la miniatura en una tarjeta con botón de play, el título y "Ya en mi canal".
Uso: python3 albertesonrrei/historia_video.py ilustracion.png miniatura.jpg salida.jpg X_CENTRO "LÍNEA 1" "LÍNEA 2" [feed]
Con "feed" al final sale en 4:5 (1080x1350) para el feed de Instagram; sin él, 9:16 para historias y TikTok.
"""
import os, sys
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anuncio_directo import F_BOLD, texto_brillo  # noqa: E402
from marco_cam import AZUL, MORADO, degradado  # noqa: E402

ilus, mini, salida, xc, l1, l2 = sys.argv[1:7]
FEED = len(sys.argv) > 7 and sys.argv[7] == "feed"
W, H = (1080, 1350) if FEED else (1080, 1920)
# medidas: alto del título, oscurecer (arriba, desde), tarjeta (ancho, y), títulos (y, salto), margen del pie
L = (dict(tit=120, top=260, osc=520, cw=780, cy=540, ty=1010, ts=84, tam=68, pie=36) if FEED else
     dict(tit=150, top=330, osc=900, cw=940, cy=1080, ty=1600, ts=92, tam=76, pie=50))
xc = float(xc)

src = Image.open(ilus).convert("RGB")
s = H / src.height
src = src.resize((int(src.width * s), H), Image.LANCZOS)
x0 = int(min(max(xc * s - W / 2, 0), src.width - W))
im = src.crop((x0, 0, x0 + W, H))
im = ImageEnhance.Color(im).enhance(1.1).filter(ImageFilter.UnsharpMask(2, 50, 2)).convert("RGBA")

# oscurecer arriba (título) y abajo (tarjeta y textos)
sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(sombra)
for y in range(H):
    a = 0
    if y < L["top"]:
        a = int(190 * (1 - y / L["top"]))
    elif y > L["osc"]:
        a = int(235 * min(1, (y - L["osc"]) / 350))
    d.line([(0, y), (W, y)], fill=(8, 4, 22, a))
im.alpha_composite(sombra)

t = texto_brillo("NUEVO VÍDEO", L["tit"])
if t.width > W - 30:
    t = t.resize((W - 30, int(t.height * (W - 30) / t.width)), Image.LANCZOS)
im.alpha_composite(t, ((W - t.width) // 2, 40))

# tarjeta con la miniatura: borde neón azul -> morado y botón de play
cw = L["cw"]
mn = Image.open(mini).convert("RGB").resize((cw, int(cw * 9 / 16)), Image.LANCZOS)
ch = mn.height
cx, cy = (W - cw) // 2, L["cy"]
r = 28
mask = Image.new("L", (cw, ch), 0)
ImageDraw.Draw(mask).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=r, fill=255)
glow = degradado(cw + 120, ch + 120)
gm = Image.new("L", glow.size, 0)
ImageDraw.Draw(gm).rounded_rectangle((60, 60, 60 + cw, 60 + ch), radius=r, fill=255)
glow.putalpha(gm.filter(ImageFilter.GaussianBlur(26)))
im.alpha_composite(glow, (cx - 60, cy - 60))
borde = degradado(cw + 16, ch + 16)
bm = Image.new("L", borde.size, 0)
ImageDraw.Draw(bm).rounded_rectangle((0, 0, cw + 15, ch + 15), radius=r + 8, fill=255)
borde.putalpha(bm)
im.alpha_composite(borde, (cx - 8, cy - 8))
mna = mn.convert("RGBA")
mna.putalpha(mask)
im.alpha_composite(mna, (cx, cy))
# botón de play (círculo blanco con triángulo)
pr = 70
pb = Image.new("RGBA", (pr * 2 + 40, pr * 2 + 40), (0, 0, 0, 0))
sm = Image.new("L", pb.size, 0)
ImageDraw.Draw(sm).ellipse((20, 26, 20 + 2 * pr, 26 + 2 * pr), fill=150)
pb.putalpha(sm.filter(ImageFilter.GaussianBlur(10)))
dp = ImageDraw.Draw(pb)
dp.ellipse((20, 20, 20 + 2 * pr, 20 + 2 * pr), fill=(255, 255, 255, 235))
c0 = 20 + pr
dp.polygon([(c0 - 22, c0 - 34), (c0 - 22, c0 + 34), (c0 + 38, c0)], fill=MORADO + (255,))
im.alpha_composite(pb, (W // 2 - pr - 20, cy + ch // 2 - pr - 20))

# título del vídeo (2 líneas)
for i, linea in enumerate((l1, l2)):
    tt = texto_brillo(linea, L["tam"], relleno=(255, 255, 255), borde=7)
    if tt.width > W - 40:
        tt = tt.resize((W - 40, int(tt.height * (W - 40) / tt.width)), Image.LANCZOS)
    im.alpha_composite(tt, ((W - tt.width) // 2, L["ty"] + i * L["ts"]))

# pie
f = ImageFont.truetype(F_BOLD, 40)
txt = "YA EN MI CANAL DE YOUTUBE  ·  @AlberteSonrreí"
ph = 78
pw = int(f.getlength(txt)) + 80
pie = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
ImageDraw.Draw(pie).rounded_rectangle((0, 0, pw - 1, ph - 1), radius=ph // 2, fill=(14, 8, 40, 230),
                                      outline=AZUL + (255,), width=3)
ImageDraw.Draw(pie).text((pw // 2, ph // 2), txt, font=f, fill="white", anchor="mm")
if pie.width > W - 40:
    pie = pie.resize((W - 40, int(pie.height * (W - 40) / pie.width)), Image.LANCZOS)
im.alpha_composite(pie, ((W - pie.width) // 2, H - pie.height - L["pie"]))
im.convert("RGB").save(salida, quality=93)
print(salida)
