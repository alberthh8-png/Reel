"""Edit "El mejor fontanero de Andorra vs una válvula" (vídeo de su trabajo, 5 dic).

Uso: python3 edit_valvula.py DIR   (DIR con valvula.mp4, voz/n0..n7.mp3+json, musica.mp3,
                                    aplausos.mp3, boom.mp3, whoosh.mp3, publico.mp4)
Sale DIR/valvula_edit.mp4 (1080x1920, 30 fps).

Montaje: tramos del original acelerados o a cámara lenta, zooms que alternan entre la válvula
que se mueve y su cara (abajo del plano), narrador con mala leche (ElevenLabs), música épica
que se corta en seco cuando la azul se abre, ¡BOOM!, aplausos y montaje de público.
"""
import json
import os
import subprocess
import sys

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from reel import fuente, pegar_centrado, texto_con_estilo  # noqa: E402

W, H, FPS = 1080, 1920, 30
SW, SH = 720, 1280
AMARILLO, BLANCO, ROJO = (255, 210, 63), (255, 255, 255), (235, 40, 60)
EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
CENSURA = {"puta": "p•ta", "mierda": "m•••da", "culo": "c•lo", "gilipollas": "g•lipollas"}

# (src0, src1, velocidad) en orden; congelado = velocidad 0 con duración en src1
TRAMOS = [
    (0.0, 3.0, 1.0),     # su cara de funeral
    (3.0, 5.5, 1.0),     # primer intento con la roja
    (9.8, 11.0, 1.0),
    (11.0, 20.5, 1.76),  # sigue con la roja
    (20.5, 24.5, 0.78),  # la roja va cediendo
    (33.0, 37.5, 0.94),  # la azul se mueve un poco
    (41.0, 57.0, 3.08),  # llave grande
    (57.0, 66.0, 3.0),
    (66.0, 67.6, 1.0),   # último intento
    (67.6, 68.5, 0.5),   # ¡se abre! a cámara lenta
    (68.5, 0.6, 0.0),    # congelado + BOOM
    (70.3, 72.3, 0.6),   # su cara al conseguirlo
]
ROJA, AZUL, CARA, CARA_FIN = (530, 70), (232, 70), (400, 1110), (390, 830)
VOZ = [0.2, 6.7, 13.1, 18.4, 22.9, 27.8, 34.0, 38.4]   # inicio de cada frase del narrador


def mapa_tiempos():
    """Lista de (t_out0, t_out1, src0, vel) y duración del tramo de vídeo original."""
    m, t = [], 0.0
    for a, b, v in TRAMOS:
        d = b if v == 0 else (b - a) / v
        m.append((t, t + d, a, v))
        t += d
    return m, t


def src_de(m, t):
    for t0, t1, a, v in m:
        if t0 <= t < t1:
            return a + (t - t0) * v
    return None


def ease(x):
    x = min(1.0, max(0.0, x))
    return x * x * (3 - 2 * x)


def zooms(T_BOOM):
    """(t, (cx, cy), z, corte) — corte=True: salto seco con whoosh; si no, transición suave."""
    return [
        (0.0, CARA, 1.0, True), (3.0, CARA, 1.7, False),
        (3.0, ROJA, 2.0, True), (5.5, CARA, 2.3, True),
        (6.7, ROJA, 1.8, True), (8.5, CARA, 2.3, True), (9.5, ROJA, 2.2, True),
        (12.1, ROJA, 2.6, False), (14.0, CARA, 2.4, True), (15.0, ROJA, 2.9, True),
        (17.2, CARA, 2.2, True), (18.6, AZUL, 2.6, True),
        (22.0, AZUL, 2.0, True), (23.2, CARA, 2.5, True), (27.2, CARA, 3.0, False),
        (27.2, AZUL, 2.4, True), (27.95, CARA, 2.6, True), (28.7, AZUL, 2.5, True), (29.45, CARA, 2.8, True),
        (30.2, AZUL, 2.4, True), (31.0, CARA, 2.8, True), (31.4, AZUL, 2.3, True),
        (T_BOOM - 0.6, AZUL, 2.9, False), (T_BOOM, AZUL, 3.3, True),
        (T_BOOM + 0.6, CARA_FIN, 1.45, True),
    ]


