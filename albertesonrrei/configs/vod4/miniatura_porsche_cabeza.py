import numpy as np
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw
fondo = Image.open('mini_nueva/raw_159.5.png').convert('RGB').crop((560, 190, 1840, 910))
fondo = ImageEnhance.Color(ImageEnhance.Contrast(fondo).enhance(1.15)).enhance(1.3)
fondo = ImageEnhance.Brightness(fondo).enhance(1.12)
# viñeta
v = Image.new('L', (1280, 720), 0); d = ImageDraw.Draw(v); d.ellipse((-200, -150, 1480, 870), fill=255)
v = v.filter(ImageFilter.GaussianBlur(120))
fondo = Image.composite(fondo, Image.eval(fondo, lambda c: int(c*0.55)), v)
cab = Image.open('mini_nueva/cabeza.png')
h = 290; cab = cab.resize((int(cab.width*h/cab.height), h), Image.LANCZOS).rotate(-8, expand=True, resample=Image.BICUBIC)
# contorno blanco
a = cab.split()[3]
borde = a.filter(ImageFilter.MaxFilter(13)).filter(ImageFilter.GaussianBlur(1))
sombra = a.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(14))
cx, cy = 275, 345  # centro de la cabeza del personaje en el fondo
x, y = cx - cab.width//2, cy - int(cab.height*0.62)
fondo.paste((0, 0, 0), (x+8, y+10), sombra.point(lambda q: int(q*0.7)))
fondo.paste((255, 255, 255), (x, y), borde)
fondo.paste(cab, (x, y), cab)
fondo.save('mini_nueva/miniatura_porsche.jpg', quality=93)
