#!/usr/bin/env python3
"""Paneles de neon elaborados: escena de varios tubos, marco, pared de ladrillo y reflejo en el suelo mojado. 320x200 (se dibujan al doble).
Uso: python .../paneles_neon.py CARPETA_TEMPORAL [final]   ('final' saca los 8 archivos a LISTO_PARA_SUBIR/7_paneles)"""
import math, random, sys
from PIL import Image, ImageDraw, ImageFont
from boceto_emblemas import captura, RAIZ, SAL
W, H, SU = 320, 200, 166   # SU = donde empieza el suelo
CI, RO, AM, VE, MO, AZ, RJ, BL = "#00e1ff", "#ff2f9e", "#ffb81f", "#19f08a", "#a855ff", "#2f7bff", "#ff3038", "#e8f4ff"
LLAVE = "M42 92V44C31 38 27 26 33 13L43 24H57L67 13C73 26 69 38 58 44V92Q50 100 42 92Z"
MANDO = "M52 50H148C176 50 186 84 190 122C193 152 168 160 152 138L138 118H62L48 138C32 160 7 152 10 122C14 84 24 50 52 50Z"
pol = lambda a, r, x, y: (x+r*math.cos(math.radians(a)), y+r*math.sin(math.radians(a)))
def ray(x, y, r1, r2, angs): return "".join("M%.1f %.1fL%.1f %.1f" % (*pol(a, r1, x, y), *pol(a, r2, x, y)) for a in angs)
def circ(x, y, r): return f"M{x-r} {y}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z"
def hexa(x, y, r): return "M"+"L".join("%.1f %.1f" % pol(60*k+30, r, x, y) for k in range(6))+"Z"
def estrella(x, y, r): return "M"+"L".join("%.1f %.1f" % pol(36*k-90, r if k % 2 == 0 else r*.42, x, y) for k in range(10))+"Z"
def rayo(x, y, e): return f"M{x+6*e} {y-16*e}L{x-7*e} {y+2*e}H{x+1*e}L{x-5*e} {y+17*e}L{x+9*e} {y-4*e}H{x+1*e}Z"
def esp(d): return [d, "translate(320 0) scale(-1 1)"]
# cada tubo: (trazo, color, grosor, transformacion, escala)
def q(d, c, w=2.6, t="", e=1): return (d, c, w, t, e)
def dos(d, c, w=2.6, t="", e=1): return [q(d, c, w, t, e), q(d, c, w, "translate(320 0) scale(-1 1) "+t, e)]
def hojas(): return "M104 116C80 104 74 76 88 44"+"".join("M%.0f %.0fQ%.0f %.0f %.0f %.0fQ%.0f %.0f %.0f %.0f" % (x, y, x-16, y-2, x-20, y-14, x-6, y-13, x, y) for x, y in ((98, 112), (86, 96), (80, 80), (81, 64), (87, 50)))
ESC = [
 ("¿QUIÉN SOY?", CI, RO, [q(MANDO, CI, 3.2, "translate(76 -24) scale(.84)", .84), q("M60 74V102M46 88H74", RO, 3, "translate(76 -24) scale(.84)", .84), q(circ(140, 76, 6)+circ(140, 100, 6)+circ(128, 88, 6)+circ(152, 88, 6), AM, 2.2, "translate(76 -24) scale(.84)", .84), q("M88 70H112V82H88Z", VE, 2.2, "translate(76 -24) scale(.84)", .84)]
   +dos(LLAVE, AM, 2.8, "translate(22 30) rotate(-32 50 50) scale(.92)", .92)+[q("M138 16L133 2L147 9L160 -3L173 9L187 2L182 16Z", AM, 2.4, "translate(0 6)")]+dos(rayo(100, 32, .62), MO, 2)),
 ("HORARIO", RO, CI, [("T", "23:00", RO, 55, 88), q("M268 20A20 20 0 1 0 286 50A17 17 0 1 1 268 20Z", AM, 2.8), q("M18 128V104H32V90H46V100H58V76H74V116H92M228 116H246V84H258V98H270V74H286V104H302V128", CI, 2.2), q("M23 113H27M37 99H41M64 86H68M64 96H68M64 106H68M250 94H254M276 84H280M276 94H280M276 104H280M292 114H296", AM, 1.8), q(estrella(40, 34, 8)+estrella(70, 24, 4.5)+estrella(236, 30, 4.5), BL, 1.7), q("M96 112H224", MO, 2.4)]),
 ("TORNEOS", AM, VE, [q("M130 22H190V54C190 78 176 90 160 90S130 78 130 54Z", AM, 3.4), q("M130 32H110C108 58 120 70 136 72M190 32H210C212 58 200 70 184 72", AM, 2.8), q("M160 90V106M142 120V112Q142 106 148 106H172Q178 106 178 112V120Z", AM, 2.8), q(estrella(160, 50, 15), RO, 2.4)]+dos(hojas(), VE, 2.2)+[q(circ(160, 50, 21), MO, 1.7), q(estrella(44, 32, 8)+estrella(276, 32, 8), CI, 2), q(estrella(30, 74, 5)+estrella(290, 74, 5), RO, 1.8)]),
 ("NORMAS", RJ, AZ, [q("M120 98V70C120 44 138 30 160 30S200 44 200 70V98Z", RJ, 3.4), q("M134 74C134 58 142 48 154 46", BL, 2.4), q("M106 98H214V114H106Z", BL, 2.6), q("M148 98V78Q148 70 160 70T172 78V98", AM, 2.4), q("M104 52L30 22M100 68L16 62M100 84L30 104", RJ, 3.4), q("M216 52L290 22M220 68L304 62M220 84L290 104", AZ, 3.4), q("M72 46L44 50M70 78L40 82", RO, 2.2), q("M248 46L276 50M250 78L280 82", CI, 2.2), q("M146 18L142 8M160 14V3M174 18L178 8", AM, 2.4)]),
 ("DISCORD", MO, CI, [q("M118 84V66C118 38 136 22 160 22S202 38 202 66V84", MO, 3.6), q("M126 82V68C126 46 140 32 160 32S194 46 194 68V82", RO, 2), q("M112 76H128V108H120Q112 108 112 100ZM208 76H192V108H200Q208 108 208 100Z", MO, 3), q("M204 108C202 118 190 120 176 120", CI, 2.6), q(circ(170, 120, 5), CI, 2.4), q("M24 30H84V68H52L38 80V68H24Z", CI, 2.8), q(circ(40, 49, 3)+circ(54, 49, 3)+circ(68, 49, 3), AM, 2.2), q("M296 44H236V82H268L282 94V82H296Z", VE, 2.8), q("M266 74C254 66 250 60 250 55C250 48 259 47 266 54C273 47 282 48 282 55C282 60 278 66 266 74Z", RO, 2.3), q("M144 58V72M152 50V80M160 56V74M168 48V82M176 58V72", VE, 2.3)]),
 ("CLIPS Y VÍDEOS", RO, AM, [q("M104 54H216V118H104Z", RO, 3.2), q("M102 46L212 20L217 37L107 62Z", CI, 2.8), q("M124 41L134 56M148 35L158 50M172 29L182 44M196 24L204 38", CI, 2.4), q("M148 68V106L180 87Z", AM, 3.4), q("M20 24H66V118H20ZM30 24V118M56 24V118M30 55H56M30 87H56", MO, 2.2), q("M254 24H300V118H254ZM264 24V118M290 24V118M264 55H290M264 87H290", MO, 2.2), q("M23 34H27M23 48H27M23 62H27M23 76H27M23 90H27M23 104H27M59 34H63M59 48H63M59 62H63M59 76H63M59 90H63M59 104H63M257 34H261M257 48H261M257 62H261M257 76H261M257 90H261M257 104H261M293 34H297M293 48H297M293 62H297M293 76H297M293 90H297M293 104H297", CI, 1.6), q(rayo(84, 86, .9)+rayo(236, 86, .9), AM, 2.2)]),
 ("TIENDA DE PUNTOS", CI, MO, [q("M122 30H198L222 58L160 120L98 58Z", CI, 3.4), q("M98 58H222M122 30L138 58L160 30L182 58L198 30M138 58L160 120L182 58", MO, 2.2), q(ray(160, 60, 74, 92, (-90-66, -90-54, -90+54, -90+66))+"M160 22V12", AM, 2.6), q(circ(52, 84, 25)+circ(268, 84, 25), AM, 3), q(hexa(52, 84, 14)+hexa(268, 84, 14), RO, 2.3), q(circ(52, 84, 5)+circ(268, 84, 5), AM, 2), q(estrella(30, 36, 7)+estrella(290, 36, 7), BL, 1.8), q("M30 114Q52 126 74 114M246 114Q268 126 290 114", AM, 2.3)]),
 ("DONACIONES", RO, AM, [q("M160 118C126 92 112 74 112 54C112 36 124 26 138 26C149 26 156 32 160 41C164 32 171 26 182 26C196 26 208 36 208 54C208 74 194 92 160 118Z", RO, 3.8), q("M160 104C134 84 123 70 123 55C123 44 130 37 139 37", RJ, 2.2), q("M88 68H130L140 50L154 88L166 58L174 72H232", AM, 2.8)]+dos("M104 46C86 24 54 16 22 20C28 32 40 38 50 40C38 42 30 42 26 41C32 54 46 60 58 60C50 64 44 65 40 64C48 76 64 82 84 78", CI, 2.8)+dos("M96 52C84 38 66 30 46 28M92 62C82 52 70 48 58 48", AZ, 1.9)+dos(circ(60, 106, 9)+circ(38, 98, 6), AM, 2.2)+[q("M160 18V5M146 18L140 7M174 18L180 7", MO, 2.4)])]
