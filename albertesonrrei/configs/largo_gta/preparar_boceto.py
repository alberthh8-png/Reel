"""Boceto barato (854x480) del largo de GTA 6 a partir de guion2.json, trozo a trozo. No es el montaje final.
Uso: LARGO_RAIZ=.../largo_gta python preparar_boceto.py [--solo 12,40] [--unir]
Cada trozo queda en boceto/pz/NNN.mkv (número «n» del guion) y los carteles en boceto/pz/cNN.mkv.
Sin argumentos hace lo que falte y une; --solo rehace esos trozos y une; --unir solo une.
"""
import json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
from PIL import Image, ImageDraw, ImageFont

R = os.environ["LARGO_RAIZ"]
SAL = os.path.join(R, "boceto"); PZ = os.path.join(SAL, "pz"); TMP = os.path.join(SAL, "tmp")
for d in (PZ, TMP):
    os.makedirs(d, exist_ok=True)
W, H, FPS = 854, 480, 30
G = json.load(open(os.path.join(R, "guion2.json"), encoding="utf8"))["guion"]

# Cortes ajustados a la palabra (o al subtítulo del juego): n -> (desde, hasta) del archivo
AJ = {1: (139.15, 145.0), 3: (374.9, 381.35), 5: (48.25, 66.5), 7: (155.02, 189.15), 9: (6754.55, 6783.7), 12: (7.1, 21.7), 13: (62.4, 79.02), 14: (86.02, 122.1),
      15: (331.6, 363.3), 17: (18077.7, 18088.3), 19: (236, 239.2), 20: (71.8, 75.3), 21: (72.2, 76.5), 22: (286.0, 290.05), 25: (1066.25, 1070.35), 27: (1370.45, 1377.0),
      28: (20.9, 61.6), 29: (169.3, 198.6), 30: (264.1, 275.0), 32: (206.7, 229.6), 40: (582.4, 599.2), 41: (606.8, 618.7), 42: (627.4, 642.0), 43: (670.7, 695.7),
      45: (219, 223.1), 46: (285.6, 290.0), 47: (703.95, 723.5), 48: (737.5, 758.0), 49: (779.4, 806.0), 51: (80.2, 84.6), 52: (395.45, 399.6), 54: (419.9, 421.75),
      56: (542.55, 547.1), 57: (1056.5, 1061.95), 64: (4381.3, 4386.4), 65: (7793.5, 7804.1), 66: (7819.1, 7832.0), 67: (7866.0, 7873.72), 68: (7880.5, 7887.2),
      71: (375, 396.58), 72: (8236, 8282.7), 73: (14102.7, 14119.0), 74: (14230.2, 14255.8), 75: (14266.8, 14295.45), 76: (14638.2, 14641.5), 77: (14845, 14851.6),
      78: (14879.95, 14891.8), 79: (14902.1, 14921.9), 82: (17227.9, 17246), 83: (17462.7, 17482), 84: (17754, 17768.9), 85: (17800, 17808.8), 86: (17845, 17862.9),
      87: (1431.3, 1436.2), 88: (1448.5, 1495.95), 89: (18218.2, 18235), 91: (18283.85, 18314.5)}
MUDO = {38, 44, 93, 94, 96}                                        # sin sonido original, obligatorio
BAJO = {2: .15, 6: .15, 10: .15, 16: .15, 31: .15, 39: .15, 70: .15, 95: .15, 11: .4, 33: .3}
TAPAR = {60, 61, 62, 63}                                           # mural y estantería
RECORTE = {31: (.47, [(57.8, .19), (58.5, .10), (59.2, .11), (59.9, .17), (60.6, .25), (61.0, .36), (61.5, .42)])}   # L3: de hombros para arriba, siguiéndola
# Cuadros desenfocados: n -> [(ancho, alto, y, hasta, [(segundo del archivo, x)...])] en fracción de la imagen
CUADRO = {65: [(.21, .48, .04, 7796.55, [(7793.5, .67), (7796.5, .67)])],
          67: [(.37, .53, .04, 7873.9, [(7871.05, .60), (7873.8, .60)])],
          76: [(.25, .53, .03, 14642, [(14638.2, .315), (14638.7, .28), (14639.2, .28), (14639.7, .305), (14640.2, .335), (14640.7, .345), (14641.2, .43), (14641.5, .47)])],
          82: [(.27, .52, .10, 17234.58, [(17233.5, .55), (17233.8, .56), (17234.1, .62), (17234.4, .66)]),
               (.28, .47, 0, 17238.17, [(17236.0, .49), (17236.2, .49), (17236.5, .445), (17236.8, .505), (17237.1, .515), (17237.4, .58), (17237.7, .66), (17238.0, .72)])]}
