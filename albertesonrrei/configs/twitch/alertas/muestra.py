#!/usr/bin/env python3
"""Une las alertas sobre una partida de Albert para ensenarselas, con sonido. Uso: python .../muestra.py CARPETA (con los .webm y txt_*.png) PARTIDA.mkv SALIDA.mp4"""
import subprocess, sys
from pathlib import Path
C, PAR, SAL = Path(sys.argv[1]), sys.argv[2], sys.argv[3]; MAR = "C:/Albert/Grabaciones/escena_obs/marco_camara.png"
# nombre, video, texto, duracion, texto de..a, rotulo
L = [("seguidor", "seguidor2_demo", "seg", 5.2, .9, 4.2, "1 · Seguidor")]+[(f"tren{k}", f"fiesta{k}", f"tren{k}", 7.1, .5, 6.3, f"2 · Tren del hype, nivel {k}") for k in (1, 3, 5)]+[("raid", "raid", "raid", 6.2, .9, 5.4, "3 · Raid")]
solo = sys.argv[4].split(",") if len(sys.argv) > 4 else None; hechos = []
for k, (n, v, t, d, a, b, rot) in enumerate(L):
    o = C/f"m_{n}.mp4"; hechos.append(o)
    if solo and n not in solo: continue
    f = f"[3]scale=iw/2:-1[mk];[0]scale=1280:720,fps=30,setsar=1[b0];[b0][mk]overlay=17:215[b];[2]format=rgba,fade=in:st={a}:d=0.18:alpha=1,fade=out:st={b}:d=0.25:alpha=1[tx];"
    f += "[1]fps=30,scale=1280:720[al];[b][al]overlay=0:0[x];[x][tx]overlay=0:0[c]"
    r = rot.replace("·", "-"); f += f";[c]drawbox=x=880:y=12:w=390:h=44:color=black@0.6:t=fill,drawtext=fontfile='C\\:/Windows/Fonts/ariblk.ttf':text='{r}':x=895:y=22:fontsize=19:fontcolor=white[v];[1:a]loudnorm=I=-17:TP=-1.5,aresample=48000,apad[au]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str([150, 184, 252, 286, 218][k]), "-t", str(d), "-i", PAR, "-c:v", "libvpx-vp9", "-i", str(C/f"{v}.webm"), "-loop", "1", "-t", str(d), "-i", str(C/f"txt_{t}.png"), "-i", MAR, "-filter_complex", f, "-map", "[v]", "-map", "[au]", "-t", str(d), "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-ac", "2", str(o)], check=True); print(n, flush=True)
if all(x.exists() for x in hechos):
    (C/"l.txt").write_text("".join(f"file '{x.as_posix()}'\n" for x in hechos)); subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", str(C/"l.txt"), "-c", "copy", "-movflags", "+faststart", SAL], check=True); print("UNIDO")
