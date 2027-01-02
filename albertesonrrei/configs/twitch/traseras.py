"""Emblemas de suscriptor: traseras de coches con los pilotos encendidos. Disenos inventados, sin marcas ni modelos reales."""
import math
import dibujos as D
N = D.N; b = D.borde
# pintura (claro, medio, oscuro), luz (halo, color, centro)
PI = [("#f2b98a", "#b8622c", "#5a2710"), ("#ffffff", "#aeb9cc", "#4d586f"), ("#fff3a0", "#ffb200", "#8c4a00"), ("#c8fff0", "#10c9a2", "#04493f"), ("#cfeeff", "#1583ff", "#06206e"), ("#d8a6ff", "#5a1bd6", "#16063f")]
LU = [("#ff3b30", "#d3202a", "#ff8f7a"), ("#ff2a3c", "#ff1f35", "#ffb3a6"), ("#ff2a2a", "#ff2330", "#ffd0c0"), ("#ff3a1f", "#ff3020", "#ffe2b8"), ("#ff1446", "#ff1446", "#ffffff"), ("#ff2bd6", "#ff2bd6", "#ffffff")]
#      techo(ancho,y)  base luna(ancho,y)  hombro(ancho,y)  cintura(ancho,y)  bajo(ancho,y)  rueda(ancho,alto)
GE = [((48, 44), (60, 88), (68, 96), (72, 120), (68, 160), (24, 40)), ((50, 50), (64, 92), (78, 100), (82, 122), (78, 160), (28, 42)),
      ((45, 60), (66, 96), (86, 106), (90, 126), (84, 162), (32, 46)), ((48, 54), (68, 94), (92, 102), (98, 124), (92, 160), (38, 54)),
      ((38, 66), (62, 98), (92, 106), (100, 126), (92, 162), (38, 50)), ((34, 64), (58, 96), (94, 102), (104, 126), (94, 162), (40, 52))]
def red(p, r):
    """Poligono con esquinas redondeadas."""
    n = len(p); s = ""
    for k in range(n):
        a, c, d = p[k-1], p[k], p[(k+1) % n]; la, ld = math.dist(a, c), math.dist(c, d); q = min(r, la/2, ld/2)
        u = (c[0]+(a[0]-c[0])*q/la, c[1]+(a[1]-c[1])*q/la); v = (c[0]+(d[0]-c[0])*q/ld, c[1]+(d[1]-c[1])*q/ld)
        s += f"{'M' if not s else 'L'}{u[0]:.1f} {u[1]:.1f}Q{c[0]:.1f} {c[1]:.1f} {v[0]:.1f} {v[1]:.1f}"
    return s+"Z"
def sim(p, r=8): return red([(100+x, y) for x, y in p]+[(100-x, y) for x, y in reversed(p)], r)
def dos(s): return s+f'<g transform="translate(200 0) scale(-1 1)">{s}</g>'
def luz(d, i, halo=1.0):
    h, c, w = LU[i]; f = f'filter="url(#bl{i})"'
    return f'<path d="{d}" fill="{h}" stroke="{h}" stroke-width="{12*halo:.0f}" {f} opacity=".95"/><path d="{d}" fill="{c}" {b(5)}/><path d="{d}" fill="none" stroke="{w}" stroke-width="2.6" opacity=".95" transform="translate(0 0)"/>'
