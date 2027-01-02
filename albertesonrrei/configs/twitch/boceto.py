#!/usr/bin/env python3
"""Boceto de la propuesta de Twitch: emotes (112 y 28 px), emblemas (72 y 18 px) y escena. Sin IA ni creditos.
Uso: python albertesonrrei/configs/twitch/boceto.py salida.jpg"""
import math, os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps
RAIZ = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, os.path.join(RAIZ, "albertesonrrei"))
from marco_cam import marco, MARGEN
M = os.path.join(RAIZ, "albertesonrrei", "marca")
F = os.path.join(RAIZ, "fonts", "Inter-ExtraBold.otf")
IMP = "C:/Windows/Fonts/impact.ttf"
N, B, AZ, MO = (18, 16, 32), (255, 255, 255), (0, 190, 255), (150, 60, 255)
S = 448
def f(t, r=F): return ImageFont.truetype(r, t)
def lienzo(): return Image.new("RGBA", (S, S), (0, 0, 0, 0))
def pega(im, o, caja):
    x0, y0, x1, y1 = caja; o = ImageOps.contain(o, (x1-x0, y1-y0))
    im.alpha_composite(o, (x0+(x1-x0-o.width)//2, y0+(y1-y0-o.height)//2))
def rotulo(im, t, y, col, tam=170):
    d = ImageDraw.Draw(im); fu = f(tam, IMP)
    while d.textlength(t, fu) > S-50: tam -= 4; fu = f(tam, IMP)
    d.text((S/2, y), t, font=fu, fill=col, anchor="mm", stroke_width=20, stroke_fill=N)
cara = Image.open(f"{M}/logo_C_pegatina.png").convert("RGBA"); cara = cara.crop(cara.getbbox())
duo = Image.open(f"{M}/albert_apolo_dibujo.jpg").convert("RGB")
def sin_verde(im):
    im = im.convert("RGBA"); p = im.load()
    for y in range(im.height):
        for x in range(im.width):
            r, g, b, _ = p[x, y]
            if g > 110 and g > r*1.25 and g > b*1.25: p[x, y] = (0, 0, 0, 0)
    return im
apolo = sin_verde(duo.crop((1510, 190, 2260, 860)).resize((450, 402))); ImageDraw.Draw(apolo).rectangle((0, 190, 34, 402), fill=(0, 0, 0, 0)); apolo = apolo.crop(apolo.getbbox())
def borde(im, g=9):
    a = im.split()[3].filter(ImageFilter.MaxFilter(2*g+1)); o = Image.new("RGBA", im.size, B+(0,)); o.putalpha(a)
    o.alpha_composite(im); return o

def e_guino(): im = lienzo(); pega(im, cara, (20, 4, 428, 444)); return im
def e_clip():
    im = lienzo(); d = ImageDraw.Draw(im)
    d.rounded_rectangle((30, 170, 418, 420), 30, fill=(225, 30, 50), outline=N, width=16)
    d.polygon([(30, 150), (400, 50), (418, 120), (48, 220)], fill=B, outline=N)
    for i in range(4):
        x = 70+i*90; d.polygon([(x, 139-i*24), (x+45, 127-i*24), (x+62, 196-i*24), (x+17, 208-i*24)], fill=N)
    d.text((224, 300), "CLIP", font=f(175, IMP), fill=B, anchor="mm"); return im
def e_fake(): im = lienzo(); pega(im, cara, (60, 0, 388, 350)); rotulo(im, "FAKE", 355, (255, 210, 0), 190); return im
def e_muro():
    im = lienzo(); d = ImageDraw.Draw(im)
    for i in range(4):
        for j in range(-1, 4):
            x = j*150+(75 if i % 2 else 0)+10; y = 190+i*62
            if min(x+150, 436) <= max(x, 12)+12: continue
            d.rectangle((max(x, 12), y, min(x+150, 436), y+62), fill=(205, 85, 50), outline=N, width=10)
    pega(im, cara, (90, 0, 358, 290))
    return im
def e_ping():
    im = lienzo(); d = ImageDraw.Draw(im)
    for i, h in enumerate((90, 170, 250, 330)):
        d.rounded_rectangle((28+i*100, 400-h, 110+i*100, 400), 14, fill=(235, 40, 50) if i == 0 else (95, 95, 110), outline=N, width=12)
    rotulo(im, "999", 130, (255, 70, 70), 230); return im
def e_apolo(): im = lienzo(); pega(im, borde(ImageOps.expand(apolo, 12, (0, 0, 0, 0))), (6, 6, 442, 442)); return im
def e_var():
    im = lienzo(); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 70, 428, 350), 34, fill=(20, 60, 190), outline=N, width=18)
    d.rectangle((190, 350, 258, 400), fill=N); d.rounded_rectangle((120, 392, 328, 425), 12, fill=N)
    d.text((224, 212), "VAR", font=f(215, IMP), fill=B, anchor="mm"); return im
