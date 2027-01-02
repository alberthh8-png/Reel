#!/usr/bin/env python3
"""Paneles con estilo propio, distinto de los emotes (sin dibujos de pegatina): 1 letrero de neon, 2 salpicadero, 3 atardecer.
Uso: python .../paneles_v3.py CARPETA_TEMPORAL"""
import math, random
from PIL import Image, ImageDraw, ImageFont
from boceto_emblemas import captura, RAIZ, SAL
random.seed(4)
T = ["¿QUIÉN SOY?", "HORARIO", "TORNEOS", "NORMAS", "DISCORD", "CLIPS Y VÍDEOS", "TIENDA DE PUNTOS", "DONACIONES"]
# iconos de linea, 100x100
I = ["M26 42C26 22 38 14 52 14C68 14 78 24 78 42M18 42H78C90 42 96 46 98 52H18ZM30 54V64C30 80 40 90 52 90S74 80 74 64V54M44 62V66M60 62V66M43 76Q52 83 61 76",
     "M50 10A40 40 0 1 1 49.9 10ZM50 26V52L66 62",
     "M30 14H70V38C70 54 60 62 50 62S30 54 30 38ZM30 22H14C14 40 22 48 33 48M70 22H86C86 40 78 48 67 48M50 62V78M34 86H66M40 78H60",
     "M8 36H90V52H64A23 23 0 1 1 26 46H8ZM46 50A11 11 0 1 1 45.9 50ZM60 24L66 10M76 26L88 14",
     "M16 62V50C16 28 32 16 50 16S84 28 84 50V62M12 56H26V82H18C14 82 12 79 12 75ZM88 56H74V82H82C86 82 88 79 88 75ZM82 82C80 90 70 92 58 92",
     "M12 22H88V78H12ZM42 38V62L62 50ZM12 32H20M12 44H20M12 56H20M12 68H20M80 32H88M80 44H88M80 56H88M80 68H88",
     "M50 10L84 30V70L50 90L16 70V30ZM50 32A18 18 0 1 1 49.9 32Z",
     "M50 86C20 64 10 48 10 34C10 20 20 12 31 12C40 12 46 17 50 24C54 17 60 12 69 12C80 12 90 20 90 34C90 48 80 64 50 86Z"]
W, H = 320, 180; FN = f"@font-face{{font-family:M;src:url('{(RAIZ/'fonts/Inter-Medium.otf').as_uri()}')}}@font-face{{font-family:B;src:url('{(RAIZ/'fonts/Inter-ExtraBold.otf').as_uri()}')}}"
def tam(t, g, ch): return min(g, ch/len(t))
def sv(c): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" style="display:block">{c}</svg>'
# ---- 1 neon sobre ladrillo
def ladrillo():
    s = '<rect width="320" height="180" fill="#07060b"/>'
    for r in range(12):
        for c in range(-1, 9): v = random.randint(17, 31); s += f'<rect x="{c*42+(21 if r % 2 else 0)+1}" y="{r*15+1}" width="40" height="13" rx="1.5" fill="rgb({v+7},{v-3},{v+5})"/>'
    return s
def neon(k):
    a, b = [("#00d5ff", "#ff3fa4"), ("#ff3fa4", "#00d5ff"), ("#ffb52e", "#00d5ff"), ("#ff4040", "#ffb52e"), ("#8b6bff", "#00d5ff"), ("#00e6a0", "#ff3fa4"), ("#ffb52e", "#b04dff"), ("#ff3fa4", "#ffb52e")][k]
    t = T[k]; z = tam(t, 30, 420)
    def tubo(d, c, w): return f'<g fill="none" stroke-linecap="round" stroke-linejoin="round" {d[0]}><path d="{d[1]}" stroke="{c}" stroke-width="{w*4}" opacity=".55" filter="url(#n2)"/><path d="{d[1]}" stroke="{c}" stroke-width="{w*1.7}" filter="url(#n1)"/><path d="{d[1]}" stroke="{c}" stroke-width="{w}"/><path d="{d[1]}" stroke="#fff" stroke-width="{w*.42}" opacity=".95"/></g>'
    tx = lambda e: f'<text x="160" y="153" text-anchor="middle" font-family="M" font-size="{z:.1f}" letter-spacing="2.5" {e}>{t}</text>'
    return sv(f'<defs><filter id="n1" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="2.2"/></filter><filter id="n2" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="9"/></filter><radialGradient id="h{k}" cx=".5" cy=".36" r=".62"><stop offset="0" stop-color="{a}" stop-opacity=".55"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient><radialGradient id="j{k}" cx=".5" cy=".84" r=".55"><stop offset="0" stop-color="{b}" stop-opacity=".42"/><stop offset="1" stop-color="{b}" stop-opacity="0"/></radialGradient><radialGradient id="vi" r=".75"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".8"/></radialGradient></defs>'
      + ladrillo()+f'<rect width="320" height="180" fill="url(#h{k})"/><rect width="320" height="180" fill="url(#j{k})"/><rect width="320" height="180" fill="url(#vi)"/><path d="M128 0V22M192 0V22" stroke="#000" stroke-width="2"/>'
      + tubo(('transform="translate(112 16) scale(.96)"', I[k]), a, 4)+tx(f'fill="{b}" filter="url(#n2)"')+tx(f'fill="{b}" stroke="{b}" stroke-width="2" filter="url(#n1)"')+tx('fill="#fff"')+f'<path d="M70 166H250" stroke="{b}" stroke-width="2.4" filter="url(#n1)"/><path d="M70 166H250" stroke="#fff" stroke-width="1.2"/>')
