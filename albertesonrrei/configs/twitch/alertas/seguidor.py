#!/usr/bin/env python3
"""Alerta de seguidor: una cremallera se abre en la pantalla, sale una personita con un cartel en blanco (el nombre lo pone Twitch encima) y se vuelve a meter.
Uso: python .../seguidor.py personita.png sonido.wav salida.webm   |  deja tambien la geometria del cartel en pantalla"""
import math, random, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from comun import croma, webm, en_paralelo
W, H, FPS, S = 640, 700, 30, 2; CX = W//2; Y0, Y1 = 40, 660; random.seed(5)
per = Image.fromarray(croma(np.array(Image.open(sys.argv[1]).convert("RGB")))); per = per.crop(per.getbbox()); PH = 560; per = per.resize((round(per.width*PH/per.height), PH), Image.LANCZOS)
def suave(t): t = max(0, min(1, t)); return t*t*(3-2*t)
def rebote(t): t = max(0, min(1, t)); return 1+2.4*(t-1)**3+1.4*(t-1)**2
fondo = Image.new("RGB", (W*S, H*S), (20, 8, 48)); d = ImageDraw.Draw(fondo)
for r in range(330, 0, -6): k = 1-r/330; d.ellipse((CX*S-r*S*.75, 350*S-r*S, CX*S+r*S*.75, 350*S+r*S), fill=(int(20+120*k), int(8+40*k), int(48+190*k)))
for _ in range(110): x, y, z = random.uniform(120, 520)*S, random.uniform(40, 660)*S, random.uniform(1, 4); d.ellipse((x-z, y-z, x+z, y+z), fill=random.choice([(255, 255, 255), (0, 225, 255), (255, 120, 220)]))
conf = [(random.uniform(-1.25, 1.25), random.uniform(-1.5, -.5), random.uniform(0, 6.28), random.choice([(0, 225, 255), (255, 47, 158), (255, 201, 40), (25, 240, 138), (168, 85, 255)])) for _ in range(46)]
def borde(ab, sl):
    """Medio ancho de la raja en cada altura: ab = 0..1, sl = altura del cursor."""
    ys = np.arange(Y0, Y1+1, 2.0); u = np.clip((ys-Y0)/max(sl-Y0, 1), 0, 1); return ys, np.where(ys < sl, 172*ab*np.sin(np.pi*np.clip(u, 0, 1)**.9)**.85, 0)
def cuadro(t):
    abre = suave(t/.75) if t < 4.55 else 1-suave((t-4.55)/.5); sl = Y0+(Y1-Y0)*abre; ab = abre**.7; im = Image.new("RGBA", (W*S, H*S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); ys, hw = borde(ab, sl)
    ap = min(1, t/.12) if t < 5.0 else max(0, 1-(t-5.0)/.18)
    iz = [((CX-a)*S, y*S) for y, a in zip(ys, hw)]; de = [((CX+a)*S, y*S) for y, a in zip(ys, hw)]
    for g, c in ((30, (10, 8, 22, 255)), (23, (38, 34, 74, 255)), (16, (62, 56, 112, 255))):      # tela de los lados
        d.line(iz, fill=c, width=g*S, joint="curve"); d.line(de, fill=c, width=g*S, joint="curve")
    if sl > Y0+6: m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(iz+de[::-1], fill=255); im.paste(fondo, (0, 0), m); d = ImageDraw.Draw(im)
    for lado, pts in ((-1, iz), (1, de)):     # dientes de metal
        for k in range(1, len(pts)-1, 5):
            j = k+(2 if lado > 0 else 0); j = min(j, len(pts)-2); x, y = pts[j]; dx, dy = pts[j+1][0]-pts[j-1][0], pts[j+1][1]-pts[j-1][1]; L = math.hypot(dx, dy) or 1; nx, ny = -dy/L*lado*-1, dx/L*lado*-1
            a, b = (x-nx*3*S, y-ny*3*S), (x+nx*9*S*-1, y+ny*9*S*-1); d.line([a, b], fill=(40, 34, 20), width=int(7.5*S)); d.line([a, b], fill=(214, 176, 92), width=int(5*S)); d.line([a, ((a[0]+b[0])/2, (a[1]+b[1])/2)], fill=(255, 240, 190), width=2*S)
    # personita
    if .9 < t < 4.5:
        e = rebote((t-.9)/.42) if t < 4.1 else 1-suave((t-4.1)/.36); e = max(.02, e); rot = 2.2*math.sin(2*math.pi*(t-1.3)/1.2) if 1.3 < t < 4.1 else 0; w, h = int(per.width*S*e), int(per.height*S*e)
        if w > 4: q = per.resize((w, h), Image.BILINEAR); z = Image.new("RGBA", im.size, (0, 0, 0, 0)); z.paste(q, (CX*S-w//2, int(Y1*S-20*S-h-(1-min(1, e))*200*S))); z = z.rotate(rot, Image.BICUBIC, center=(CX*S, 640*S)) if rot else z; im.alpha_composite(z); d = ImageDraw.Draw(im)
        u = t-.95
        if 0 < u < 1.7:
            for vx, vy, a, c in conf: x, y = CX+vx*300*min(u, 1)**.7*1.0, 330+vy*330*u+420*u*u; g = a+u*9; p, r = math.cos(g)*9, math.sin(g)*9; d.polygon([((x-p-r*.5)*S, (y-r+p*.5)*S), ((x+p-r*.5)*S, (y+r+p*.5)*S), ((x+p+r*.5)*S, (y+r-p*.5)*S), ((x-p+r*.5)*S, (y-r-p*.5)*S)], fill=c+(255,))
    # cursor
    if t < .85 or t > 4.5:
        x, y = CX*S, sl*S; d.rounded_rectangle((x-17*S, y-20*S, x+17*S, y+18*S), 8*S, fill=(226, 190, 104), outline=(40, 34, 20), width=3*S); d.line((x-8*S, y-12*S, x-8*S, y+8*S), fill=(255, 245, 205), width=3*S); d.rounded_rectangle((x-8*S, y+8*S, x+8*S, y+62*S), 7*S, fill=(240, 206, 120), outline=(40, 34, 20), width=3*S); d.ellipse((x-4*S, y+44*S, x+4*S, y+54*S), fill=(40, 34, 20))
    im = im.resize((W, H), Image.LANCZOS)
    if ap < 1: im.putalpha(im.split()[3].point(lambda v: int(v*ap)))
    return im
if __name__ == "__main__":
    print("MB", round(webm(en_paralelo(cuadro, [k/FPS for k in range(int(5.2*FPS))]), sys.argv[3], FPS, sys.argv[2], vol=1.6), 2))
    a = np.array(per)[..., :3].astype(int); m = (a.min(2) > 205) & (np.array(per)[..., 3] > 200); m[int(PH*.42):] = False; yy, xx = np.where(m); x0 = CX-per.width//2; y0 = Y1-20-PH; print("cartel", x0+np.percentile(xx, 1), y0+np.percentile(yy, 1), x0+np.percentile(xx, 99), y0+np.percentile(yy, 99))