ROSA = {78}                                                        # el mismo cuadro con la cámara suelta: se busca por color
LUCIA = {"L2_conduce", "L1_movil_sofa", "A2L", "L12_conduce_2", "L3_gimnasio", "L10_hall_hotel", "L6_copa", "A5L", "A1L", "L7_mira_el_mar"}
JASON = {"J2_arbol", "F13", "J4_atropello_playa", "C1", "J3_levanta_persona", "F07", "J6_cerveza_huyendo", "F11", "A1J", "J7_cae_azotea"}
OSCURO = {47: 1.3, 48: 1.3, 49: 1.45, 58: 1.35, 60: 1.35, 61: 1.35, 62: 1.35, 63: 1.35, 64: 1.35, 77: 1.35, 78: 1.4, 79: 1.3, 53: 1.25, 80: 1.4, 81: 1.3, 84: 1.25, 85: 1.4, 86: 1.25, 65: 1.25, 66: 1.25, 67: 1.2, 68: 1.25, 69: 1.25}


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


def lectura(txt):
    return round(len(txt) / 16 + .8, 1)


def cartel(out, txt, narr, rojo):
    im = Image.new("RGB", (W, H), (70, 14, 24) if rojo else (22, 20, 58)); d = ImageDraw.Draw(im); f = fuente(42); ls = lineas(d, txt, f, W - 90); y = 220 - 28 * len(ls)
    for l in ls:
        d.text((W / 2, y), l, font=f, fill="white", anchor="ma"); y += 56
    if narr:
        f = fuente(22, False); y += 24
        for l in lineas(d, "NARRADOR: " + narr, f, W - 110):
            d.text((W / 2, y), l, font=f, fill=(255, 210, 63), anchor="ma"); y += 30
    im.save(out)


def capa(out, narr="", rotulo="", titulo=""):
    im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im)
    if narr:
        f = fuente(20, False); ls = lineas(d, "NARRADOR: " + narr, f, W - 80); d.rectangle((0, 0, W, 26 * len(ls) + 14), fill=(10, 10, 30, 215))
        for i, l in enumerate(ls):
            d.text((W / 2, 7 + 26 * i), l, font=f, fill=(255, 210, 63), anchor="ma")
    if rotulo:
        f = fuente(22); a = d.textlength(rotulo, font=f) + 24; c = (214, 60, 140, 235) if rotulo == "LUCÍA" else (30, 110, 220, 235)
        d.rounded_rectangle((W - a - 14, 76, W - 14, 112), 8, fill=c); d.text((W - 14 - a / 2, 94), rotulo, font=f, fill="white", anchor="mm")
    if titulo:
        f = fuente(36); d.rectangle((0, 330, W, 400), fill=(22, 20, 58, 225)); d.text((W / 2, 365), titulo, font=f, fill="white", anchor="mm")
    im.save(out)


def tapado(src, a, b):
    """Mural y estantería desenfocados con la receta de preparar_mision_rara.py."""
    o = os.path.join(TMP, f"tapado_{a:.1f}_{b:.1f}.mkv")
    if not os.path.exists(o):
        sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vod24"))
        from preparar_mision_rara import tapar
        tapar(src, a, b, o + ".tmp.mkv"); os.replace(o + ".tmp.mkv", o)
    return o


def rosa(src, a, b):
    """Desenfoca el cuadro rosa de la sala de billar allí donde aparezca (por color, solo en la parte alta)."""
    import cv2, numpy as np
    o = os.path.join(TMP, f"rosa_{a:.2f}_{b:.2f}.mkv")
    if os.path.exists(o):
        return o
    e = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a + .2:.3f}", "-i", src, "-an", "-vf", f"fps={FPS},scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    s = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-ss", f"{a:.3f}", "-t", f"{b - a + .2:.3f}", "-i", src,
                          "-map", "0:v", "-map", "1:a:0", "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-c:a", "pcm_s16le", o + ".tmp.mkv"], stdin=subprocess.PIPE)
    while len(r := e.stdout.read(W * H * 3)) == W * H * 3:
        f = np.frombuffer(r, np.uint8).reshape(H, W, 3); h, sa, v = cv2.split(cv2.cvtColor(f, cv2.COLOR_BGR2HSV))
        m = ((h > 150) & (h < 177) & (sa > 110) & (v > 60)).astype(np.uint8) * 255; m[int(H * .58):] = 0
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); m = cv2.dilate(m, np.ones((27, 27), np.uint8))
        m = cv2.GaussianBlur(m, (0, 0), 5).astype(np.float32)[..., None] / 255; s.stdin.write((f * (1 - m) + cv2.GaussianBlur(f, (0, 0), 16) * m).astype(np.uint8).tobytes())
    s.stdin.close(); e.wait(); s.wait(); os.replace(o + ".tmp.mkv", o)
    return o


