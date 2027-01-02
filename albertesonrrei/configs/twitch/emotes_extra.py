#!/usr/bin/env python3
"""Por partes, para que tarde poco: PARTE=piezas; luego PARTE=11_boost,12_gol... (varias a la vez); al final PARTE=hoja.
Emotes nuevos: 5 animados (suscriptores), nivel 2 y 3, 3 de bits y el de la pinata (animado). Borrador, sin IA.
Uso: python .../emotes_extra.py CARPETA_TEMPORAL   (antes, emotes_rangos.py con la misma carpeta)"""
import math, os, random, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFilter, ImageFont, ImageOps
sys.path.insert(0, str(Path(__file__).parent)); import dibujos as D
from boceto_emblemas import captura, RAIZ, SAL, TMP
OUT = SAL/"emotes_extra"; OUT.mkdir(exist_ok=True); L = 448; N = D.N; b = D.borde; PARTE = os.environ.get("PARTE", "").split(","); quiero = lambda n: PARTE == [""] or n in PARTE; random.seed(7)
TX = f'font-family="Impact" text-anchor="middle" paint-order="stroke" stroke="{N}" stroke-linejoin="round"'
# ---- piezas
gol = f'<defs><linearGradient id="go" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff7a8"/><stop offset="1" stop-color="#ff9d00"/></linearGradient></defs><text x="100" y="150" font-size="130" textLength="180" lengthAdjust="spacingAndGlyphs" fill="url(#go)" stroke-width="20" {TX}>GOL</text>'
def pent(x, y, r, a=0): return " ".join(f"{x+r*math.cos(math.radians(a+72*k-90)):.1f},{y+r*math.sin(math.radians(a+72*k-90)):.1f}" for k in range(5))
balon = f'<defs><radialGradient id="ba" cx=".35" cy=".3"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#a9b8d6"/></radialGradient><clipPath id="bc"><circle cx="100" cy="100" r="84"/></clipPath></defs><circle cx="100" cy="100" r="86" fill="url(#ba)" {b(12)}/><g clip-path="url(#bc)"><polygon points="{pent(100,100,32)}" fill="#3a2bd8"/>'+"".join(f'<polygon points="{pent(100+84*math.cos(math.radians(72*k-90)),100+84*math.sin(math.radians(72*k-90)),30,36)}" fill="#3a2bd8"/><line x1="{100+32*math.cos(math.radians(72*k-90)):.0f}" y1="{100+32*math.sin(math.radians(72*k-90)):.0f}" x2="{100+62*math.cos(math.radians(72*k-90)):.0f}" y2="{100+62*math.sin(math.radians(72*k-90)):.0f}" stroke="{N}" stroke-width="5"/>' for k in range(5))+"</g>"
MP = "M52 50 H148 C176 50 186 84 190 122 C193 152 168 160 152 138 L138 118 H62 L48 138 C32 160 7 152 10 122 C14 84 24 50 52 50Z"
def mando(lado):
    z = "0 0 L 104 0 88 40 110 76 92 112 106 200 0 200Z" if lado < 0 else "200 0 L 104 0 88 40 110 76 92 112 106 200 200 200Z"
    return f'<defs><linearGradient id="ma{lado}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#9aa6c4"/></linearGradient><clipPath id="mc{lado}"><path d="M{z}"/></clipPath></defs><g clip-path="url(#mc{lado})"><path d="{MP}" fill="url(#ma{lado})" {b(10)}/><path d="M50 72 V100 M36 86 H64" stroke="{N}" stroke-width="12"/><circle cx="150" cy="74" r="7" fill="#ffc928"/><circle cx="150" cy="98" r="7" fill="#22d37a"/><circle cx="138" cy="86" r="7" fill="#1b96ff"/><circle cx="162" cy="86" r="7" fill="#ff3355"/><circle cx="78" cy="106" r="13" fill="#2a2740" {b(4)}/><circle cx="122" cy="106" r="13" fill="#2a2740" {b(4)}/><rect x="82" y="60" width="36" height="20" rx="5" fill="#6a2bff" {b(4)}/></g><path d="M104 46 L92 62 L108 82 L94 116" fill="none" stroke="{N}" stroke-width="5"/>'
