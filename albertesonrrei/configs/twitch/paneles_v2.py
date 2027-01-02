#!/usr/bin/env python3
"""Paneles con escenas (sin iconos sueltos) e icono de los puntos del canal. Borrador, sin IA.
Uso: python .../paneles_v2.py CARPETA_TEMPORAL   (antes, emotes_extra.py con PARTE=piezas en la misma carpeta)"""
import math, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
sys.path.insert(0, str(Path(__file__).parent)); import dibujos as D
from boceto_emblemas import captura, RAIZ, SAL, TMP
M = SAL.parent; N = D.N; b = D.borde
ban = Image.open(M/"banner_youtube.jpg").convert("RGB")
ban.crop((0, 400, 620, 850)).save(TMP/"f_monte.jpg", quality=92); ban.crop((1950, 400, 2560, 850)).save(TMP/"f_ciudad.jpg", quality=92)
# pieza suelta desde la hoja de piezas (mismo orden que emotes_extra.py)
ks = "gol balon ma mb roja azul casco nota llave acero gafas moneda rayos halo fuego corona pin pa pb c1 c2 c3".split(); H = Image.open(TMP/"piezas.png"); L = 448
for j, k in enumerate(ks): im = H.crop((j % 6*L, j//6*L, (j % 6+1)*L, (j//6+1)*L)); im.crop(im.getbbox()).save(TMP/f"z_{k}.png")
COPA = f'<defs><linearGradient id="cu" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff8c4"/><stop offset=".5" stop-color="#ffb400"/><stop offset="1" stop-color="#9a4f00"/></linearGradient></defs><path d="M52 40C8 34 12 100 66 102M148 40C192 34 188 100 134 102" fill="none" stroke="{N}" stroke-width="28"/><path d="M52 40C8 34 12 100 66 102M148 40C192 34 188 100 134 102" fill="none" stroke="url(#cu)" stroke-width="13"/><path d="M48 16H152V68C152 108 124 124 100 124S48 108 48 68Z" fill="url(#cu)" {b(9)}/><path d="M88 120H112V152H88Z" fill="#b86a00" {b(9)}/><rect x="56" y="150" width="88" height="34" rx="7" fill="#6a2bff" {b(9)}/><path d="M66 32V70C66 86 74 98 84 104" stroke="#fff" stroke-width="9" fill="none" opacity=".8" stroke-linecap="round"/><path transform="translate(76 42) scale(.5)" d="M42 92 V44 C31 38 27 26 33 13 L43 24 H57 L67 13 C73 26 69 38 58 44 V92 Q50 100 42 92Z" fill="{N}"/>'
CLAQ = f'<defs><linearGradient id="cq" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff6a86"/><stop offset="1" stop-color="#b3002d"/></linearGradient></defs><rect x="14" y="78" width="172" height="108" rx="12" fill="url(#cq)" {b(10)}/><path d="M12 62L170 14L182 50L24 98Z" fill="#fff" {b(10)}/><path d="M44 52L64 86M84 40L104 74M124 28L144 62" stroke="{N}" stroke-width="16"/><path d="M82 108V160L128 134Z" fill="#fff"/>'
BOC = f'<path d="M10 22H150V104H70L36 136V104H10Z" fill="#00beff" {b(10)}/><path d="M66 76H190V152H172V180L140 152H66Z" fill="#963cff" {b(10)}/><circle cx="98" cy="114" r="10" fill="#fff"/><circle cx="128" cy="114" r="10" fill="#fff"/><circle cx="158" cy="114" r="10" fill="#fff"/>'
def s(c, st): return f'<div style="position:absolute;{st}">{D.svg(c, t="100%")}</div>'.replace('height="100%"', "")
def i(n, st): return f'<img src="{n}" style="position:absolute;{st}">'
def av(c, st): return f'<div style="position:absolute;{st}"><svg viewBox="-75 -62 325 325" style="width:100%;display:block">{c}</svg></div>'
def luces(a, c): return f'<div style="position:absolute;inset:0;background:radial-gradient(circle at {a},{c},transparent 62%)"></div>'
def rayas(x, y, c): return f'<div style="position:absolute;inset:-60px;background:repeating-conic-gradient(from 0deg at {x} {y},{c} 0 7deg,transparent 7deg 20deg);opacity:.33"></div>'
g1 = Image.open(M/"logo_C_pegatina.png").convert("RGBA"); g1 = g1.crop(g1.getbbox()); g1.thumbnail((420, 420), Image.LANCZOS); g1.save(TMP/"guino_s.png"); U = "guino_s.png"  # pequeño: el grande no llegaba a cargar
mon = lambda l: "".join(i("z_moneda.png", f"left:{x}px;top:{y}px;width:{w}px;transform:rotate({r}deg);filter:blur({bl}px)") for x, y, w, r, bl in l)
P = [
 ("¿QUIÉN SOY?", "f_monte.jpg", luces("50% 60%", "#963cff99")+i("duo.png", "height:212px;left:26px;top:8px")),
 ("HORARIO", "f_ciudad.jpg", luces("70% 30%", "#ff3fa088")+"<div class=neon>23:00</div><div class=dias>VIE · SÁB · DOM</div>"+i("z_c2.png", "width:205px;left:-22px;top:88px;transform:rotate(-8deg)")),
 ("TORNEOS", "", "<div style='position:absolute;inset:0;background:linear-gradient(105deg,#0a49d6 50%,#ff6a00 50%)'></div>"+rayas("50%", "45%", "#fff")+av("<g transform='translate(8 142) scale(.98) rotate(-14)'>"+D.coche(4)+"</g>", "width:215px;left:-58px;top:-12px")+av(D.coche(2).join(["<g transform='translate(192 142) scale(-.98 .98) rotate(-14)'>", "</g>"]), "width:215px;left:160px;top:-12px")+s(COPA, "width:124px;left:96px;top:6px")),
 ("NORMAS", "f_ciudad.jpg", "<div style='position:absolute;inset:0;background:linear-gradient(90deg,#ff2540bb,#14103888 45%,#1b78ffcc)'></div>"+i("z_roja.png", "width:86px;left:10px;top:66px")+i("z_azul.png", "width:86px;right:10px;top:66px")+i("apolo.png", "height:178px;left:78px;top:6px")+i("z_gafas.png", "width:84px;left:125px;top:53px;transform:rotate(4deg)")),
 ("DISCORD", "f_monte.jpg", luces("30% 50%", "#5b6cffcc")+i("ceja.png", "height:176px;left:14px;top:10px")+s(BOC, "width:140px;left:166px;top:8px")),
 ("CLIPS Y VÍDEOS", "", "<div style='position:absolute;inset:0;background:linear-gradient(120deg,#2b0a6b,#e0115f)'></div>"+rayas("62%", "50%", "#ffc928")+s(CLAQ, "width:158px;left:8px;top:4px;transform:rotate(-9deg)")+i(U, "height:172px;left:158px;top:-4px;transform:rotate(9deg)")),
 ("TIENDA DE PUNTOS", "", "<div style='position:absolute;inset:0;background:linear-gradient(120deg,#062a6e,#6a1bd6)'></div>"+luces("50% 50%", "#35c0ffaa")+av(D.escudo_cristal(2), "width:170px;left:-26px;top:10px")+av(D.escudo_cristal(4), "width:170px;right:-26px;top:10px")+av(D.escudo_cristal(5), "width:232px;left:44px;top:-22px")+mon(((20, 124, 42, 10, 0), (250, 120, 46, -20, 0), (140, 126, 40, 30, 0)))),
 ("DONACIONES", "", "<div style='position:absolute;inset:0;background:linear-gradient(120deg,#5b2500,#ffae00)'></div>"+rayas("50%", "50%", "#fff6b8")+mon(((8, 8, 54, 20, 1.5), (262, 2, 50, -10, 1.5), (4, 92, 70, -15, 0), (248, 88, 74, 25, 0), (66, 126, 44, 50, 0), (212, 130, 44, 0, 0)))+i((SAL/"emotes_extra/18_forrado.png").as_uri(), "height:172px;left:74px;top:-2px")) ]
css = f"""@font-face{{font-family:I;src:url('{(RAIZ/'fonts/Inter-ExtraBold.otf').as_uri()}')}}@font-face{{font-family:K;src:url('{(RAIZ/'fonts/InterDisplay-BlackItalic.otf').as_uri()}')}}*{{box-sizing:border-box}}
.p{{position:relative;width:320px;height:210px;border-radius:18px;overflow:hidden;background:#12102a center/cover}}.p>img,.p>div{{filter:drop-shadow(0 5px 7px #0008)}}.m{{position:absolute;inset:0;border-radius:18px;padding:4px;background:linear-gradient(120deg,#00beff,#963cff,#ff3fa0);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor}}
.t{{position:absolute;left:12px;right:12px;bottom:12px;height:44px;background:linear-gradient(100deg,#0b0a24f5,#2a0f55f5);border:3px solid #00beff;transform:skewX(-9deg);border-radius:7px;display:flex;align-items:center;justify-content:center;box-shadow:0 0 16px #00beff99}}.t b{{transform:skewX(9deg);font:25px K;color:#fff;letter-spacing:.4px;white-space:nowrap}}
.neon{{position:absolute;right:14px;top:14px;font:68px K;color:#fff;text-shadow:0 0 6px #ff3fa0,0 0 18px #ff3fa0,0 0 34px #ff3fa0}}.dias{{position:absolute;right:16px;top:92px;font:16px I;color:#fff;background:#0b0a24cc;border-radius:6px;padding:4px 9px}}"""
Z = 2  # al doble, para que se vean nitidos
html = f"<style>{css}</style><div style='display:grid;grid-template-columns:repeat(4,320px);gap:0;zoom:{Z}'>"+"".join(f"<div class=p style=\"background-image:url('{f}')\">{c}<div class=t><b>{t}</b></div><div class=m></div></div>" for t, f, c in P)+"</div>"
R = captura(html, "paneles2", 1280*Z, 420*Z)
# ---- icono de puntos
moneda = f'''<defs><linearGradient id="t1" x1="0" y1="0" x2=".7" y2="1"><stop offset="0" stop-color="#fffbd6"/><stop offset=".45" stop-color="#ffb400"/><stop offset="1" stop-color="#8a4300"/></linearGradient></defs>'''
hx = lambda r: [(100+r*math.cos(math.radians(60*k+30)), 100+r*math.sin(math.radians(60*k+30))) for k in range(6)]
bz, q = D.bisel(hx(90), 2, .74, 100, 100); tuerca = bz+D.pol(q, "#ffc42e")+f'<circle cx="100" cy="100" r="40" fill="{N}"/><circle cx="100" cy="100" r="40" fill="none" stroke="#8f4d00" stroke-width="9"/><path d="M68 84 A36 36 0 0 1 100 64" stroke="#fff6b8" stroke-width="7" fill="none" stroke-linecap="round"/>'+D.chispa(52, 48, 22)
gota = f'<defs><linearGradient id="gt" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="#e6fbff"/><stop offset=".45" stop-color="#19b2ff"/><stop offset="1" stop-color="#3a18c9"/></linearGradient></defs><path d="M100 8 C130 58 168 86 168 126 C168 166 138 192 100 192 S32 166 32 126 C32 86 70 58 100 8Z" fill="url(#gt)" {b(11)}/><path d="M58 120 C58 98 72 82 82 66" stroke="#fff" stroke-width="13" fill="none" stroke-linecap="round"/><path transform="translate(60 76) scale(.86)" d="M42 92 V44 C31 38 27 26 33 13 L43 24 H57 L67 13 C73 26 69 38 58 44 V92 Q50 100 42 92Z" fill="#fff" stroke="{N}" stroke-width="6"/>'
mcara = moneda+f'<circle cx="100" cy="100" r="92" fill="url(#t1)" {b(11)}/><circle cx="100" cy="100" r="74" fill="#5a1fd0" stroke="#8f4d00" stroke-width="5"/>'
I = captura("<div style='display:flex'>"+"".join(D.svg(x, t=448) for x in (tuerca, mcara, gota))+"</div>", "puntos", 1344, 448); ic = [I.crop((k*448, 0, k*448+448, 448)) for k in range(3)]
g = ImageOps.contain(Image.open(M/"logo_C_pegatina.png").convert("RGBA").crop(Image.open(M/"logo_C_pegatina.png").getbbox()), (400, 400), Image.LANCZOS); ic[1].alpha_composite(g, ((448-g.width)//2, 24))
(SAL/"puntos").mkdir(exist_ok=True)
for im, n in zip(ic, ("1_tuerca", "2_moneda", "3_gota")):
    for t in (448, 112, 56, 28): im.resize((t, t), Image.LANCZOS).save(SAL/"puntos"/f"{n}{'' if t == 448 else f'_{t}'}.png", optimize=True)
# ---- hoja
F = lambda t: ImageFont.truetype(str(RAIZ/"fonts/Inter-ExtraBold.otf"), t); G = (165, 165, 180); o = Image.new("RGB", (1200, 730), (24, 24, 27)); d = ImageDraw.Draw(o)
d.text((40, 16), "PANELES · con escenas", font=F(24), fill="white")
for k in range(8): im = R.crop((k % 4*640, k//4*420, k % 4*640+640, k//4*420+420)).resize((270, 177), Image.LANCZOS); o.paste(im, (40+k % 4*283, 56+k//4*190), im)
d.text((40, 452), "ICONO DE LOS PUNTOS DEL CANAL", font=F(24), fill="white")
for k, (im, t, a) in enumerate(zip(ic, ("1 · Tuercas", "2 · Albertines", "3 · Gotas"), ("Tuerca de oro", "Moneda con tu cara", "Gota con la llave"))):
    x = 40+k*380; m = im.resize((150, 150), Image.LANCZOS); o.paste(m, (x, 498), m); d.text((x+168, 515), t, font=F(20), fill=(0, 190, 255)); d.text((x+168, 542), a, font=F(13), fill=G)
    d.rounded_rectangle((x+168, 572, x+300, 612), 8, fill=(40, 40, 46)); q = im.resize((24, 24), Image.LANCZOS); o.paste(q, (x+178, 580), q); d.text((x+212, 583), "12.450", font=F(16), fill="white")
d.text((40, 690), "BORRADOR. En el recuadro, cómo se vería debajo del chat.", font=F(14), fill=G); o.save(SAL/"boceto_paneles_v2.jpg", quality=92)
