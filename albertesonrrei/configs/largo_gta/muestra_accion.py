"""Versión 2 (30 dic). Muestra de estilo (~2 min) del largo de ACCIÓN de GTA 6 (Albert, 30 dic): solo grabaciones sin su cámara, zooms en los golpes,
subtítulos traducidos con emoji y sonido del juego. Sin narrador, sin música añadida, sin títulos.
Uso: GTA_RAIZ=C:/Albert/Grabaciones python muestra_accion.py SALIDA.mp4 [--hoja HOJA.jpg]   (--hoja: solo la hoja de lo ya montado)
     … --solo MOMENTO  : solo ese momento    … --plan : tabla de tiempos sin renderizar
Encuadre 16:9 que sigue la acción: [t, zoom, x, y, "corte"?] en segundos del original y píxeles de 1920x1080. La ventana acaba por encima
de y=925 cuando el juego pinta sus propios subtítulos, para que no salgan dos veces.
"""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

R = os.environ.get("GTA_RAIZ", "C:/Albert/Grabaciones")
SRC = {"n2": R + "/2026-12-23 21-35-03.mkv", "n3": R + "/2026-12-23 19-17-08.mkv", "n4": R + "/2026-12-20 12-42-54.mkv"}
W, H, FPS, SR = 1920, 1080, 60, 48000
C = "corte"
TARDE = "eq=gamma=1.3:contrast=1.05:saturation=1.05"


def P(src, t0, t1, cam, vel=1.0, filtro="", son=None):
    """son: None = el suyo; lista [(src, t0, t1, ganancia dB, retardo s)] = sustituye al suyo; [] = lo cubre el anterior."""
    return dict(src=src, t0=t0, t1=t1, cam=cam, vel=vel, filtro=filtro, son=son)


def golpe(src, t0, g, t1, cam, d=0.55):
    """Seguido, media velocidad durante d segundos en el golpe g, y seguido."""
    return [P(src, t0, g, cam), P(src, g, g + d, cam, 0.5), P(src, g + d, t1, cam)]


RADIO = [("n4", 7218.42, 7230.26, 0, 0)]
MAR = 6600.0      # ambiente de playa limpio (sin voces ni radio, comprobado): sustituye a la canción de la azotea
SOL = [[7168.3, 1.3, 850, 460], [7169.5, 1.3, 790, 460], [7170.35, 1.45, 830, 470], [7171.0, 1.5, 780, 500], [7171.8, 1.45, 780, 510]]
PATIN = [[7218.4, 1.5, 960, 500], [7221.0, 1.5, 950, 500], [7221.9, 1.55, 930, 520], [7222.4, 1.4, 890, 540], [7223.35, 1.35, 900, 560]]
PATIN2 = [[7225.1, 1.37, 760, 465], [7225.7, 1.37, 740, 465], [7227.0, 1.4, 860, 480], [7229.0, 1.5, 960, 505], [7230.3, 1.55, 960, 520]]
AZOTEA = [[7612.2, 1.45, 800, 520], [7613.5, 1.45, 850, 520], [7615.0, 1.6, 880, 560], [7615.4, 1.6, 880, 600], [7615.8, 1.45, 880, 600],
          [7616.146, 1.45, 1120, 700, C], [7617.3, 1.7, 1130, 740], [7617.379, 1.1, 1000, 540, C], [7618.4, 1.15, 1010, 540]]

