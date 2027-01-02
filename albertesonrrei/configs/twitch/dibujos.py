"""Piezas SVG propias para Twitch: coches por rango (suscriptores) y escudos (bits). Ningun modelo, logo ni rango de Rocket League."""
import math
N = "#0e0b1c"
COL = [("#ffd0a0", "#d9772f", "#6b2d0c"), ("#ffffff", "#aab6c9", "#4b566c"), ("#fff6b8", "#ffb400", "#8f4d00"), ("#d4fff4", "#14d3ac", "#06574f"), ("#d9f5ff", "#1b96ff", "#0a2f8f"), ("#ffe0ff", "#b13dff", "#3a0a92")]
def mez(a, b, t):
    a, b = a.lstrip("#"), b.lstrip("#"); return "#"+"".join(f"{round(int(a[i:i+2], 16)*(1-t)+int(b[i:i+2], 16)*t):02x}" for i in (0, 2, 4))
def tono(i, l):
    """l de 0 (sombra) a 1 (brillo)."""
    c, m, o = COL[i]; return mez(o, m, l*2) if l < .5 else mez(m, c, l*2-1)
def pts(p): return " ".join(f"{x:.1f},{y:.1f}" for x, y in p)
def pol(p, f, e=""): return f'<polygon points="{pts(p)}" fill="{f}" {e}/>'
def borde(w): return f'stroke="{N}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"'
def svg(c, vb="0 0 200 200", t=448): return f'<svg xmlns="http://www.w3.org/2000/svg" width="{t}" height="{t}" viewBox="{vb}" style="display:block">{c}</svg>'

# ------------------------------------------------ hojas (alas de metal con dos caras)
def hoja(x, y, ang, largo, ancho, i, l=.75):
    a = math.radians(ang); ux, uy = math.cos(a), math.sin(a); nx, ny = -uy, ux
    b = (x, y); p = (x+ux*largo, y+uy*largo); m = (x+ux*largo*.38, y+uy*largo*.38)
    q1 = (m[0]+nx*ancho, m[1]+ny*ancho); q2 = (m[0]-nx*ancho, m[1]-ny*ancho)
    return pol([b, q1, p, q2], N, borde(7))+pol([b, q1, p], tono(i, l-.38))+pol([b, q2, p], tono(i, l+.2))
def par(f):  # simetrico
    return f(1)+f(-1)
def ala(i, lado, xs, n, r=1.0):
    s = ""
    for k in range(n):
        an = -62+k*(74/max(n-1, 1)); an = an if lado > 0 else 180-an
        s = hoja(100+lado*xs, 112-6*k*.6, an, (104-k*13)*r, 11*r, i, .78-k*.07)+s
    return s
def corona(x, y, s):
    p = [(-26, 16), (-32, -12), (-15, 2), (0, -20), (15, 2), (32, -12), (26, 16)]; q = [(x+a*s, y+b*s) for a, b in p]
    return pol(q, "#ffc928", borde(6))+pol([q[0], q[1], q[2], q[3], (x, y+16*s)], "#ffe47a")+f'<circle cx="{x}" cy="{y+5*s}" r="{5.5*s}" fill="#ff2f6d" {borde(2.5)}/>'+"".join(f'<circle cx="{x+a*s}" cy="{y+b*s}" r="{4*s}" fill="#fff3b0" {borde(2.5)}/>' for a, b in ((-32, -13), (0, -21), (32, -13)))

# ------------------------------------------------ COCHES: lado derecho, suelo en y=0, largo ~170
CAR = [
 dict(r=21, w=(36, 128), b="M2 -16 V-72 Q2 -86 16 -86 H98 Q108 -86 114 -78 L134 -50 L158 -44 Q168 -41 168 -30 V-16 Q168 -8 158 -8 H12 Q2 -8 2 -16Z", v=["M96 -76 H105 L123 -51 H96Z"], a=None),
 dict(r=21, w=(36, 128), b="M4 -16 V-40 Q6 -50 18 -52 L36 -78 Q41 -85 52 -85 H86 Q96 -85 103 -77 L124 -53 L154 -46 Q167 -42 167 -28 V-16 Q167 -8 157 -8 H14 Q4 -8 4 -16Z", v=["M30 -54 L44 -75 H62 V-54Z", "M68 -75 H87 Q92 -75 96 -70 L110 -54 H68Z"], a="M-4 -62 L30 -74 L30 -66 L8 -56Z"),
 dict(r=22, w=(36, 130), b="M0 -18 Q-2 -42 14 -46 L40 -52 Q58 -76 82 -76 Q104 -76 122 -50 L154 -40 Q172 -35 172 -18 L166 -8 H8Z", v=["M50 -53 Q62 -68 78 -68 V-51Z", "M84 -68 Q100 -67 112 -49 L84 -51Z"], a="M-8 -66 L30 -62 L28 -54 L-6 -56Z"),
 dict(r=28, w=(34, 134), b="M-4 -24 L2 -54 L36 -60 L54 -86 L90 -86 L108 -58 L158 -52 L176 -34 L170 -14 H4Z", v=["M46 -61 L59 -78 H70 V-60Z", "M76 -78 H87 L99 -58 L76 -60Z"], a="M-12 -82 L30 -76 L27 -66 L-10 -70Z"),
 dict(r=24, w=(34, 134), b="M-4 -20 L2 -48 L38 -58 Q62 -78 86 -74 L126 -48 L180 -24 L176 -8 H4Z", v=["M52 -58 Q68 -68 84 -66 L112 -49 L70 -50Z"], a="M-18 -84 L34 -76 L31 -65 L-15 -71Z"),
 dict(r=25, w=(34, 136), b="M-6 -20 L-2 -52 L34 -60 Q60 -84 88 -78 L128 -50 L188 -22 L182 -6 H2Z", v=["M50 -60 Q68 -74 86 -70 L116 -50 L70 -51Z"], a="M-26 -94 L36 -84 L33 -72 L-22 -80Z")]
