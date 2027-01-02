#!/usr/bin/env python3
"""Las mismas alertas, para las Alertas de Twitch (HTML y CSS propios, sin JavaScript). La matricula sigue al coche con @keyframes.
Uso: python .../alertas_twitch.py CARPETA (con pista_*.json) SALIDA   -> SALIDA/<alerta>.html y .css, y prueba.html para verlas en local.
En el HTML, VIDEO_URL se cambia por la direccion del video en la biblioteca de Twitch. Twitch pone la clase "playing" a lo que lleva "has-animation" al empezar."""
import json, sys
from pathlib import Path
C, OUT = Path(sys.argv[1]), Path(sys.argv[2]); OUT.mkdir(parents=True, exist_ok=True)
X, Y, E, W, H = 150, 130, 1280/1536, 1200, 280                       # recorte del video y caja de la placa, como en alertas.html
BASE = """@font-face{font-family:Redondita;src:local("Arial Rounded MT Bold"),local("ArialRoundedMTBold")}
html{overflow:hidden}
body{margin:0}
.caja{position:absolute;left:0;top:0;width:1280px;height:720px;overflow:hidden}
.caja video{position:absolute;left:0;top:0;width:1280px;height:720px}
.linea{position:absolute;left:0;width:1280px;margin:0;text-align:center;white-space:nowrap;color:#fff;font-family:Redondita,"Arial Rounded MT Bold","Segoe UI",sans-serif;font-weight:400;-webkit-text-stroke:7px #0b0916;paint-order:stroke fill;opacity:0}
.linea b{color:#ffe14a;font-weight:400}
.linea.playing{animation:sale DURs linear both}
@keyframes sale{0%,AA%{opacity:0}AB%,BA%{opacity:1}BB%,100%{opacity:0}}
"""
PLACA = """.placa{position:absolute;left:0;top:0;width:1200px;height:280px;padding:8px 30px 0 180px;box-sizing:border-box;transform-origin:0 0;display:flex;align-items:center;justify-content:center;overflow:hidden;opacity:0}
.placa span{font-family:Bahnschrift,"Arial Narrow",sans-serif;font-weight:700;font-size:136px;max-width:100%;font-stretch:75%;line-height:.94;text-transform:uppercase;text-align:center;word-break:break-all;text-wrap:balance;color:#12101c}
.placa.playing{animation:placa DURs linear both}
"""
def textos(dur, a, b):
    p = lambda t: f"{100*t/dur:.2f}"; return BASE.replace("DUR", str(dur)).replace("AA", p(a)).replace("AB", p(a+.2)).replace("BA", p(b)).replace("BB", p(b+.2))
def placa(c, dur):
    """Un fotograma clave por cada 2 del video; la pista es afin, asi que basta matrix()."""
    es = {int(k): v for k, v in json.load(open(C/f"pista_{c}.json"))["esquinas"].items()}; ks = sorted(es); a, z = ks[0], ks[-1]; L = []
    for k in sorted({*range(a, z, 2), a+4, z-3, z}):
        (x0, y0), (x1, y1), _, (x3, y3) = [((x-X)*E, (y-Y)*E) for x, y in es[k]]; o = max(0, min(1, (k-a)/4, (z-k)/3))
        L.append(f"{100*k/25/dur:.2f}%{{opacity:{o:.2g};transform:matrix({(x1-x0)/W:.4f},{(y1-y0)/W:.4f},{(x3-x0)/H:.4f},{(y3-y0)/H:.4f},{x0:.1f},{y0:.1f})}}")
    return PLACA.replace("DUR", str(dur))+"@keyframes placa{0%{opacity:0}"+"".join(L)+"100%{opacity:0}}\n"
# Twitch arranca los videos en silencio y solo los activa si hay algun "has-animation": sin texto animado (los trenes), la marca va en la caja
def linea(k, y, z, t, c=None):
    """Twitch bloquea style="..." en el HTML, asi que la posicion de cada linea va en el CSS."""
    return f'  <p class="linea l{k}{" titulo" if c else ""} has-animation">{t}</p>\n', f".l{k}{{top:{y}px;font-size:{z}px"+(f";text-shadow:0 0 16px {c},0 0 34px {c}" if c else "")+"}\n"
def alerta(n, video, c, dur, a, b, lin, nombre="{username}", extra=""):
    L = [linea(k, *l) for k, l in enumerate(lin, 1)]; h = f'<div class="caja{"" if lin else " has-animation"}">\n  <video id="main-image" src="VIDEO_URL" autoplay playsinline></video>\n'+(f'  <div class="placa has-animation"><span>{nombre}</span></div>\n' if c else "")+"".join(a for a, _ in L)+"</div>\n"
    css = textos(dur, a, b)+"".join(x for _, x in L)+extra+(placa(c, dur) if c else ""); (OUT/f"{n}.html").write_text(h, encoding="utf8"); (OUT/f"{n}.css").write_text(css, encoding="utf8"); return n, video, h, css