MOMENTOS = {
    "coche_inmortal": [
        *golpe("n2", 91.2, 92.983, 98.6, [
            [91.2, 1.37, 975, 484], [92.2, 1.37, 990, 484], [92.85, 1.5, 1000, 520], [92.983, 1.3, 960, 500, C], [93.5, 1.35, 860, 500],
            [94.0, 1.45, 850, 510], [94.6, 1.75, 920, 530], [95.6, 2.1, 940, 550], [97.0, 2.4, 960, 565], [97.283, 1.55, 1000, 660, C],
            [97.7, 1.5, 950, 650], [98.6, 1.55, 980, 700]], 0.5)],
    "altavoz": [
        P("n4", 6739.2, 6749.52, [
            [6739.2, 1.3, 900, 500], [6740.3, 1.55, 900, 560], [6741.6, 1.55, 860, 540], [6742.4, 1.3, 820, 480], [6743.6, 1.25, 800, 480],
            [6744.6, 1.35, 850, 500], [6745.6, 1.3, 900, 480], [6746.2, 1.25, 1150, 488], [6747.2, 1.25, 1130, 488], [6747.8, 1.25, 980, 470],
            [6748.4, 1.3, 920, 460], [6749.6, 1.35, 900, 480]]),
        P("n4", 6759.72, 6770.0, [
            [6759.72, 1.3, 930, 490], [6761.1, 1.3, 930, 490], [6764.9, 1.5, 960, 470], [6765.6, 1.75, 1010, 460], [6770.0, 2.0, 1030, 430]]),
        P("n4", 6773.4, 6777.5, [[6773.4, 1.2, 1120, 450], [6774.05, 1.2, 1120, 450], [6774.7, 1.3, 800, 490], [6775.4, 1.4, 790, 480], [6777.5, 1.45, 820, 480]],
          son=[("n4", 6773.66, 6777.5, 0, 0.26), ("n4", 6778.0, 6778.4, 0, 0)]),
        P("n4", 6779.55, 6783.3, [[6779.55, 1.7, 780, 520], [6783.3, 1.95, 780, 480]])],
    "npc_me_odian": [
        *golpe("n3", 110.2, 111.05, 112.4, [[110.2, 1.37, 960, 484], [110.8, 1.37, 960, 484], [111.2, 1.5, 1000, 560], [111.7, 1.5, 960, 560], [112.4, 1.3, 960, 500]]),
        *golpe("n3", 124.3, 125.6, 126.6, [[124.3, 1.4, 960, 484], [125.2, 1.4, 965, 484], [125.7, 1.43, 980, 480], [126.6, 1.43, 980, 475]]),
        *golpe("n3", 141.9, 142.4, 143.75, [[141.9, 1.37, 960, 484], [142.3, 1.4, 900, 520], [142.8, 1.45, 860, 540], [143.3, 1.3, 800, 470], [143.75, 1.3, 780, 460]]),
        *golpe("n2", 146.1, 146.65, 148.4, [[146.1, 1.37, 944, 484], [146.5, 1.42, 980, 520], [146.9, 1.5, 1010, 560], [147.6, 1.45, 990, 540], [148.4, 1.4, 965, 490]]),
        *golpe("n2", 164.8, 165.85, 167.0, [[164.8, 1.37, 950, 484], [165.4, 1.4, 960, 540], [165.8, 1.5, 980, 560], [167.0, 1.35, 1060, 520]]),
        *golpe("n2", 253.4, 253.75, 256.0, [[253.4, 1.38, 1110, 482], [253.8, 1.45, 1060, 510], [254.6, 1.45, 1060, 520], [256.0, 1.6, 1010, 600]])],
    "carrera": [
        P("n3", 1217.29, 1223.6, [[1217.29, 1.2, 900, 452], [1222.0, 1.2, 900, 452], [1223.6, 1.3, 900, 440]], filtro=TARDE),
        P("n3", 1245.0, 1251.6, [
            [1245.0, 1.32, 960, 455], [1246.6, 1.32, 960, 455], [1247.3, 1.4, 980, 540], [1248.4, 1.35, 980, 520], [1249.4, 1.45, 960, 540],
            [1250.5, 1.3, 960, 500], [1251.6, 1.3, 1000, 500]], filtro=TARDE),
        P("n3", 1261.7, 1266.6, [
            [1261.7, 1.32, 980, 455], [1262.5, 1.35, 1060, 490], [1263.5, 1.35, 980, 490], [1264.4, 1.45, 960, 540], [1265.6, 1.45, 960, 540],
            [1266.6, 1.35, 960, 465]], filtro=TARDE),
        P("n3", 1308.6, 1312.5, [[1308.6, 1.32, 1000, 460], [1309.5, 1.4, 1100, 530], [1311.0, 1.4, 960, 530], [1312.5, 1.35, 780, 510]], filtro=TARDE),
        P("n3", 1337.1, 1341.0, [[1337.1, 1.3, 960, 480], [1341.0, 1.5, 960, 540]], filtro=TARDE),
        P("n3", 1341.6, 1343.4, [[1341.6, 1.3, 940, 470], [1343.4, 1.35, 940, 470]], filtro=TARDE)],
    "pelea_familia_playa": [
        P("n4", 6624.33, 6636.35, [
            [6624.33, 1.25, 950, 480], [6627.5, 1.25, 960, 480], [6629.0, 1.35, 900, 490], [6630.0, 1.45, 880, 510], [6631.0, 1.45, 960, 510],
            [6632.0, 1.5, 880, 540], [6633.6, 1.55, 880, 550], [6634.4, 1.75, 860, 580], [6635.4, 1.75, 850, 600], [6636.0, 1.5, 860, 560]]),
        P("n4", 6645.72, 6648.34, [
            [6645.72, 1.3, 1080, 500], [6646.1, 1.35, 1000, 510], [6646.7, 1.35, 1080, 520], [6647.1, 1.25, 1100, 540], [6647.7, 1.45, 900, 600], [6648.34, 1.35, 900, 580]]),
        P("n4", 6691.7, 6695.5, [
            [6691.7, 1.45, 860, 540], [6692.5, 1.6, 820, 560], [6693.6, 1.6, 860, 560], [6694.3, 1.45, 760, 550], [6695.5, 1.35, 960, 520]]),
        P("n4", 6695.5, 6696.05, [[6695.5, 1.35, 960, 520], [6696.05, 1.6, 1060, 580]]),
        P("n4", 6696.05, 6698.2, [[6696.05, 1.6, 1060, 580], [6697.3, 1.5, 1050, 560], [6698.2, 1.45, 1000, 580]]),
        P("n4", 6706.12, 6711.6, [
            [6706.12, 1.45, 850, 580], [6706.6, 1.45, 850, 560], [6707.5, 1.4, 900, 535], [6708.3, 1.3, 1085, 505], [6711.6, 1.45, 960, 540]])],
    "huida_patinete_azotea": [
        P("n4", 7167.58, 7170.38, SOL, son=[("n4", 7167.58, 7172.44, 0, 0)]), P("n4", 7170.38, 7171.0, SOL, 0.5, son=[]),
        P("n4", 7171.0, 7171.82, SOL, son=[]),
        P("n4", 7218.42, 7221.6, PATIN, son=RADIO), P("n4", 7221.6, 7223.35, PATIN, 0.5, son=[]), P("n4", 7225.1, 7230.26, PATIN2, son=[]),
        P("n4", 7488.35, 7491.0, [[7488.35, 1.37, 900, 465], [7491.0, 1.4, 900, 465]], son=[("n4", MAR, MAR + 13.62, 0, 0)]),
        P("n4", 7524.5, 7528.3, [[7524.5, 1.3, 860, 480], [7526.0, 1.4, 820, 500], [7528.3, 1.75, 740, 560]], son=[]),
        P("n4", 7612.2, 7615.1, AZOTEA, son=[]), P("n4", 7615.1, 7616.147, AZOTEA, 0.5, son=[]), P("n4", 7616.147, 7618.3, AZOTEA, son=[])],
}
GOLPE = ("n4", 6690.55, 6691.0)                 # puñetazo de la pelea: hace de golpe de la caída (el suyo va pegado a la canción)

