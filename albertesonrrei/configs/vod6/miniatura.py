"""Miniatura final: imagen generada + logo del juego arriba a la izquierda (con sombra) + revelado suave.
Uso: python3 miniatura.py imagen.png logo.png salida.jpg [ancho_logo_relativo]"""
import sys
from PIL import Image, ImageFilter, ImageEnhance

src, logo, out = sys.argv[1:4]
rel = float(sys.argv[4]) if len(sys.argv) > 4 else 0.30
im = Image.open(src).convert("RGB").resize((1920, 1080), Image.LANCZOS)
im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
im = ImageEnhance.Color(im).enhance(1.08)
im = ImageEnhance.Contrast(im).enhance(1.04).convert("RGBA")
lg = Image.open(logo).convert("RGBA")
lw = int(1920 * rel)
lg = lg.resize((lw, int(lg.height * lw / lg.width)), Image.LANCZOS)
x, y = 55, 45
sombra = Image.new("RGBA", (lg.width + 80, lg.height + 80), (0, 0, 0, 0))
a = Image.new("L", sombra.size, 0)
a.paste(lg.getchannel("A"), (40, 40))
sombra.putalpha(a.filter(ImageFilter.GaussianBlur(10)).point(lambda v: int(min(255, v * 1.3))))
im.alpha_composite(sombra, (x - 40 + 4, y - 40 + 6))
im.alpha_composite(lg, (x, y))
im.convert("RGB").save(out, quality=93)
print(out)