hechas = [alerta(f"sub_{m}", f"sub_{c}", c, 5.2, .8, 4.2, [(612, 38, "¡Al garaje, <b>{username}</b>!"), (660, 26, t)]) for m, c, t in [(1, "bes", "nueva suscripción"), (2, "bes", "ya van {tenure} meses"), (3, "dep", "ya van {tenure} meses"), (6, "sup", "ya van {tenure} meses"), (12, "ley", "ya van {tenure} meses")]]
hechas.append(alerta("seguidor", "seguidor", "dep", 5.2, .8, 4.2, [(628, 40, "<b>¡Nuevo pelotudito!</b>")]))
# regalos a la comunidad: "al menos" N; el regalo suelto lleva tambien a quien va
for m, c, v in [(1, "bes", "sub_bes"), (5, "dep", "sub_dep"), (10, "sup", "sub_sup"), (20, "ley", "sub_ley")]: hechas.append(alerta(f"regalo_{m}", v, c, 5.2, .8, 4.2, [(612, 38, "<b>{sender}</b> regala {amount} subs" if m > 1 else "<b>{sender}</b> regala subs: {amount}"), (660, 26, "¡ronda de coches para todos!")], "{sender}"))
hechas.append(alerta("regalo_suelto", "sub_bes", "bes", 5.2, .8, 4.2, [(612, 38, "<b>{sender}</b> regala una sub"), (660, 26, "para {username}")], "{sender}"))
for n, t, u in [("regalo_anon", "<b>Un anónimo</b> regala subs: {amount}", "¡ronda de coches para todos!"), ("regalo_anon_suelto", "<b>Un anónimo</b> regala una sub", "para {username}")]: hechas.append(alerta(n, "sub_bes", "bes", 5.2, .8, 4.2, [(612, 38, t), (660, 26, u)], "Anónimo"))
TIT = '.titulo{font-family:"Inter Display","Arial Black",sans-serif;font-weight:900;font-style:italic;letter-spacing:1px;-webkit-text-stroke-width:11px}\n'; BIT = ".caja video{left:240px;top:-10px;width:800px;height:560px}\n"
for k, (m, f, c) in enumerate([(1, "¡todo suma, pelotudito!", "#d9772f"), (100, "¡directo al depósito de nitro!", "#aab6c9"), (1000, "¡golazo por toda la escuadra!", "#ffb400"), (5000, "¡esto no se saca ni atracando el banco!", "#14d3ac"), (10000, "¡cinco estrellas de búsqueda por esto!", "#1b96ff"), (25000, "¡leyenda absoluta del canal!", "#b13dff")]): hechas.append(alerta(f"bits_{m}", f"bits_{k}", None, 4.8, .62, 4.3, [(448, 66, "{amount} BITS", c), (530, 40, "<b>{username}</b>"), (584, 25, f)], extra=BIT+TIT))
hechas.append(alerta("raid", "raid", None, 6, .9, 5.4, [(250, 92, "¡REDADA!", "#ff3038"), (365, 40, "<b>{username}</b> llega con <b>{amount}</b> pelotuditos"), (424, 30, "Mantengan la calma")], extra=TIT))
for k in range(1, 6): hechas.append(alerta(f"tren_{k}", f"tren_nivel_{k}", None, 7.6, .5, 6.8, []))      # el texto ya va dentro del video
def prueba(n, video, h, css, nombre):
    for k, v in {"{username}": nombre, "{tenure}": "12", "{sender}": nombre, "{amount}": "5000", "VIDEO_URL": f"{video}.webm"}.items(): h = h.replace(k, v)
    (OUT/f"prueba_{n}.html").write_text(f'<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:#333}}{css}</style>{h}<script>const v=document.querySelector("video");v.muted=true;v.play();v.addEventListener("playing",()=>document.querySelectorAll(".has-animation").forEach(e=>e.classList.add("playing")),{{once:true}})</script>', encoding="utf8")
for x in hechas: prueba(*x, sys.argv[3] if len(sys.argv) > 3 else "ApoloFan"); print(x[0], len(x[2]), len(x[3]))
(OUT/"todas.json").write_text(json.dumps({n: [v, h, c] for n, v, h, c in hechas}, ensure_ascii=False), encoding="utf8")       # para cargarlas de golpe en el editor de Twitch
