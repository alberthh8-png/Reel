"""Tercera tanda de Rocket con audio viral (Albert, 29 dic: "el C2 me gusta. Y me gustan también los otros dos nuevos"), de directos antiguos.
Tiempos en segundos de cada vídeo bajado (E1.mp4, C.mp4, A.mp4; ver audios_candidatos/directos_antiguos.json, campo "local").
La sincronía es la del bruto que aprobó; "trozos" dice qué segundo del audio suena en qué segundo del clip terminado.
clips/tapar_viejos.json: el nombre de Hugo (16 años), seguido fotograma a fotograma [segundo, x, y, medio ancho, medio alto].
Ejecutar en una carpeta de trabajo: python RUTA/preparar_audio_viral3.py CARPETA_AUDIOS CARPETA_VIDEOS
"""
import glob, hashlib, json, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageFilter

AUD, VID, SR = sys.argv[1], sys.argv[2], 48000
CFG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clips")
FIJAS = [(0, 9e9, 256, 0, 335, 118), (0, 9e9, 1030, 0, 1280, 118)]     # chat del juego y avisos de arriba a la derecha


def leer(n):
    with wave.open(os.path.join(AUD, n + ".wav")) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, w.getnchannels()).mean(1) / 32768


def cajas_en(t, pistas, fijas):
    r = [c[2:] for c in fijas if c[0] <= t < c[1]]
    for p in pistas:
        p = np.array(p, float)
        if p[0, 0] - 0.034 <= t <= p[-1, 0] + 0.034:
            v = [[np.interp(t + d, p[:, 0], p[:, j]) for j in range(1, 5)] for d in (-1 / 60, 0, 1 / 60)]
            r.append([min(q[0] - q[2] for q in v), min(q[1] - q[3] for q in v), max(q[0] + q[2] for q in v), max(q[1] + q[3] for q in v)])
    return r


