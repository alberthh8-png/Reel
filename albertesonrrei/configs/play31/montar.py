"""Montador de clips verticales de GRABACIÓN NORMAL de la Play (solo juego), con subtítulos grandes + emoji y título de Albert.

USO (desde cualquier carpeta):
    python montar.py CLIPS.py --tmp CARPETA_TEMPORAL                      todos los clips del archivo
    python montar.py CLIPS.py --tmp … --solo 04_pasajero                  uno solo
    python montar.py CLIPS.py --tmp … --solo 04_pasajero --preview [PASO] hoja pequeña de fotogramas ya montados, SIN renderizar
                                                                          (sin PASO: uno por subtítulo; con PASO: cada PASO s)
    python montar.py CLIPS.py --tmp … --solo 04_pasajero --titulo         vuelve a poner solo el título (no toca imagen ni sonido)
    python montar.py CLIPS.py --revisar                                   duración, md5, LUFS, pico, congelados y negros de lo entregado
También enseña los cortes entre trozos y avisa de los subtítulos de más de 25 letras/s, de más de 2 líneas o que se salen de su trozo.

SALIDA: ENTREGA/NOMBRE.mp4, y en ENTREGA/capas/ el vídeo sin título y el título en PNG. Para quitar el título basta con usar el de capas.

CLIPS.py define (ver clips_1345.py):
    ORIGEN   carpeta de los vídeos        ENTREGA  carpeta de salida
    CLIPS = {nombre: {"titulo": "texto" o None ("\\n" = salto de línea), "trozos": [T(...)…], "subs": [(ini, fin, "texto", "emojis")…], "sfx": [(s_final, wav, vol)…], "limite": 0.8}}   (bájalo si el pico del mp4 pasa de -1)
    T(archivo, t0, t1, camino, vel=1, filtro=None, audio=None)
        camino = [[s, zoom, x, y, "corte"?]…]  s del original; centro en 1920x1080; ventana 4:3 de 1440/zoom de ancho; "corte" = salto seco
        vel    = 0.35 pone la IMAGEN a cámara lenta; el sonido sigue a su velocidad desde t0
        filtro = filtro de ffmpeg solo para la imagen (LUZ sube la luz sin teñir)
        audio  = [(archivo, s, dur, volumen)…] para cambiar el sonido del trozo (si falta: el suyo). Un archivo None es silencio.
    Los segundos de los subtítulos son los del original; si hay varios vídeos en un clip: (ini, fin, texto, emojis, archivo).
    Un meme como inserto es otro T() con su ruta completa: se encaja en 1920x1080.

GEOMETRÍA: ventana del juego 1080x810 en y=470-1280, título justo encima, subtítulos desde y=1300 (2 líneas acaban en ~1480).
En los GTA de la Play los subtítulos pequeños empiezan en y≈885 (3 líneas) o y≈955 (1 línea): la ventana tiene que acabar antes.
"""
import argparse, hashlib, importlib.util, os, re, subprocess, sys
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(AQUI, "..", "vod13"), os.path.join(AQUI, "..", "..", "..")]
from crudo import ventanas  # noqa: E402
from reel import fuente  # noqa: E402

W, H, AN, AL, Y0, FPS, SR = 1080, 1920, 1080, 810, 470, 60, 48000
Y_SUB, TAM, ANCHO = 1300, 66, 900
C = "corte"
LUZ = "hqdn3d=2:1.5:4:4,eq=gamma=1.5:contrast=1.06:saturation=1.12"      # eq=gamma solo toca la luz, no el color


def T(archivo, t0, t1, camino, vel=1.0, filtro=None, audio=None):
    return dict(archivo=archivo, t0=t0, t1=t1, camino=camino, vel=vel, filtro=filtro, audio=audio)


def ruta(m, a):
    return a if os.path.isabs(a) else os.path.join(m.ORIGEN, a + ("" if "." in a else ".mp4"))


def dur(tr):
    return round((tr["t1"] - tr["t0"]) / tr["vel"] * FPS) / FPS