def llama(i, s, c=None):
    c = c or ["#ff7a1a", "#ff7a1a", "#ff8a00", "#14e0b8", "#1b96ff", "#d13dff"][i]
    def f(k, col, e=""): return f'<path d="M4 {-50*1} C{-30*k} {-62} {-44*k} {-46} {-92*k} {-52} C{-62*k} {-42} {-66*k} {-38} {-112*k} {-28} C{-64*k} {-26} {-60*k} {-20} {-84*k} {-10} C{-40*k} {-12} {-26*k} {-2} 4 -12Z" fill="{col}" {e}/>'
    return f(s, mez(c, "#000000", .25), borde(7))+f(s*.86, c)+f"<g transform='translate(0 -8) scale(1 .74)'>{f(s*.62, mez(c, '#ffffff', .55))}</g><g transform='translate(0 -16) scale(1 .46)'>{f(s*.42, '#ffffff')}</g>"
def rueda(x, r, i):
    s = f'<circle cx="{x}" cy="{-r+6}" r="{r}" fill="#1c1a2b" {borde(6)}/><circle cx="{x}" cy="{-r+6}" r="{r*.66}" fill="{tono(i, .3)}"/>'
    for a in range(0, 360, 72):
        q = math.radians(a-90); s += f'<line x1="{x}" y1="{-r+6}" x2="{x+math.cos(q)*r*.6:.1f}" y2="{-r+6+math.sin(q)*r*.6:.1f}" stroke="{COL[i][0]}" stroke-width="{r*.2:.1f}"/>'
    return s+f'<circle cx="{x}" cy="{-r+6}" r="{r*.66}" fill="none" stroke="{COL[i][0]}" stroke-width="2.5"/><circle cx="{x}" cy="{-r+6}" r="{r*.17}" fill="{N}"/>'