def zoom_en(zs, t):
    """Interpola dentro del plano actual (entre un corte y el siguiente)."""
    act = None
    for i, (tz, c, z, corte) in enumerate(zs):
        if tz <= t:
            act = i
    if act is None:
        return zs[0][1], zs[0][2]
    tz, c, z, _ = zs[act]
    if act + 1 < len(zs) and not zs[act + 1][3]:
        tn, cn, zn, _ = zs[act + 1]
        k = ease((t - tz) / max(1e-3, tn - tz))
        return (c[0] + (cn[0] - c[0]) * k, c[1] + (cn[1] - c[1]) * k), z + (zn - z) * k
    # dentro de un plano con corte: pequeño empuje continuo
    return c, z * (1 + 0.04 * min(1.0, t - tz))


Y_V = 330            # franja del título arriba; el vídeo va debajo
HV = H - Y_V


def recorte(img, c, z, alto=HV):
    """Zoom z (1 = todo el ancho) centrado en c, salida W x alto."""
    cw = SW / z
    ch = cw * alto / W
    if ch > SH:
        ch = SH
        cw = ch * W / alto
    x0 = min(max(c[0] - cw / 2, 0), SW - cw)
    y0 = min(max(c[1] - ch / 2, 0), SH - ch)
    M = np.array([[W / cw, 0, -x0 * W / cw], [0, alto / ch, -y0 * alto / ch]], np.float32)
    return cv2.warpAffine(img, M, (W, alto), flags=cv2.INTER_LINEAR)