# ---- 2 salpicadero: fibra de carbono, aluminio y aguja
def dash(k):
    t = T[k]; z = min(25, 166/(len(t)*.66)); cx, cy, r = 66, 88, 52; v = -120+240*(k+1)/8; s = ""
    for q in range(25):
        a = math.radians(-210+240*q/24); g = q % 4 == 0; r1 = r-4; r2 = r-(13 if g else 8); s += f'<path d="M{cx+r1*math.cos(a):.1f} {cy+r1*math.sin(a):.1f}L{cx+r2*math.cos(a):.1f} {cy+r2*math.sin(a):.1f}" stroke="{"#ff2b3d" if q > 18 else "#e9edf7"}" stroke-width="{2 if g else 1}"/>'
    an = math.radians(v-90)
    return sv(f'<defs><pattern id="cf" width="8" height="8" patternUnits="userSpaceOnUse"><rect width="8" height="8" fill="#101116"/><rect width="4" height="4" fill="#23252e"/><rect x="4" y="4" width="4" height="4" fill="#1c1e26"/><path d="M0 0H4M4 4H8" stroke="#343743" stroke-width=".7"/></pattern><linearGradient id="bf" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".16"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient><linearGradient id="al" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f4f6fb"/><stop offset=".35" stop-color="#7f8697"/><stop offset=".55" stop-color="#dfe3ec"/><stop offset="1" stop-color="#4a4f5e"/></linearGradient><radialGradient id="es"><stop offset="0" stop-color="#20242f"/><stop offset="1" stop-color="#07080c"/></radialGradient><filter id="lb" x="-50%" y="-300%" width="200%" height="700%"><feGaussianBlur stdDeviation="4"/></filter></defs>'
      f'<rect width="320" height="180" fill="url(#cf)"/><rect width="320" height="180" fill="url(#bf)"/><rect x="2" y="2" width="316" height="176" fill="none" stroke="url(#al)" stroke-width="4"/>'
      f'<circle cx="{cx}" cy="{cy}" r="{r+5}" fill="url(#al)"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#es)"/>{s}<g transform="translate({cx-17} {cy-17}) scale(.34)" fill="none" stroke="#fff" stroke-width="7" stroke-linejoin="round" stroke-linecap="round"><path d="{I[k]}"/></g>'
      f'<path d="M{cx+26*math.cos(an):.1f} {cy+26*math.sin(an):.1f}L{cx+(r-5)*math.cos(an):.1f} {cy+(r-5)*math.sin(an):.1f}" stroke="#ff2b3d" stroke-width="4" stroke-linecap="round" filter="url(#lb)"/><path d="M{cx+26*math.cos(an):.1f} {cy+26*math.sin(an):.1f}L{cx+(r-5)*math.cos(an):.1f} {cy+(r-5)*math.sin(an):.1f}" stroke="#ff4a58" stroke-width="3" stroke-linecap="round"/>'
      f'<text x="134" y="92" font-family="B" font-size="{z:.1f}" fill="#f5f7fc" letter-spacing=".6">{t}</text><path d="M134 106H300" stroke="#ff2b3d" stroke-width="6" filter="url(#lb)"/><path d="M134 106H300" stroke="#ff3a4b" stroke-width="3"/><path d="M134 106H300" stroke="#ffd6da" stroke-width="1"/><text x="134" y="126" font-family="M" font-size="9.5" letter-spacing="3" fill="#8d93a5">ALBERTESONRREI</text>')
# ---- 3 atardecer: siluetas
def sierra(y, h, n, sem): r = random.Random(sem); return f"M0 180V{y}"+"".join(f"L{320*(q+.5)/n:.0f} {y-h*r.uniform(.45, 1):.0f}L{320*(q+1)/n:.0f} {y-h*r.uniform(0, .25):.0f}" for q in range(n))+"V180Z"
def ciudad(y, sem):
    r = random.Random(sem); s = f"M0 180V{y}"; x = 0
    while x < 320: w = r.randint(14, 30); h = r.randint(8, 46); s += f"V{y-h}H{x+w}"; x += w
    return s+"V180Z"