def coche(i, fuego=None):
    c = CAR[i]; u = f"c{i}"; s = f'''<defs><linearGradient id="{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{COL[i][0]}"/><stop offset=".38" stop-color="{tono(i,.62)}"/><stop offset=".62" stop-color="{COL[i][1]}"/><stop offset="1" stop-color="{COL[i][2]}"/></linearGradient>
<linearGradient id="v{u}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#bfe9ff"/><stop offset=".45" stop-color="#3b5d9a"/><stop offset="1" stop-color="#131a3a"/></linearGradient><clipPath id="k{u}"><path d="{c['b']}"/></clipPath></defs>'''
    fu = [0, 0, .5, .72, .9, 1.0][i] if fuego is None else fuego
    if fu: s += llama(i, fu)
    if i == 0:
        for y, co in ((-94, "#c9d2e0"), (-102, "#e88a3a")): s += f'<line x1="6" y1="{y}" x2="112" y2="{y}" stroke="{N}" stroke-width="13" stroke-linecap="round"/><line x1="6" y1="{y}" x2="112" y2="{y}" stroke="{co}" stroke-width="7" stroke-linecap="round"/>'
    if c["a"]:
        s += f'<path d="M6 -50 L2 -74 M22 -52 L20 -72" stroke="{N}" stroke-width="9"/><path d="{c["a"]}" fill="{tono(i,.9)}" {borde(6)}/>'
    s += f'<path d="{c["b"]}" fill="url(#{u})" {borde(8)}/><g clip-path="url(#k{u})"><rect x="-10" y="-22" width="210" height="20" fill="{N}" opacity=".55"/>'
    if i == 0: s += f'<rect x="10" y="-70" width="78" height="40" rx="4" fill="#fff" opacity=".9"/><path transform="translate(49 -50) rotate(62) scale(.44) translate(-50 -52)" d="M42 92 V44 C31 38 27 26 33 13 L43 24 H57 L67 13 C73 26 69 38 58 44 V92 Q50 100 42 92Z" fill="{COL[0][1]}" stroke="{N}" stroke-width="7"/>'
    if i == 1: s += f'<path d="M-10 -40 H200 V-32 H-10Z" fill="#ff3355"/>'
    if i == 2: s += f'<path d="M66 -90 L96 -90 L70 0 L40 0Z M104 -90 L114 -90 L88 0 L78 0Z" fill="#fff" opacity=".85"/>'
    if i == 3: s += f'<path d="M100 -60 L180 -44 L180 -36 L90 -44Z" fill="{N}" opacity=".8"/><path d="M40 -48 L96 -46 L84 -30 L52 -30Z" fill="{COL[3][2]}"/>'
    if i >= 4: s += f'<path d="M30 -46 L96 -42 L78 -24 L52 -24Z" fill="{N}"/><path d="M36 -43 L88 -39 L75 -28 L56 -28Z" fill="{["#00e5ff", "#ff5cf4"][i-4]}"/><path d="M96 -58 L190 -18 L190 -12 L104 -42Z" fill="#fff" opacity=".8"/>'
    s += f'</g>'
    for v in c["v"]: s += f'<path d="{v}" fill="url(#v{u})" {borde(4)}/>'
    if i == 3: s += f'<path d="M112 -58 V-74 H138 V-55Z" fill="#c9d2e0" {borde(5)}/><path d="M116 -80 H134" stroke="{N}" stroke-width="12" stroke-linecap="round"/><path d="M116 -80 H134" stroke="#ff3355" stroke-width="6" stroke-linecap="round"/>'
    hx, hy = [(152, -34), (150, -36), (152, -30), (158, -42), (154, -28), (156, -27)][i]
    s += f'<path d="M{hx} {hy} l16 4 l-3 9 l-16 -4Z" fill="#fffbe0" {borde(3)}/>'
    return s+"".join(rueda(x, c["r"], i) for x in c["w"])
def aro(i, r=82, g=13):
    s = f'<circle cx="100" cy="100" r="{r}" fill="none" stroke="{N}" stroke-width="{g+11}"/>'
    for k in range(12):
        a0, a1 = math.radians(k*30+2), math.radians(k*30+28); l = .55+.4*math.cos(math.radians(k*30+15+125))
        s += f'<path d="M{100+r*math.cos(a0):.1f} {100+r*math.sin(a0):.1f} A{r} {r} 0 0 1 {100+r*math.cos(a1):.1f} {100+r*math.sin(a1):.1f}" fill="none" stroke="{tono(i, max(.05, min(1, l)))}" stroke-width="{g}"/>'
    return s
def rango(i):
    s = ""
    if i >= 4: s += par(lambda l: ala(i, l, 52, [0, 0, 0, 0, 3, 4][i], [0, 0, 0, 0, .92, 1.08][i]))
    if i >= 3: s += f'<circle cx="100" cy="100" r="82" fill="{mez(COL[i][2], N, .55)}"/>'+aro(i, [0, 0, 0, 74, 78, 80][i], [0, 0, 0, 9, 12, 14][i])
    gi = [0, -8, -16, -18, -20, -22][i]; es = [1.06, 1.06, .98, 1.04, 1.06, 1.06][i]; tx = [100, 100, 112, 112, 112, 112][i]; ty = [146, 142, 140, 138, 136, 140][i]
    s += f'<g transform="translate({tx} {ty}) rotate({gi}) scale({es}) translate(-84 0)">{coche(i)}</g>'
    if i == 5: s += corona(100, 16, 1.05)
    return s

# ------------------------------------------------ ESCUDOS de bits: metal biselado y cristal tallado
def luz(p, q, cx, cy):
    nx, ny = (p[0]+q[0])/2-cx, (p[1]+q[1])/2-cy; m = math.hypot(nx, ny) or 1; return max(.04, min(1, .5+.5*(-(nx*.5+ny*.85)/m)))
def esc(p, k, cx, cy): return [(cx+(x-cx)*k, cy+(y-cy)*k) for x, y in p]
FORMAS = [
 [(100, 36), (150, 50), (146, 112), (100, 168), (54, 112), (50, 50)],
 [(100, 40), (128, 30), (156, 52), (148, 116), (100, 172), (52, 116), (44, 52), (72, 30)],
 [(100, 28), (122, 42), (160, 36), (152, 86), (146, 122), (100, 176), (54, 122), (48, 86), (40, 36), (78, 42)]]
