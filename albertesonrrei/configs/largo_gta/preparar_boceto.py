"""Boceto barato (854x480) del largo de GTA 6, capítulo a capítulo. No es el montaje final.
Uso: LARGO_RAIZ=.../largo_gta CRUDO_RAIZ=.../vod24 python preparar_boceto.py [--hojas] [--solo 5,10] [--unir]
Cada capítulo queda en boceto/cap/NN.mkv: para cambiar uno, --solo NN. Solo se unen con --unir.
"""
import json, os, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

R = os.environ["LARGO_RAIZ"]; C = os.environ["CRUDO_RAIZ"]
SAL = os.path.join(R, "boceto"); CAP = os.path.join(SAL, "cap"); TMP = os.path.join(SAL, "tmp")
for d in (CAP, TMP):
    os.makedirs(d, exist_ok=True)
W, H, FPS = 854, 480, 30
yt = lambda v: (f"{R}/fuera/yt/{v}.mkv", 0)
A, B, E = yt("W93YYRBoFZ4"), yt("ROv_ldf1esk"), yt("zB5-oCr5kMQ")
T1, T2, T3 = [(f"{R}/fuera/trozos/tw_{x}.mp4", int(x.split("-")[0]) - .02) for x in ("3240-3480", "3795-4175", "5585-5960")]
N2, N3, N4 = [(f"{C}/n{i}.mkv", 0) for i in (2, 3, 4)]
MUDO, TAPAR = "mudo", "tapar"                  # MUDO: radio con letra sexual (n4 7486-7618). TAPAR: mural y estantería

# (número, título, frase del narrador, trozos)
CAPS = [
    ("", "", "Este es el Alberte. Dice que los NPC le odian sin motivo. Vamos a enseñar los motivos.",
     [(N2, 91.5, 98.5), (N3, 110.2, 112.5), (N3, 124.1, 126.9), (N3, 141.9, 143.9), (N2, 146.1, 148.5), (N2, 164.7, 167.1), (N2, 253.4, 256)]),
    ("1", "Aún no he hecho nada", "", [(T2, 3809.9, 3827.0), (T2, 3843.2, 3861.5), (T2, 3946.4, 3984.0), (T2, 4001.6, 4024.4), (T2, 4040.5, 4051.7)]),
    ("2", "El coche del vecino", "", [(T1, 3247.1, 3262.3), (T1, 3301.0, 3319), (T1, 3326, 3362.2)]),
    ("3", "Le robo el altavoz", "Prueba número tres. Una persona tomando el sol. Grave error.", [(N4, 6735, 6750.3), (N4, 6754.55, 6783.7)]),
    ("4", "Un fontanero con una excavadora", "", [(T3, 5605.8, 5646.6), (T3, 5754.2, 5787.4), (T3, 5849.0, 5860.6)]),
    ("5", "Mi carrera promedio", "Le han dejado un coche. Prestado. Despedíos del coche.",
     [(N3, 1179, 1187.2), (N3, 1217.1, 1233.9), (N3, 1244.5, 1256.4), (N3, 1261.5, 1267), (N3, 1301.7, 1312.6), (N3, 1331.8, 1344), (N3, 1393.6, 1406.9)]),
    ("6", "Perdón, señora", "", [(T2, 4126.6, 4158)]),
    ("7", "El único que me quiere vive en un contenedor", "", [(E, 854, 884), (E, 907.1, 919.6)]),
    ("8", "La policía contra un patinete", "La policía de Leónida, contra un inútil en patinete. Va ganando el inútil.",
     [(N4, 7164, 7183.4), (N4, 7208.7, 7212.95), (N4, 7214, 7223.3), (N4, 7224.5, 7231), (N4, 7242.5, 7250), (N4, 7336.5, 7345.2), (N4, 7486.5, 7491.5, MUDO)]),
    ("9", "Atraco un banco con un lanzagranadas", "", [(B, 582.4, 599.2), (B, 606.8, 618.7), (B, 627.4, 642), (B, 670.7, 695.7)]),
    ("10", "El coche del principio", "¿Os acordáis del choque del principio? Pues el coche sigue vivo. De momento.",
     [(N2, 98.5, 109.2), (N2, 284.8, 294.4), (N2, 478.7, 483.4), (N2, 541, 574.6), (N2, 922.4, 929.3), (N2, 939.6, 943)]),
    ("11", "Así se paran las obras", "", [(A, 1510.0, 1543.35)]),
    ("12", "Los ciclistas", "", [(A, 702.0, 725.2), (A, 737.5, 758.2), (A, 776.3, 806.0)]),
    ("13", "Lucía está soltera", "", [(A, 1354.3, 1362.9), (A, 1370.1, 1388.9), (A, 1399.3, 1424.5), (A, 1431.3, 1436.2), (A, 1448.4, 1495.9)]),
    ("14", "La misión más rara que he hecho", "A partir de aquí hay spoilers. Si no te has pasado el juego, aguántate o vete.",
     [(N4, 4008.7, 4021.3, TAPAR), (N4, 4022.4, 4024.4, TAPAR), (N4, 4030.6, 4033.6, TAPAR), (N4, 4368.3, 4371.9, TAPAR), (N4, 4381.3, 4386.4),
      (N4, 4568.7, 4571, TAPAR), (N4, 4571, 4588.2), (N4, 4628.0, 4642), (N4, 4664, 4674.8), (N4, 4689.9, 4700), (N4, 4721, 4724.5), (N4, 4729, 4743.65)]),
    ("15", "Nunca conozcas a tus ídolos", "",
     [(N3, 500.2, 533.6), (N3, 687.6, 703.6), (N3, 720.5, 739.6), (N3, 748.4, 755.75), (N3, 761, 769.4), (N3, 786.8, 806.5)]),
    ("", "El que más me odia soy yo", "Después de media ciudad intentándolo, lo consiguió él.", [(N4, 7524, 7530.5, MUDO), (N4, 7610, 7618, MUDO)]),
    ("FIN", "SUSCRÍBETE · DALE LIKE · PÁSASELO A TUS AMIGOS", "Aquí irán la música, el logo y la despedida de Leónidas.", []),
]