SUBS = {                                        # (desde, hasta, texto, emoji) en segundos del original; del subtítulo oficial del juego
    "altavoz": [
        (6743.9, 6746.95, "Tu p••a madre… Tienes suerte de no haberte criado en mi familia…", "🤬"),
        (6747.0, 6749.5, "Tremenda paliza te habrías llevado por esa conducta.", "👋😡"),
        (6759.85, 6760.95, "¡Hoy solo quería f•••ar!", "🍆😩"), (6761.05, 6761.95, "Calla la p••a boca.", "🙄"),
        (6763.2, 6765.0, "¡Es mi propósito en la vida!", "😤"),
        (6765.45, 6770.0, "¿Cuál es el tuyo? ¡Porque parece que es reventarme el día!", "🤬🏖️"),
        (6773.9, 6777.45, "¡Me acordaré de tu cara porque es fea de la h•••ia!", "🤡😂"), (6779.6, 6780.7, "Pobre tío.", "🥲"),
        (6780.75, 6783.25, "Me resbala.", "😎")],
    "carrera": [
        (1217.29, 1219.85, "¿Tienes la chancla en el acelerador, blanquito?", "🩴😏"), (1220.0, 1221.5, "No, mis Ugglies.", "😎"),
        (1221.6, 1223.5, "¿Perdona? ¿Ese horror?", "🤨🤮"),
        (1245.5, 1249.9, "Yago, pero ¿cuánto humo vas a comer? ¿Y sigues con hambre?", "💨😂"),
        (1262.4, 1263.5, "¡Comepinga!", "😡"), (1264.5, 1265.9, "¡Llegó papá!", "👑😎"),
        (1309.0, 1311.0, "¿Todavía por aquí, matado?", "💀"), (1311.05, 1312.4, "¿Es que te gusto?", "😘"),
        (1337.2, 1340.9, "C•ño, ¡tengo que parar! ¡El coche se va a la mi•••a!", "😭💨")],
    "pelea_familia_playa": [
        (6624.38, 6628.4, "Anda, ahí estáis, con todo listo para vivir otro día de mi•••a.", "👋😁"),
        (6629.3, 6631.0, "¡Tú! ¿Sabes con quién c•ño estás hablando?", "🤨"), (6631.05, 6632.25, "¡Paso de esta mi•••a!", "🙄"),
        (6632.3, 6633.2, "¿Buscas pelea o qué?", "🥊"), (6633.25, 6634.1, "¿Qué has dicho?", "👂😠"),
        (6645.72, 6647.3, "¡Eh, que te f•••en! ¡Vete a la mi•••a!", "🖕"),
        (6691.72, 6692.9, "¡Bah, vete a chuparla!", "🤬"), (6693.9, 6694.95, "Vete a la mi•••a, imbécil.", "🥊"),
        (6708.7, 6711.55, "¿Hola? ¿Policía? Vengan, es grave…", "📞🚓")],
    "huida_patinete_azotea": [],
}
RADIO_SUBS = [                                  # lo que dice la radio (Scribe); en segundos del SONIDO, no de la imagen
    (7218.5, 7219.75, "Cocoteo FM.", "🥥📻"), (7219.76, 7221.34, "Y yo tengo una pregunta para ti, Gata.", "🤔"), (7221.35, 7221.85, "Dime.", "👀"),
    (7221.9, 7224.3, "Cuando tú estás sola en tu casa, ¿tú perreas?", "💃😏"), (7224.45, 7226.5, "Eh, en casa mismo y en todos lados,", "😌"),
    (7226.55, 7228.4, "si ya nadie saca a uno a bailar.", "😩"), (7228.55, 7230.2, "No, eso está malo. Eso está malo.", "😂")]