def rotulo(texto, emojis, tam=TAM, color=(255, 255, 255), ancho=ANCHO, minimo=60, lineas=2, repartir=True):
    """Texto centrado con borde negro y los emojis al final. Baja un poco la letra si así cabe en 2 líneas.
    repartir = las 2 líneas, lo más iguales posible (sin palabras sueltas abajo). Con "\n" en el texto, las líneas son esas."""
    emojis = emojis.replace("\ufe0f", "")       # si no, algunos salen con un hueco al lado
    d0 = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    while True:
        f, fe = fuente(tam), ImageFont.truetype("C:/Windows/Fonts/seguiemj.ttf", int(tam * 1.05))
        an = lambda s: d0.textlength(s, font=f)
        ae = d0.textlength(emojis, font=fe) + 14 if emojis else 0
        pal, lin = texto.split(), [""]
        if "\n" in texto:
            lin = texto.split("\n")
            if max(an(l) for l in lin) <= ancho or tam <= minimo:
                break
            tam -= 2
            continue
        for i, w in enumerate(pal):
            t = (lin[-1] + " " + w).strip()
            if an(t) + (ae if i == len(pal) - 1 else 0) > ancho and lin[-1]:
                lin.append(w)
            else:
                lin[-1] = t
        if len(lin) <= lineas or tam <= minimo:
            break
        tam -= 2
    if repartir and len(lin) == 2 and "\n" not in texto:
        lin = min(([" ".join(pal[:i]), " ".join(pal[i:])] for i in range(1, len(pal))),
                  key=lambda l: (len(pal) > 3 and " " not in l[1], max(an(l[0]), an(l[1]) + ae)))
    al = int(tam * 1.28)
    im = Image.new("RGBA", (W, al * len(lin) + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lin):
        ult = i == len(lin) - 1
        x = (W - an(l) - (ae if ult else 0)) / 2
        d.text((x, 8 + i * al), l, font=f, fill=color, stroke_width=7, stroke_fill=(0, 0, 0))
        if ult and emojis:
            d.text((x + an(l) + 14, 20 + i * al), emojis, font=fe, embedded_color=True)
    return im, len(lin)


def pegar(img, png, y):
    a = np.asarray(png).astype(np.float32)
    zona = img[y:y + a.shape[0]]
    al = a[:, :, 3:] / 255
    zona[:] = (zona * (1 - al) + a[:, :, 2::-1] * al).astype(np.uint8)


def titulo_png(t):
    im, n = rotulo(t, "", tam=70, color=(255, 210, 63), ancho=960, minimo=62, repartir=False)
    return im, Y0 - 12 - im.height


def subtitulos(c, nombre):
    """Pasa los subtítulos a segundos del clip final y avisa de lo que no cuadra."""
    sal, t = [], 0.0
    puestos = set()
    for tr in c["trozos"]:
        for j, s in enumerate(c["subs"]):
            if len(s) > 4 and s[4] != tr["archivo"]:
                continue
            a, b = max(s[0], tr["t0"]), min(s[1], tr["t1"])
            if b - a < 0.15:
                continue
            i, f = t + (a - tr["t0"]) / tr["vel"], t + (b - tr["t0"]) / tr["vel"]
            if sal and sal[-1][2] == j and i - sal[-1][1] < 0.1:
                sal[-1][1] = f
            else:
                sal.append([i, f, j])
            puestos.add(j)
        t += dur(tr)
    out = []
    for i, f, j in sal:
        s = c["subs"][j]
        im, n = rotulo(s[2], s[3])
        cps = len(s[2]) / (f - i)
        if cps > 25 or n > 2 or f - i < 0.6:
            print(f"  AVISO {nombre} {i:.1f}s «{s[2]}»: {cps:.0f} letras/s, {n} líneas, {f - i:.2f} s")
        out.append((i, f - 0.04, im, s[2]))
    for j, s in enumerate(c["subs"]):
        if j not in puestos:
            print(f"  AVISO {nombre}: «{s[2]}» ({s[0]}) no cae en ningún trozo")
    return out, t


def componer(img, z, x, y):
    m = np.float32([[z * .75, 0, AN / 2 - z * .75 * x], [0, z * .75, AL / 2 - z * .75 * y]])
    fg = cv2.warpAffine(img, m, (AN, AL), flags=cv2.INTER_CUBIC if z * .75 > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE)
    p = cv2.resize(fg, (240, 180), interpolation=cv2.INTER_AREA)[:, 69:171]          # 9:16 del centro
    p = cv2.GaussianBlur(p, (0, 0), 6)
    fondo = cv2.resize(p, (W, H), interpolation=cv2.INTER_CUBIC).astype(np.int16) - 31
    sal = np.clip(fondo, 0, 255).astype(np.uint8)
    sal[Y0:Y0 + AL] = fg
    return sal


def leer(m, tr, t0, n):
    f = "fps=60,scale=1920:1080:force_original_aspect_ratio=decrease:in_color_matrix=bt709,pad=1920:1080:-1:-1"
    f = (tr["filtro"] + "," if tr["filtro"] else "") + f
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-i", ruta(m, tr["archivo"]), "-an", "-vf", f, "-frames:v", str(n),
                          "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, bufsize=1920 * 1080 * 3)
    img = None
    for _ in range(n):
        b = p.stdout.read(1920 * 1080 * 3)
        if len(b) == 1920 * 1080 * 3:
            img = np.frombuffer(b, np.uint8).reshape(1080, 1920, 3)
        yield img
    p.stdout.close()
    p.wait()


def sonido(m, c, total, out):
    """Todo el sonido en un wav: cada trozo con 20 ms de más por lado, cruzados en los cortes."""
    x, t, cz = np.zeros((int(total * SR) + SR, 2), np.float32), 0.0, 0.02
    def trozo(a, s, d):
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{max(s - cz, 0):.4f}", "-t", f"{d + 2 * cz:.4f}", "-i", ruta(m, a), "-vn", "-ac", "2",
                            "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
        return np.frombuffer(r, np.float32).reshape(-1, 2).copy()
    for tr in c["trozos"]:
        tt = t
        for a, s, d, v in tr["audio"] or [(tr["archivo"], tr["t0"], dur(tr), 1.0)]:
            if a:
                p, k = trozo(a, s, d), int(2 * cz * SR)
                r = np.linspace(0, 1, k)[:, None] ** .5
                p[:k] *= r
                p[-k:] *= r[::-1]
                i = int(round((tt - cz) * SR))
                if i < 0:
                    p, i = p[-i:], 0
                x[i:i + len(p)] += p * v
            tt += d
        t += dur(tr)
    for s, wav, v in c.get("sfx", []):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-vn", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True)
        p, i = np.frombuffer(r.stdout, np.float32).reshape(-1, 2), int(s * SR)
        n = min(len(p), len(x) - i)
        x[i:i + n] += p[:n] * v
    x = x[:int(total * SR)]
    k = int(.12 * SR)
    x[-k:] *= np.linspace(1, 0, k)[:, None]
    crudo = out + ".f32"
    x.tofile(crudo)
    ent = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", crudo]
    # compresión suave + ganancia medida + limitador: llega a -14 sin el bombeo de loudnorm
    base, g = "acompressor=threshold=-24dB:ratio=2.5:attack=15:release=250", 0.0
    for _ in range(4):
        af = f"{base},volume={g:.2f}dB,alimiter=limit={c.get('limite', 0.8)}:level=0:attack=4:release=80"
        e = subprocess.run(["ffmpeg", "-hide_banner", *ent, "-af", af + ",ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
        i = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1])
        if abs(i + 14) < 0.15:
            break
        g += -14 - i
    subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-af", af, "-c:a", "pcm_s16le", out], check=True)
    os.remove(crudo)
    print(f"  sonido: {i} LUFS, ganancia {g:.1f} dB")


def render(m, k, tmp):
    c = m.CLIPS[k]
    subs, total = subtitulos(c, k)
    wav = os.path.join(tmp, k + ".wav")
    sonido(m, c, total, wav)
    capas = os.path.join(m.ENTREGA, "capas")
    os.makedirs(capas, exist_ok=True)
    limpio = os.path.join(capas, k + "_sin_titulo.mp4") if c["titulo"] else os.path.join(m.ENTREGA, k + ".mp4")
    sal = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                            "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast" if c["titulo"] else "medium",
                            "-crf", "15" if c["titulo"] else "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
                            "-color_trc", "bt709", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", limpio], stdin=subprocess.PIPE)
    nf = 0
    for tr in c["trozos"]:
        n = int(round(dur(tr) * FPS))
        ts = [tr["t0"] + i / FPS * tr["vel"] for i in range(n)]
        z, x, y = ventanas(tr["camino"], ts)
        fu = leer(m, tr, tr["t0"], int(ts[-1] * FPS - tr["t0"] * FPS + 0.5) + 1)
        img, leido = next(fu), 0
        for i in range(n):
            q = int((ts[i] - tr["t0"]) * FPS + 0.5)
            while leido < q:
                img, leido = next(fu), leido + 1
            fr = componer(img, z[i], x[i], y[i])
            for a, b, png, _ in subs:
                if a <= nf / FPS < b:
                    pegar(fr, png, Y_SUB)
            sal.stdin.write(fr.tobytes())
            nf += 1
    sal.stdin.close()
    if sal.wait():
        raise RuntimeError("falló " + k)
    if c["titulo"]:
        poner_titulo(m, k)
    print(f"  {k}: {nf / FPS:.2f} s", flush=True)


def poner_titulo(m, k):
    capas = os.path.join(m.ENTREGA, "capas")
    im, y = titulo_png(m.CLIPS[k]["titulo"])
    png = os.path.join(capas, k + "_titulo.png")
    lienzo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    lienzo.paste(im, (0, y))
    lienzo.save(png)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(capas, k + "_sin_titulo.mp4"), "-i", png, "-filter_complex",
                    "[0:v][1:v]overlay=0:0:format=auto,format=yuv420p[v]", "-map", "[v]", "-map", "0:a", "-c:a", "copy", "-c:v", "libx264", "-preset", "medium",
                    "-crf", "18", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart",
                    os.path.join(m.ENTREGA, k + ".mp4")], check=True)