def tubos(ts, cap):
    """cap: sombra / halo / luz."""
    s = ""
    for t in ts:
        if t[0] == "T":
            _, tx, c, z, y = t; a = f'x="160" y="{y}" text-anchor="middle" font-family="M" font-size="{z}" letter-spacing="1"'
            s += {"sombra": f'<text {a} fill="none" stroke="#000" stroke-width="4">{tx}</text>', "halo": f'<text {a} fill="{c}" stroke="{c}" stroke-width="6">{tx}</text>', "luz": f'<text {a} fill="{c}" stroke="{c}" stroke-width="3.2" stroke-linejoin="round">{tx}</text><text {a} fill="#fff">{tx}</text>'}[cap]; continue
        d, c, w, tr, e = t; g = f'transform="{tr}"' if tr else ""; w = w/e
        s += {"sombra": f'<path d="{d}" {g} stroke="#000" stroke-width="{w*1.3:.2f}"/>', "halo": f'<path d="{d}" {g} stroke="{c}" stroke-width="{w*2:.2f}"/>',
              "luz": f'<path d="{d}" {g} stroke="{c}" stroke-width="{w*1.25:.2f}"/><path d="{d}" {g} stroke="#fff" stroke-opacity=".93" stroke-width="{w*.5:.2f}"/>'}[cap]
    return f'<g fill="none" stroke-linecap="round" stroke-linejoin="round">{s}</g>'
