"""Emblemas de suscriptor: traseras de coches con los pilotos encendidos, en version realista. Disenos inventados, sin marcas ni modelos reales.
Orden de Albert (2 ene): Bestia, Deportivo, Supercoche y Leyenda. Sin brillo en los escapes y con los alerones bajos."""
import math
import dibujos as D
N = "#08070f"
NOMBRES = ["Bestia", "Deportivo", "Supercoche", "Leyenda"]
# pintura: brillo, claro, medio, oscuro
PI = [("#e6ecf8", "#565d70", "#1d2029", "#07080c"), ("#fff7c9", "#ffc62e", "#e08600", "#6b3000"), ("#dff1ff", "#3b9dff", "#0f4fd0", "#04164f"), ("#f0d9ff", "#8d45ff", "#4a12b8", "#14052f")]
LU = [("#ff2a1a", "#ff3a28", "#ffe0c8"), ("#ff1f2a", "#ff2b36", "#ffe3da"), ("#ff1238", "#ff1f45", "#fff0f0"), ("#ff22c8", "#ff3ad2", "#fff0fd")]
# techo (ancho, y), base de la luna (ancho, y), hombro (ancho, y), bajo (ancho, y), ancho de rueda
GE = [((50, 58), (70, 92), (94, 108), (90, 156), 32), ((46, 64), (68, 96), (93, 110), (88, 156), 30), ((40, 70), (64, 99), (97, 112), (90, 156), 36), ((36, 70), (60, 99), (100, 112), (92, 156), 38)]
def dos(s): return f'<g transform="translate(100 0)">{s}</g><g transform="translate(100 0) scale(-1 1)">{s}</g>'
def trasera(i):
    (tw, ty), (bw, by), (sw, sy), (lw, ly), rw = GE[i]; h, c, m, o = PI[i]; lh, lc, lb = LU[i]; u = f"r{i}"; my = (sy+ly)/2
    s = f'''<defs><linearGradient id="p{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{h}"/><stop offset=".1" stop-color="{c}"/><stop offset=".45" stop-color="{m}"/><stop offset=".85" stop-color="{o}"/></linearGradient>
<linearGradient id="s{u}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#000" stop-opacity="0"/><stop offset=".62" stop-color="#000" stop-opacity=".05"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></linearGradient>
<linearGradient id="v{u}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#5f7ea8"/><stop offset=".35" stop-color="#1f2c47"/><stop offset="1" stop-color="#070a14"/></linearGradient>
<linearGradient id="n{u}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#0b0a12"/><stop offset=".5" stop-color="#34323f"/><stop offset="1" stop-color="#0b0a12"/></linearGradient>
<radialGradient id="e{u}"><stop offset="0" stop-color="#050508"/><stop offset=".62" stop-color="#15151c"/><stop offset=".7" stop-color="#f4f7ff"/><stop offset=".86" stop-color="#8b93a6"/><stop offset="1" stop-color="#2b2e3a"/></radialGradient>
<linearGradient id="oro" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fff3b0"/><stop offset=".5" stop-color="#f5b000"/><stop offset="1" stop-color="#8a4a00"/></linearGradient>
<filter id="g{u}" x="-50%" y="-150%" width="200%" height="400%"><feGaussianBlur stdDeviation="{[4.5, 5, 6, 6.5][i]}"/></filter><filter id="d{u}"><feGaussianBlur stdDeviation="1.6"/></filter></defs>'''
    cab = f"M0 {ty} C{tw*.7:.0f} {ty} {tw-3} {ty+2} {tw+2} {ty+9} C{tw+9} {ty+19} {bw-4} {by-9} {bw} {by+4} H0Z"
    lun = f"M0 {ty+6} C{tw*.66:.0f} {ty+6} {tw-8} {ty+7} {tw-4} {ty+13} C{tw+2} {ty+21} {bw-14} {by-10} {bw-11} {by-3} H0Z"
    cue = f"M0 {by} H{bw-6} C{bw+10} {by+1} {sw-9} {sy-9} {sw-1} {sy} C{sw+4} {sy+8} {sw+4} {my-4} {sw+2} {my+3} C{sw+1} {ly-10} {lw+3} {ly-3} {lw-4} {ly} H0Z"
    if i == 0: s += dos(f'<path d="{cab}" fill="none" stroke="#9aa4ba" stroke-width="11" stroke-linejoin="round"/><path d="{cue}" fill="none" stroke="#9aa4ba" stroke-width="11.5" stroke-linejoin="round"/><rect x="{lw-rw+4}" y="{ly-30}" width="{rw}" height="46" rx="7" fill="none" stroke="#9aa4ba" stroke-width="10"/>')
    # ruedas
    x0 = lw-rw+4; s += dos(f'<rect x="{x0}" y="{ly-30}" width="{rw}" height="46" rx="7" fill="url(#n{u})" stroke="{N}" stroke-width="5"/>'+"".join(f'<path d="M{x0+rw*q:.1f} {ly-2}V{ly+14}" stroke="#08080d" stroke-width="2"/>' for q in (.25, .5, .75)))
    # retrovisores
    s += dos(f'<path d="M{bw-6} {by-5} L{bw+7} {by-12} H{bw+17} Q{bw+20} {by-6} {bw+15} {by-2} H{bw+2}Z" fill="{m}" stroke="{N}" stroke-width="4" stroke-linejoin="round"/>')
    # carroceria
    s += dos(f'<path d="{cab}" fill="{N}" stroke="{N}" stroke-width="6" stroke-linejoin="round"/><path d="{cue}" fill="{N}" stroke="{N}" stroke-width="6.5" stroke-linejoin="round"/>')
    s += dos(f'<path d="{cab}" fill="url(#p{u})"/><path d="{cab}" fill="url(#s{u})"/><path d="{lun}" fill="url(#v{u})"/><path d="{lun[:-3]}" fill="none" stroke="#05060c" stroke-width="2"/>')
    hy = by-15; s += dos(f'<rect x="13" y="{hy}" width="17" height="20" rx="6" fill="#05060c" opacity=".85"/>')
    s += f'<path d="M{100-tw*.7:.0f} {by-4}L{100-tw*.3:.0f} {ty+8}H{100-tw*.02:.0f}L{100-tw*.36:.0f} {by-4}Z" fill="#fff" opacity=".17"/><rect x="88" y="{ty+7}" width="24" height="3.4" rx="1.5" fill="{lc}"/>'
    s += dos(f'<path d="{cue}" fill="url(#p{u})"/>'
      f'<path d="M0 {by+3} H{bw-8} C{bw+6} {by+4} {sw-14} {sy-7} {sw-6} {sy}" fill="none" stroke="#fff" stroke-width="3" opacity=".8" filter="url(#d{u})"/>'
      f'<path d="{cue}" fill="url(#s{u})"/>')
    # paragolpes, difusor y juntas
    dy = ly-17; dw = [60, 58, 64, 66][i]
    s += dos(f'<path d="M0 {dy} H{dw-8} L{dw} {ly-9} L{dw-3} {ly+3} H0Z" fill="#0d0c14" stroke="{N}" stroke-width="2"/><path d="M0 {dy} H{dw-8} L{dw} {ly-9}" fill="none" stroke="#5b5970" stroke-width="1.6"/>'+"".join(f'<path d="M{x} {dy+4} L{x*1.14:.1f} {ly+4}" stroke="#4b495c" stroke-width="2.6"/>' for x in [(6, 18), (6, 18), (6, 17, 28), (6, 17, 28)][i])
      +f'<path d="M{sw-5} {my+10} L{sw-24} {my+12} L{sw-22} {my+17} L{sw-7} {my+17}Z" fill="#14121f"/><rect x="{sw-21}" y="{my+12.6}" width="12" height="2.6" rx="1" fill="{lc}"/>')
    ry = sy+21; s += dos(f'<path d="M0 {ry+4} H44 C52 {ry+4} 56 {ry-1} 60 {ry-4}" fill="none" stroke="#000" stroke-width="1.8" opacity=".55"/><path d="M0 {ry+6} H44 C53 {ry+6} 57 {ry+1} 61 {ry-2}" fill="none" stroke="#fff" stroke-width="1" opacity=".35"/>')
    def led(d, ho=1.0, gr=3.4): return f'<path d="{d}" fill="none" stroke="{lh}" stroke-width="{gr+7*ho:.1f}" stroke-linecap="round" stroke-linejoin="round" filter="url(#g{u})"/><path d="{d}" fill="none" stroke="{lc}" stroke-width="{gr+1.6}" stroke-linecap="round" stroke-linejoin="round"/><path d="{d}" fill="none" stroke="{lb}" stroke-width="{gr*.45:.1f}" stroke-linecap="round" stroke-linejoin="round"/>'
    def opt(d): return f'<path d="{d}" fill="#1a0509" stroke="{N}" stroke-width="3" stroke-linejoin="round"/>'
    y = sy
    hx = lambda x, yy, r: "M"+"L".join(f"{x+r*math.cos(math.radians(60*k+30)):.1f} {yy+r*math.sin(math.radians(60*k+30)):.1f}" for k in range(6))+"Z"
    if i == 0:    # cuatro pilotos redondos, sin raya en medio
        aro = lambda x, r: f"M{x-r} {y+13}a{r} {r} 0 1 0 {2*r} 0a{r} {r} 0 1 0 {-2*r} 0Z"
        s += dos("".join(f'<circle cx="{x}" cy="{y+13}" r="{r+4.5}" fill="#0a0306" stroke="#5d6476" stroke-width="1.6"/>'+led(aro(x, r), .9, 3.2)+f'<circle cx="{x}" cy="{y+13}" r="{r-4.2}" fill="{lc}"/><circle cx="{x-1}" cy="{y+12}" r="2.2" fill="{lb}"/>' for x, r in ((74, 10), (47, 8.6))))
    if i == 1:    # dos trazos en punta
        s += dos(opt(f"M26 {y+5} L82 {y+1} L90 {y+6} L87 {y+17} L70 {y+22} L30 {y+15}Z")+led(f"M33 {y+9} L80 {y+6} L84 {y+9}", .9)+led(f"M40 {y+13} L69 {y+17} L82 {y+14}", .6, 2.6))
    if i == 2:    # barra de lado a lado
        s += dos(opt(f"M0 {y+5} H46 L88 {y+1} L95 {y+6} L88 {y+18} L52 {y+14} H0Z"))+dos(led(f"M0 {y+9.5} H48 L88 {y+6}", 1)+led(f"M56 {y+11.5} L84 {y+13.5} L89 {y+7}", .5, 2.2))
    if i == 3:    # trazo en Y con barra fina
        s += dos(opt(f"M0 {y+5} H40 L92 {y} L98 {y+4} L80 {y+14} L68 {y+29} L54 {y+27} L60 {y+14} H0Z"))+dos(led(f"M0 {y+9} H50 L93 {y+3.5}", 1)+led(f"M78 {y+9} L66 {y+14} L60 {y+25}", .8, 3))
    # matricula
    py = ry+ [7, 6, 5, 6][i]; s += f'<rect x="80" y="{py}" width="40" height="11" rx="2" fill="#eef1f8" stroke="{N}" stroke-width="2.4"/><rect x="80" y="{py}" width="5" height="11" fill="#1c49c9"/><path d="M89 {py+5.5}H116" stroke="#15131f" stroke-width="4.6" stroke-dasharray="4 2.2"/>'
    # escapes, sin brillo
    for x, yy, r in [((41, ly-4, 6.2), (54, ly-4.5, 6.2)), ((40, ly-4, 5.8), (52, ly-4.5, 5.8)), ((42, ly-4, 6.6), (56, ly-4.5, 6.6)), ((42, ly-4, 6.8), (57, ly-4.5, 6.8))][i]:
        s += dos(f'<circle cx="{x}" cy="{yy}" r="{r+1.4}" fill="{N}"/><circle cx="{x}" cy="{yy}" r="{r}" fill="url(#e{u})"/>')
    # alerones bajos
    def ala(d, br, f=f"url(#p{u})"): return dos(f'<path d="{d}" fill="{N}" stroke="{N}" stroke-width="5" stroke-linejoin="round"/>')+dos(f'<path d="{d}" fill="{f}"/><path d="{d}" fill="url(#s{u})" opacity=".8"/>')+dos(f'<path d="{br}" fill="none" stroke="#fff" stroke-width="1.8" opacity=".85" stroke-linecap="round"/>')
    if i == 0: s += ala(f"M0 {by-3} H{bw-8} C{bw+6} {by-3} {bw+13} {by} {bw+17} {by+5} L{bw+10} {by+7} C{bw} {by+4} {bw-12} {by+5} 0 {by+5}Z", f"M0 {by-1.4} H{bw-8} C{bw+2} {by-1.4} {bw+8} {by} {bw+12} {by+3}")
    if i == 1: s += ala(f"M0 {by-6} C{bw*.6:.0f} {by-6} {bw} {by-4} {bw+10} {by-1} L{bw+13} {by+7} C{bw} {by+3} {bw*.6:.0f} {by+3} 0 {by+3}Z", f"M0 {by-4.4} C{bw*.6:.0f} {by-4.4} {bw} {by-2.6} {bw+8} {by}")
    if i == 2: s += dos(f'<path d="M44 {by+2} L48 {by-9} H55 L54 {by+2}Z" fill="#11131f" stroke="{N}" stroke-width="2.5"/>')+ala(f"M0 {by-15} C40 {by-15} 70 {by-14} 90 {by-12} L91 {by-6} C70 {by-8} 40 {by-8} 0 {by-8}Z", f"M0 {by-13.4} C40 {by-13.4} 68 {by-12.6} 86 {by-11}")+dos(f'<path d="M88 {by-17} L95 {by-16} L96 {by+1} L89 {by-2}Z" fill="{m}" stroke="{N}" stroke-width="3" stroke-linejoin="round"/>')
    if i == 3: s += dos(f'<path d="M40 {by+2} L46 {by-11} H53 L51 {by+2}Z" fill="#0f0a1f" stroke="{N}" stroke-width="2.5"/>')+ala(f"M0 {by-13} C26 {by-13} 50 {by-18} 92 {by-18} L93 {by-11} C60 {by-11} 30 {by-6} 0 {by-6}Z", f"M0 {by-11.4} C26 {by-11.4} 50 {by-16.4} 88 {by-16.4}")+dos(f'<path d="M0 {by-7.4} C30 {by-7.4} 60 {by-12.4} 91 {by-12.4}" fill="none" stroke="#ffc22e" stroke-width="2.6"/><path d="M90 {by-25} L99 {by-22} L99 {by-1} L91 {by-6}Z" fill="url(#oro)" stroke="{N}" stroke-width="3" stroke-linejoin="round"/>')+D.corona(100, 47, .78)
    return s