def e_fuga():
    im = lienzo(); d = ImageDraw.Draw(im)
    for a in (-60, -30, 0, 30, 60):
        x = 224+math.sin(math.radians(a))*215; y = 235-math.cos(math.radians(a))*215
        d.line((224, 250, x, y), fill=N, width=58); 
    for a in (-60, -30, 0, 30, 60):
        x = 224+math.sin(math.radians(a))*205; y = 235-math.cos(math.radians(a))*205
        d.line((224, 250, x, y), fill=(60, 190, 255), width=34)
    d.rounded_rectangle((8, 270, 440, 390), 20, fill=(170, 178, 195), outline=N, width=16)
    d.rounded_rectangle((160, 245, 288, 415), 20, fill=(200, 130, 50), outline=N, width=16); return im
def gema(c1, c2, im=None, caja=(30, 60, 418, 420), roto=False):
    im = im or lienzo(); d = ImageDraw.Draw(im); x0, y0, x1, y1 = caja; w = x1-x0; h = y1-y0; cx = (x0+x1)/2; m = y0+h*.33
    p = [(x0+w*.22, y0), (x1-w*.22, y0), (x1, m), (cx, y1), (x0, m)]
    d.polygon(p, fill=c1); d.polygon([(x0+w*.32, m), (x1-w*.32, m), (cx, y1)], fill=c2); d.polygon([(x0+w*.22, y0), (cx, y0), (x0+w*.32, m), (x0, m)], fill=c2)
    d.line(p+[p[0], p[1]], fill=N, width=18, joint="curve"); d.line([(x0, m), (x1, m)], fill=N, width=10)
    if roto: d.line([(cx+20, y0), (cx-30, m-10), (cx+35, m+70), (cx-15, m+130), (cx, y1)], fill=N, width=24)
    return im
def e_diamante(): return gema((70, 190, 255), (190, 240, 255), roto=True)
def e_calma():
    im = lienzo(); d = ImageDraw.Draw(im)
    d.polygon([(110, 60), (338, 60), (388, 180), (60, 180)], fill=(40, 40, 60), outline=N)
    d.rounded_rectangle((20, 165, 428, 345), 50, fill=(150, 60, 255), outline=N, width=16)
    for x in (105, 343):
        d.ellipse((x-52, 195, x+52, 299), fill=(255, 235, 120), outline=N, width=12); d.ellipse((x-16, 232, x+16, 264), fill=N)
        d.rectangle((x-62, 185, x+62, 222), fill=(110, 30, 200))
    d.rectangle((170, 290, 278, 312), fill=N)
    for x in (50, 318): d.rounded_rectangle((x, 335, x+80, 395), 14, fill=N)
    return im
EMO = [("1 Guiño", e_guino), ("2 Clip", e_clip), ("3 Apolo", e_apolo), ("4 Fake", e_fake), ("5 NoEntra", e_muro),
       ("6 VAR", e_var), ("7 Ping", e_ping), ("8 Fuga", e_fuga), ("9 Casi", e_diamante), ("10 Calma", e_calma)]