def preview(m, k, tmp, paso, cols=8, an=230):
    c = m.CLIPS[k]
    subs, total = subtitulos(c, k)
    print(f"{k}: {total:.1f} s")
    ini, t = [], 0.0
    for tr in c["trozos"]:
        ini.append(t)
        t += dur(tr)
    inst = list(np.arange(0.02, total, paso)) if paso else sorted([a + (b - a) / 2 for a, b, *_ in subs] + [i + .02 for i in ini])
    cel = []
    for s in inst:
        i = max(j for j in range(len(ini)) if ini[j] <= s)
        tr = c["trozos"][i]
        t = tr["t0"] + (s - ini[i]) * tr["vel"]
        z, x, y = ventanas(tr["camino"], [t])
        fr = componer(next(leer(m, tr, t, 1)), z[0], x[0], y[0])
        for a, b, png, _ in subs:
            if a <= s < b:
                pegar(fr, png, Y_SUB)
        if c["titulo"]:
            pegar(fr, *titulo_png(c["titulo"]))
        fr = cv2.resize(fr[230:1580], (an, int(1350 * an / W)), interpolation=cv2.INTER_AREA)
        cv2.putText(fr, f"{s:.1f} ({t:.1f})", (4, 14), cv2.FONT_HERSHEY_SIMPLEX, .45, (0, 255, 255), 1, cv2.LINE_AA)
        cel.append(fr)
    while len(cel) % cols:
        cel.append(np.zeros_like(cel[0]))
    cv2.imwrite(os.path.join(tmp, k + "_prev.jpg"), np.vstack([np.hstack(cel[i:i + cols]) for i in range(0, len(cel), cols)]), [1, 82])