def dur(p):
    return round((p["t1"] - p["t0"]) / p["vel"] * FPS) / FPS


def ventana(cam, ts, suave=0.12, base=H):
    """base: la ventana no baja de esa altura (860 deja fuera el mapa y el marcador del juego)."""
    tr = [[]]
    for k in cam:
        if len(k) > 4 and tr[-1]:
            tr.append([])
        tr[-1].append(k[:4])
    out = np.zeros((len(ts), 3))
    for i, t in enumerate(tr):
        a = -1e9 if i == 0 else t[0][0]
        b = tr[i + 1][0][0] if i + 1 < len(tr) else 1e9
        m = (ts >= a - 1e-4) & (ts < b - 1e-4)
        for j in range(3):
            out[m, j] = np.mean([np.interp(ts[m] + d, [k[0] for k in t], [k[j + 1] for k in t]) for d in np.linspace(-2 * suave, 2 * suave, 9)], axis=0)
    z = np.maximum(out[:, 0], 1)
    return z, np.clip(out[:, 1], W / 2 / z, W - W / 2 / z), np.clip(out[:, 2], H / 2 / z, np.maximum(base - H / 2 / z, H / 2 / z))


def rotulo(texto, emo, tam=62, ancho=1500):
    f, fe = ImageFont.truetype("C:/Windows/Fonts/ariblk.ttf", tam), ImageFont.truetype("C:/Windows/Fonts/seguiemj.ttf", tam)
    d = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    ae = d.textlength(emo, font=fe) + 16 if emo else 0
    n = 1 if d.textlength(texto, font=f) + ae <= ancho else 2
    pal = texto.split()
    if n == 1:
        lin = [texto]
    else:                                       # dos líneas igualadas
        i = min(range(1, len(pal)), key=lambda i: abs(d.textlength(" ".join(pal[:i]), font=f) - d.textlength(" ".join(pal[i:]), font=f) - ae))
        lin = [" ".join(pal[:i]), " ".join(pal[i:])]
    al = int(tam * 1.25)
    im = Image.new("RGBA", (W, H))
    d = ImageDraw.Draw(im)
    y = 1030 - al * len(lin)
    for i, l in enumerate(lin):
        u = i == len(lin) - 1
        x = (W - d.textlength(l, font=f) - (ae if u else 0)) / 2
        assert x > 30, texto
        d.text((x, y + i * al), l, font=f, fill="white", stroke_width=7, stroke_fill="black")
        if u and emo:
            d.text((x + d.textlength(l, font=f) + 16, y + i * al + 14), emo, font=fe, embedded_color=True)
    a = np.asarray(im)[y - 10:H].astype(np.float32)
    return y - 10, a[..., 2::-1] * (a[..., 3:] / 255), 1 - a[..., 3:] / 255