# ---- emblemas
MET = [(200, 120, 60), (190, 198, 212), (255, 200, 40), (60, 215, 200), (70, 150, 255), (190, 80, 255)]
def b_font(i):
    im = lienzo(); d = ImageDraw.Draw(im); c = (200, 208, 222)
    if i == 0:
        d.regular_polygon((224, 224, 205), 6, fill=(200, 130, 60), outline=N); d.ellipse((134, 134, 314, 314), fill=(0, 0, 0, 0), outline=N, width=16)
    elif i == 1:
        d.line((110, 340, 320, 130), fill=N, width=116); d.line((110, 340, 320, 130), fill=c, width=80)
        d.ellipse((220, 20, 430, 230), fill=c, outline=N, width=18); d.polygon([(290, 0), (448, 0), (448, 160), (325, 125)], fill=(0, 0, 0, 0))
        d.ellipse((30, 300, 150, 420), fill=c, outline=N, width=18)
    elif i == 2:
        d.rounded_rectangle((20, 150, 330, 250), 20, fill=c, outline=N, width=18); d.rounded_rectangle((240, 150, 350, 330), 30, fill=c, outline=N, width=18)
        d.rectangle((140, 80, 190, 160), fill=N); d.rounded_rectangle((70, 30, 260, 95), 24, fill=(235, 50, 60), outline=N, width=16)
        d.ellipse((255, 345, 335, 435), fill=(60, 190, 255), outline=N, width=12)
    elif i == 3:
        d.ellipse((24, 24, 424, 424), fill=(235, 50, 60), outline=N, width=20)
        for a in range(0, 360, 60):
            q = math.radians(a); d.pieslice((60, 60, 388, 388), a+10, a+50, fill=N)
        d.ellipse((150, 150, 298, 298), fill=(255, 210, 60), outline=N, width=18)
    elif i == 4:
        d.pieslice((60, 50, 388, 400), 180, 360, fill=(45, 70, 190), outline=N, width=18)
        d.rounded_rectangle((60, 215, 440, 290), 34, fill=(30, 45, 130), outline=N, width=18); d.ellipse((170, 90, 280, 200), fill=B)
    else:
        d.polygon([(30, 130), (130, 230), (224, 60), (318, 230), (418, 130), (380, 390), (68, 390)], fill=(255, 200, 40))
        d.line([(30, 130), (130, 230), (224, 60), (318, 230), (418, 130), (380, 390), (68, 390), (30, 130)], fill=N, width=20, joint="curve")
        d.line((130, 330, 318, 330), fill=(60, 190, 255), width=44)
    return im
def b_apolo(i):
    im = lienzo(); d = ImageDraw.Draw(im); m = (150, 95, 60)
    if i == 0:
        d.ellipse((110, 200, 338, 410), fill=m, outline=N, width=16)
        for x, y in ((20, 130), (115, 40), (235, 40), (330, 130)): d.ellipse((x, y, x+98, y+125), fill=m, outline=N, width=16)
    elif i == 1:
        for x, y in ((20, 90), (20, 220), (300, 90), (300, 220)): d.ellipse((x, y, x+130, y+130), fill=B, outline=N, width=18)
        d.rectangle((85, 170, 365, 275), fill=B); d.line((140, 165, 310, 165), fill=N, width=18); d.line((140, 282, 310, 282), fill=N, width=18)
    elif i == 2:
        d.ellipse((50, 20, 398, 300), outline=N, width=80); d.ellipse((60, 30, 388, 290), outline=(235, 50, 60), width=56)
        d.ellipse((144, 250, 304, 420), fill=(255, 200, 40), outline=N, width=18)
    elif i == 3: pega(im, apolo, (16, 16, 432, 432))
    elif i == 4:
        pega(im, apolo, (16, 16, 432, 432)); d.rounded_rectangle((90, 130, 358, 210), 20, fill=N)
    else:
        pega(im, apolo, (30, 110, 418, 444)); k = [(110, 20), (165, 90), (224, 10), (283, 90), (338, 20), (325, 150), (123, 150)]
        d.polygon(k, fill=(255, 200, 40)); d.line(k+[k[0]], fill=N, width=16)
    return im
def b_gema(i):
    c = MET[i]; return gema(c, tuple(min(255, v+75) for v in c), roto=(i == 5))