def fotogramas(d, video, a, b, pistas, fijas):
    """Saca los fotogramas a 60 fps y tapa los nombres; los reutiliza si nada ha cambiado."""
    os.makedirs(d, exist_ok=True)
    clave, marca = hashlib.md5(json.dumps([video, a, b, pistas, fijas]).encode()).hexdigest(), os.path.join(d, "tapado.txt")
    if os.path.exists(marca) and open(marca).read() == clave:
        return
    for f in os.listdir(d):
        os.remove(os.path.join(d, f))
    subprocess.run(["ffmpeg", "-v", "error", "-threads", "4", "-ss", f"{a:.3f}", "-i", os.path.join(VID, video), "-t", f"{b - a + 0.1:.3f}", "-an",
                    "-vf", "fps=60,scale=1280:720", "-q:v", "2", d + "/f_%05d.jpg"], check=True)
    for f in sorted(glob.glob(d + "/f_*.jpg")):
        im = Image.open(f).convert("RGB")
        for c in cajas_en(a + (int(f[-9:-4]) - 1) / 60, pistas, fijas):
            izq = 256 if c[1] < 385 else 0          # a esa altura está su cámara, que no se toca
            c = (max(izq, int(c[0])), max(0, int(c[1])), min(1280, int(c[2])), min(720, int(c[3])))
            if c[2] - c[0] > 2 and c[3] - c[1] > 2:
                z = im.crop(c)
                z = z.resize((max(1, z.width // 24), max(1, z.height // 12)), Image.BOX).resize(z.size, Image.BICUBIC)
                im.paste(z.filter(ImageFilter.GaussianBlur(4)), c[:2])
        im.save(f, quality=94)
    open(marca, "w").write(clave)


def clip(nombre, video, base, tramos, trozos, pistas, fijas=()):
    """tramos: (desde, hasta, opciones) en segundos del vídeo.
    trozos: (audio, desde, hasta, segundo del clip, fundido de entrada, de salida, [(palabra, inicio, fin) en segundos del audio])."""
    total, pal, moms, u = sum(b - a for a, b, _ in tramos), [], [], 0.0
    out, fijas = np.zeros(int(total * SR), np.float32), FIJAS + list(fijas)
    for n, t0, t1, en, entra, sale, palabras in trozos:
        x = leer(n)[int(t0 * SR):int(t1 * SR)].copy()
        i = int(en * SR); x = x[:len(out) - i]
        f, g = int(entra * SR), int(sale * SR)
        x[:f] *= np.linspace(0, 1, f); x[-g:] *= np.linspace(1, 0, g)
        out[i:i + len(x)] += x
        pal += [{"type": "word", "text": p, "start": en + p0 - t0, "end": min(en + p1 - t0, total)} for p, p0, p1 in palabras]
    with wave.open(f"w_{nombre}.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    json.dump({"words": pal}, open(f"pal_{nombre}.json", "w", encoding="utf-8"), ensure_ascii=False)
    for k, (a, b, mas) in enumerate(tramos):
        d = f"p_{nombre}{k}"
        fotogramas(d, video, a, b, pistas, fijas)
        moms.append(dict(id=f"{nombre}{k}", frames=d, s_frames=a, s0=a, s1=b, wav=f"w_{nombre}.wav", wav_inicio=a - u,
                         palabras=f"pal_{nombre}.json", stt=a - u, graves=[], stickers=[], zooms=[], suave=True, **mas))
        u += b - a
    json.dump(dict(formato="juego", titulos=[], cam_entera=True, **base, momentos=moms),
              open(os.path.join(CFG, f"cfg_{nombre}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(nombre, round(total, 2), "s ·", " ".join(f"{p['start']:.2f}|{p['text']}" for p in pal))


HUGO = json.load(open(os.path.join(CFG, "tapar_viejos.json")))
SEP = [[46, 230, 314, 379], [0.545, 0.45]]      # cámara de los dos directos del reto (E1 y C)

# salvada en el 4,0 · fuera el rato con el balón en el medio campo (145,17 → 148,95) · se le queda pegada = "calma, calma, calma" ·
# gol de oro (12,4 del bruto) · brazos en alto. El audio salta donde calla (5,52 → 9,30): mismo segundo que en el bruto
Z, J = 140.0, 3.78
clip("r_calma_prorroga", "E1.mp4", dict(cam=SEP[0], cara=SEP[1]), [
    (Z, Z + 5.17, {"crop_x": [[Z, 775], [Z + 2.8, 775], [Z + 3.5, 660]], "brillo": 1.25}),
    (Z + 8.95, Z + 13.6, {"crop_x": [[Z + 9.35, 625], [Z + 9.75, 740], [Z + 10.2, 740], [Z + 10.5, 640], [Z + 12.2, 640], [Z + 12.45, 615]],
                          "reacciones": [[Z + 12.95, 0.7, 0]], "brillo": 1.25})], [
    ("bro", 0, 5.52, 0, 0.004, 0.03, [("¡Bro!", 0.14, 0.32), ("Calma,", 1.70, 2.06), ("coño.", 2.12, 2.6), ("Calma", 3.84, 4.12), ("calma", 4.22, 4.46),
                                      ("calma", 4.56, 4.78), ("cal...", 4.86, 5.12), ("calma", 5.18, 5.46)]),
    ("bro", 9.30, 13.32, 9.30 - J, 0.02, 0.05, [("calma", a, b) for a, b in (
        (9.34, 9.52), (9.56, 9.74), (9.76, 10.06), (10.08, 10.42), (10.72, 11.14), (11.2, 11.44), (11.5, 11.86), (11.94, 12.22),
        (12.26, 12.62), (12.7, 13.06), (13.1, 13.3))])], HUGO["prorroga"])

# cada parada (2,95 · 4,6 · 6,65 del bruto) con su "¡Qué paradón de Oblak!". Fuera 1,44 s: en la imagen, el balón rodando tras la tercera
# (4569,95 → 4571,39); en el audio, "Chicharito chuta fuera": "por Dios" acaba en 9,46 (hay silencio)
# y la cola de "fuera" llega a 11,13: ese hueco se rellena con el público limpio de 11,15-11,47. El gol sigue cayendo justo antes de "No me puedo creer"
Z, J = 4568.0, 1.44
clip("r_oblak_paradas", "C.mp4", dict(cam=[46, 230, 314, 380], cara=[0.52, 0.53]), [
    (4555.8, 4559.7, {"crop_x": [[4555.8, 640]]}), (4563.4, 4564.9, {"crop_x": [[4563.4, 640]]}),
    (Z, Z + 1.95, {"crop_x": [[Z + 0.9, 650], [Z + 1.25, 760], [Z + 1.95, 720]]}),
    (Z + 3.39, Z + 7.5, {"crop_x": [[Z + 3.39, 640], [Z + 4.6, 640], [Z + 5.3, 740], [Z + 5.75, 740], [Z + 6.3, 640]],
                         "reacciones": [[Z + 6.5, 1.1, 0]]})], [
    ("oblak", 0, 9.47, 0, 0.004, 0.02, [("¡Uy,", 0.06, 0.28), ("qué", 0.34, 0.5), ("robo!", 0.56, 1.0),
        ("¡Qué", 3.32, 3.52), ("paradón", 3.6, 3.92), ("de", 3.96, 4.02), ("Oblak!", 4.06, 4.4),
        ("¡Qué", 4.9, 5.12), ("paradón", 5.24, 5.66), ("de", 5.74, 5.78), ("Oblak!", 5.84, 6.16),
        ("¡Qué", 6.94, 7.12), ("paradón", 7.24, 7.66), ("de", 7.72, 7.8), ("Oblaaak!", 7.84, 8.24),
        ("Pero", 8.3, 8.46), ("bueno,", 8.5, 8.82), ("por", 9.12, 9.22), ("Dios.", 9.22, 9.46)]),
    ("oblak", 11.15, 11.47, 9.45, 0.02, 0.04, []),
    ("oblak", 11.17, 12.88, 11.17 - J, 0.04, 0.05, [("¡No", 11.52, 11.74), ("me", 11.82, 11.96), ("puedo", 12.04, 12.46), ("creer!", 12.52, 12.8)])],
    HUGO["oblak"], [(Z + 5.75, 9e9, 316, 188, 1280, 268)])

# "Si meten gol, me mato" · la toca en 4,5, 5,4 y 8,1 · corre hacia atrás · gol de oro (12,3) = "¡Los amo, padres!" · se ríe y se tapa la cara
Z = 179.6
clip("r_si_meten_gol", "A.mp4", dict(cam=[33, 235, 287, 377], cara=[0.52, 0.45]), [
    (Z, Z + 14.0, {"crop_x": [[Z, 770], [Z + 0.7, 800], [Z + 2.0, 790], [Z + 2.9, 680], [Z + 5.0, 640], [Z + 8.0, 640], [Z + 8.17, 800], [Z + 8.28, 800], [Z + 8.8, 650]],
                   "reacciones": [[Z + 13.12, 1.0, 0]]})], [
    ("losamo2", 0, 14.0, 0, 0.004, 0.12, [("Si", 0.06, 0.2), ("me...", 0.24, 0.5), ("eh,", 0.6, 0.76), ("si", 1.0, 1.12), ("meten", 1.18, 1.58), ("gol,", 1.62, 1.95),
        ("me", 2.2, 2.4), ("mato.", 2.46, 3.12), ("Ey,", 3.62, 3.86), ("no,", 3.94, 4.1), ("no", 4.16, 4.26), ("digas", 4.28, 4.52),
        ("eso,", 4.56, 4.78), ("loco.", 4.84, 5.08), ("Cálmate,", 5.14, 5.52), ("Rocket", 5.56, 5.8), ("League.", 5.84, 6.02),
        ("¡Metan", 6.06, 6.6), ("gol!", 6.66, 7.4), ("¡Me", 7.8, 8.1), ("mato!", 8.2, 9.1), ("Cálmate,", 9.5, 10.22), ("mano.", 10.28, 10.44),
        ("Si", 10.46, 10.56), ("muero...", 10.6, 10.95), ("pásala.", 11.24, 11.64), ("¡Los", 12.0, 12.22), ("amo,", 12.26, 12.54), ("padres!", 12.6, 13.24)])],
    HUGO["padres"], [(Z + 12.655, 9e9, 290, 188, 1280, 268)])
