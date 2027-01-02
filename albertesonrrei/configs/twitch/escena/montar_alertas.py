#!/usr/bin/env python3
"""Prepara las alertas: la pagina local que usa OBS (suscripciones, regalos, bits, raids, seguidores y tren del hype) y los cinco trenes con su texto.
Uso: python .../montar_alertas.py CARPETA (con sub_*.webm, seguidor2.webm, bits_*.webm, raid.webm, tren_n*.webm, pista_*.json y txt_tren*.png) pagina|trenes"""
import json, re, shutil, subprocess, sys
from pathlib import Path
AQ = Path(__file__).resolve().parent; RAIZ = AQ.parents[3]; C = Path(sys.argv[1]); OUT = Path("C:/Albert/Grabaciones/escena_obs/alertas"); OUT.mkdir(parents=True, exist_ok=True)
LUFS = {"bits": -17, "raid": -16, "sub": -18, "seguidor": -18}
def ff(*a): subprocess.run(["ffmpeg", "-v", "error", "-y", *map(str, a)], check=True)
def pagina():
    # sub_sup y pista_sup son los del azul realista (coche_sup2); sub_ley y pista_ley, los del morado realista (coche_ley3)
    for o, d in [("seguidor2", "seguidor"), ("raid", "raid")]+[(f"sub_{c}", f"sub_{c}") for c in ("bes", "dep", "sup", "ley")]+[(f"bits_{k}", f"bits_{k}") for k in range(6)]:     # el video no se toca: solo se iguala el volumen
        ff("-i", C/f"{o}.webm", "-c:v", "copy", "-af", f"loudnorm=I={LUFS[d.split('_')[0]]}:TP=-1.5,aresample=48000", "-c:a", "libopus", "-b:a", "112k", OUT/f"{d}.webm")
    X, Y, E = 150, 130, 1280/1536; pis = {}
    for c in ("bes", "dep", "sup", "ley"):
        es = {int(k): v for k, v in json.load(open(C/f"pista_{c}.json"))["esquinas"].items()}; ks = sorted(es); assert ks == list(range(ks[0], ks[-1]+1)); pis[c] = {"k0": ks[0], "q": [[[round((x-X)*E, 1), round((y-Y)*E, 1)] for x, y in es[k]] for k in ks]}
    (OUT/"alertas_neon.html").write_text((AQ/"alertas.html").read_text(encoding="utf8").replace("/*PISTAS*/{}", json.dumps(pis, separators=(",", ":"))), encoding="utf8"); shutil.copy(RAIZ/"fonts/InterDisplay-BlackItalic.otf", OUT/"titulo.otf"); print("pagina lista")
def trenes():
    for n in range(1, 6):   # el texto va dentro del video, porque cada nivel tiene el suyo
        ff("-c:v", "libvpx-vp9", "-i", C/f"tren_n{n}.webm", "-loop", "1", "-t", "7.6", "-i", C/f"txt_tren{n}.png", "-filter_complex", "[1]format=rgba,scale=960:540,fade=in:st=0.5:d=0.2:alpha=1,fade=out:st=6.8:d=0.3:alpha=1[t];[0][t]overlay=format=auto:shortest=1,format=yuva420p[v]", "-map", "[v]", "-map", "0:a", "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "38", "-deadline", "good", "-cpu-used", "6", "-row-mt", "1", "-threads", "4", "-auto-alt-ref", "0", "-g", "60", "-c:a", "copy", OUT/f"tren_nivel_{n}.webm")
        print("tren", n, round((OUT/f"tren_nivel_{n}.webm").stat().st_size/1e6, 1), "MB", flush=True)
{"pagina": pagina, "trenes": trenes}[sys.argv[2]]()