def fuente(t, negra=True):
    return ImageFont.truetype("C:/Windows/Fonts/" + ("ariblk.ttf" if negra else "arialbd.ttf"), t)


def lineas(d, txt, f, ancho):
    out, l = [], ""
    for p in txt.split():
        if l and d.textlength(l + " " + p, font=f) > ancho:
            out.append(l); l = p
        else:
            l = (l + " " + p).strip()
    return out + [l]


def cartel(out, arriba, txt, color=(255, 210, 63), pie=""):
    im = Image.new("RGB", (W, H), (22, 20, 58)); d = ImageDraw.Draw(im); y = 110
    for t, f, c in ((arriba, fuente(30), color), (txt, fuente(42), "white"), (pie, fuente(20, False), (190, 200, 255))):
        if t:
            for l in lineas(d, t, f, W - 90):
                d.text((W / 2, y), l, font=f, fill=c, anchor="ma"); y += int(f.size * 1.35)
            y += 16
    im.save(out)


def banda(out, txt):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); f = fuente(20, False); ls = lineas(d, "NARRADOR: " + txt, f, W - 80)
    alto = 26 * len(ls) + 14; d.rectangle((0, 0, W, alto), fill=(10, 10, 30, 215))
    for i, l in enumerate(ls):
        d.text((W / 2, 7 + 26 * i), l, font=f, fill=(255, 210, 63), anchor="ma")
    im.save(out)


def tapado(src, a, b):
    """Mural y estantería desenfocados con la receta de preparar_mision_rara.py."""
    o = os.path.join(TMP, f"tapado_{a:.1f}_{b:.1f}.mkv")
    if not os.path.exists(o):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vod24"))
        from preparar_mision_rara import tapar
        tapar(src, a, b, o + ".tmp.mkv"); os.replace(o + ".tmp.mkv", o)
    return o


def plan(i):
    """Piezas del capítulo i: carteles (imagen, segundos) y trozos."""
    num, tit, narr, tr = CAPS[i]; ps = []
    if num == "14":
        p = f"{TMP}/spoilers.png"; cartel(p, "AVISO", "SPOILERS DE LA HISTORIA", (255, 80, 80), "A partir de aquí se cuenta el final"); ps.append((p, 3))
    if tit:
        p = f"{TMP}/c{i:02d}.png"
        cartel(p, {"": "REMATE", "FIN": ""}.get(num, f"CAPÍTULO {num}"), tit, pie="NARRADOR: " + narr if num == "FIN" else "")
        ps.append((p, 8 if num == "FIN" else 1.5))
    return ps, tr


def capitulo(i):
    num, tit, narr, tr = CAPS[i]; ps, _ = plan(i); ent, fl, et, t = [], [], "", 0.0; k = 0
    for p, s in ps:
        ent += ["-loop", "1", "-framerate", str(FPS), "-t", str(s), "-i", p]
        fl += [f"[{k}:v]format=yuv420p,setsar=1,trim=end_frame={round(s * FPS)}[v{k}]", f"anullsrc=r=48000:cl=stereo,atrim=0:{s}[a{k}]"]; k += 1; t += s
    ini = t
    for x in tr:
        (src, off), a, b = x[:3]; op = x[3] if len(x) > 3 else ""; n = round((b - a) * FPS); d = n / FPS
        if op == TAPAR:
            src, a, off = tapado(src, a, b), 0, 0
        ent += ["-ss", f"{a - off:.3f}", "-t", f"{d + .3:.3f}", "-i", src]
        fl.append(f"[{k}:v:0]setpts=PTS-STARTPTS,fps={FPS},scale={W}:{H},setsar=1,format=yuv420p,tpad=stop_mode=clone:stop=9,trim=end_frame={n}[v{k}]")
        fl.append(f"[{k}:a:0]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{d:.4f},afade=t=in:d=0.03,afade=t=out:st={d - .04:.4f}:d=0.04"
                  + (",volume=0" if op == MUDO else "") + f"[a{k}]"); k += 1; t += d
    fl.append("".join(f"[v{j}][a{j}]" for j in range(k)) + f"concat=n={k}:v=1:a=1[v][a]"); v = "[v]"
    if narr and num != "FIN":
        p = f"{TMP}/n{i:02d}.png"; banda(p, narr); ent += ["-i", p]
        t0 = ini + (7 if i == 0 else 0); fl.append(f"[v][{k}:v]overlay=0:0:enable='between(t,{t0},{t0 + (14 if i == 0 else 6)})'[w]"); v = "[w]"
    o = f"{CAP}/{i:02d}.mkv"
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", ";".join(fl), "-map", v, "-map", "[a]", "-c:v", "libx264", "-preset", "ultrafast",
                        "-crf", "28", "-maxrate", "1150k", "-bufsize", "2300k", "-g", "60", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", o + ".tmp.mkv"], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"cap {i}: {r.stderr[-1500:]}")
    os.replace(o + ".tmp.mkv", o); print(i, tit, round(t, 2), flush=True)


