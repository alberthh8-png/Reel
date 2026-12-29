"""El del VAR con SU voz del directo (Albert, 29 dic: "ese está chulo por lo que digo… quita el audio y pon solo el audio normal").
Sin audio viral, voz grave ni efectos: solo cortes, volumen nivelado, su título arriba y subtítulos grandes por encima de los textos de TikTok.
"Josito y Eduardo" queda fuera (nombre dudoso). Tiempos en segundos desde el 7783 del directo.
Ejecutar en la carpeta del directo (video.mp4 y audio.mp4): python RUTA/preparar_var_real.py SALIDA.mp4 [--preview 0.5 2 …]
"""
import json, os, re, subprocess, sys, wave
from multiprocessing import Pool
import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", ".."))
import albertesonrrei.compilacion as C  # noqa: E402

INI, DUR, FPS, SR, DIR = 7783, 29, 60, 48000, "p_var_real"
CAM, CARA = (32, 235, 287, 377), (0.48, 0.34)
Y_J, H_J, Y_S, TAM_S, ANCHO_S = 445, 1350, 1500, 94, 780          # subtítulos entre 1450 y 1550 y sin pasar de x=930
TITULO, TAM_T, ALTO_T, Y_T = ["Tu amigo soltando", "cualquier excusa para", "no decir que es malo"], 80, 92, 136
# (sonido e imagen de su cámara: desde, hasta · juego: [segundo, x del centro, y de arriba, alto] · repetición a cámara lenta: desde, hasta · su cara)
TRAMOS = [
    dict(a=3.60, b=7.36, caja=[(5.3, 640, 0, 720), (6.0, 660, 0, 580)]),                                      # "es remontable" → gol
    dict(a=8.32, b=11.44, caja=[(8.8, 641, 158, 465), (9.0, 641, 151, 465), (10.85, 641, 151, 465), (11.0, 641, 158, 465)]),   # 3 → 2
    dict(a=12.08, b=16.45, caja=[(12.1, 640, 130, 430), (13.3, 640, 140, 430), (13.9, 640, 200, 430), (14.3, 640, 200, 430), (14.9, 665, 172, 430),
                                 (15.2, 690, 140, 430), (16.1, 690, 140, 430), (16.4, 660, 165, 430)]),        # la repetición mientras lo explica
    dict(a=16.45, b=18.13, caja=[(16.5, 650, 140, 430)], cara=True),                                          # "Fuera de juego, clarísimo"
    dict(a=23.55, b=27.72, rep=(15.0, 17.4), caja=[(15.0, 675, 160, 430), (15.2, 690, 140, 430), (16.1, 690, 140, 430), (16.4, 655, 165, 430),
                                                   (16.7, 645, 140, 430)]),                                   # el toque y el gol, a cámara lenta
]
SUBS = ["Parece:3.64-3.84 que:3.88-3.94 no,:3.96-4.06", "pero:4.08-4.18 esto:4.20-4.34 es:4.36-4.46", "remontable.:4.54-5.18",
        "No:8.40-8.47 me:8.49-8.55 ha:8.56-8.62", "gustado:8.64-8.94", "ese:8.96-9.13 gol.:9.16-9.36", "No:9.92-10.06 me:10.14-10.21 ha:10.22-10.30",
        "gustado,:10.32-10.64", "Andrea.:10.66-10.98", "Andrea,:11.04-11.40", "mira,:12.18-12.40 mira,:12.60-12.76", "solo:12.78-12.89 te:12.90-12.97 voy:12.98-13.05",
        "a:13.06-13.09 explicar:13.10-13.38", "un:13.40-13.50 par:13.52-13.64 de:13.66-13.76", "cosas.:13.78-14.18", "¿Ves:14.64-14.82 eso?:14.86-15.00",
        "¿Ves:15.02-15.16 eso,:15.18-15.30", "Andrea?:15.32-15.60", "Fuera:16.50-16.85", "de:16.88-17.02 juego,:17.08-17.42", "clarísimo.:17.46-18.10",
        "Yo:23.64-23.72 lo:23.74-23.86 siento,:23.90-24.14", "Andrea,:24.16-24.48", "pero:24.52-24.66 el:24.70-24.80 VAR:24.84-24.99", "ha:25.00-25.07 hablado:25.08-25.58",
        "y:25.78-25.86 eso:25.90-26.04 era:26.06-26.16", "un:26.18-26.38 fuera:26.42-26.67", "de:26.68-26.82 juego:26.84-27.08", "loquísimo.:27.10-27.62"]