COD = ["-c:v", "libx264", "-preset", "ultrafast", "-crf", "28", "-maxrate", "1500k", "-bufsize", "3000k", "-g", "60", "-pix_fmt", "yuv420p", "-video_track_timescale", "15360", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2"]


def ff(args, o):
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-filter_complex_threads", "2", *args, *COD, o + ".tmp.mkv"], capture_output=True, text=True)
    if r.returncode:
        raise SystemExit(f"{o}: {r.stderr[-1500:]}")
    os.replace(o + ".tmp.mkv", o); print(os.path.basename(o), flush=True)


def plano(img, s, o):
    ff(["-loop", "1", "-framerate", str(FPS), "-t", str(s), "-i", img, "-f", "lavfi", "-t", str(s), "-i", "anullsrc=r=48000:cl=stereo", "-vf", "format=yuv420p,setsar=1", "-frames:v", str(round(s * FPS))], o)


def interp(ks, a):
    """Expresión de ffmpeg con interpolación lineal entre (segundo, x)."""
    e = str(ks[-1][1])
    for (t0, x0), (t1, x1) in reversed(list(zip(ks, ks[1:]))):
        e = f"if(lt(t,{t1 - a:.3f}),{x0}+({x1 - x0:.4f})*(t-{t0 - a:.3f})/{t1 - t0:.3f},{e})"
    return e


def trozo(b, t, i):
    n = t["n"]; src = t["archivo"]; a, z = AJ.get(n, (t["desde"], t["hasta"])); nf = round((z - a) * FPS); d = nf / FPS; ini = a
    if n in TAPAR:
        src, ini = tapado(src, t["desde"], t["hasta"]), 0
    if n in ROSA:
        src, ini = rosa(src, a, z), 0
    tw = os.path.basename(src).startswith("tw_"); eq = "eq=contrast=1.14:saturation=1.35:gamma=0.92," if tw else (f"eq=gamma={OSCURO[n]}," if n in OSCURO else "")
    rec = f"crop=iw*{RECORTE[n][0]}:ih*{RECORTE[n][0]}:'iw*({interp(RECORTE[n][1], a)})':0," if n in RECORTE else ""
    fl = [f"[0:v:0]setpts=PTS-STARTPTS,fps={FPS},{rec}scale={W}:{H},setsar=1,{eq}format=yuv420p,tpad=stop_mode=clone:stop=9,trim=end_frame={nf}[v]"]; v = "[v]"
    for q, (an, al, y, fin, ks) in enumerate(CUADRO.get(n, [])):
        aw, ah = int(W * an) // 2 * 2, int(H * al) // 2 * 2; x = interp(ks, a)
        fl.append(f"{v}split[b{q}0][b{q}1];[b{q}1]crop={aw}:{ah}:x='{W}*({x})':y={int(H * y)},gblur=sigma=16[b{q}2];[b{q}0][b{q}2]overlay=x='{W}*({x})':y={int(H * y)}:eval=frame:enable='between(t,{ks[0][0] - a:.3f},{fin - a:.3f})'[w{q}]"); v = f"[w{q}]"
    ent = ["-ss", f"{ini:.3f}", "-t", f"{d + .4:.3f}", "-i", src]; k = 1
    par = "pareja" in b["bloque"]; rot = "LUCÍA" if par and t["id"] in LUCIA else ("JASON" if par and t["id"] in JASON else "")
    if rot == "JASON" and any(x["id"] == t["id"] for x in b["trozos"][:i]):
        rot = ""
    capas = []
    if rot:
        capas.append((dict(rotulo=rot), 0, min(d, 5)))
    if b["leonidas"] and i == 0 and b["orden"] not in (10, 17, 18, 24, 29):
        capas.append((dict(narr=b["leonidas"]), 0, max(2.5, lectura(b["leonidas"]) - (b["cartel_s"] if b["cartel"] else 0))))
    if n == 40:
        capas.append((dict(titulo=b["cartel"]), 0, 2))
    for j, (kw, t0, t1) in enumerate(capas):
        p = f"{TMP}/k{n}_{j}.png"; capa(p, **kw); ent += ["-i", p]; fl.append(f"{v}[{k}:v]overlay=0:0:enable='between(t,{t0},{t1})'[c{j}]"); v = f"[c{j}]"; k += 1
    fl.append(f"[0:a:0]asetpts=PTS-STARTPTS,aresample=48000,aformat=channel_layouts=stereo,apad,atrim=0:{d:.4f},afade=t=in:d=0.02,afade=t=out:st={d - .03:.4f}:d=0.03{',volume=0' if n in MUDO else ''}[a]")
    ff([*ent, "-filter_complex", ";".join(fl), "-map", v, "-map", "[a]"], f"{PZ}/{n:03d}.mkv")


def secuencia():
    """Orden final: [(archivo, bloque, n o None)]."""
    s = []
    for b in G:
        if b["orden"] == 28:
            s.append((f"{PZ}/negro.mkv", b, None))
        elif b["cartel"] and b["orden"] != 14:
            s.append((f"{PZ}/c{b['orden']:02d}.mkv", b, None))
        s += [(f"{PZ}/{t['n']:03d}.mkv", b, t["n"]) for t in b["trozos"]]
    return s


def carteles():
    for b in G:
        o = f"{PZ}/c{b['orden']:02d}.mkv"
        if b["orden"] == 28:
            Image.new("RGB", (W, H)).save(f"{TMP}/negro.png"); plano(f"{TMP}/negro.png", 2, f"{PZ}/negro.mkv")
        elif b["cartel"] and b["orden"] != 14:
            ent = b["orden"] in (10, 17, 18, 24, 29); s = max(b["cartel_s"], lectura(b["leonidas"])) if ent and b["orden"] != 18 else b["cartel_s"]
            p = f"{TMP}/c{b['orden']}.png"; cartel(p, b["cartel"], b["leonidas"] if ent else "", "SPOILERS" in b["bloque"]); plano(p, s, o)


def sonda(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)


def lufs(f):
    m = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-vn", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1])


def unir():
    """Iguala a -16 LUFS por escena (mismo bloque y archivo), une sin recodificar la imagen y apunta los minutos."""
    s = secuencia(); arch = {t["n"]: t["archivo"] for b in G for t in b["trozos"]}; dur = [sonda(f) for f, _, _ in s]; L = [lufs(f) if n else -99 for f, _, n in s]; gr = {}
    for (f, b, n), d, l in zip(s, dur, L):
        if n and l > -60:
            gr.setdefault((b["orden"], arch[n]), []).append((d, l))
    esc = {}
    for k, v in gr.items():
        from math import log10
        esc[k] = max(-14, min(16, -16 - 10 * log10(sum(d * 10 ** (l / 10) for d, l in v) / sum(d for d, _ in v))))
    t, inf = 0.0, []; wavs = []
    for j, ((f, b, n), d) in enumerate(zip(s, dur)):
        g = esc.get((b["orden"], arch.get(n)), 0); w = f"{TMP}/w{j:03d}.wav"
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vn", "-af", f"volume={g:.2f}dB,alimiter=limit=0.85:level=0,volume={BAJO.get(n, 1)},apad,atrim=0:{d:.5f}", "-c:a", "pcm_s16le", w], check=True)
        wavs.append(w)
        if not inf or inf[-1]["orden"] != b["orden"]:
            inf.append({"orden": b["orden"], "bloque": b["bloque"], "cartel": b["cartel"], "inicio": f"{int(t // 60)}:{int(t % 60):02d}", "inicio_s": round(t, 2), "dur_s": 0, "guion_s": b["dur"], "piezas": []})
        inf[-1]["dur_s"] = round(inf[-1]["dur_s"] + d, 2); inf[-1]["piezas"].append({"n": n, "en": round(t, 2), "dur": round(d, 2), "ganancia_db": round(g, 1)}); t += d
    for nom, fs in (("v", [f for f, _, _ in s]), ("a", wavs)):
        open(f"{TMP}/l{nom}.txt", "w", encoding="utf8").write("".join(f"file '{f}'\n" for f in fs))
    o = f"{SAL}/boceto_largo_gta.mp4"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{TMP}/lv.txt", "-f", "concat", "-safe", "0", "-i", f"{TMP}/la.txt", "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-c:a", "aac", "-b:a", "112k", "-movflags", "+faststart", o], check=True)
    json.dump(inf, open(f"{SAL}/capitulos.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
    print("TOTAL", round(t, 2), sonda(o), os.path.getsize(o) // 2 ** 20, "MB", flush=True)


if __name__ == "__main__":
    if "--unir" not in sys.argv:
        solo = {int(x) for x in sys.argv[sys.argv.index("--solo") + 1].split(",")} if "--solo" in sys.argv else None
        if not solo:
            carteles()
        tr = [(b, t, i) for b in G for i, t in enumerate(b["trozos"]) if (t["n"] in solo if solo else not os.path.exists(f"{PZ}/{t['n']:03d}.mkv"))]
        for x in [x for x in tr if x[1]["n"] in TAPAR]:              # 1080p en Python: de uno en uno
            tapado(x[1]["archivo"], x[1]["desde"], x[1]["hasta"])
        with ThreadPoolExecutor(3) as e:
            list(e.map(lambda x: trozo(*x), tr))
    unir()