def panel(k):
    t, a, c, ts = ESC[k]; z = min(31, 300/(len(t)*.72)); an = len(t)*z*.74/2; r = random.Random(k)
    x1, x2 = 160-an-10, 160+an+10   # el marco se abre alrededor del titulo
    ts = ts+[q(f"M{max(x1, 12):.0f} 146H18Q8 146 8 136V18Q8 8 18 8H{104 if k in (0, 4) else 92}M{min(x2, 308):.0f} 146H302Q312 146 312 136V18Q312 8 302 8H{216 if k in (0, 4) else 228}", c, 2)]
    lad = "".join(f'<rect x="{x*40+(20 if y % 2 else 0)+.8:.1f}" y="{y*14+.8:.1f}" width="38.4" height="12.4" rx="1.4" fill="hsl({r.randint(300, 335)},{r.randint(10, 24)}%,{r.uniform(8, 15):.1f}%)"/><path d="M{x*40+(20 if y % 2 else 0)+2} {y*14+1.6}h36" stroke="#fff" stroke-opacity=".07" stroke-width="1"/>' for y in range(12) for x in range(-1, 9))
    tit = lambda e: f'<text x="160" y="155" text-anchor="middle" font-family="M" font-size="{z:.1f}" letter-spacing="2.2" {e}>{t}</text>'
    letrero = f'<g filter="url(#so)" opacity=".75" transform="translate(3 4)">{tubos(ts, "sombra")}{tit("fill=#000".replace("#000", chr(34)+"#000"+chr(34)))}</g><g filter="url(#g3)" opacity=".62">{tubos(ts, "halo")}{tit(f"""fill="{c}" stroke="{c}" stroke-width="5" """)}</g><g filter="url(#g1)">{tubos(ts, "halo")}{tit(f"""fill="{c}" stroke="{c}" stroke-width="2.4" """)}</g>{tubos(ts, "luz")}{tit(f"""fill="#fff" stroke="{c}" stroke-width=".7" """)}'
    grapas = "".join(f'<rect x="{x}" y="{y}" width="5" height="3" rx="1" fill="#b9bfd0" opacity=".55"/>' for x, y in ((5.5, 40), (5.5, 110), (309.5, 40), (309.5, 110), (50, 6.5), (265, 6.5)))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="display:block"><defs><filter id="g1" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="2.4"/></filter><filter id="g3" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="10"/></filter><filter id="so"><feGaussianBlur stdDeviation="1.6"/></filter>
