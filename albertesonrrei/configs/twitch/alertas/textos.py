#!/usr/bin/env python3
"""Textos de muestra de las alertas (1280x720, transparentes) para ensenarlas; en Twitch los escribe la propia alerta. Uso: python .../textos.py CARPETA_TEMPORAL SALIDA"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from boceto_emblemas import captura, RAIZ
OUT = Path(sys.argv[2]); N = "#0b0916"
css = f"""<style>@font-face{{font-family:K;src:url('{(RAIZ/'fonts/InterDisplay-BlackItalic.otf').as_uri()}')}}@font-face{{font-family:B;src:url('{(RAIZ/'fonts/Inter-ExtraBold.otf').as_uri()}')}}body{{width:1280px}}
.p{{position:relative;width:1280px;height:720px;overflow:hidden}}.p>*{{position:absolute;left:0;right:0;text-align:center;margin:0}}.t{{font:66px K;color:#fff;-webkit-text-stroke:11px {N};paint-order:stroke fill;text-shadow:0 0 16px var(--c),0 0 34px var(--c);letter-spacing:1px}}
.s{{font:700 30px 'Arial Rounded MT Bold','Arial Rounded MT';color:#fff;-webkit-text-stroke:7px {N};paint-order:stroke fill}}.s b{{color:#ffe14a}}.g{{font-size:40px}}
.m{{width:430px;margin:0 auto!important;height:78px;background:linear-gradient(#fff,#c3cbe0);border:5px solid {N};border-radius:13px;box-shadow:inset 0 0 0 3px #1b1a26;font:700 46px/68px Bahnschrift;letter-spacing:2px;color:#14131c;padding-left:44px;overflow:hidden}}.m i{{position:absolute;left:3px;top:3px;bottom:3px;width:44px;background:#6a1bd6;border-radius:7px 0 0 7px;font:13px/92px B;color:#fff;letter-spacing:0}}.m i::before{{content:'★';position:absolute;left:0;right:0;top:-22px;color:#ffc928;font-size:20px}}
.l{{left:30px!important;right:auto!important;bottom:20px;font:20px B;color:#fff;background:{N}cc;padding:8px 14px;border-radius:9px}}</style>"""
def sub(n, m): return f'<div class=m style="top:540px"><i>SUB</i>{n}</div><p class=s style="top:632px">¡al garaje! · {m}</p>'
TR = [("se ha salido de la vía", "#a855ff"), ("¡contra el muro!", "#a855ff"), ("¡choque frontal!", "#ff5cae"), ("¡ha volado!", "#ff8a12"), ("¡ESTO HA REVENTADO!", "#ff3017")]
P = {"bits": '<p class=t style="top:448px;--c:#14d3ac">5.000 BITS</p><p class="s g" style="top:530px"><b>ElVecino33</b></p><p class=s style="top:584px;font-size:25px">no llega ni para una junta, pero gracias</p>',
     "raid": '<p class=t style="top:250px;font-size:92px;--c:#ff3038">¡REDADA!</p><p class="s g" style="top:365px"><b>DonSiniestro</b> llega con <b>25</b> pelotuditos</p><p class=s style="top:424px">Mantengan la calma</p>',
     "sub_bes": sub("VALVULITA", "lleva 1 mes"), "sub_dep": sub("TURBO_NICO", "lleva 3 meses"), "sub_sup": sub("LATUERCA", "lleva 6 meses"), "sub_ley": sub("APOLOFAN", "lleva 12 meses"),
     **{f"tren{k+1}": f'<p class=t style="top:60px;--c:{c}">¡TREN DEL HYPE!</p><p class="s g" style="top:146px"><b>NIVEL {k+1}</b> · {t}</p>' for k, (t, c) in enumerate(TR)},
     "seg": '<p class=s style="top:136px;left:0;font-size:37px;color:#1a1440;-webkit-text-stroke:0">LaTuerca</p><p class=s style="top:186px;font-size:20px;color:#6a1bd6;-webkit-text-stroke:0">¡nuevo pelotudito!</p>'}
im = captura(css+"".join(f"<div class=p>{h}</div>" for h in P.values()), "textos", 1280, 720*len(P))
for k, n in enumerate(P): im.crop((0, k*720, 1280, k*720+720)).save(OUT/f"txt_{n}.png")
print(im.size)