def sirena(c): return f'<defs><linearGradient id="si{c[1:]}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="{c}"/><stop offset="1" stop-color="{D.mez(c,"#000000",.5)}"/></linearGradient></defs><path d="M52 150 V104 C52 68 74 52 100 52 C126 52 148 68 148 104 V150Z" fill="url(#si{c[1:]})" {b(10)}/><path d="M70 104 C70 84 80 72 94 70" stroke="#fff" stroke-width="9" fill="none" stroke-linecap="round"/><rect x="34" y="146" width="132" height="30" rx="10" fill="#4b566c" {b(10)}/><rect x="42" y="151" width="116" height="7" rx="3" fill="#aab6c9"/>'
casco = f'<path d="M30 120 C22 10 178 10 170 120" fill="none" stroke="{N}" stroke-width="26"/><path d="M30 120 C22 10 178 10 170 120" fill="none" stroke="#963cff" stroke-width="14"/>'+"".join(f'<rect x="{x}" y="88" width="34" height="66" rx="15" fill="#00beff" {b(8)}/><rect x="{x+7}" y="98" width="9" height="40" rx="4" fill="#d9f5ff"/>' for x in (8, 158))
nota = f'<path d="M70 150 V50 L150 34 V130" fill="none" stroke="#00e5ff" stroke-width="16"/><ellipse cx="52" cy="152" rx="26" ry="19" fill="#00e5ff"/><ellipse cx="132" cy="132" rx="26" ry="19" fill="#00e5ff"/>'
LLV = "M42 92 V44 C31 38 27 26 33 13 L43 24 H57 L67 13 C73 26 69 38 58 44 V92 Q50 100 42 92Z"
def llave(c1, c2, c3): return f'<defs><linearGradient id="ll{c2[1:]}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c1}"/><stop offset=".5" stop-color="{c2}"/><stop offset="1" stop-color="{c3}"/></linearGradient></defs><g transform="rotate(40 100 100) translate(-4 -6) scale(2.06)"><path d="{LLV}" fill="url(#ll{c2[1:]})" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><path d="M47 48 V88" stroke="#fff" stroke-width="3" opacity=".8" stroke-linecap="round"/></g>'
gafas = f'<path d="M6 70 H194 V88 H184 C184 126 120 130 112 92 H88 C80 130 16 126 16 88 H6Z" fill="{N}" stroke="#fff" stroke-width="5"/><path d="M30 84 L52 84 L36 108Z M126 84 L148 84 L132 108Z" fill="#00e5ff"/>'
moneda = f'<circle cx="100" cy="100" r="80" fill="#ffb400" {b(14)}/><circle cx="100" cy="100" r="58" fill="#ffe47a" stroke="#d98e00" stroke-width="8"/><polygon points="{" ".join(f"{100+30*math.cos(math.radians(60*k)):.0f},{100+30*math.sin(math.radians(60*k)):.0f}" for k in range(6))}" fill="#d98e00"/><circle cx="100" cy="100" r="13" fill="#ffe47a"/>'
rayos = "".join(f'<path d="M100 100 L{100+97*math.cos(math.radians(a-8)):.0f} {100+97*math.sin(math.radians(a-8)):.0f} L{100+97*math.cos(math.radians(a+8)):.0f} {100+97*math.sin(math.radians(a+8)):.0f}Z" fill="#ffd94a"/>' for a in range(0, 360, 30))
halo = f'<ellipse cx="100" cy="100" rx="82" ry="26" fill="none" stroke="{N}" stroke-width="28"/><ellipse cx="100" cy="100" rx="82" ry="26" fill="none" stroke="#ffe24a" stroke-width="15"/><path d="M36 88 Q60 78 96 77" stroke="#fff" stroke-width="5" fill="none"/>'
fuego = f'<g transform="translate(100 196) rotate(90) scale(1.28 2.3) translate(0 31)">{D.llama(5, 1.25)}</g>'
CP = D.CAR[1]["b"]
def pinata(lado=0):
    """Coche de papel: tiras de flecos. lado -1/1 = mitad rota."""
    cols = ["#ff2f8e", "#ffc928", "#00c8ff", "#7dff5a", "#b13dff"]; z = {0: "M-20 -140 H200 V20 H-20Z", -1: "M-20 -140 H84 L74 -70 L96 -52 L78 -30 L90 20 H-20Z", 1: "M200 -140 H84 L74 -70 L96 -52 L78 -30 L90 20 H200Z"}[lado]
    filas = "".join(f'<path d="M-10 {y} H190 V{y+15} '+" ".join(f"L{x} {y+(23 if k % 2 else 15)}" for k, x in enumerate(range(184, -16, -6)))+f'Z" fill="{cols[j % 5]}"/>' for j, y in reversed(list(enumerate(range(-92, 0, 15)))))
    return f'<defs><clipPath id="p{lado}"><path d="{CP}"/></clipPath><clipPath id="q{lado}"><path d="{z}"/></clipPath></defs><g transform="translate(16 150)" clip-path="url(#q{lado})"><path d="{CP}" fill="none" {b(16)}/><g clip-path="url(#p{lado})"><rect x="-10" y="-100" width="200" height="110" fill="#ff2f8e"/>{filas}<path d="M30 -54 L44 -75 H62 V-54Z M68 -75 H87 Q92 -75 96 -70 L110 -54 H68Z" fill="#fff" stroke="{N}" stroke-width="4"/></g>'+"".join(f'<circle cx="{x}" cy="-12" r="22" fill="#ffc928" {b(8)}/><circle cx="{x}" cy="-12" r="11" fill="#ff2f8e"/>' for x in (38, 130))+"</g>"