def palma(x, y, e): return f'<g transform="translate({x} {y}) scale({e})" fill="none" stroke="#0a0618" stroke-linecap="round"><path d="M0 0C3 -26 2 -50 9 -74" stroke-width="5"/>'+"".join(f'<path d="M9 -74Q{9+a*.6} {-74+b-13} {9+a} {-74+b}" stroke-width="5.5"/>' for a, b in ((-34, 6), (-26, -14), (34, 8), (28, -13), (-20, 22), (24, 24)))+"</g>"
def sol(k):
    a, b, c = [("#1b1464", "#c02a86", "#ffb347"), ("#0c0f3f", "#4a2a9c", "#ff6fa1"), ("#2a0a4a", "#e0383e", "#ffd05a"), ("#3b0a2e", "#d3273e", "#ff9a4a"), ("#0a1a4f", "#4150d8", "#ff8ad0"), ("#1a0b45", "#a326b8", "#ff8a5c"), ("#062a4a", "#0e8f9c", "#ffe28a"), ("#3a0c50", "#f0457f", "#ffd08a")][k]
    t = T[k]; z = tam(t, 31, 400); mon = k % 2 == 0; e = k*3+5
    fon = f'<path d="{sierra(122, 62, 6, e)}" fill="{a}" opacity=".62"/><path d="{sierra(136, 40, 9, e+1)}" fill="{a}"/>' if mon else f'<path d="{ciudad(126, e)}" fill="{a}" opacity=".6"/><path d="{ciudad(140, e+1)}" fill="{a}"/>'+palma(28, 150, .82)+palma(296, 152, .95)
    return sv(f'<defs><linearGradient id="ci{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".5" stop-color="{b}"/><stop offset=".82" stop-color="{c}"/></linearGradient><linearGradient id="so{k}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff6c8"/><stop offset="1" stop-color="{b}"/></linearGradient><clipPath id="cs{k}"><path d="M90 0H230V66H90ZM90 70H230V80H90ZM90 85H230V94H90ZM90 100H230V107H90ZM90 114H230V119H90Z"/></clipPath><filter id="sb"><feGaussianBlur stdDeviation="10"/></filter></defs>'
      f'<rect width="320" height="180" fill="url(#ci{k})"/><circle cx="160" cy="70" r="60" fill="{c}" opacity=".55" filter="url(#sb)"/><circle cx="160" cy="70" r="55" fill="url(#so{k})" clip-path="url(#cs{k})"/>{fon}'
      f'<g transform="translate(123 30) scale(.74)" stroke-linejoin="round" stroke-linecap="round"><path d="{I[k]}" fill="none" stroke="#0a0618" stroke-width="9"/></g><rect y="136" width="320" height="44" fill="#0a0618"/><path d="M0 136H320" stroke="{c}" stroke-width="2"/><text x="160" y="{158+z*.36:.1f}" text-anchor="middle" font-family="B" font-size="{z*.78:.1f}" letter-spacing="1.5" fill="#fff">{t}</text>')
ES = [("1 · LETRERO DE NEÓN", "Como el cartel de un bar de noche.", neon), ("2 · SALPICADERO", "Fibra de carbono y relojes de coche. Va a juego con los emblemas.", dash), ("3 · ATARDECER", "Siluetas limpias, con montañas de Andorra y ciudad con palmeras.", sol)]
if __name__ == "__main__":
    Z = 2; R = captura(f"<style>{FN}</style><div style='zoom:{Z};width:{W*4}px;display:flex;flex-wrap:wrap'>"+"".join(f(k) for _, _, f in ES for k in range(8))+"</div>", "paneles3", W*4*Z, H*6*Z)
    F = lambda t: ImageFont.truetype(str(RAIZ/"fonts/Inter-ExtraBold.otf"), t); o = Image.new("RGB", (1200, 1190), (24, 24, 27)); d = ImageDraw.Draw(o)
    for e, (n, a, _) in enumerate(ES):
        y = 16+e*392; d.text((40, y), n, font=F(23), fill="white"); d.text((40, y+31), a, font=F(14), fill=(165, 165, 180))
        for k in range(8): x0, y0 = k % 4*W*Z, (e*2+k//4)*H*Z; o.paste(R.crop((x0, y0, x0+W*Z, y0+H*Z)).convert("RGB").resize((270, 152), Image.LANCZOS), (40+k % 4*283, y+58+k//4*163))
    o.save(SAL/"boceto_paneles_v3.jpg", quality=92)