def con_franja(video):
    """Pone el vídeo debajo de una franja oscura con el propio vídeo desenfocado."""
    fondo = cv2.resize(video[:max(1, HV // 3)], (W // 8, Y_V // 8))
    fondo = cv2.GaussianBlur(cv2.resize(fondo, (W, Y_V)), (0, 0), 12)
    fondo = (fondo * 0.35).astype(np.uint8)
    return np.vstack([fondo, video])


def emoji(ch, tam):
    f = ImageFont.truetype(EMOJI, 109)
    im = Image.new("RGBA", (140, 140), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((70, 70), ch, font=f, embedded_color=True, anchor="mm")
    im = im.crop(im.getbbox())
    return im.resize((tam, int(im.height * tam / im.width)), Image.LANCZOS)


def titulo(lineas, emo=None, tam=78):
    while max(fuente(tam).getbbox(l, stroke_width=10)[2] for l in lineas) + (tam if emo else 0) > W - 90:
        tam -= 2
    capas = [texto_con_estilo(l, fuente(tam), BLANCO + (255,), borde=10, color_borde=(0, 0, 0)) for l in lineas]
    if emo:
        e = emoji(emo, int(tam * 1.05))
        ult = capas[-1]
        n = Image.new("RGBA", (ult.width + e.width + 4, max(ult.height, e.height)), (0, 0, 0, 0))
        n.alpha_composite(ult, (0, (n.height - ult.height) // 2))
        n.alpha_composite(e, (ult.width - 40, (n.height - e.height) // 2))
        capas[-1] = n
    return capas


def cargar_palabras(d):
    """Palabras del narrador con tiempos de salida (a partir de la alineación de ElevenLabs)."""
    out = []
    for i, t0 in enumerate(VOZ):
        al = json.load(open(os.path.join(d, "voz", f"n{i}.json")))
        chars, st, en = al["characters"], al["character_start_times_seconds"], al["character_end_times_seconds"]
        pal, a = "", None
        bloque = []
        for c, s, e in zip(chars, st, en):
            if c.isspace():
                if pal:
                    bloque.append((pal, t0 + a, t0 + b))
                pal, a = "", None
                continue
            if a is None:
                a = s
            pal += c
            b = e
        if pal:
            bloque.append((pal, t0 + a, t0 + b))
        # trocear en grupos de 3 palabras para el karaoke
        for k in range(0, len(bloque), 3):
            out.append(bloque[k:k + 3])
    return out


def censura(p):
    base = p.strip(".,!¡?¿:").lower()
    if base in CENSURA:
        return p.lower().replace(base, CENSURA[base]).upper()
    return p.upper()


def subs(frame, grupos, t):
    act = None
    for k, g in enumerate(grupos):
        sig = grupos[k + 1][0][1] if k + 1 < len(grupos) else 1e9
        if g[0][1] - 0.03 <= t < min(g[-1][2] + 0.35, sig - 0.03):
            act = g
    if not act:
        return
    f = fuente(76)
    txts = [censura(p) for p, _, _ in act]
    anchos = [f.getbbox(x, stroke_width=9)[2] for x in txts]
    esp = 36
    total = sum(anchos) + esp * (len(txts) - 1)
    esc = min(1.0, (W - 120) / total)
    x = (W - total * esc) / 2
    for (p, a, b), tx, w in zip(act, txts, anchos):
        on = a <= t < b + 0.05
        capa = texto_con_estilo(tx, f, (AMARILLO if on else BLANCO) + (255,), borde=10, color_borde=(0, 0, 0))
        pegar_centrado(frame, capa, x + w * esc / 2, 1420 - (6 if on else 0), escala=esc * (1.1 if on else 1.0))
        x += (w + esp) * esc


def main(d):
    m, T_VID = mapa_tiempos()
    T_BOOM = m[9][1]
    t_fin_voz = VOZ[-1] + json.load(open(os.path.join(d, "voz", "n7.json")))["character_end_times_seconds"][-1]
    T_TOTAL = max(T_VID + 4.0, t_fin_voz + 1.2)
    T_PUB = T_VID   # empieza el montaje de público
    print("boom", round(T_BOOM, 2), "fin vídeo", round(T_VID, 2), "total", round(T_TOTAL, 2))
    zs = zooms(T_BOOM)
    grupos = cargar_palabras(d)

    # fotogramas del original que hacen falta (todo va hacia delante)
    nf = int(T_TOTAL * FPS)
    cap = cv2.VideoCapture(os.path.join(d, "valvula.mp4"))
    fps_src = cap.get(cv2.CAP_PROP_FPS)
    pub = cv2.VideoCapture(os.path.join(d, "publico.mp4"))
    pub_frames = []
    while True:
        ok, f = pub.read()
        if not ok:
            break
        pub_frames.append(f)
    # su cara para la esquina del montaje de público
    cap2 = cv2.VideoCapture(os.path.join(d, "valvula.mp4"))
    cap2.set(cv2.CAP_PROP_POS_FRAMES, int(71.0 * fps_src))
    _, fcara = cap2.read()
    cara = cv2.resize(fcara[830 - 150:830 + 150, 390 - 150:390 + 150], (400, 400))
    mask = np.zeros(cara.shape[:2], np.uint8)
    cv2.circle(mask, (200, 200), 196, 255, -1)

    t_sup = titulo(["EL MEJOR FONTANERO", "DE ANDORRA", "VS UNA VÁLVULA"], "🔧", 78)
    t_fin = titulo(["ETIQUETA A TU", "FONTANERO", "DE CONFIANZA"], "👇", 78)
    boom_txt = texto_con_estilo("¡ABIERTA!", fuente(170), AMARILLO + (255,), borde=14, color_borde=(0, 0, 0),
                                brillo=ROJO)

    salida = os.path.join(d, "video_sin_audio.mp4")
    ff = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "medium", "-crf", "17",
                           "-pix_fmt", "yuv420p", salida], stdin=subprocess.PIPE)
    idx_leido, actual = -1, None
    for n in range(nf):
        t = n / FPS
        if t < T_VID:
            s = src_de(m, t)
            if s is None:   # congelado
                s = 68.5
            objetivo = int(round(s * fps_src))
            while idx_leido < objetivo:
                ok, f = cap.read()
                if not ok:
                    break
                actual, idx_leido = f, idx_leido + 1
            c, z = zoom_en(zs, t)
            # sacudida en el BOOM
            if T_BOOM <= t < T_BOOM + 0.6:
                k = 1 - (t - T_BOOM) / 0.6
                c = (c[0] + 14 * k * np.sin(t * 90), c[1] + 14 * k * np.cos(t * 77))
            img = con_franja(recorte(actual, c, z))
            if T_BOOM <= t < T_BOOM + 0.12:   # destello
                img = cv2.addWeighted(img, 0.35, np.full_like(img, 255), 0.65, 0)
        else:
            # montaje de público + su cara en un círculo
            pf = pub_frames[min(len(pub_frames) - 1, int((t - T_PUB) * 24))] if pub_frames else np.zeros((H, W, 3), np.uint8)
            ph, pw = pf.shape[:2]
            esc = max(W / pw, H / ph)
            pf = cv2.resize(pf, (int(pw * esc) + 1, int(ph * esc) + 1))
            y0, x0 = (pf.shape[0] - H) // 2, (pf.shape[1] - W) // 2
            img = pf[y0:y0 + H, x0:x0 + W].copy()
            k = ease((t - T_PUB) / 0.35)
            cx, cy = 540, int(1680 + (1 - k) * 500)
            cv2.circle(img, (cx, cy), 210, (63, 210, 255), -1)
            y_a, y_b = cy - 200, min(H, cy + 200)
            if y_b > y_a:
                roi = img[y_a:y_b, cx - 200:cx + 200]
                mk = mask[:y_b - y_a] > 0
                roi[mk] = cara[:y_b - y_a][mk]

        pil = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB)).convert("RGBA")
        # texto de arriba (siempre) y el final
        capas = t_fin if t >= T_TOTAL - 4.5 else t_sup
        y = 78
        for cp in capas:
            pegar_centrado(pil, cp, W / 2, y)
            y += 88
        if T_BOOM <= t < T_BOOM + 1.6:
            k = (t - T_BOOM) / 1.6
            pegar_centrado(pil, boom_txt, W / 2, 560, escala=1.25 - 0.25 * min(1, k * 4), alfa=1 - max(0, k - 0.7) / 0.3,
                           angulo=-6)
        subs(pil, grupos, t)
        ff.stdin.write(cv2.cvtColor(np.asarray(pil.convert("RGB")), cv2.COLOR_RGB2BGR).tobytes())
    ff.stdin.close()
    ff.wait()

    # ---------- audio ----------
    sr = 44100

    def leer(ruta):
        r = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-ac", "2", "-ar", str(sr), "-f", "f32le", "-"],
                           capture_output=True)
        return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()

    N = int(T_TOTAL * sr)
    mezcla = np.zeros((N, 2), np.float32)

    def poner(x, t0, vol):
        i = int(t0 * sr)
        x = x[:max(0, N - i)]
        mezcla[i:i + len(x)] += x * vol

    # sonido original (herramientas, suspiros) siguiendo el mapa de tiempos
    orig = leer(os.path.join(d, "valvula.mp4"))
    tt = np.arange(int(T_VID * sr)) / sr
    src = np.array([src_de(m, x) if src_de(m, x) is not None else -1 for x in tt[::441]])
    src = np.repeat(src, 441)[:len(tt)]
    ok = src >= 0
    ii = np.clip((src * sr).astype(int), 0, len(orig) - 1)
    o = np.zeros((len(tt), 2), np.float32)
    o[ok] = orig[ii[ok]]
    poner(o, 0, 0.55)
    # música hasta el BOOM (se corta en seco) y vuelve triunfal con los aplausos
    mus = leer(os.path.join(d, "musica.mp3"))
    a = mus[:int(T_BOOM * sr)]
    a[-int(0.03 * sr):] *= np.linspace(1, 0, int(0.03 * sr))[:, None]
    poner(a, 0, 0.32)
    vuelta = mus[int(36 * sr):int((36 + T_TOTAL - T_BOOM - 1.2) * sr)].copy()
    vuelta *= np.minimum(1, np.arange(len(vuelta)) / (1.0 * sr))[:, None]
    vuelta[-int(1.0 * sr):] *= np.linspace(1, 0, int(1.0 * sr))[:, None]
    poner(vuelta, T_BOOM + 1.2, 0.22)
    poner(leer(os.path.join(d, "boom.mp3")), T_BOOM - 0.05, 1.0)
    ap = leer(os.path.join(d, "aplausos.mp3"))
    ap = ap[:int((T_TOTAL - T_BOOM - 0.3) * sr)]
    ap[-int(0.8 * sr):] *= np.linspace(1, 0, int(0.8 * sr))[:, None]
    poner(ap, T_BOOM + 0.3, 0.6)
    wh = leer(os.path.join(d, "whoosh.mp3"))
    for tz, _, _, corte in zs:
        if corte and 0.5 < tz < T_BOOM - 0.1:
            poner(wh, tz - 0.15, 0.25)
    for i, t0 in enumerate(VOZ):
        poner(leer(os.path.join(d, "voz", f"n{i}.mp3")), t0, 1.0)
    wav = os.path.join(d, "mezcla.f32")
    mezcla.astype(np.float32).tofile(wav)
    final = os.path.join(d, "valvula_edit.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", salida, "-f", "f32le", "-ar", str(sr), "-ac", "2", "-i", wav,
                    "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
                    "-ar", "48000", "-shortest", final], check=True)
    print("ok", final)


if __name__ == "__main__":
    main(sys.argv[1])
