#!/usr/bin/env python3
"""Saca un juego de 6 emblemas a 72/36/18 px (PNG, maximo 25 KB). Uso: python .../exportar_emblemas.py CARPETA_TEMPORAL bits|subs"""
import sys
from PIL import Image, ImageOps
import dibujos as D
from boceto_emblemas import captura, SAL
que = sys.argv[2]
if que == "bits": fn, noms = D.escudo_cristal, ["1", "100", "1000", "5000", "10000", "25000"]
else:
    import traseras; fn, noms = traseras.trasera, ["01_mes_bestia", "03_meses_deportivo", "06_meses_supercoche", "12_meses_leyenda"]
T = 448; R = captura("<div style='display:flex'>"+"".join(D.svg(fn(i), "-75 -62 325 325", T) for i in range(len(noms)))+"</div>", "exp_"+que, T*len(noms), T)
out = SAL/"LISTO_PARA_SUBIR"/{"bits": "5_emblemas_bits", "subs": "4_emblemas_suscriptores"}[que]; out.mkdir(exist_ok=True)
for i, n in enumerate(noms):
    im = R.crop((i*T, 0, i*T+T, T)); im = im.crop(im.getbbox()); l = max(im.size); c = Image.new("RGBA", (l, l), (0, 0, 0, 0)); c.paste(im, ((l-im.width)//2, (l-im.height)//2))
    for t in (72, 36, 18):
        p = out/f"{que}_{n}_{t}.png"; c.resize((t, t), Image.LANCZOS).save(p, optimize=True); assert p.stat().st_size < 25_000, p
print(que, "ok", max(p.stat().st_size for p in out.glob("*.png")), "bytes el mayor")