def preparar():
    """Fotogramas de 7783 a 7812 y su sonido cortado (fundidos de 12 ms), con el volumen nivelado."""
    if not os.path.isdir(DIR):
        os.makedirs(DIR)
        subprocess.run(["ffmpeg", "-v", "error", "-ss", str(INI), "-i", "video.mp4", "-t", str(DUR), "-an", "-vf", "fps=60,scale=1280:720", "-q:v", "2",
                        DIR + "/f_%05d.jpg"], check=True)
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-ss", str(INI), "-i", "audio.mp4", "-t", str(DUR), "-vn", "-ac", "2", "-ar", str(SR), "-f", "s16le", "-"],
                                     capture_output=True, check=True).stdout, np.int16).reshape(-1, 2).astype(np.float32)
    tr, f = [], int(0.012 * SR)
    for t in TRAMOS:
        s = x[round(t["a"] * SR):round(t["b"] * SR)].copy()
        s[:f] *= np.linspace(0, 1, f)[:, None]; s[-f:] *= np.linspace(1, 0, f)[:, None]
        tr.append(s)
    with wave.open("w_var_real.wav", "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(np.concatenate(tr).astype(np.int16).tobytes())
    ln = "loudnorm=I=-14:TP=-1.5:LRA=11"
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", "w_var_real.wav", "-af", ln + ":print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
    m = json.loads(re.findall(r"\{[^{}]+\}", r)[-1])
    print("volumen original", m["input_i"], "LUFS, pico", m["input_tp"])
    return f"{ln}:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}"


INICIOS = np.cumsum([0] + [t["b"] - t["a"] for t in TRAMOS])
TOTAL = float(INICIOS[-1])


def u_de(s):
    return next(float(INICIOS[k]) + s - t["a"] for k, t in enumerate(TRAMOS) if t["a"] - 0.02 <= s < t["b"] + 0.02)


BLOQUES = [[(p.rsplit(":", 1)[0].upper(), *(u_de(float(q)) for q in p.rsplit(":", 1)[1].split("-"))) for p in b.split()] for b in SUBS]


def foto(s):
    return Image.open(f"{DIR}/f_{min(DUR * FPS, max(0, round(s * FPS)) + 1):05d}.jpg").convert("RGB")


def caja(k, s):
    """Encuadre 4:5 interpolado con suavidad: [segundo, x del centro, y de arriba, alto]."""
    v = k[0] if s <= k[0][0] else k[-1]
    for p, q in zip(k, k[1:]):
        if p[0] <= s < q[0]:
            e = (1 - np.cos(np.pi * (s - p[0]) / (q[0] - p[0]))) / 2
            v = [p[i] + (q[i] - p[i]) * e for i in range(4)]
    _, cx, y, h = v
    return (cx - h * 0.4, y, cx + h * 0.4, y + h)


def capa_texto(palabras, activa):
    d0, tam, esp = ImageDraw.Draw(Image.new("L", (1, 1))), TAM_S + 2, 24
    while tam == TAM_S + 2 or sum(an) + esp * (len(an) - 1) > ANCHO_S - 22:      # el grupo largo encoge lo justo
        tam -= 2
        f = C.fuente(tam)
        an = [d0.textlength(p, font=f) for p in palabras]
    assert tam >= 82, (palabras, tam)
    im = Image.new("RGBA", (C.W, 170), (0, 0, 0, 0))
    x = x0 = (C.W - sum(an) - esp * (len(an) - 1)) / 2
    sombra = Image.new("L", im.size, 0)
    ImageDraw.Draw(sombra).rounded_rectangle((x - 22, 34, C.W - x + 22, 136), 30, fill=150)
    im.paste((0, 0, 0, 255), (0, 0), sombra.filter(ImageFilter.GaussianBlur(9)))
    d = ImageDraw.Draw(im); x = x0
    for i, (p, w) in enumerate(zip(palabras, an)):
        d.text((x, 85), p, font=f, anchor="lm", fill=C.AMARILLO if i == activa else C.BLANCO, stroke_width=11, stroke_fill=(0, 0, 0))
        x += w + esp
    return im


_T = None


def base():
    global _T
    if _T is None:
        C.CAM = CAM
        _T = Image.new("RGB", (C.W, C.H), (13, 9, 24))
        d, f = ImageDraw.Draw(_T), C.fuente(TAM_T)
        d.rectangle((0, Y_J - 6, C.W, Y_J - 1), fill=C.ROSA); d.rectangle((0, Y_J + H_J, C.W, Y_J + H_J + 5), fill=C.ROSA)
        for i, l in enumerate(TITULO):
            d.text(((C.W - d.textlength(l, font=f)) / 2, Y_T + 8 + i * ALTO_T), l, font=f, fill=(255, 210, 63), stroke_width=7, stroke_fill=(0, 0, 0))
    return _T.copy()


def render(n):
    u = n / FPS
    k = max(i for i in range(len(TRAMOS)) if u >= INICIOS[i] - 1e-6)
    t = TRAMOS[k]
    s = t["a"] + u - INICIOS[k]
    src, fr = foto(s), base()
    r, jug = s, src
    if "rep" in t:
        r = t["rep"][0] + (t["rep"][1] - t["rep"][0]) * (s - t["a"]) / (t["b"] - t["a"])
        jug = foto(r)
    j = jug.resize((C.W, H_J), Image.LANCZOS, box=caja(t["caja"], r)).filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2))
    fr.paste(j, (0, Y_J))
    x0, y0, x1, y1 = CAM                         # su cámara pequeña, como en los demás clips
    pw = 303; ph = int(pw * (y1 - y0) / (x1 - x0))
    pip = src.crop((x0 + 1, y0 + 1, x1 - 1, y1 - 1)).filter(ImageFilter.GaussianBlur(0.45)).resize((pw, ph), Image.LANCZOS)
    m = Image.new("L", (pw + 12, ph + 12), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, pw + 11, ph + 11), 22, fill=255)
    px, py = C.W - pw - 34, Y_J + 20
    fr.paste(C.ROSA, (px, py), m)
    fr.paste(ImageEnhance.Contrast(pip).enhance(1.05), (px + 6, py + 6), m.resize((pw, ph)))
    if t.get("cara"):                            # su cara en grande, sin deformar; pegada arriba para que el texto no le pise la barbilla
        p = (s - t["a"]) / (t["b"] - t["a"])
        fr.paste(C.cara_grande(src, p, CARA, C.W), (0, Y_J))
    for i, b in enumerate(BLOQUES):
        sig = BLOQUES[i + 1][0][1] if i + 1 < len(BLOQUES) else 99
        if b[0][1] - 0.03 <= u < min(b[-1][2] + 0.4, sig - 0.03, next(float(z) for z in INICIOS if z > b[0][1] + 1e-3)):
            act = next((q for q, (_, a, z) in enumerate(b) if a <= u < z + 0.04), -1)
            c = capa_texto([p for p, _, _ in b], act)
            fr.paste(c, (0, Y_S - 85), c)
    return fr.tobytes()


if __name__ == "__main__":
    sal = sys.argv[1]
    af = preparar()
    print(round(TOTAL, 2), "s ·", " ".join(f"{b[0][1]:.2f}|{' '.join(p for p, _, _ in b)}" for b in BLOQUES))
    if "--preview" in sys.argv:
        for q in map(float, sys.argv[sys.argv.index("--preview") + 1:]):
            Image.frombytes("RGB", (C.W, C.H), render(int(q * FPS))).save(f"{sal[:-4]}_prev_{q:05.2f}.jpg", quality=92)
        sys.exit()
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{C.W}x{C.H}", "-r", str(FPS), "-i", "-",
                           "-i", "w_var_real.wav", "-af", af, "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p", "-profile:v", "high",
                           "-movflags", "+faststart", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", sal], stdin=subprocess.PIPE)
    with Pool(os.cpu_count()) as pool:
        for x in pool.imap(render, range(int(TOTAL * FPS)), chunksize=8):
            ff.stdin.write(x)
    ff.stdin.close()
    sys.exit(ff.wait())
