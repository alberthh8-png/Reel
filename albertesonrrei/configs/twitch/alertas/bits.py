#!/usr/bin/env python3
"""Alerta de bits: los cristales se juntan, estallan y aparece el escudo que toca (0 a 5). El nombre y la cantidad los pone Twitch encima.
Uso: python .../bits.py NIVEL sonido.wav salida.webm CARPETA_TEMPORAL"""
import math, random, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageOps
sys.path.insert(0, str(Path(__file__).resolve().parents[1])); N, SON, SAL, T = int(sys.argv[1]), sys.argv[2], sys.argv[3], sys.argv[4]; sys.argv = ["x", T]
import dibujos as D
from boceto_emblemas import captura, SAL as MAR
from comun import webm
W, H, FPS = 800, 560, 30; CX, CY = 400, 240; random.seed(10+N)
es = captura(D.svg(D.escudo_cristal(N), "-75 -62 325 325", 900), f"esc{N}", 900, 900); es = es.crop(es.getbbox()); es = ImageOps.contain(es, (430, 380), Image.LANCZOS)
mon = Image.open(MAR/"LISTO_PARA_SUBIR/6_puntos_del_canal/2a_albertin_oro.png").convert("RGBA").resize((72, 72), Image.LANCZOS)
hexa = lambda c: tuple(int(c[i:i+2], 16) for i in (1, 3, 5)); n = 16+N*7; fu = .8+N*.07
def tro(): c = D.COL[random.choice([N, N, max(0, N-1), 4, 5])]; return dict(a=random.uniform(0, 6.283), v=random.uniform(.55, 1.25)*fu, z=random.uniform(11, 27), g=random.uniform(0, 6.28), w=random.uniform(-7, 7), c=(hexa(c[0]), hexa(c[1]), hexa(c[2])))
TR = [tro() for _ in range(n)]; MO = [(random.uniform(-330, 330), random.uniform(0, .7), random.uniform(0, 6.28)) for _ in range(5+N*3)]
halo = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(halo).ellipse((CX-180, CY-150, CX+180, CY+150), fill=hexa(D.COL[N][1])+(190,)); halo = halo.filter(ImageFilter.GaussianBlur(52))
def rom(d, x, y, z, g, c, al=255):
    u, v = (math.cos(g)*z, math.sin(g)*z), (-math.sin(g)*z*.5, math.cos(g)*z*.5); p = [(x+u[0], y+u[1]), (x+v[0], y+v[1]), (x-u[0], y-u[1]), (x-v[0], y-v[1])]
    d.polygon(p, fill=c[1]+(al,), outline=(14, 11, 28, al)); d.polygon([p[0], p[1], (x, y)], fill=c[0]+(al,)); d.polygon([p[2], p[3], (x, y)], fill=c[2]+(al,)); d.line(p+[p[0]], fill=(14, 11, 28, al), width=3)
def reb(t): t = max(0, min(1, t)); return 1+2.7*(t-1)**3+1.7*(t-1)**2
def cuadro(t):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); T0, TF = .5, 4.3; fin = max(0, (t-TF)/.45)
    if t < T0:
        k = t/T0
        for q in TR: r = 330*(1-k**2.2); rom(d, CX+math.cos(q["a"]+k*2)*r, CY+math.sin(q["a"]+k*2)*r*.75, q["z"]*(.6+.4*k), q["g"]+q["w"]*t, q["c"], int(255*min(1, k*3)))
        r = 10+60*k**3; d.ellipse((CX-r, CY-r, CX+r, CY+r), fill=(255, 255, 255, int(230*k**2))); return im
    u = t-T0; vis = max(0, 1-fin)
    if vis > 0:
        z = halo.copy(); z.putalpha(z.split()[3].point(lambda v: int(v*min(1, u*5)*vis*(.8+.2*math.sin(u*5))))); im.alpha_composite(z); L = Image.new("RGBA", im.size, (0, 0, 0, 0)); e = ImageDraw.Draw(L); c = hexa(D.COL[N][0])
        for k in range(14): a = k*2*math.pi/14+u*.35; R = 285*reb(u/.35)*(1+.05*math.sin(k*2+u*3)); e.polygon([(CX, CY)]+[(CX+R*math.cos(a+s), CY+R*.86*math.sin(a+s)) for s in (-.075, .075)], fill=c+(int(105*vis),))
        im.alpha_composite(L); d = ImageDraw.Draw(im)
    for q in TR:
        r = 400*q["v"]*(1-math.exp(-3.1*u)); x, y = CX+math.cos(q["a"])*r, CY+math.sin(q["a"])*r*.72+70*u*u*.55; al = int(255*max(0, min(1, (3.0-u)/.9))); al > 0 and -40 < y < H+40 and rom(d, x, y, q["z"], q["g"]+q["w"]*u*.6, q["c"], al)
    for x0, t0, g in MO:
        v = u-.35-t0
        if v > 0:
            y = -50+620*v*v*.9; sw = abs(math.cos(g+v*6)); m = mon.resize((max(6, int(58*sw)), 58)); -60 < y < H and im.paste(m, (int(CX+x0-m.width/2), int(y)), m)
    if fin < 1:
        s = reb(u/.38)*(1+.018*math.sin(u*4))*(1+.35*fin); q = es.resize((max(2, int(es.width*s)), max(2, int(es.height*s))), Image.BILINEAR); b = (u*.75) % 1.5     # brillo que lo cruza
        if b < 1: m = Image.new("L", q.size, 0); X = -q.width*.4+b*q.width*1.8; ImageDraw.Draw(m).polygon([(X, 0), (X+q.width*.16, 0), (X-q.width*.16, q.height), (X-q.width*.32, q.height)], fill=125); m = m.filter(ImageFilter.GaussianBlur(6)); al = q.split()[3]; bl = Image.new("RGBA", q.size, (255, 255, 255, 255)); q = Image.composite(bl, q, m); q.putalpha(al)
        if fin: q.putalpha(q.split()[3].point(lambda v: int(v*(1-fin))))
        im.alpha_composite(q, (max(0, int(CX-q.width/2)), max(0, int(CY-q.height/2))))
    if u < .22: f = Image.new("RGBA", im.size, (0, 0, 0, 0)); r = 120+900*u; ImageDraw.Draw(f).ellipse((CX-r, CY-r*.8, CX+r, CY+r*.8), fill=(255, 255, 255, int(235*(1-u/.22)))); im.alpha_composite(f.filter(ImageFilter.GaussianBlur(14)))
    return im
print("MB", round(webm((cuadro(k/FPS) for k in range(int(4.9*FPS))), SAL, FPS, SON, vol=1.5), 2))