PIE = dict(gol=gol, balon=balon, ma=mando(-1), mb=mando(1), roja=sirena("#ff2540"), azul=sirena("#1b78ff"), casco=casco, nota=nota, llave=llave("#fff3a0", "#ffb400", "#a35a00"), acero=llave("#ffffff", "#aab6c9", "#566178"),
  gafas=gafas, moneda=moneda, rayos=rayos, halo=halo, fuego=fuego, corona=D.corona(100, 100, 2.6), pin=pinata(), pa=pinata(-1), pb=pinata(1),
  c1=f'<g transform="translate(30 105) scale(.66)">{D.coche(5, .7)}</g>'.replace('scale(.66)', 'translate(38 20) scale(.66)'), c2=f'<g transform="translate(68 125) scale(.66)">{D.coche(5, .95)}</g>', c3=f'<g transform="translate(68 125) scale(.66)">{D.coche(5, 1.2)}</g>')
PIE["c1"] = f'<g transform="translate(68 125) scale(.66)">{D.coche(5, .7)}</g>'
ks = list(PIE); F0 = TMP/"piezas.png"
if quiero("piezas") or not F0.exists(): captura("<div style='display:flex;flex-wrap:wrap;width:2688px'>"+"".join(D.svg(PIE[k], t=L) for k in ks)+"</div>", "piezas", 2688, L*((len(ks)+5)//6))
if PARTE == ["piezas"]: sys.exit()
H = Image.open(F0).convert("RGBA")
P = {k: (lambda im: im.crop(im.getbbox()))(H.crop(((j % 6)*L, j//6*L, (j % 6+1)*L, (j//6+1)*L))) for j, k in enumerate(ks)}
P["ceja"] = Image.open(TMP/"ceja.png"); P["apolo"] = Image.open(TMP/"apolo.png"); g = Image.open(SAL.parent/"logo_C_pegatina.png").convert("RGBA"); P["guino"] = g.crop(g.getbbox())

def nuevo(): return Image.new("RGBA", (L, L), (0, 0, 0, 0))
def pon(c, k, x, y, w=None, h=None, rot=0, a=1.0):
    """Pega la pieza k centrada en x,y."""
    im = P[k] if isinstance(k, str) else k; r = (w/im.width) if w is not None else h/im.height
    if r*im.width < 2: return
    im = im.resize((max(2, round(im.width*r)), max(2, round(im.height*r))), Image.LANCZOS)
    if rot: im = im.rotate(rot, Image.BICUBIC, expand=True)
    if a < 1: im.putalpha(im.split()[3].point(lambda v: int(v*a)))
    t = nuevo(); t.paste(im, (round(x-im.width/2), round(y-im.height/2))); c.alpha_composite(t)
def pega(im, g=9):
    a = im.split()[3].point(lambda v: 255 if v > 100 else 0).filter(ImageFilter.MaxFilter(2*g+1)).filter(ImageFilter.GaussianBlur(1.5)).point(lambda v: max(0, min(255, (v-90)*4)))
    o = Image.new("RGBA", im.size, (255, 255, 255, 0)); o.putalpha(a); o.alpha_composite(im); return o
def gif(frames, ruta, ms, lado=224):
    pal = []
    for f in frames:
        f = f.resize((lado, lado), Image.LANCZOS); m = f.split()[3].point(lambda v: 255 if v >= 128 else 0)
        base = Image.new("RGB", f.size, (255, 255, 255)); base.paste(f, mask=f.split()[3]); q = base.quantize(127, method=Image.MEDIANCUT, dither=Image.NONE); q.paste(127, mask=ImageChops.invert(m)); pal.append(q)
    pal[0].save(ruta, save_all=True, append_images=pal[1:], duration=ms, loop=0, transparency=127, disposal=2, optimize=False)
    return ruta.stat().st_size/1024
def sal(t): return 1-(1-t)**3                # entra rapido y frena
def rebote(t): return 1+2.3*(t-1)**3+1.3*(t-1)**2   # se pasa y vuelve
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