def revisar(m, nombres):
    for k in nombres:
        f = os.path.join(m.ENTREGA, k + ".mp4")
        e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-filter_complex", f"[0:v]crop={AN}:{AL}:0:{Y0},freezedetect=n=0.001:d=0.5,blackdetect=d=0.2:pix_th=0.06[v];"
                            "[0:a]ebur128=peak=true[a]", "-map", "[v]", "-map", "[a]", "-f", "null", "-"], capture_output=True, text=True).stderr
        d = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout.split()
        print(k, "| duración v/a/total", d, "|", re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1], "LUFS | pico", re.findall(r"Peak:\s+(-?[\d.]+)", e)[-1],
              "| md5", hashlib.md5(open(f, "rb").read()).hexdigest(), "|", re.findall(r"(?:freeze_start|black_start)[:=] ?[\d.]+", e) or "sin congelados ni negros")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("clips")
    ap.add_argument("--tmp", default=".")
    ap.add_argument("--solo", nargs="*")
    ap.add_argument("--preview", nargs="?", const=0.0, type=float)
    ap.add_argument("--titulo", action="store_true")
    ap.add_argument("--revisar", action="store_true")
    a = ap.parse_args()
    sys.modules["montar"] = sys.modules["__main__"]
    esp = importlib.util.spec_from_file_location("clips", os.path.abspath(a.clips))
    m = importlib.util.module_from_spec(esp)
    esp.loader.exec_module(m)
    os.makedirs(a.tmp, exist_ok=True)
    os.makedirs(m.ENTREGA, exist_ok=True)
    nombres = a.solo or list(m.CLIPS)
    if a.revisar:
        revisar(m, nombres)
    else:
        for k in nombres:
            if a.preview is not None:
                preview(m, k, a.tmp, a.preview)
            elif a.titulo:
                poner_titulo(m, k)
            else:
                render(m, k, a.tmp)
