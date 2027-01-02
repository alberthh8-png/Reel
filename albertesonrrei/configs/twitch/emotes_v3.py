#!/usr/bin/env python3
"""Diez emotes fijos (32 a 41): cara de Albert o Apolo y una palabra corta. Sin IA.
Uso: python .../emotes_v3.py CARPETA_TEMPORAL   (la misma que emotes_v2.py, que deja piezas.png, piezas2.png y frente.png)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from piezas import *
OUT = SAL/"emotes_v3"; OUT.mkdir(exist_ok=True)
for j, k in enumerate("ja lag eh vamos fuera crack gorro casq silb tarj lagr cad girar".split()):
    im = Image.open(TMP/"piezas2.png").convert("RGBA").crop((j % 5*L, j//5*L, j % 5*L+L, j//5*L+L)); P[k] = im.crop(im.getbbox())
P["frente"] = Image.open(TMP/"frente.png")
def txt(t, c1, c2, tam, ancho):
    i = "x"+c1[1:]+c2[1:]; return f'<defs><linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><text x="100" y="142" font-size="{tam}" textLength="{ancho}" lengthAdjust="spacingAndGlyphs" fill="url(#{i})" stroke-width="18" {TX}>{t}</text>'
guante = f'<path d="M52 186V150C30 138 18 112 14 88C12 74 30 70 36 84L46 104V34C46 18 68 18 68 34V84V22C68 6 92 6 92 22V82V26C92 10 116 10 116 26V86V42C116 28 138 28 138 42V112C140 92 170 84 172 100C174 122 158 146 136 160V186Z" fill="#35e06a" {b(12)}/><path d="M50 166H138" stroke="#fff" stroke-width="14"/><path d="M68 84V104M92 82V104M116 86V104" stroke="{N}" stroke-width="6" stroke-linecap="round"/><path d="M60 122H126V146H60Z" fill="#fff" opacity=".85"/>'
cora = f'<defs><linearGradient id="co" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff8fb0"/><stop offset="1" stop-color="#ff1350"/></linearGradient></defs><path d="M100 182C40 136 14 104 14 68C14 38 38 22 60 22C80 22 92 32 100 46C108 32 120 22 140 22C162 22 186 38 186 68C186 104 160 136 100 182Z" fill="url(#co)" {b(13)}/><path d="M42 72C42 56 52 48 64 48" stroke="#fff" stroke-width="12" fill="none" stroke-linecap="round"/>'
P3 = dict(hola=txt("HOLA", "#ffffff", "#8fdcff", 92, 180), gg=txt("GG", "#d6ff8a", "#1fc93c", 130, 130), nidios=txt("NI DIOS", "#ffffff", "#8effb0", 78, 190), ojo=txt("OJO", "#fff7a8", "#ff9d00", 112, 170), malo=txt("MALO", "#ffd0d0", "#ff2b45", 90, 182), casi=txt("CASI", "#e6fbff", "#25aaff", 92, 178),
  calma=txt("CALMA", "#f0d9ff", "#9a4dff", 80, 188), ez=txt("EZ", "#fff7a8", "#ff9d00", 130, 120), z1=txt("Z", "#ffffff", "#8fb4ff", 130, 80), guante=guante, cora=cora)
ks3 = list(P3); H3 = captura("<div style='display:flex;flex-wrap:wrap;width:2688px'>"+"".join(D.svg(P3[k], t=L) for k in ks3)+"</div>", "piezas3", 2688, L*2)
for j, k in enumerate(ks3): im = H3.crop((j % 6*L, j//6*L, j % 6*L+L, j//6*L+L)); P[k] = im.crop(im.getbbox())
def hola(c): pon(c, "frente", 224, 196, h=372, rot=5); pon(c, "hola", 224, 372, w=396, rot=-4)
def gg(c): pon(c, "ceja", 236, 196, h=376); pon(c, "gg", 224, 356, w=300, rot=-5)
def nidios(c): pon(c, "apolo", 224, 196, h=330); pon(c, "guante", 72, 212, h=210, rot=14); pon(c, ImageOps.mirror(P["guante"]), 378, 212, h=210, rot=-14); pon(c, "nidios", 224, 376, w=424)
def ojo(c):
    f = Image.new("RGBA", (L, L), (255, 176, 0, 255)); pon(f, "apolo", 216, 356, h=860); m = Image.new("L", (L, L), 0); ImageDraw.Draw(m).rounded_rectangle((26, 40, 422, 300), 62, fill=255)
    ImageDraw.Draw(c).rounded_rectangle((12, 26, 436, 314), 74, fill=N); c.paste(f, (0, 0), m); pon(c, "ojo", 224, 342, w=350)
def malo(c): pon(c, "apolo", 224, 190, h=362, rot=4); pon(c, "malo", 224, 372, w=404, rot=3)
def casi(c): pon(c, "guino", 224, 196, h=380, rot=-5); pon(c, "lagr", 96, 214, h=92, rot=10); pon(c, "casi", 224, 374, w=386, rot=4)
def calma(c): pon(c, "ceja", 228, 196, h=376, rot=3); pon(c, "gafas", 243, 184, w=206, rot=4); pon(c, "calma", 224, 376, w=414)
def ez(c): pon(c, "guino", 224, 200, h=392, rot=6); pon(c, "gafas", 229, 190, w=258, rot=3); pon(c, "ez", 322, 356, w=226, rot=-8)
def zzz(c): pon(c, "apolo", 196, 262, h=356, rot=12); pon(c, "z1", 300, 120, h=92, rot=-6); pon(c, "z1", 360, 82, h=118, rot=8); pon(c, "z1", 246, 66, h=70, rot=-14)
def amor(c): pon(c, "guino", 224, 220, h=400); pon(c, "cora", 84, 330, w=168, rot=14); pon(c, "cora", 372, 106, w=120, rot=-16); pon(c, "cora", 378, 356, w=130, rot=-12)
EM = [("32_hola", hola, "32 Hola", "Al entrar"), ("33_gg", gg, "33 GG", "Fin de partida"), ("34_ni_dios", nidios, "34 Ni Dios", "Paradón"), ("35_ojo", ojo, "35 Ojo", "Se viene algo"), ("36_malo", malo, "36 Malo", "Fallo ridículo"),
      ("37_casi", casi, "37 Casi", "Nunca llegaré a Diamante"), ("38_calma", calma, "38 Calma", "Cuando te enfadas"), ("39_ez", ez, "39 EZ", "Victoria fácil"), ("40_zzz", zzz, "40 Zzz", "Partida aburrida"), ("41_amor", amor, "41 Amor", "Gracias y cariño")]
F = lambda t: ImageFont.truetype(str(RAIZ/"fonts/Inter-ExtraBold.otf"), t); G = (165, 165, 180); o = Image.new("RGB", (1200, 790), (24, 24, 27)); d = ImageDraw.Draw(o)
def item(im, x, y, t, a): m = im.resize((150, 150), Image.LANCZOS); o.paste(m, (x, y), m); q = im.resize((28, 28), Image.LANCZOS); o.paste(q, (x+158, y+61), q); d.text((x, y+157), t, font=F(16), fill="white"); d.text((x, y+178), a, font=F(12), fill=G)
d.text((40, 16), "EMOTES FIJOS NUEVOS", font=F(24), fill="white")
for j, (n, f, t, a) in enumerate(EM):
    c = nuevo(); f(c); im = pega(c); im.save(OUT/f"{n}.png", optimize=True); [im.resize((t2, t2), Image.LANCZOS).save(OUT/f"{n}_{t2}.png", optimize=True) for t2 in (112, 56, 28)]; item(im, 40+j % 5*230, 56+j//5*236, t, a)
d.text((40, 536), "YA ELEGIDOS", font=F(24), fill="white")
for j, (r, t, a) in enumerate(((SAL/"emotes_v2/23_lag_fijo.png", "23 Lag", "Animado"), (SAL/"emotes_v2/24_eh_fijo.png", "24 ¿Eh?", "Animado"), (SAL/"emotes_v2/27_crack.png", "27 Crack", "Sub de nivel 2"), (SAL/"emotes_v2/20_rey_apolo.png", "20 Rey Apolo", "Bits"), (SAL/"puntos/2a_albertin_oro.png", "Albertines", "Puntos del canal"))): item(Image.open(r), 40+j*230, 574, t, a)
o.save(SAL/"boceto_emotes_v3.jpg", quality=92)