def plan(solo=None):
    t, pz, subs = 0.0, [], []
    for m, l in MOMENTOS.items():
        if solo and m != solo:
            continue
        for p in l:
            d = dur(p)
            for a, b, x, e in SUBS.get(m, []):
                i, f = max(a, p["t0"]), min(b, p["t1"])
                if f - i > 0.15:
                    subs.append((t + (i - p["t0"]) / p["vel"], t + (f - p["t0"]) / p["vel"], x, e))
            if p["son"] is RADIO:
                subs += [(t + a - 7218.42, t + b - 7218.42, x, e) for a, b, x, e in RADIO_SUBS]
            pz.append((m, t, d, p))
            t += d
    return t, pz, subs


def audio(src, a, d, vel=1.0):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.4f}", "-t", f"{d:.4f}", "-i", SRC[src], "-map", "0:a:0", "-af",
                        f"atempo={vel:.5f}" if vel != 1 else "anull", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).copy()


def orillas(x, s=0.03):
    n = min(int(SR * s), len(x) // 2)
    r = np.linspace(0, 1, n)[:, None]
    x[:n] *= r
    x[len(x) - n:] *= r[::-1]
    return x


def lufs(x):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "ebur128", "-f", "null", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode("utf8", "ignore")
    return float(r.split("I:")[-1].split("LUFS")[0])


def sonido(total, pz, wav):
    mez = np.zeros((int(round(total * SR)) + SR, 2), np.float32)
    grupos = {}                                 # bloques de sonido con el mismo volumen: cada momento, y la azotea aparte
    for i, (m, t, d, p) in enumerate(pz):
        if p["son"] is None:
            seg = pz[i - 1][3] if i else None
            sigue = seg and seg["src"] == p["src"] and abs(seg["t1"] - p["t0"]) < 1e-3
            x = audio(p["src"], p["t0"], p["t1"] - p["t0"], p["vel"])[:int(round(d * SR))]
            grupos.setdefault(m, []).append((t, orillas(x, 0.006 if sigue else 0.03)))
        for s, a, b, g, r in p["son"] or []:
            k = "mar" if a == MAR else m
            grupos.setdefault(k, []).append((t + r, orillas(audio(s, a, b - a) * 10 ** (g / 20), 0.06)))
    for k, l in grupos.items():
        v = lufs(np.concatenate([x for _, x in l]))
        g = 10 ** (((-20 if k == "mar" else -16) - v) / 20)
        print(f"sonido {k}: {v:.1f} LUFS, {20 * np.log10(g):+.1f} dB", flush=True)
        for t, x in l:
            i = int(round(t * SR))
            x = x[:len(mez) - i]
            mez[i:i + len(x)] += x * g
    for m, t, d, p in pz:
        if p["cam"] is AZOTEA and p["t0"] == 7616.147:
            x = orillas(audio(GOLPE[0], GOLPE[1], GOLPE[2] - GOLPE[1]), 0.02)
            x *= 0.7 / max(np.abs(x).max(), 1e-3)
            i = int(round((t - 0.03) * SR))
            mez[i:i + len(x)] += x
    mez = mez[:int(round(total * SR))]
    n = int(SR * 0.5)
    mez[-n:] *= np.linspace(1, 0, n)[:, None]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "alimiter=limit=0.8:level=false:release=120",
                    "-ar", str(SR), "-c:a", "pcm_s16le", wav], input=mez.tobytes(), check=True)