<filter id="ag" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".012 .11" numOctaves="2" seed="{k+2}"/><feDisplacementMap in="SourceGraphic" scale="13"/><feGaussianBlur stdDeviation="1.1 2.2"/></filter><filter id="hu"><feTurbulence type="fractalNoise" baseFrequency=".011 .02" numOctaves="3" seed="{k+9}"/><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.5 -.62"/></filter>
<radialGradient id="a{k}" cx=".5" cy=".36" r=".6"><stop offset="0" stop-color="{a}" stop-opacity=".5"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient><radialGradient id="b{k}" cx=".5" cy=".88" r=".6"><stop offset="0" stop-color="{c}" stop-opacity=".42"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient><radialGradient id="v{k}" r=".78"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".72"/></radialGradient>
<linearGradient id="su{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#05040a" stop-opacity=".15"/><stop offset="1" stop-color="#05040a" stop-opacity=".82"/></linearGradient><clipPath id="pa{k}"><rect width="320" height="{SU}"/></clipPath><clipPath id="sl{k}"><rect y="{SU}" width="320" height="{H-SU}"/></clipPath>
<g id="E{k}"><rect width="320" height="{SU}" fill="#050308"/>{lad}<rect width="320" height="{SU}" fill="url(#a{k})"/><rect width="320" height="{SU}" fill="url(#b{k})"/><rect width="320" height="{SU}" fill="url(#v{k})"/>{grapas}{letrero}</g></defs>
<g clip-path="url(#pa{k})"><use href="#E{k}"/></g><g clip-path="url(#sl{k})"><rect y="{SU}" width="320" height="40" fill="#06050b"/><g filter="url(#ag)"><use href="#E{k}" transform="translate(0 {SU*1.62:.1f}) scale(1 -.62)"/></g><rect y="{SU}" width="320" height="40" fill="url(#su{k})"/></g><path d="M0 {SU}H320" stroke="#000" stroke-width="2.5"/><path d="M0 {SU+1.6}H320" stroke="{c}" stroke-opacity=".5" stroke-width=".8"/><rect width="320" height="200" filter="url(#hu)" opacity=".1"/></svg>'''
Z = 2; FN = f"@font-face{{font-family:M;src:url('{(RAIZ/'fonts/Inter-Medium.otf').as_uri()}')}}"
R = captura(f"<style>{FN}</style><div style='zoom:{Z};width:{W*4}px;display:flex;flex-wrap:wrap'>"+"".join(panel(k) for k in range(8))+"</div>", "neon", W*4*Z, H*2*Z).convert("RGB")
ims = [R.crop((k % 4*W*Z, k//4*H*Z, (k % 4+1)*W*Z, (k//4+1)*H*Z)) for k in range(8)]
if "final" in sys.argv:
    o = SAL/"LISTO_PARA_SUBIR/7_paneles"; o.mkdir(exist_ok=True)
    for k, n in enumerate("1_quien_soy 2_horario 3_torneos 4_normas 5_discord 6_clips 7_tienda 8_donaciones".split()): ims[k].resize((320, 200), Image.LANCZOS).save(o/f"{n}.png", optimize=True)
F = lambda t: ImageFont.truetype(str(RAIZ/"fonts/Inter-ExtraBold.otf"), t); o = Image.new("RGB", (1200, 1560), (24, 24, 27)); d = ImageDraw.Draw(o); d.text((40, 16), "PANELES DE NEÓN · más elaborados", font=F(24), fill="white")
for k, im in enumerate(ims): o.paste(im.resize((552, 345), Image.LANCZOS), (40+k % 2*568, 62+k//2*361))
d.text((40, 1514), "En Twitch se ven a 320 px de ancho; aquí están ampliados.", font=F(14), fill=(165, 165, 180)); o.save(SAL/"boceto_paneles_neon.jpg", quality=91)
