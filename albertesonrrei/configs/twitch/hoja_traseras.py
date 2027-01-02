#!/usr/bin/env python3
"""Hoja de los 4 emblemas de suscriptor. Uso: python .../hoja_traseras.py CARPETA_TEMPORAL"""
from PIL import Image, ImageDraw, ImageFont, ImageOps
import dibujos as D, traseras
from boceto_emblemas import captura, RAIZ, SAL
T = 900; R = captura("<div style='display:flex'>"+"".join(D.svg(traseras.trasera(i), "-25 -10 250 250", T) for i in range(4))+"</div>", "subs4", T*4, T)
F = lambda t: ImageFont.truetype(str(RAIZ/"fonts/Inter-ExtraBold.otf"), t); G = (165, 165, 180)
o = Image.new("RGB", (1200, 800), (24, 24, 27)); d = ImageDraw.Draw(o); d.text((40, 16), "EMBLEMAS DE SUSCRIPTOR · 4 coches", font=F(24), fill="white")
for i, (n, m) in enumerate(zip(traseras.NOMBRES, ("1 mes", "3 meses", "6 meses", "12 meses"))):
    im = R.crop((i*T, 0, i*T+T, T)); im = im.crop(im.getbbox()); x, y = 40+i % 2*580, 60+i//2*360; q = ImageOps.contain(im, (420, 300), Image.LANCZOS); o.paste(q, (x+(420-q.width)//2, y+300-q.height), q)
    d.text((x+440, y+150), n, font=F(20), fill=(0, 190, 255)); d.text((x+440, y+178), m, font=F(14), fill=G)
    for t, dx in ((18, 440), (36, 468), (72, 440)): q = ImageOps.contain(im, (t, t), Image.LANCZOS); o.paste(q, (x+dx, (y+226-q.height//2) if t < 72 else y+248), q)
d.text((40, 772), "A la derecha, los tres tamaños de Twitch: 18, 36 y 72 px.", font=F(13), fill=G); o.save(SAL/"boceto_traseras.jpg", quality=93)
