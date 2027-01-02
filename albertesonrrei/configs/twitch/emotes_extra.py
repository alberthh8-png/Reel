#!/usr/bin/env python3
"""Por partes, para que tarde poco: PARTE=piezas; luego PARTE=11_boost,12_gol... (varias a la vez); al final PARTE=hoja.
Emotes nuevos: 5 animados (suscriptores), nivel 2 y 3, 3 de bits y el de la pinata (animado). Borrador, sin IA.
Uso: python .../emotes_extra.py CARPETA_TEMPORAL   (antes, emotes_rangos.py con la misma carpeta)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from piezas import *
an = {}
# 11 Boost
if quiero("11_boost"):
    fr = []
    for k in range(18):
        c = nuevo(); d = ImageDraw.Draw(c)
        for j in range(6):
            y = 40+j*68; x = 470-((k*52+j*137) % 620); d.line((x, y+(470-x)*.0, x+90, y), fill=(190, 140, 255, 255), width=12)
        q = 2*math.pi*k/18; pon(c, ("c1", "c2", "c3", "c3", "c2", "c2")[k//3 % 6], 218+8*math.sin(q), 224+10*math.sin(2*q), w=438, rot=24+3*math.sin(q)); fr.append(pega(c))
    an["11_boost"] = (fr, 50, 4)
# 12 Gol
if quiero("12_gol"):
    fr = []
    for k in range(26):
        c = nuevo()
        if k < 8: t = k/7; pon(c, "balon", -40+264*t, 400-200*sal(t), w=60+250*t, rot=-40*k)
        else:
            t = min(1, (k-8)/6); pon(c, "rayos", 224, 224, w=440*sal(t), rot=3*k); pon(c, "balon", 224, 224-105*sal(t), w=310-110*sal(t), rot=-320-5*(k-8)); pon(c, "gol", 224, 312, w=max(20, 420*rebote(t)))
        fr.append(pega(c))
    an["12_gol"] = (fr, 60, 22)
# 13 Apolo DJ
if quiero("13_apolo_dj"):
    fr = []
    for k in range(20):
        q = 2*math.pi*k/20; c = nuevo(); t = nuevo(); pon(t, "apolo", 224, 262, h=350); pon(t, "casco", 215, 164, w=330); t = t.rotate(11*math.sin(q), Image.BICUBIC, center=(224, 420))
        pon(c, "nota", 52, 120-26*math.sin(q), w=74, rot=12*math.sin(q)); pon(c, "nota", 400, 96+26*math.sin(q), w=74, rot=-12*math.sin(q)); c.paste(t, (0, int(14*abs(math.sin(q)))), t); fr.append(pega(c))
    an["13_apolo_dj"] = (fr, 50, 3)
# 14 Mando roto
if quiero("14_mando"):
    fr = []
    for k in range(26):
        c = nuevo()
        if k < 11: x = 224+(13 if k % 2 else -13)*(k/10); pon(c, "ma", x-97, 224, h=240); pon(c, "mb", x+97, 224, h=240)
        else:
            t = sal(min(1, (k-11)/5)); pon(c, "rayos", 224, 210, w=420*t, rot=12); pon(c, "ma", 127-26*t, 224+34*t, h=240, rot=24*t); pon(c, "mb", 321+26*t, 224+34*t, h=240, rot=-24*t)
        fr.append(pega(c))
    an["14_mando"] = (fr, 60, 20)
# 15 Sirena
if quiero("15_sirena"):
    fr = []
    for k in range(24):
        q = k/24; c = nuevo(); m = .5+.5*math.cos(2*math.pi*q); col = tuple(int(x*m+y*(1-m)) for x, y in zip((255, 37, 64), (27, 120, 255)))
        d = ImageDraw.Draw(c)
        for s in (0, 180):
            a = math.radians(360*q+s); ex, ey = 224+math.cos(a)*212, 215+math.sin(a)*60; d.polygon([(224, 210), (ex-math.sin(a)*20, ey-80), (ex-math.sin(a)*20, ey+80)], fill=col+(255,))
        u = Image.blend(P["roja"].resize((300, 290)), P["azul"].resize((300, 290)), 1-m); pon(c, u, 224, 262, w=262); fr.append(pega(c))
    an["15_sirena"] = (fr, 50, 1)
# 21 Pinata: se balancea, dos llavazos, revienta y salgo yo
conf = [(random.uniform(0, 2*math.pi), random.uniform(120, 270), random.choice(["#ff2f8e", "#ffc928", "#00c8ff", "#7dff5a", "#b13dff"]), random.uniform(0, 180), random.choice("ttm")) for _ in range(34)]
def confeti(c, t, caida=0):
    d = ImageDraw.Draw(c)
    for a, r, co, g0, tp in conf:
        x = 224+math.cos(a)*r*t; y = 205+math.sin(a)*r*t+caida
        if tp == "m" and r > 170: pon(c, "moneda", x, y, w=52, rot=g0); continue
        q = math.radians(g0+t*260); u, v = math.cos(q)*19, math.sin(q)*19; d.polygon([(x-u-v*.5, y-v+u*.5), (x+u-v*.5, y+v+u*.5), (x+u+v*.5, y+v-u*.5), (x-u+v*.5, y-v-u*.5)], fill=co)
if quiero("21_pinata"):
    fr = []
    for k in range(44):
        c = nuevo()
        if k < 20:
            hit = {8: -11, 9: -14, 10: -8, 11: 6, 16: -13, 17: -16, 18: -9, 19: 5}.get(k, 6*math.sin(2*math.pi*k/8)); t = nuevo(); ImageDraw.Draw(t).line((224, -20, 224, 150), fill=N, width=12); pon(t, "pin", 224, 235, w=318); c.alpha_composite(t.rotate(hit, Image.BICUBIC, center=(224, 0)))
            g = {5: 60, 6: 30, 7: 0, 8: -30, 9: -20, 10: 10, 13: 60, 14: 30, 15: 0, 16: -35, 17: -25, 18: 5}.get(k)
            if g is not None: pon(c, "acero", 372, 335-(30-g)*.8, h=200, rot=g-20)
        else:
            t = min(1, (k-20)/9); e = sal(t); pon(c, "rayos", 224, 215, w=436*e, rot=2.5*k); 
            if t < 1: pon(c, "pa", 150-170*e, 270+90*t, h=190, rot=50*e, a=1-t*.3); pon(c, "pb", 300+170*e, 270+90*t, h=190, rot=-50*e, a=1-t*.3)
            confeti(c, e, max(0, k-29)*3.0); pon(c, "guino", 224, 224, h=max(20, 380*rebote(t)), rot=7*math.sin((k-20)*.55))
        fr.append(pega(c, 7))
    an["21_pinata"] = (fr, 65, 34)
    for z, k in enumerate((1, 9, 17, 22, 25, 38)): fr[k].save(TMP/f"pin{z}.png")
info = []
for n, (fr, ms, mini) in an.items():
    kb = gif(fr, OUT/f"{n}.gif", ms); fr[mini].save(OUT/f"{n}_fijo.png", optimize=True); print(f"{n}: {len(fr)} fotogramas, {kb:.0f} KB")
if not quiero("hoja"): sys.exit()
# ---- fijos
def jefe(c): pon(c, "ceja", 218, 262, h=360); pon(c, "corona", 236, 70, w=270, rot=-8)
def dios(c): pon(c, "rayos", 224, 240, w=440); pon(c, "guino", 224, 262, h=356); pon(c, "halo", 224, 56, w=270)
def forrado(c):
    for x, y, w, r in ((62, 380, 120, 0), (386, 380, 120, 20), (56, 90, 92, 10), (396, 100, 92, 30)): pon(c, "moneda", x, y, w=w, rot=r)
    pon(c, "guino", 224, 222, h=430); pon(c, "gafas", 230, 205, w=272, rot=-3)
def llaveoro(c):
    pon(c, "llave", 224, 224, h=420); d = ImageDraw.Draw(c)
    for x, y, r in ((90, 110, 62), (360, 330, 56), (110, 300, 34)): d.polygon([(x+(r if j % 2 == 0 else r*.25)*math.cos(math.pi*j/4), y+(r if j % 2 == 0 else r*.25)*math.sin(math.pi*j/4)) for j in range(8)], fill="#fff7c2", outline=N, width=6)
def rey(c): pon(c, "fuego", 224, 224, h=432); pon(c, "apolo", 228, 285, h=300); pon(c, "corona", 222, 112, w=220, rot=3)
FI = {"16_jefe": jefe, "17_dios": dios, "18_forrado": forrado, "19_llave_de_oro": llaveoro, "20_rey_apolo": rey}
fijos = {}
for n, f in FI.items(): c = nuevo(); f(c); fijos[n] = pega(c); fijos[n].save(OUT/f"{n}.png", optimize=True)
# ---- hoja
F = lambda t: ImageFont.truetype(str(RAIZ/"fonts/Inter-ExtraBold.otf"), t); G = (165, 165, 180)
o = Image.new("RGB", (1200, 800), (24, 24, 27)); d = ImageDraw.Draw(o)
def item(im, x, y, t, a, s=150): m = im.resize((s, s), Image.LANCZOS); o.paste(m, (x, y), m); q = im.resize((28, 28), Image.LANCZOS); o.paste(q, (x+s+8, y+s//2-14), q); d.text((x, y+s+6), t, font=F(16), fill="white"); d.text((x, y+s+27), a, font=F(12), fill=G)
d.text((40, 16), "SUSCRIPTORES · 5 ANIMADOS", font=F(24), fill="white")
for j, (n, t, a) in enumerate((("11_boost", "11 Boost", "Hype"), ("12_gol", "12 Gol", "Golazo"), ("13_apolo_dj", "13 Apolo DJ", "Temazo en la radio"), ("14_mando", "14 Mando", "Cuando fallas"), ("15_sirena", "15 Sirena", "Persecución o raid"))): item(Image.open(OUT/f"{n}_fijo.png"), 40+j*230, 54, t, a)
d.text((40, 272), "NIVEL 2 Y NIVEL 3", font=F(24), fill="white"); d.text((500, 272), "BITS", font=F(24), fill="white")
for x, n, t, a in ((40, "16_jefe", "16 Jefe", "Sub de nivel 2"), (270, "17_dios", "17 Dios", "Sub de nivel 3"), (500, "18_forrado", "18 Forrado", "1.000 bits"), (730, "19_llave_de_oro", "19 Llave de oro", "5.000 bits"), (960, "20_rey_apolo", "20 Rey Apolo", "10.000 bits")): item(fijos[n], x, 310, t, a)
d.text((40, 530), "21 · PIÑATA (animada): le dan dos llavazos, revienta y sales tú", font=F(24), fill="white")
for j, k in enumerate((1, 9, 17, 22, 25, 38)): m = Image.open(TMP/f"pin{j}.png").resize((180, 180), Image.LANCZOS); o.paste(m, (40+j*190, 570), m)
d.text((40, 764), "BORRADOR. Los animados se mueven en sus archivos GIF; aquí se ve un fotograma de cada uno.", font=F(14), fill=G)
o.save(SAL/"boceto_emotes_extra.jpg", quality=92); 