def faros(i):
    hx = lambda x, y, r: red([(x+r*math.cos(math.radians(60*k+30)), y+r*math.sin(math.radians(60*k+30))) for k in range(6)], 2)
    ce = lambda x, y, r: f"M{x-r} {y}A{r} {r} 0 1 0 {x+r} {y}A{r} {r} 0 1 0 {x-r} {y}Z"
    if i == 0: return dos(luz(red([(146, 102), (164, 102), (165, 128), (146, 128)], 4), i, .7))
    if i == 1: return dos(luz(red([(140, 106), (176, 104), (179, 122), (166, 133), (140, 128)], 9), i, .9)+f'<path d="{ce(163, 117, 6)}" fill="#fff" opacity=".9"/>')
    if i == 2: return dos(luz(red([(126, 112), (182, 108), (185, 124), (160, 131), (126, 124)], 5), i))+"" 
    if i == 3: return dos(luz(hx(173, 118, 15), i)+luz(hx(144, 119, 11), i, .8))
    if i == 4: return luz("M10 112L54 116L146 116L190 112L186 126L150 124L142 121L58 121L50 124L14 126Z", i, 1.2)
    return dos(luz("M196 106L160 112L118 113L118 119L158 119L148 138L162 138L176 119L199 117Z", i, 1.2))+f'<path d="M84 113H116V119H84Z" fill="{LU[5][1]}"/><path d="M84 116H116" stroke="#fff" stroke-width="2.4"/>'
def aleron(i):
    c, m, o = PI[i]; g = f'fill="url(#pt{i})"'
    if i == 2: return f'<path d="{sim([(60, 84), (78, 84), (82, 95), (60, 96)], 4)}" {g} {b(6)}/>'
    if i == 3: return dos(f'<path d="M150 98V72H162V98Z" fill="{o}" {b(5)}/>')+f'<path d="{sim([(86, 58), (92, 76), (60, 74)], 4)}" {g} {b(7)}/><path d="M22 64H178" stroke="{c}" stroke-width="3" opacity=".9"/>'
    if i == 4: return dos(f'<path d="M140 102L146 54H157L153 102Z" fill="{o}" {b(5)}/><path d="M182 32L200 30L202 66L186 66Z" {g} {b(6)}/>')+f'<path d="{sim([(92, 40), (94, 57), (40, 54)], 4)}" {g} {b(7)}/><path d="M16 46H184" stroke="{c}" stroke-width="3.5"/>'
    if i == 5: return dos(f'<path d="M136 100L146 44H158L151 100Z" fill="{o}" {b(5)}/><path d="M184 46L206 16L203 62L190 70Z" fill="url(#oro)" {b(6)}/>')+f'<path d="{sim([(20, 40), (94, 30), (98, 49), (30, 54)], 4)}" {g} {b(7)}/><path d="M10 37L82 46H118L190 37" stroke="#ffd34a" stroke-width="4.5" fill="none"/>'
    return ""
def escape(i):
    n = [[(128, 158, 5)], [(138, 158, 7)], [(128, 157, 7), (145, 157, 7)], [(122, 155, 9), (144, 155, 9)], [(116, 156, 9), (137, 156, 9)], [(116, 155, 10), (139, 155, 10)]][i]; s = ""
    for x, y, r in n:
        if i >= 3: col = ["", "", "", "#ff9a1f", "#27b6ff", "#ff4df0"][i]; s += f'<circle cx="{x}" cy="{y}" r="{r+8}" fill="{col}" filter="url(#bl{i})"/>'
        s += f'<circle cx="{x}" cy="{y}" r="{r}" fill="#dfe6f2" {b(4)}/><circle cx="{x}" cy="{y}" r="{r*.62:.1f}" fill="{N if i < 3 else ["", "", "", "#ffcf5a", "#9fe4ff", "#ffc2fa"][i]}"/>'
    return dos(s)
