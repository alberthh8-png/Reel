"""Segunda tanda de Rocket con audio viral (Albert, 29 dic: "que pegue con el audio"). Para TikTok e Instagram.
Cada trozo de audio va colocado en segundos del DIRECTO; las palabras de los subtítulos, escritas a mano con el segundo del audio
(Scribe se equivoca con los gritos: el segundo "¡Pepe!" suena en 2,4 y "¡Aquí…!" en 4,05, no en 0,6 y 3,2).
Cada caja tapa el nombre de un menor (Hugo, 16 años): seguimiento [segundo, x, y, medio ancho, medio alto] en clips/tapar_hugo.json.
Ejecutar en la carpeta del directo: python RUTA/preparar_audio_viral2.py CARPETA_AUDIOS (bro, pepe, malisimo y lepego .wav)
"""
import glob, hashlib, json, os, shutil, sys, wave
import numpy as np
from PIL import Image, ImageFilter
from preparar_clips import BASE, CFG, M

AUD, SR = sys.argv[1], 48000


def leer(n):
    with wave.open(os.path.join(AUD, n + ".wav")) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, w.getnchannels()).mean(1) / 32768


def cajas_en(t, pistas, fijas):
    """Cajas a desenfocar en el segundo t: la etiqueta interpolada (unida a la de los fotogramas vecinos, por si va rápido) y las fijas."""
    r = [c[2:] for c in fijas if c[0] <= t < c[1]]
    for p in pistas:
        p = np.array(p, float)
        if p[0, 0] - 0.034 <= t <= p[-1, 0] + 0.034:
            v = [[np.interp(t + d, p[:, 0], p[:, j]) for j in range(1, 5)] for d in (-1 / 60, 0, 1 / 60)]
            r.append([min(q[0] - q[2] for q in v), min(q[1] - q[3] for q in v), max(q[0] + q[2] for q in v), max(q[1] + q[3] for q in v)])
    return r