def muestra(im, t):
    im = borde(ImageOps.expand(im, 14, (0, 0, 0, 0)), 11)
    return im.resize((t, t), Image.LANCZOS)
W, H = 1200, 1180
o = Image.new("RGB", (W, H), (24, 24, 27)); d = ImageDraw.Draw(o)
def cab(y, a, b): d.text((40, y), a, font=f(26), fill=B); d.text((40, y+34), b, font=f(15), fill=(165, 165, 180))
cab(22, "BOCETO · EMOTES", "Grande, el dibujo. Al lado, el tamaño real en el chat (28 px). Los finales irían con tu dibujo bien hecho.")
for k, (n, fn) in enumerate(EMO):
    x = 40+(k % 5)*228; y = 92+(k//5)*168; im = fn()
    for t, dx, dy in ((112, 0, 0), (28, 126, 42)):
        m = muestra(im, t); o.paste(m, (x+dx, y+dy), m)
    d.text((x, y+118), n, font=f(19), fill=B)
cab(440, "BOCETO · EMBLEMAS DE SUSCRIPTOR", "1, 2, 3, 6, 9 y 12 meses. Al lado de cada uno, el tamaño real junto al nombre (18 px).")
for r, (t, fn) in enumerate((("A · De aprendiz a rey\n     de las tuberías", b_font), ("B · La vida de Apolo", b_apolo), ("C · Nunca llegaré\n     a Diamante", b_gema))):
    y = 508+r*112; d.multiline_text((40, y+18), t, font=f(20), fill=B, spacing=4)
    for i in range(6):
        im = fn(i); x = 340+i*138
        for tt, dx, dy in ((72, 0, 0), (18, 82, 27)):
            m = muestra(im, tt); o.paste(m, (x+dx, y+dy), m)
cab(856, "BOCETO · ESCENA EN DIRECTO", "Todo a la izquierda, como ahora: cámara con tu marco, chat con fondo y la franja de abajo libre.")
ex, ey, ew, eh = 40, 922, 426, 240
d.rectangle((ex, ey, ex+ew, ey+eh), fill=(58, 92, 84)); d.text((ex+ew*.64, ey+eh*.5), "EL JUEGO", font=f(26), fill=(120, 160, 150), anchor="mm")
cw, ch = 88, 50; mk = marco(324, 184, 1); mk = mk.resize((int(mk.width*cw/324), int(mk.height*cw/324)), Image.LANCZOS)
cx, cy = ex+12, ey+48; d.rectangle((cx, cy, cx+cw, cy+ch), fill=(35, 35, 50)); m = ImageOps.contain(cara, (46, 46)); o.paste(m, (cx+27, cy+2), m)
g = int(MARGEN*cw/324); o.paste(mk, (cx-g, cy-g), mk)
d.rounded_rectangle((cx, cy+64, cx+cw+8, cy+140), 6, fill=(20, 18, 34)); 
for i, c in enumerate(((255, 110, 60), (60, 230, 120), (90, 170, 255), (220, 110, 255))): d.rectangle((cx+6, cy+72+i*16, cx+28, cy+78+i*16), fill=c); d.rectangle((cx+33, cy+72+i*16, cx+62+i*8, cy+78+i*16), fill=(220, 220, 230))
d.rounded_rectangle((ex+ew-142, ey+40, ex+ew-10, ey+72), 8, fill=(20, 18, 34), outline=AZ, width=2); d.text((ex+ew-76, ey+56), "ALERTA (4 s)", font=f(13), fill=B, anchor="mm")
tx = 500
for i, (a, b) in enumerate((("Inicio", "Tu bucle «Ya casi empezamos», que ya está hecho"), ("En directo", "Cámara con marco neón y chat legible"),
        ("Pausa", "«Me he ido a arreglar una fuga. Vigila Apolo»"), ("Torneo", "Marcador y quién juega, para los sábados"), ("Final", "«Cierro la llave de paso» + próximo directo"))):
    d.text((tx, ey+4+i*47), a, font=f(20), fill=AZ); d.text((tx+130, ey+7+i*47), b, font=f(16), fill=(225, 225, 235))
o.save(sys.argv[1], quality=90)
