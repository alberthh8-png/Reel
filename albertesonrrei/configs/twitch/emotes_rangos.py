#!/usr/bin/env python3
"""Emotes elegidos (1, 3, 4, 6 y 7) y boceto de emblemas tipo rango. Sin IA: dibujos de la marca + SVG con Edge.
Uso: python albertesonrrei/configs/twitch/emotes_rangos.py CARPETA_TEMPORAL"""
import os, subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageOps
RAIZ = Path(__file__).resolve().parents[3]; M = RAIZ/"albertesonrrei/marca"; SAL = M/"twitch"; TMP = Path(sys.argv[1]); TMP.mkdir(exist_ok=True)
EDGE = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
FUENTE = str(RAIZ/"fonts/Inter-ExtraBold.otf")
NEG = "#12101f"

def captura(html, nombre, w, h):
    p = TMP/f"{nombre}.html"; p.write_text(html, encoding="utf8"); o = TMP/f"{nombre}.png"
    subprocess.run([EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={TMP/'perfil'}",
                    "--default-background-color=00000000", f"--window-size={w},{h}", f"--screenshot={o}", p.as_uri()], check=True, capture_output=True, timeout=90)
    return Image.open(o).convert("RGBA")
def sin_verde(im):
    import numpy as np
    a = np.array(im.convert("RGB")).astype(int); r, g, b = a[..., 0], a[..., 1], a[..., 2]; mx = np.maximum(r, b)
    exc = np.clip(g-mx, 0, 255); alfa = np.clip(255-exc*1.25, 0, 255); g2 = np.minimum(g, mx)
    return Image.fromarray(np.dstack([r, g2, b, alfa]).astype("uint8"), "RGBA")
def solo(im, pts):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).polygon(pts, fill=255); m = m.filter(ImageFilter.GaussianBlur(1))
    from PIL import ImageChops
    im.putalpha(ImageChops.multiply(im.split()[3], m)); return im.crop(im.getbbox())
