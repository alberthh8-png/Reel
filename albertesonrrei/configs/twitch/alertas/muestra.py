#!/usr/bin/env python3
"""Une las alertas sobre una partida de Albert para ensenarselas, con sonido. Uso: python .../muestra.py CARPETA (con los .webm y txt_*.png) PARTIDA.mkv SALIDA.mp4"""
import subprocess, sys
from pathlib import Path
C, PAR, SAL = Path(sys.argv[1]), sys.argv[2], sys.argv[3]; MAR = "C:/Albert/Grabaciones/escena_obs/marco_camara.png"
# nombre, video, texto, duracion, texto de..a, rotulo, colocacion (escala, x, y) solo para el seguidor
L = [("seg_a", "seguidor", "seg", 5.3, 1.3, 4.05, "1 · Seguidor", (.78, 640, 60)), ("seg_b", "seguidor", "seg", 5.3, 1.3, 4.05, "1 · Seguidor (en otro sitio)", (.62, 330, 190)),
     ("sub_bes", "coche_bes", "sub_bes", 5.2, .9, 4.1, "2 · Suscriptor, 1 mes", None), ("sub_dep", "coche_dep", "sub_dep", 5.2, .9, 4.1, "2 · Suscriptor, 3 meses", None), ("sub_sup", "coche_sup", "sub_sup", 5.2, .9, 4.1, "2 · Suscriptor, 6 meses", None), ("sub_ley", "coche_ley", "sub_ley", 5.2, .9, 4.1, "2 · Suscriptor, 12 meses", None)]
L += [(f"tren{k}", f"tren{k}", f"tren{k}", 5.3 if k < 5 else 6.2, .4, 4.9 if k < 5 else 5.8, f"3 · Tren del hype, nivel {k}", None) for k in range(1, 6)]+[("bits", "bits_3", "bits", 5.0, .62, 4.4, "4 · Bits", None), ("raid", "raid", "raid", 6.2, .9, 5.4, "5 · Raid", None)]
solo = sys.argv[4].split(",") if len(sys.argv) > 4 else None; hechos = []
for k, (n, v, t, d, a, b, rot, pos) in enumerate(L):
    o = C/f"m_{n}.mp4"; hechos.append(o)
    if solo and n not in solo: continue
    f = f"[3]scale=iw/2:-1[mk];[0]scale=1280:720,fps=30,setsar=1[b0];[b0][mk]overlay=17:215[b];[2]format=rgba,fade=in:st={a}:d=0.18:alpha=1,fade=out:st={b}:d=0.25:alpha=1[tx];"
    if pos: e, x, y = pos; f += f"[1]fps=30[al];[al]pad=1280:720:320:10:color=black@0[al2];[al2][tx]overlay=0:0:format=auto,crop=640:700:320:10,scale=iw*{e}:-1[q];[b][q]overlay={x}:{y}[c]"
    elif v.startswith("bits"): f += "[1]fps=30[al];[b][al]overlay=240:-10[x];[x][tx]overlay=0:0[c]"
    else: f += "[1]fps=30,scale=1280:720[al];[b][al]overlay=0:0[x];[x][tx]overlay=0:0[c]"
    r = rot.replace("·", "-"); f += f";[c]drawbox=x=880:y=664:w=390:h=44:color=black@0.6:t=fill,drawtext=fontfile='C\\:/Windows/Fonts/ariblk.ttf':text='{r}':x=895:y=674:fontsize=19:fontcolor=white[v];[1:a]loudnorm=I=-17:TP=-1.5,aresample=48000,apad[au]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(150+k*17+(40 if v == "raid" else 0)), "-t", str(d), "-i", PAR, "-c:v", "libvpx-vp9", "-i", str(C/f"{v}.webm"), "-loop", "1", "-t", str(d), "-i", str(C/f"txt_{t}.png"), "-i", MAR, "-filter_complex", f, "-map", "[v]", "-map", "[au]", "-t", str(d), "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ac", "2", str(o)], check=True); print(n, flush=True)
if all(x.exists() for x in hechos):
    (C/"l.txt").write_text("".join(f"file '{x.as_posix()}'\n" for x in hechos)); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(C/"l.txt"), "-c", "copy", "-movflags", "+faststart", SAL], check=True); print("UNIDO")