def bisel(p, i, k=.76, cx=100, cy=98, ac=None):
    q = esc(p, k, cx, cy); n = len(p); s = pol(p, N, borde(9))
    for a in range(n):
        b = (a+1) % n; l = luz(p[a], p[b], cx, cy); s += pol([p[a], p[b], q[b], q[a]], tono(i, l), f'stroke="{tono(i, min(1, l+.25))}" stroke-width=".8"')
    return s, q
def cristal(q, i, cx=100, cy=98, k=.42):
    n = len(q); r = esc(q, k, cx, cy-4); s = pol(q, N)
    for a in range(n):
        b = (a+1) % n; l = luz(q[a], q[b], cx, cy); m = ((q[a][0]+q[b][0])/2, (q[a][1]+q[b][1])/2)
        s += pol([q[a], m, r[a]], tono(i, max(.05, l*.85-.1)))+pol([m, q[b], r[b]], tono(i, l*.7))+pol([m, r[b], r[a]], tono(i, min(1, l*.8+.2)))
    s += pol(r, tono(i, .86))+pol([r[0], r[1], (cx, cy-4)], "#ffffff", 'opacity=".75"')+pol([r[-1], r[0], (cx, cy-4)], "#ffffff", 'opacity=".45"')
    return s
def chispa(x, y, r): return f'<path d="M{x} {y-r} Q{x} {y} {x+r} {y} Q{x} {y} {x} {y+r} Q{x} {y} {x-r} {y} Q{x} {y} {x} {y-r}Z" fill="#fff"/>'
def escudo_cristal(i):
    s = ""; 
    if i >= 2: s += par(lambda l: ala(i, l, 30, [0, 0, 2, 3, 4, 5][i], [0, 0, .8, .92, 1.0, 1.12][i]))
    if i >= 1: s += hoja(100, 90, -90, [0, 74, 80, 84, 90, 78][i], 15, i, .8)+hoja(100, 130, 90, [0, 58, 60, 62, 64, 66][i], 14, i, .6)
    f = FORMAS[min(2, i//2)]; b, q = bisel(f, i, .78); s += b
    if i >= 3: b2, q = bisel(q, [0, 0, 0, 2, 1, 2][i], .88); s += b2
    s += cristal(q, [0, 1, 2, 3, 4, 5][i])+chispa(80, 70, 11)
    if i == 5: s += corona(100, 20, 1.05)
    return s
def engranaje(i, r, d, cx=100, cy=100):
    p = []
    for k in range(d):
        for a, rr in ((0, r), (.28, r+13), (.62, r+13), (.9, r)): q = math.radians((k+a)*360/d-90-.45*360/d); p.append((cx+rr*math.cos(q), cy+rr*math.sin(q)))
    return pol(p, tono(1, .32), borde(8))+f'<circle cx="{cx}" cy="{cy}" r="{r-8}" fill="none" stroke="{tono(i,.55)}" stroke-width="6"/>'
def escudo_blindado(i):
    """Acero oscuro, tubos y nucleo encendido."""
    s = ""; neon = ["#ff9a4a", "#e9f2ff", "#ffd23a", "#2dffd2", "#35c0ff", "#ff5cf4"][i]
    if i >= 2: s += engranaje(i, [0, 0, 70, 74, 76, 78][i], [0, 0, 8, 10, 12, 12][i])
    if i >= 3: s += par(lambda l: ala(i, l, 44, [0, 0, 0, 2, 3, 3][i], [0, 0, 0, .8, .9, 1.0][i]))
    f = FORMAS[[0, 1, 1, 2, 2, 2][i]]; b, q = bisel(f, 1, .84); s += f'<g style="filter:brightness(.62)">{b}</g>'
    s += pol(q, neon)+pol(esc(q, .93, 100, 98), "#17142b")
    g = esc(q, .78, 100, 98); m = len(g)
    for a in range(m): s += pol([g[a], g[(a+1) % m], (100, 94)], mez("#17142b", "#56608a", luz(g[a], g[(a+1) % m], 100, 98)*.7))
    hx = lambda r: [(100+r*math.cos(math.radians(60*k)), 94+r*math.sin(math.radians(60*k))) for k in range(6)]
    b, q2 = bisel(hx(33), i, .7, 100, 94); s += b+f'<circle cx="100" cy="94" r="20" fill="{neon}"/><circle cx="100" cy="94" r="12" fill="#fff"/>'
    for x, y in ((66, 62), (134, 62), (100, 146)): s += f'<circle cx="{x}" cy="{y}" r="5.5" fill="{COL[i][0]}" {borde(3)}/>'
    if i == 5: s += corona(100, 22, 1.0)
    return s
