#!/usr/bin/env python3
"""Segunda tanda de emotes: caras de Albert y Apolo con palabras cortas. Sin IA.
Uso: PARTE=piezas2, luego PARTE=22_jaja,23_lag... (varias a la vez) y al final PARTE=hoja  python .../emotes_v2.py CARPETA_TEMPORAL"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from piezas import *
import traseras
OUT = SAL/"emotes_v2"; OUT.mkdir(exist_ok=True)
def txt(t, c1, c2, tam=92, ancho=184):
    i = "t"+c1[1:]+c2[1:]; return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><text x="100" y="138" font-size="{tam}" textLength="{ancho}" lengthAdjust="spacingAndGlyphs" fill="url(#{i})" stroke-width="18" {TX}>{t}</text>'
gorro = f'<defs><clipPath id="go1"><path d="M100 24L158 176Q100 196 42 176Z"/></clipPath></defs><path d="M100 24L158 176Q100 196 42 176Z" fill="#ff2f8e" {b(12)}/><g clip-path="url(#go1)"><path d="M20 90L180 50V80L20 120Z M20 150L180 110V140L20 180Z" fill="#ffc928"/></g><path d="M100 24L158 176Q100 196 42 176Z" fill="none" {b(8)}/><circle cx="100" cy="26" r="20" fill="#00e5ff" {b(8)}/>'
casq = f'<defs><linearGradient id="cs" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe98a"/><stop offset="1" stop-color="#ff9d00"/></linearGradient></defs><path d="M28 140C28 60 62 34 100 34C138 34 172 60 172 140Z" fill="url(#cs)" {b(10)}/><path d="M84 36H116L122 138H78Z" fill="#ffd24a" {b(6)}/><rect x="12" y="130" width="176" height="24" rx="12" fill="#ffb000" {b(9)}/><circle cx="100" cy="104" r="17" fill="#fffbe0" {b(8)}/>'
silb = f'<path d="M10 70H188V104H132A48 48 0 1 1 48 100H10Z" fill="#ffc928" {b(12)}/><circle cx="90" cy="124" r="20" fill="{N}"/>'
tarj = f'<g transform="rotate(10 100 100)"><rect x="46" y="22" width="108" height="156" rx="14" fill="#ff1f3d" {b(12)}/><path d="M62 40V120" stroke="#fff" stroke-width="10" opacity=".55" stroke-linecap="round"/></g>'
lagr = f'<path d="M100 20C130 76 150 104 150 132A50 50 0 0 1 50 132C50 104 70 76 100 20Z" fill="#35c0ff" {b(14)}/><path d="M74 128C74 112 80 100 88 86" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/>'
cad = f'<path d="M12 30C26 124 70 142 100 142S174 124 188 30" fill="none" stroke="{N}" stroke-width="28"/><path d="M12 30C26 124 70 142 100 142S174 124 188 30" fill="none" stroke="#ffb400" stroke-width="17" stroke-dasharray="15 5"/>'
girar = "".join(f'<circle cx="{100+66*math.cos(math.radians(45*k)):.0f}" cy="{100+66*math.sin(math.radians(45*k)):.0f}" r="{9+k*1.9:.0f}" fill="{D.mez("#6d6d83", "#ffffff", k/7)}" {b(7)}/>' for k in range(8))
P2 = dict(ja=txt("JA", "#fff7a8", "#ff9d00", 120, 130), lag=txt("LAG", "#ff8a6b", "#ff1f3d", 104), eh=txt("¿EH?", "#ffffff", "#9fd4ff", 96), vamos=txt("VAMOS", "#d6ff8a", "#1fc93c", 78, 188), fuera=txt("FUERA", "#ffffff", "#ffb3bd", 78, 188),
  crack=txt("CRACK", "#fff7a8", "#ff9d00", 78, 188), gorro=gorro, casq=casq, silb=silb, tarj=tarj, lagr=lagr, cad=cad, girar=girar)
k2 = list(P2); F2 = TMP/"piezas2.png"
if PARTE == ["piezas2"] or not F2.exists(): captura("<div style='display:flex;flex-wrap:wrap;width:2240px'>"+"".join(D.svg(P2[k], t=L) for k in k2)+"</div>", "piezas2", 2240, L*((len(k2)+4)//5))
H2 = Image.open(F2).convert("RGBA")
for j, k in enumerate(k2): im = H2.crop((j % 5*L, j//5*L, j % 5*L+L, j//5*L+L)); P[k] = im.crop(im.getbbox())
FR = TMP/"frente.png"
if not FR.exists():
    im = Image.open(RAIZ/"albertesonrrei/marca/logo_B.jpg").convert("RGB").crop((540, 380, 1540, 1560)).convert("RGBA"); m = Image.new("L", im.size, 0); k = 1000/297
    ImageDraw.Draw(m).polygon([(x*k, y*k) for x, y in ((12, 110), (14, 99), (35, 81), (60, 67), (62, 50), (75, 25), (100, 8), (135, 1), (170, 4), (205, 19), (232, 46), (247, 80), (251, 120), (249, 150), (246, 164), (257, 163), (264, 180), (262, 200), (250, 225), (238, 236), (227, 236), (222, 255), (208, 285), (190, 311), (168, 327), (143, 331), (118, 325), (98, 309), (80, 284), (68, 255), (62, 236), (50, 236), (36, 218), (28, 195), (28, 175), (36, 163), (48, 163), (48, 145), (42, 133), (25, 126))], fill=255)
    im.putalpha(m.filter(ImageFilter.GaussianBlur(1.5))); im.crop(im.getbbox()).save(FR)
P["frente"] = Image.open(FR)
if PARTE == ["piezas2"]: sys.exit()
def guarda(n, fr, ms, mini): kb = gif(fr, OUT/f"{n}.gif", ms); fr[mini].save(OUT/f"{n}_fijo.png", optimize=True); print(f"{n}: {len(fr)} fotogramas, {kb:.0f} KB")
TAU = 2*math.pi
if quiero("22_jaja"):
    fr = []
    for k in range(24):
        q = TAU*k/24; c = nuevo(); pon(c, "guino", 224, 236+10*math.sin(4*q), h=370, rot=9*math.sin(2*q))
        for s in (-1, 1): t = (k/12+(s > 0)*.5) % 1; pon(c, "lagr", 224+s*(95+95*t), 190+10*t+150*t*t, h=64*(1-.35*t), rot=-s*(30-20*t))
        for s, x, y in ((0, 84, 92), (1, 366, 110)): t = min(1, ((k-12*s) % 24)/5); v = (k-12*s) % 24; v < 20 and pon(c, "ja", x, y-14*t, w=max(12, 165*rebote(t)), rot=14 if s == 0 else -14)
        fr.append(pega(c))
    guarda("22_jaja", fr, 50, 17)
if quiero("23_lag"):
    fr = []; random.seed(3)
    for k in range(26):
        c = nuevo(); pon(c, "ceja", 224, 185, h=366); pon(c, "girar", 372, 88, w=124, rot=-45*(k//2)); pon(c, "lag", 224, 362, w=330)
        if k in (6, 7, 8, 9, 17, 18, 19):
            o = nuevo(); y = 0
            while y < L: h = random.choice((26, 40, 58)); dx = random.choice((-38, -20, 0, 18, 36)); o.paste(c.crop((0, y, L, min(L, y+h))), (dx, y)); y += h
            a = o.split(); r = ImageChops.offset(a[0], 9, 0); c = Image.merge("RGBA", (r, a[1], ImageChops.offset(a[2], -9, 0), a[3]))
        fr.append(pega(c))
    guarda("23_lag", fr, 70, 1)
if quiero("24_eh"):
    fr = []; m = Image.new("L", (L, L), 0); ImageDraw.Draw(m).rounded_rectangle((26, 26, 422, 422), 70, fill=255)
    for k in range(28):
        t = min(1, k/20); z = 400+620*t*t; f = Image.new("RGBA", (L, L), (74, 24, 168, 255)); ImageDraw.Draw(f).ellipse((70, 40, 378, 348), fill=(141, 59, 255, 255)); pon(f, "apolo", 224-8*t, 250+z*.18*t, h=z)
        c = nuevo(); ImageDraw.Draw(c).rounded_rectangle((14, 14, 434, 434), 80, fill=N); c.paste(f, (0, 0), m)
        if k >= 19: pon(c, "eh", 224, 362, w=max(20, 370*rebote(min(1, (k-19)/4))))
        fr.append(pega(c))
    guarda("24_eh", fr, 75, 27)
if quiero("25_vamos"):
    fr = []
    for k in range(20):
        q = abs(math.sin(TAU*k/20)); c = nuevo(); pon(c, "rayos", 224, 210, w=430, rot=1.5*k); pon(c, "frente", 224, 222-46*q, h=338, rot=6*math.sin(TAU*k/20)); pon(c, "vamos", 224, 366, w=392+22*(1-q), rot=-4); fr.append(pega(c))
    guarda("25_vamos", fr, 50, 2)
if quiero("26_fuera"):
    fr = []
    for k in range(28):
        t = rebote(min(1, max(0, k-5)/6)) if k > 5 else 0; c = nuevo(); pon(c, "apolo", 180, 206, h=366, rot=3*math.sin(TAU*k/14))
        if k > 5: pon(c, "tarj", 362, 330-205*t, h=190, rot=5*math.sin(TAU*k/9))
        pon(c, "silb", 128+(3 if k % 4 < 2 and k < 8 else 0), 268, w=118, rot=8); k > 8 and pon(c, "fuera", 224, 378, w=max(20, 400*rebote(min(1, (k-8)/5)))); fr.append(pega(c))
    guarda("26_fuera", fr, 65, 20)
if quiero("31_fiesta"):
    fr = []; random.seed(9); co = [(random.uniform(0, L), random.uniform(0, L), random.choice(["#ff2f8e", "#ffc928", "#00c8ff", "#7dff5a", "#b13dff"]), random.uniform(0, 180), random.choice((1, 1, 2))) for _ in range(30)]
    for k in range(32):
        q = TAU*k/16; c = nuevo(); d = ImageDraw.Draw(c)
        for x, y, cc, g0, v in co:
            yy = (y+v*L*k/32) % L; xx = x+12*math.sin(TAU*k/32+g0); e = math.radians(g0+360*k/32); u, w = math.cos(e)*17, math.sin(e)*17; d.polygon([(xx-u-w*.5, yy-w+u*.5), (xx+u-w*.5, yy+w+u*.5), (xx+u+w*.5, yy+w-u*.5), (xx-u+w*.5, yy-w-u*.5)], fill=cc)
        for quien, gx, gy, x, y, h, s, gw in (("apolo", 12, -168, 322, 300, 272, -1, 84), ("frente", 6, -182, 142, 276, 296, 1, 92)):
            t = nuevo(); pon(t, "gorro", x+gx, y+gy, w=gw, rot=4); pon(t, quien, x, y, h=h); c.alpha_composite(t.rotate(10*s*math.sin(q), Image.BICUBIC, center=(x, 440), translate=(0, int(-22*abs(math.sin(q+(0 if s > 0 else 1.57))))+8)))
        fr.append(pega(c, 7))
    guarda("31_fiesta", fr, 55, 4)
if not quiero("hoja"): sys.exit()
def crack(c): pon(c, "frente", 224, 190, h=360); pon(c, "gafas", 226, 222, w=218); pon(c, "crack", 224, 374, w=404, rot=-4)
def familia(c): pon(c, "apolo", 308, 262, h=300, rot=-5); pon(c, "gafas", 318, 212, w=140, rot=-3); pon(c, "ceja", 146, 236, h=360, rot=4); pon(c, "gafas", 161, 225, w=175, rot=6)
def currante(c): pon(c, "acero", 112, 262, h=300, rot=18); pon(c, "apolo", 246, 262, h=350); pon(c, "casq", 238, 104, w=262, rot=-3)
def forrado(c):
    for x, y, w, r in ((58, 92, 98, 10), (392, 84, 98, 30), (54, 352, 104, 0), (396, 352, 104, 20)): pon(c, "moneda", x, y, w=w, rot=r)
    pon(c, "apolo", 224, 224, h=424); pon(c, "cad", 208, 380, w=190); pon(c, "moneda", 208, 424-10, w=62); pon(c, "gafas", 230, 156, w=214, rot=3)
def rey(c): pon(c, "fuego", 224, 224, h=432); pon(c, "apolo", 228, 285, h=300); pon(c, "corona", 222, 112, w=220, rot=3)
FI = {"27_crack": crack, "28_familia": familia, "29_apolo_currante": currante, "30_apolo_forrado": forrado, "20_rey_apolo": rey}; fijos = {}
for n, f in FI.items(): c = nuevo(); f(c); fijos[n] = pega(c); fijos[n].save(OUT/f"{n}.png", optimize=True)
# ---- albertines
g = P["guino"]
def borde_moneda(r1, r2, n): return " ".join(f"{100+(r1 if k % 2 else r2)*math.cos(math.pi*k/n):.1f},{100+(r1 if k % 2 else r2)*math.sin(math.pi*k/n):.1f}" for k in range(2*n))
ORO = '<defs><linearGradient id="or1" x1="0" y1="0" x2=".8" y2="1"><stop offset="0" stop-color="#fffbd0"/><stop offset=".4" stop-color="#ffbe1a"/><stop offset=".7" stop-color="#e08a00"/><stop offset="1" stop-color="#7d3c00"/></linearGradient><linearGradient id="or2" x1="1" y1="1" x2=".1" y2="0"><stop offset="0" stop-color="#fff3a6"/><stop offset=".5" stop-color="#f0a000"/><stop offset="1" stop-color="#a35a00"/></linearGradient><radialGradient id="es" cx=".4" cy=".3"><stop offset="0" stop-color="#8d4bff"/><stop offset="1" stop-color="#2a0c85"/></radialGradient><path id="ar" d="M100 100m-69 0a69 69 0 1 1 138 0"/><path id="ab" d="M100 100m-79 0a79 79 0 0 0 158 0"/></defs>'
m1 = ORO+f'<polygon points="{borde_moneda(96, 89, 36)}" fill="url(#or1)" {b(6)}/><circle cx="100" cy="100" r="84" fill="url(#or2)" stroke="#8a4a00" stroke-width="2"/><circle cx="100" cy="100" r="58" fill="url(#es)" stroke="#8a4a00" stroke-width="6"/><circle cx="100" cy="100" r="61" fill="none" stroke="#fff3a6" stroke-width="2"/><text font-family="Impact" font-size="17" fill="#6b3000" letter-spacing="2.6"><textPath href="#ar" startOffset="50%" text-anchor="middle">ALBERTINES</textPath></text>'+"".join(D.chispa(100+71*math.cos(math.radians(a)), 100+71*math.sin(math.radians(a)), 7).replace("#fff", "#6b3000") for a in (35, 62.5, 90, 117.5, 145))
m2 = ORO+f'<circle cx="100" cy="100" r="95" fill="#5a1bd6" {b(7)}/>'+"".join(f'<path d="M100 100L{100+95*math.cos(math.radians(a-13)):.1f} {100+95*math.sin(math.radians(a-13)):.1f}A95 95 0 0 1 {100+95*math.cos(math.radians(a+13)):.1f} {100+95*math.sin(math.radians(a+13)):.1f}Z" fill="#fff"/>' for a in range(0, 360, 60))+f'<circle cx="100" cy="100" r="95" fill="none" {b(7)}/><circle cx="100" cy="100" r="72" fill="#12102a" stroke="#00beff" stroke-width="5"/><circle cx="100" cy="100" r="62" fill="url(#es)" stroke="#ff3fa0" stroke-width="3"/>'
bz, q0 = D.bisel([(100+96*math.cos(math.radians(60*k+30)), 100+96*math.sin(math.radians(60*k+30))) for k in range(6)], 2, .84, 100, 100)
m3 = ORO+bz+D.pol(q0, "url(#or2)")+f'<circle cx="100" cy="100" r="60" fill="url(#es)" stroke="#7d3c00" stroke-width="7"/><circle cx="100" cy="100" r="56" fill="none" stroke="#fff3a6" stroke-width="2"/>'+D.chispa(50, 52, 18)
I = captura("<div style='display:flex'>"+"".join(D.svg(x, t=L) for x in (m1, m2, m3))+"</div>", "albertines", L*3, L); mo = []
(SAL/"puntos").mkdir(exist_ok=True)
for k, n in enumerate(("2a_albertin_oro", "2b_albertin_ficha", "2c_albertin_tuerca")):
    im = I.crop((k*L, 0, k*L+L, L)); pon(im, "guino", 224, 226, h=[226, 236, 226][k]); mo.append(im)
    for t in (448, 112, 56, 28): im.resize((t, t), Image.LANCZOS).save(SAL/"puntos"/f"{n}{'' if t == 448 else f'_{t}'}.png", optimize=True)
# ---- hojas
F = lambda t: ImageFont.truetype(str(RAIZ/"fonts/Inter-ExtraBold.otf"), t); G = (165, 165, 180)
o = Image.new("RGB", (1200, 760), (24, 24, 27)); d = ImageDraw.Draw(o)
def item(im, x, y, t, a, s=150): m = im.resize((s, s), Image.LANCZOS); o.paste(m, (x, y), m); q = im.resize((28, 28), Image.LANCZOS); o.paste(q, (x+s+8, y+s//2-14), q); d.text((x, y+s+6), t, font=F(16), fill="white"); d.text((x, y+s+27), a, font=F(12), fill=G)
A = lambda n: Image.open(OUT/f"{n}_fijo.png")
d.text((40, 16), "SUSCRIPTORES · 5 ANIMADOS", font=F(24), fill="white")
for j, (n, t, a) in enumerate((("22_jaja", "22 Jaja", "Cuando la lías"), ("23_lag", "23 Lag", "Te quedas congelado"), ("24_eh", "24 ¿Eh?", "Apolo te juzga"), ("25_vamos", "25 Vamos", "Golazo o remontada"), ("26_fuera", "26 Fuera", "Apolo, el árbitro"))): item(A(n), 40+j*230, 54, t, a)
d.text((40, 264), "NIVEL 2 Y NIVEL 3", font=F(24), fill="white"); d.text((500, 264), "BITS · La vida de Apolo", font=F(24), fill="white")
for x, n, t, a in ((40, "27_crack", "27 Crack", "Sub de nivel 2"), (270, "28_familia", "28 Familia", "Sub de nivel 3"), (500, "29_apolo_currante", "29 Apolo currante", "1.000 bits"), (730, "30_apolo_forrado", "30 Apolo forrado", "5.000 bits"), (960, "20_rey_apolo", "20 Rey Apolo  (aprobado)", "10.000 bits")): item(fijos[n], x, 302, t, a)
d.text((40, 512), "PIÑATA (animada)", font=F(24), fill="white"); item(A("31_fiesta"), 40, 550, "31 Fiesta", "Apolo y tú bailando")
d.text((330, 512), "ALBERTINES · cara más pequeña", font=F(24), fill="white")
for k, (im, t) in enumerate(zip(mo, ("A · Moneda de oro", "B · Ficha neón", "C · Tuerca"))):
    x = 330+k*290; m = im.resize((150, 150), Image.LANCZOS); o.paste(m, (x, 550), m); d.text((x, 706), t, font=F(16), fill="white"); d.rounded_rectangle((x+160, 604, x+268, 642), 8, fill=(40, 40, 46)); q = im.resize((24, 24), Image.LANCZOS); o.paste(q, (x+168, 611), q); d.text((x+198, 614), "12.450", font=F(15), fill="white")
o.save(SAL/"boceto_emotes_v2.jpg", quality=92)
T = 448; R = captura("<div style='display:flex'>"+"".join(D.svg(traseras.trasera(i), "-35 -35 270 270", T) for i in range(6))+"</div>", "subs", T*6, T)
o = Image.new("RGB", (1200, 560), (24, 24, 27)); d = ImageDraw.Draw(o); d.text((40, 16), "EMBLEMAS DE SUSCRIPTOR · Traseras encendidas", font=F(24), fill="white")
for i, (n, m) in enumerate((("Tartana", "1 mes"), ("Tuneado", "2 meses"), ("Deportivo", "3 meses"), ("Bestia", "6 meses"), ("Supercoche", "9 meses"), ("Leyenda", "12 meses"))):
    im = R.crop((i*T, 0, i*T+T, T)); x = 40+i % 3*385; y = 50+i//3*245; im = im.crop(im.getbbox()); q = ImageOps.contain(im, (250, 190), Image.LANCZOS); o.paste(q, (x+(250-q.width)//2, y+190-q.height), q)
    d.text((x+262, y+92), n, font=F(18), fill=(0, 190, 255)); d.text((x+262, y+116), m, font=F(13), fill=G)
    for t, dx in ((18, 262), (36, 290)): q = ImageOps.contain(im, (t, t), Image.LANCZOS); o.paste(q, (x+dx, y+158-q.height//2), q)
d.text((40, 535), "Debajo del nombre, el tamaño real en el chat (18 px) y en pantallas de alta resolución (36 px).", font=F(13), fill=G); o.save(SAL/"boceto_traseras.jpg", quality=92)