def sonda(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)


def unir():
    """Iguala el volumen por capítulo (-16 LUFS medidos), une sin recodificar la imagen y apunta los minutos."""
    ent, fl, t, inf = [], [], 0.0, []
    with open(f"{TMP}/l.txt", "w", encoding="utf8") as f:
        for i, (num, tit, narr, tr) in enumerate(CAPS):
            p = f"{CAP}/{i:02d}.mkv"; f.write(f"file '{p}'\n"); d = sonda(p)
            m = subprocess.run(["ffmpeg", "-hide_banner", "-i", p, "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
            L = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1]); g = 0 if L < -60 else max(-15, min(18, -16 - L))
            ent += ["-i", p]; fl.append(f"[{i}:a]volume={g:.2f}dB,alimiter=limit=0.89:level=0[a{i}]")
            inf.append({"num": num, "titulo": tit or "Arranque", "inicio": f"{int(t // 60)}:{t % 60:04.1f}", "inicio_s": round(t, 2), "duracion_s": round(d, 2), "lufs_original": L, "ganancia_db": round(g, 1)}); t += d
    n = len(CAPS); fl.append("".join(f"[a{i}]" for i in range(n)) + f"concat=n={n}:v=0:a=1[a]"); wav = f"{TMP}/todo.wav"; o = f"{SAL}/boceto_largo_gta.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-filter_complex", ";".join(fl), "-map", "[a]", "-c:a", "pcm_s16le", wav], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{TMP}/l.txt", "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "112k", "-movflags", "+faststart", o], check=True)
    json.dump(inf, open(f"{SAL}/capitulos.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("TOTAL", round(t, 2), sonda(o), os.path.getsize(o) // 2**20, "MB")


def duraciones():
    inf = [{"archivo": f"cap/{i:02d}.mkv", "num": c[0], "titulo": c[1] or "Arranque", "duracion_s": round(sonda(f"{CAP}/{i:02d}.mkv"), 2),
            "trozos": [[os.path.basename(x[0][0]), *x[1:]] for x in c[3]]} for i, c in enumerate(CAPS) if os.path.exists(f"{CAP}/{i:02d}.mkv")]
    json.dump(inf, open(f"{SAL}/capitulos.json", "w", encoding="utf8"), ensure_ascii=False, indent=1); print("SUMA", round(sum(x["duracion_s"] for x in inf), 1))


def hojas():
    """Antes de renderizar: primer, último y un fotograma cada 2 s de cada trozo, con su segundo."""
    f = fuente(15, False)
    for i, (num, tit, narr, tr) in enumerate(CAPS):
        fs = []
        for x in tr:
            (src, off), a, b = x[:3]; ts = [a + .03]
            while ts[-1] + 2 < b - .6:
                ts.append(ts[-1] + 2)
            fs += [(src, off, t, j == 0) for j, t in enumerate(ts)] + [(src, off, b - .08, None)]
        if not fs:
            continue
        im = Image.new("RGB", (8 * 240, -(-len(fs) // 8) * 135))
        for j, (src, off, t, m) in enumerate(fs):
            r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t - off:.3f}", "-i", src, "-frames:v", "1", "-vf", "scale=240:135", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
            g = Image.frombytes("RGB", (240, 135), r); d = ImageDraw.Draw(g)
            d.text((3, 2), f"{t:.1f}", font=f, fill=(80, 255, 80) if m else ((255, 90, 90) if m is None else "white"), stroke_width=2, stroke_fill="black"); im.paste(g, (j % 8 * 240, j // 8 * 135))
        im.save(f"{TMP}/hoja_{i:02d}.jpg", quality=80); print("hoja", i, flush=True)


if __name__ == "__main__":
    if "--hojas" in sys.argv:
        hojas(); sys.exit()
    if "--unir" not in sys.argv:
        for i in ([int(x) for x in sys.argv[sys.argv.index("--solo") + 1].split(",")] if "--solo" in sys.argv else range(len(CAPS))):
            capitulo(i)
    if "--unir" in sys.argv:
        unir()
    else:
        duraciones()