def render(out, solo=None):
    import cv2
    total, pz, subs = plan(solo)
    wav = out + ".wav"
    sonido(total, pz, wav)
    rot = [(a, b, rotulo(x, e)) for a, b, x, e in subs]
    s = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                          "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "20M", "-bufsize", "40M",
                          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], stdin=subprocess.PIPE)
    for m, t, d, p in pz:
        n = round(d * FPS)
        ts = p["t0"] + np.arange(n) * p["vel"] / FPS
        z, x, y = ventana(p["cam"], ts, base=860 if m == "carrera" and p["t0"] > 1240 or p["cam"] is PATIN2 else H)
        q = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{p['t0']:.4f}", "-t", f"{p['t1'] - p['t0'] + .2:.4f}", "-i", SRC[p["src"]], "-an", "-vf",
                              f"fps={FPS}," + (p["filtro"] + "," if p["filtro"] else "") + "scale=in_color_matrix=bt709", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
        img, leido = None, -1
        for i in range(n):
            while leido < int(i * p["vel"] + 1e-6):
                b = q.stdout.read(W * H * 3)
                if len(b) == W * H * 3:
                    img = np.frombuffer(b, np.uint8).reshape(H, W, 3)
                leido += 1
            f = cv2.warpAffine(img, np.float32([[z[i], 0, W / 2 - z[i] * x[i]], [0, z[i], H / 2 - z[i] * y[i]]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
            for a, b, (y0, col, res) in rot:
                if a <= t + i / FPS < b:
                    f[y0:H] = (f[y0:H] * res + col).astype(np.uint8)
            s.stdin.write(f.tobytes())
        q.stdout.close()
        q.wait()
        print(f"{t:6.1f} {m} {p['src']} {p['t0']}-{p['t1']} x{p['vel']:.2f}", flush=True)
    s.stdin.close()
    if s.wait():
        raise SystemExit("ffmpeg ha fallado")
    os.remove(wav)


def hoja(video, out, paso=2.0, col=8, w=150):
    h = w * 9 // 16
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-an", "-fps_mode", "passthrough", "-vf", f"select='not(mod(n\\,{round(paso * FPS)}))',scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    F = np.frombuffer(r, np.uint8).reshape(-1, h, w, 3)
    im = Image.new("RGB", (col * w, -(-len(F) // col) * h))
    d, f = ImageDraw.Draw(im), ImageFont.truetype("arialbd.ttf", 13)
    for i, a in enumerate(F):
        x, y, t = i % col * w, i // col * h, i * paso
        im.paste(Image.fromarray(a), (x, y))
        d.rectangle((x, y, x + 40, y + 15), fill=0)
        d.text((x + 2, y), f"{int(t // 60)}:{t % 60:04.1f}", font=f, fill="yellow")
    im.save(out, quality=88)


if __name__ == "__main__":
    a = sys.argv[1:]
    val = lambda k: a[a.index(k) + 1] if k in a else None
    if "--plan" in a:
        total, pz, subs = plan()
        for m, t, d, p in pz:
            print(f"{int(t // 60)}:{t % 60:05.2f} {d:5.2f} {m} {p['src']} {p['t0']}-{p['t1']}")
        print(round(total, 2))
        for a_, b_, x, e in subs:              # letras por segundo: más de 26 no da tiempo a leer
            print(f"{int(a_ // 60)}:{a_ % 60:04.1f} {b_ - a_:4.1f} s {len(x) / (b_ - a_):4.1f} l/s  {x} {e}")
    elif val("--hoja"):
        hoja(a[0], val("--hoja"), float(val("--paso") or 2), int(val("--col") or 8), int(val("--ancho") or 150))
    else:
        render(a[0], val("--solo"))