def pegatina(im, lado=896, g=22):
    im = im.crop(im.getbbox()); im = ImageOps.contain(im, (lado-2*g-8, lado-2*g-8), Image.LANCZOS)
    c = Image.new("RGBA", (lado, lado), (0, 0, 0, 0)); c.alpha_composite(im, ((lado-im.width)//2, (lado-im.height)//2))
    a = c.split()[3].point(lambda v: 255 if v > 90 else 0).resize((lado//2, lado//2)).filter(ImageFilter.MaxFilter(g//2*2+1)).resize((lado, lado)).filter(ImageFilter.GaussianBlur(3)).point(lambda v: max(0, min(255, (v-100)*5)))
    o = Image.new("RGBA", c.size, (255, 255, 255, 0)); o.putalpha(a); o.alpha_composite(c); return o

duo = Image.open(M/"albert_apolo_dibujo.jpg")
k = 1000/600
ceja = solo(sin_verde(duo.crop((560, 20, 1560, 960))), [(x*k, y*k) for x, y in ((40, 0), (475, 0), (475, 222), (448, 238), (443, 290), (408, 343), (374, 346), (370, 440), (300, 475), (205, 475), (184, 425), (166, 378), (140, 322), (118, 240), (40, 200))])
ceja.save(TMP/"ceja.png")
apolo = solo(sin_verde(duo.crop((1480, 180, 2300, 900))), [(20, 0), (819, 0), (819, 330), (660, 400), (640, 719), (115, 719), (150, 400), (20, 330)]); apolo.save(TMP/"apolo.png")

def svg(c, vb="0 0 100 100", t=896): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{t}" height="{t}" viewBox="{vb}">{c}</svg>'
TXT = f'font-family="Impact" text-anchor="middle" paint-order="stroke" stroke="{NEG}" stroke-linejoin="round"'
fake = f'''<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff27a"/><stop offset="1" stop-color="#ffb300"/></linearGradient></defs>
<image href="ceja.png" x="6" y="0" width="88" height="80"/><text x="50" y="97" font-size="43" textLength="92" lengthAdjust="spacingAndGlyphs" fill="url(#g)" stroke-width="8" {TXT}>FAKE</text>'''
var = f'''<defs><linearGradient id="v" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#00a8ff"/><stop offset="1" stop-color="#6a2bff"/></linearGradient></defs>
<path d="M42 74h16v12h-16z" fill="{NEG}"/><rect x="24" y="83" width="52" height="10" rx="5" fill="{NEG}"/>
<rect x="4" y="10" width="92" height="68" rx="9" fill="{NEG}"/><rect x="9" y="15" width="82" height="58" rx="5" fill="url(#v)"/><path d="M9 15h36L23 73H9z" fill="#fff" opacity=".16"/>
<text x="50" y="63" font-size="50" textLength="72" lengthAdjust="spacingAndGlyphs" fill="#fff" stroke-width="6" {TXT}>VAR</text>'''
ping = f'''<defs><linearGradient id="p" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ff8a6b"/><stop offset="1" stop-color="#ff1f3d"/></linearGradient></defs>
'''+"".join(f'<rect x="{5+i*23.3}" y="{96-h}" width="20" height="{h}" rx="4" fill="{"#ff2b45" if i==0 else "#6d6d83"}" stroke="{NEG}" stroke-width="4"/>' for i, h in enumerate((16, 28, 40, 52)))+f'''
<text x="50" y="52" font-size="56" textLength="88" lengthAdjust="spacingAndGlyphs" fill="url(#p)" stroke-width="9" {TXT}>999</text>'''
h = captura("<body style='margin:0;display:flex'>"+svg(fake)+svg(var)+svg(ping)+"</body>", "emotes", 2688, 896)
guino = Image.open(M/"logo_C_pegatina.png").convert("RGBA"); guino = guino.crop(guino.getbbox()); g0 = Image.new("RGBA", (896, 896), (0, 0, 0, 0)); gg = ImageOps.contain(guino, (884, 884), Image.LANCZOS); g0.alpha_composite(gg, ((896-gg.width)//2, 6))
EM = {"1_guino": g0, "3_apolo": pegatina(apolo), "4_fake": pegatina(h.crop((0, 0, 896, 896))), "6_var": pegatina(h.crop((896, 0, 1792, 896))), "7_ping": pegatina(h.crop((1792, 0, 2688, 896)))}
(SAL/"emotes").mkdir(parents=True, exist_ok=True)
for n, im in EM.items():
    for t in (896, 112, 56, 28): im.resize((t, t), Image.LANCZOS).save(SAL/"emotes"/f"{n}{'' if t == 896 else '_'+str(t)}.png", optimize=True)

# ---- rangos
COL = [("#f0b27a", "#9a5426", "#5a2c10"), ("#ffffff", "#9fabbd", "#525c70"), ("#fff3a0", "#f2a900", "#8a5200"), ("#c9fff2", "#1fc9a8", "#0a6a60"), ("#d2f3ff", "#1f9dff", "#0b3f9c"), ("#ffd6ff", "#a63cff", "#3f0f9e")]
NOM = ["Aprendiz", "Peón", "Oficial", "Maestro", "Élite", "Leyenda"]
def grad(i, id): a, b, c = COL[i]; return f'<linearGradient id="{id}" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".5" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
def st(w=4): return f'stroke="{NEG}" stroke-width="{w}" stroke-linejoin="round"'
def espejo(s): return s+f'<g transform="translate(100 0) scale(-1 1)">{s}</g>'
def alas(i, n):
    pl = ["M26 40 L2 30 L10 46 L5 48 L14 60 L28 66Z", "M26 34 L-4 14 L4 33 L-4 32 L6 48 L0 49 L12 64 L28 70Z", "M26 30 L-10 0 L-3 20 L-11 19 L0 37 L-7 38 L6 54 L1 57 L14 70 L28 74Z"][n-1]
    return espejo(f'<path d="{pl}" fill="url(#w{i})" {st()}/>')
LL = "M42 92 V44 C31 38 27 26 33 13 L43 24 H57 L67 13 C73 26 69 38 58 44 V92 Q50 100 42 92Z"
def llave(g, tf, w=6): return f'<path d="{LL}" fill="{g}" transform="{tf}" {st(w)}/>'
def corona(y=0, s=1, c="#ffc928"): return f'<path transform="translate(50 {y}) scale({s})" d="M-20 16 L-25 -6 L-11 4 L0 -12 L11 4 L25 -6 L20 16Z" fill="{c}" {st()}/><circle cx="50" cy="{y+8*s}" r="{3.4*s}" fill="#ff3355"/>'
ESC = "M50 16 L80 25 V50 C80 70 66 82 50 92 C34 82 20 70 20 50 V25Z"; ESI = "M50 25 L72 32 V50 C72 65 62 74 50 82 C38 74 28 65 28 50 V32Z"
def escudos(i):
    d = f'<defs>{grad(i, f"a{i}")}{grad(i, f"w{i}")}</defs>'; s = ""
    if i >= 2: s += alas(i, min(i-1, 3))
    if i >= 1: s += "".join(llave("#c8d0de", f"translate(50 52) rotate({r}) scale(1.22) translate(-50 -50)") for r in ((-42, 42)))
    s += f'<path d="{ESC}" fill="url(#a{i})" {st(5)}/><path d="{ESI}" fill="#1b1736" stroke="{COL[i][0]}" stroke-width="2"/>'
    s += f'<g fill="url(#a{i})">'+"".join(f'<path d="M34 {y} L50 {y-11} L66 {y} V{y+9} L50 {y-2} L34 {y+9}Z"/>' for y in ([56], [50, 64], [44, 57, 70], [44, 57, 70])[min(i, 3)])+"</g>" if i < 4 else f'<path d="M38 38H62L70 49 50 74 30 49Z" fill="url(#a{i})" stroke="#fff" stroke-width="2"/><path d="M38 38 50 49 62 38M30 49H70M50 49V74" stroke="#fff" stroke-width="1.6" fill="none"/>'
    if i == 5: s += corona(8, .95)
    return d+s
HEX = lambda r: " ".join(f"{50+r*c:.1f},{52+r*s:.1f}" for c, s in ((1, 0), (.5, .866), (-.5, .866), (-1, 0), (-.5, -.866), (.5, -.866)))
def tuercas(i):
    d = f'<defs>{grad(i, f"a{i}")}{grad(i, f"w{i}")}<radialGradient id="o{i}"><stop offset="0" stop-color="#fff"/><stop offset=".45" stop-color="{COL[i][1]}"/><stop offset="1" stop-color="{COL[i][2]}"/></radialGradient></defs>'; s = ""
    if i >= 3: s += alas(i, i-2)
    if i >= 1:
        for a in {1: (90, ), 2: (0, 180), 3: (0, 180), 4: (0, 180, 45, -45), 5: (0, 180, 40, -40)}[i]:
            s += f'<path transform="rotate({a} 50 52)" d="M40 26 L50 {-2 if a in (0, 180) else 4} L60 26Z" fill="url(#a{i})" {st()}/>' if i > 1 else espejo(f'<path d="M28 42 L6 52 L28 62Z" fill="url(#a{i})" {st()}/>')
    s += f'<polygon points="{HEX(36)}" fill="url(#a{i})" {st(5)}/><polygon points="{HEX(27)}" fill="{COL[i][2]}"/><circle cx="50" cy="52" r="19" fill="url(#o{i})" {st(4)}/>'
    s += f'<path d="M36 46 a16 16 0 0 1 14 -9" stroke="#fff" stroke-width="3.5" fill="none" stroke-linecap="round" opacity=".85"/>'
    if i == 5: s += corona(6, .9)
    return d+s
def calaveras(i):
    a, b, c = COL[i]; ojo = ["#12101f", "#12101f", "#12101f", "#2bffd0", "#35c8ff", "#ff4df0"][i]
    d = f'<defs>{grad(i, f"a{i}")}<linearGradient id="f{i}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient></defs>'; s = ""
    if i >= 4: s += f'<path d="M50 96 C10 98 -6 70 4 42 C8 52 14 54 16 50 C10 30 20 12 30 -4 C32 10 38 12 42 8 C44 0 48 -4 52 -8 C54 4 60 8 64 6 C68 2 70 -2 70 -6 C84 12 90 30 84 50 C88 54 94 50 96 42 C106 70 90 98 50 96Z" fill="url(#f{i})" {st()}/>'
    if i >= 2: s += "".join(llave(f"url(#a{i})" if i > 2 else "#c8d0de", f"translate(50 56) rotate({r}) scale(1.28) translate(-50 -50)") for r in (-50, 50))
    s += f'<path d="M50 18 C29 18 19 32 19 48 C19 59 24 64 30 68 V82 H70 V68 C76 64 81 59 81 48 C81 32 71 18 50 18Z" fill="{"#f4f1e6" if i < 3 else a}" {st(5)}/>'
    s += f'<ellipse cx="37" cy="52" rx="9" ry="10" fill="{NEG}"/><ellipse cx="63" cy="52" rx="9" ry="10" fill="{NEG}"/>'+(f'<circle cx="37" cy="53" r="5.5" fill="{ojo}"/><circle cx="63" cy="53" r="5.5" fill="{ojo}"/>' if i >= 3 else "")
    s += f'<path d="M50 60 L45 69 H55Z" fill="{NEG}"/><path d="M42 74V82M50 74V82M58 74V82" stroke="{NEG}" stroke-width="3.5"/>'
    if i >= 1 and i < 5: s += f'<path d="M20 40 C20 20 34 12 50 12 C66 12 80 20 80 40Z" fill="url(#a{i})" {st(5)}/><path d="M40 32 H84 Q104 33 103 45 Q72 38 40 43Z" fill="{c}" {st(4)}/>'
    if i == 5: s += corona(14, 1.25)
    return d+s
EST = [("1 · Escudos de taller", "Galones, llaves cruzadas,\nalas y corona", escudos), ("2 · Núcleos de tuerca", "Una tuerca que se va\ncargando de energía", tuercas), ("3 · Calaveras fontaneras", "Gorra de currante, ojos\nencendidos y fuego", calaveras)]
T = 432
html = "<body style='margin:0'>"+"".join("<div style='display:flex'>"+"".join(svg(fn(i), "-14 -14 128 128", T) for i in range(6))+"</div>" for _, _, fn in EST)+"</body>"
R = captura(html, "rangos", T*6, T*3)
W, H = 1200, 900; o = Image.new("RGB", (W, H), (24, 24, 27)); d = ImageDraw.Draw(o); f = lambda t: ImageFont.truetype(FUENTE, t)
d.text((40, 22), "TUS 5 EMOTES", font=f(26), fill="white"); d.text((40, 56), "Al lado, el tamaño real en el chat.", font=f(15), fill=(165, 165, 180))
for j, (n, im) in enumerate(EM.items()):
    x = 40+j*228
    for t, dx, dy in ((128, 0, 0), (28, 142, 50)): m = im.resize((t, t), Image.LANCZOS); o.paste(m, (x+dx, 88+dy), m)
d.text((40, 244), "BOCETO · EMBLEMAS TIPO RANGO", font=f(26), fill="white"); d.text((40, 278), "Abajo, el tamaño real junto al nombre en el chat (18 px).", font=f(15), fill=(165, 165, 180))
for i, (n, m) in enumerate(zip(NOM, (1, 2, 3, 6, 9, 12))): d.text((370+i*142, 322), f"{n}", font=f(16), fill="white", anchor="mm"); d.text((370+i*142, 342), f"{m} {'mes' if m == 1 else 'meses'}", font=f(13), fill=(165, 165, 180), anchor="mm")
for r, (n, t, _) in enumerate(EST):
    y = 362+r*178; d.text((40, y+36), n, font=f(19), fill=(0, 190, 255)); d.multiline_text((40, y+66), t, font=f(14), fill=(215, 215, 225), spacing=4)
    for i in range(6):
        im = R.crop((i*T, r*T, (i+1)*T, (r+1)*T)); x = 370+i*142
        m = im.resize((130, 130), Image.LANCZOS); o.paste(m, (x-65, y), m)
        b = im.crop(im.getbbox()); q = ImageOps.contain(b, (18, 18), Image.LANCZOS); o.paste(q, (x-q.width//2, y+138), q)
o.save(SAL/"boceto_rangos.jpg", quality=92)