def tapar(m, pistas, fijas):
    for f in sorted(glob.glob(m["frames"] + "/f_*.jpg")):
        cajas = cajas_en(m["s_frames"] + (int(f[-9:-4]) - 1) / 60, pistas, fijas)
        if not cajas:
            continue
        im = Image.open(f).convert("RGB")
        for c in cajas:
            c = (max(256, int(c[0])), max(0, int(c[1])), min(1280, int(c[2])), min(720, int(c[3])))
            if c[2] - c[0] > 2 and c[3] - c[1] > 2:
                z = im.crop(c)
                z = z.resize((max(1, z.width // 24), max(1, z.height // 12)), Image.BOX).resize(z.size, Image.BICUBIC)
                im.paste(z.filter(ImageFilter.GaussianBlur(6)), c[:2])
        im.save(f, quality=93)


def clip(nombre, tramos, trozos, pistas=(), fijas=()):
    """tramos: (desde, hasta, opciones) en segundos del directo.
    trozos: (audio, desde, hasta, segundo del directo, volumen, fundido final, [(palabra, inicio, fin) en segundos del audio])."""
    total, inis, u = sum(b - a for a, b, _ in tramos), [], 0.0
    for a, b, _ in tramos:
        inis.append(u); u += b - a
    out, pal = np.zeros(int(total * SR), np.float32), []
    for n, t0, t1, en, vol, sale, palabras in trozos:
        en = next(ui + en - a for (a, b, _), ui in zip(tramos, inis) if a <= en < b)
        x = leer(n)[int(t0 * SR):int(t1 * SR)].copy() * vol
        i = int(en * SR); x = x[:len(out) - i]
        f, g = int(0.03 * SR), int(sale * SR)
        x[:f] *= np.linspace(0, 1, f); x[-g:] *= np.linspace(1, 0, g)
        out[i:i + len(x)] += x
        pal += [{"type": "word", "text": p, "start": en + p0 - t0, "end": min(en + p1 - t0, total)} for p, p0, p1 in palabras]
    with wave.open(f"w_{nombre}.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    json.dump({"words": pal}, open(f"pal_{nombre}.json", "w", encoding="utf-8"), ensure_ascii=False)
    moms = []
    for k, ((a, b, mas), ui) in enumerate(zip(tramos, inis)):
        d = f"p_{nombre}{k}"
        clave, marca = hashlib.md5(json.dumps([a, b, pistas, fijas]).encode()).hexdigest(), os.path.join(d, "tapado.txt")
        nueva = not (os.path.exists(marca) and open(marca).read() == clave)
        if nueva and os.path.exists(os.path.join(d, "inicio.txt")):
            os.remove(os.path.join(d, "inicio.txt"))      # vuelve a sacar los fotogramas limpios
        m = M(f"{nombre}{k}", a, b, **mas)
        if nueva:
            tapar(m, pistas, fijas); open(marca, "w").write(clave)
        m.update(wav=f"w_{nombre}.wav", wav_inicio=a - ui, palabras=f"pal_{nombre}.json", stt=a - ui, suave=True)
        moms.append(m)
    json.dump(dict(BASE, momentos=moms), open(os.path.join(CFG, f"cfg_{nombre}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(nombre, round(total, 2), "s ·", " ".join(f"{p['start']:.2f}|{p['text']}" for p in pal))


HUGO = json.load(open(os.path.join(CFG, "tapar_hugo.json")))
CAL = [(3.84, 4.12), (4.22, 4.46), (4.56, 4.78), (5.18, 5.45), (5.62, 5.84), (5.92, 6.12), (6.2, 6.4), (6.5, 6.7), (6.8, 7.06),
       (7.14, 7.38), (7.78, 8.02), (8.08, 8.32), (8.4, 8.66)]
# choque que lanza el balón a su portería = "¡Bro!" · le cae encima = "Calma, coño" · flota delante del arco = "calma, calma…" · risa.
# El encuadre se va a la derecha para que se vea la portería. Subtítulos de 3 en 3 (la coma cierra línea)
clip("r_calma_salvada", [(5010.6, 5018.3, {"crop_x": [[5010.6, 700], [5011.3, 800], [5015.5, 800], [5016.4, 640]],
                                           "reacciones": [[5016.75, 2.0, 0]]})], [
    ("bro", 0.10, 0.45, 5011.05, 1, 0.04, [("¡Bro!", 0.14, 0.32)]),
    ("bro", 1.65, 2.80, 5012.15, 1, 0.04, [("Calma,", 1.70, 2.06), ("coño.", 2.12, 2.6)]),
    ("bro", 3.80, 8.68, 5013.42, 1, 0.08, [("calma," if k == 10 else "calma", a, b) for k, (a, b) in enumerate(CAL)])], HUGO["calma"])
# contacto en la línea (8003,4) = "¡Aquí no ha entrado ni Dios!"
clip("r_pepe_salvada", [(8000.95, 8007.3, {"reacciones": [[8006.0, 1.4, 0]]})], [
    ("pepe", 2.30, 3.35, 8001.0, 1, 0.08, [("¡Pepe!", 2.38, 3.2)]),
    ("pepe", 3.80, 8.58, 8002.5, 1, 0.1, [("¡Aquí", 4.02, 4.26), ("no", 4.28, 4.34), ("ha", 4.36, 4.44), ("entrado", 4.46, 4.72),
                                         ("ni", 4.74, 4.88), ("Dios!", 4.9, 7.1), ("Madre", 7.4, 7.74), ("mía.", 7.78, 8.1),
                                         ("¡Dios!", 8.14, 8.5)])], HUGO["pepe"])
# regala el balón (7296,5) = "¿cómo la mandas pa allá?" · gol (7300,0) = "malísimo" · se tapa la cara = "Paso ya de ti". El nombre
# que dice detrás de "Hostia" no va en los subtítulos (dudoso)
clip("r_malisimo", [(7295.35, 7303.5, {"reacciones": [[7302.12, 1.5, 0]]})], [
    ("malisimo", 9.40, 9.98, 7295.60, 2.2, 0.03, [("Hostia,", 9.42, 9.6)]),
    ("malisimo", 9.96, 12.95, 7296.16, 1, 0.04, [("pero", 10.0, 10.28), ("¿cómo", 10.3, 10.66), ("la", 10.7, 10.82), ("mandas", 10.88, 11.35),
                                              ("pa", 11.46, 11.64), ("allá,", 11.7, 12.1), ("tío?", 12.2, 12.8)]),
    ("malisimo", 14.85, 17.24, 7299.55, 1, 0.04, [("Eres", 14.92, 15.2), ("malísimo,", 15.24, 16.0), ("illo,", 16.05, 16.26),
                                                ("eres", 16.3, 16.5), ("malísimo.", 16.54, 17.2)]),
    ("malisimo", 29.77, 31.15, 7302.1, 1.5, 0.05, [("Paso", 29.82, 30.3), ("ya", 30.34, 30.5), ("de", 30.54, 30.68), ("ti.", 30.72, 31.0)])],
    [[[7301.7, 497, 30, 75, 22], [7301.87, 485, 16, 80, 24], [7302.05, 470, 0, 85, 26]]],
    json.load(open(os.path.join(CFG, "tapar_malisimo.json"))))
# narración en su orden: "Acá está Alexis" · tiro (5585,1) y larguero (5586,4) = "¡le pegóóó!" · 1 s de ambiente de la propia narración
# mientras se levanta · salto a su cara aguantando la rabia = "Alexis y la Copa América"
clip("r_alexis_fallo", [(5581.96, 5587.75, {}), (5588.85, 5590.95, {"reacciones": [[5588.86, 2.4, 0]]})], [
    ("lepego", 0.55, 2.17, 5581.96, 1, 0.03, [("Acá", 0.72, 0.96), ("está", 0.98, 1.2), ("Alexis.", 1.2, 2.1)]),
    ("lepego", 5.82, 8.98, 5583.55, 1, 0.03, [("Alexis...", 5.9, 6.7), ("¡le", 7.3, 7.54), ("pegóóó!", 7.58, 8.95)]),
    ("lepego", 4.74, 5.84, 5586.68, 1, 0.03, []),
    ("lepego", 2.68, 4.78, 5588.85, 1, 0.1, [("Alexis", 2.76, 3.4), ("y", 3.44, 3.5), ("la", 3.54, 3.62), ("Copa", 3.7, 4.0),
                                             ("América.", 4.04, 4.7)])], HUGO["alexis"])
# r4_calladito (aprobado; lo monta preparar_audio_viral.py): lo mismo, solo con el nombre tapado sobre una copia de los fotogramas
if os.path.isdir("p_r4_calladito0"):
    c = json.load(open(os.path.join(CFG, "cfg_r4_calladito.json"), encoding="utf-8")); m = c["momentos"][0]
    shutil.rmtree("p_r4_tapado0", ignore_errors=True); shutil.copytree("p_r4_calladito0", "p_r4_tapado0")
    m["frames"] = "p_r4_tapado0"; tapar(m, HUGO["r4"], [])
    json.dump(c, open(os.path.join(CFG, "cfg_r4_calladito_tapado.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