def trasera(i):
    t, lu, ho, ci, ba, (rw, rh) = GE[i]; c, m, o = PI[i]
    s = f'''<defs><linearGradient id="pt{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c}"/><stop offset=".42" stop-color="{m}"/><stop offset="1" stop-color="{o}"/></linearGradient><linearGradient id="lu{i}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9fd4ff"/><stop offset=".4" stop-color="#2c4a86"/><stop offset="1" stop-color="#0c1230"/></linearGradient>
<linearGradient id="oro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff6b8"/><stop offset=".5" stop-color="#ffb800"/><stop offset="1" stop-color="#9a5200"/></linearGradient><filter id="bl{i}" x="-60%" y="-120%" width="220%" height="340%"><feGaussianBlur stdDeviation="{[3, 4, 5, 6, 7, 8][i]}"/></filter><clipPath id="cu{i}"><path d="{sim([lu, ho, ci, ba], 9)}"/></clipPath></defs>'''
    if i >= 4:   # estelas de luz detras
        h = LU[i][0]; w = [0, 0, 0, 0, 9, 12][i]
        for k in range([0, 0, 0, 0, 2, 3][i]): y = 92+k*17; dy = 30+k*12; s += dos(f'<path d="M150 {y+18} C184 {y+10} 200 {y-2} {211+3*k} {y-dy*.7:.0f}" fill="none" stroke="{N}" stroke-width="{w+6-k*2}" stroke-linecap="round"/><path d="M150 {y+18} C184 {y+10} 200 {y-2} {211+3*k} {y-dy*.7:.0f}" fill="none" stroke="{[h, "#ffb800", "#8d3bff"][k] if i == 5 else [h, "#27b6ff"][k]}" stroke-width="{w-k*2}" stroke-linecap="round"/><path d="M160 {y+15} C186 {y+8} 199 {y-3} {209+3*k} {y-dy*.7+4:.0f}" fill="none" stroke="#fff" stroke-width="2.5" opacity=".8" stroke-linecap="round"/>')
    s += dos(f'<rect x="{100+ba[0]-rw+5}" y="{176-rh}" width="{rw}" height="{rh}" rx="8" fill="#1d1b2b" {b(7)}/>'+"".join(f'<path d="M{100+ba[0]-rw+10+q*(rw-10)/3:.0f} {164}V173" stroke="#4a4763" stroke-width="3"/>' for q in range(4)))
    s += f'<path d="{sim([t, lu], 12 if i < 2 else 15)}" fill="url(#pt{i})" {b(8)}/><path d="{sim([(t[0]-7, t[1]+8), (lu[0]-9, lu[1]-4)], 8)}" fill="url(#lu{i})" {b(4)}/><path d="M{100-t[0]*.55:.0f} {lu[1]-6}L{100-t[0]*.2:.0f} {t[1]+10}H{100+t[0]*.1:.0f}L{100-t[0]*.2:.0f} {lu[1]-6}Z" fill="#fff" opacity=".3"/>'
    if i in (0, 1): s += f'<rect x="{100-20}" y="{t[1]-7}" width="40" height="7" rx="3" fill="{LU[i][1]}" {b(4)}/>'
    s += f'<path d="{sim([lu, ho, ci, ba], 9)}" fill="url(#pt{i})" {b(8)}/><g clip-path="url(#cu{i})"><path d="M0 {lu[1]+5}H200" stroke="#fff" stroke-width="4" opacity=".65"/><path d="M-10 {ba[1]-22}H210V200H-10Z" fill="#332f52"/><path d="M-10 {ba[1]-22}H210" stroke="{c}" stroke-width="2.5" opacity=".8"/>'
    if i >= 2: s += "".join(f'<path d="M{100+x} {ba[1]-12}L{100+x*1.25:.0f} {ba[1]+4}" stroke="{c if i < 5 else "#ffb800"}" stroke-width="4"/>' for x in ((-12, 0, 12) if i < 5 else (-9, 0, 9)))
    if i == 2: s += f'<path d="M88 90H112V140H88Z" fill="#fff" opacity=".85"/><path d="M94 90H106V140H94Z" fill="#ff2330"/>'
    if i == 5: s += f'<path d="M-4 108L30 126L22 150L-4 150Z M204 108L170 126L178 150L204 150Z" fill="url(#oro)" stroke="{N}" stroke-width="4"/>'
    s += "</g>"
    if i != 2 and i != 4 and i != 5: s += f'<rect x="80" y="{ci[1]-8}" width="40" height="15" rx="3" fill="#fff" {b(4)}/><path d="M86 {ci[1]-.5}H114" stroke="{N}" stroke-width="5" stroke-dasharray="6 3"/>'
    s += aleron(i)+faros(i)+escape(i)
    if i == 5: s += D.corona(100, 12, 1.05)
    return s
