"""Short del final de GTA 6 (Albert, 29 dic): de la señal de Cal en el balcón a la muerte en el coche, con SU título arriba.
Dos salidas con el mismo montaje: A acaba en el plano de Lucía; B salta de los disparos al plano abierto del puente.
Encuadre: ventana de 1080 de ancho sobre fondo desenfocado; en los planos de dos se abre (campo "ancho") para que se vean los dos.
Se recorta y 60-955 del original: fuera las franjas negras y los subtítulos pequeños del juego (van en y~975).

Uso: python preparar_final.py TRAMO.mkv SALIDA [A] [B] [--preview] [--imagen] [--musica 1E CARPETA_MUSICA]
TRAMO = 18145-18345 s del vídeo del 24 en H.264 (ffmpeg -ss 18145 -t 200). Sin A ni B: los dos.
La imagen (_final/imagen_X.mp4) y la mezcla del juego (_final/mezcla_X_None.wav) quedan aparte: cambiar la música no toca el vídeo.
Música (ElevenLabs, instrumental): entra de forma que el subidón caiga entre "Solos tú y yo" y él saliendo con las manos en alto;
se corta con el primer disparo y, tras el último, suena solo el acorde final apagándose. Va 11 dB bajo las voces en cada frase.
"""
import os, re, subprocess, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
from reel import fuente

OFF, FPS, SR = 18145.0, 60, 48000
Y0, ALTO, CENTRO = 60, 895, 1005          # franja útil del original y centro vertical de la ventana en el 1080x1920
CRUCE = 0.12                              # fundido de sonido en cada salto (s)

# (inicio, fin, ancho del recorte, centro x al empezar, centro x al acabar): un renglón por plano
COMUN = [
    (18154.55, 18156.833, 716, 975, 975), (18156.833, 18158.933, 870, 830, 830), (18158.933, 18160.367, 716, 950, 950),
    (18160.367, 18162.25, 1250, 950, 950),
    (18176.35, 18177.95, 716, 1300, 1300), (18177.95, 18179.45, 1100, 1300, 1300),
    (18192.4, 18195.15, 870, 970, 970),
    (18214.55, 18216.2, 870, 1260, 1070),
    (18218.4, 18220.2, 716, 1060, 970),
    (18222.05, 18222.7, 716, 1060, 1060), (18222.7, 18225.033, 870, 1010, 1010), (18225.033, 18227.45, 716, 930, 930),
    (18227.45, 18229.5, 716, 750, 750),
    (18230.85, 18232.617, 1150, 930, 930), (18232.617, 18233.95, 1150, 960, 960),
    (18236.75, 18237.983, 1150, 930, 930), (18237.983, 18239.4, 716, 1080, 1080),
    (18241.283, 18242.6, 716, 1080, 1080),
    (18283.95, 18285.55, 1000, 1000, 1000),
    (18286.95, 18287.933, 1000, 1000, 1000), (18287.933, 18291.2, 716, 1200, 1200),
    (18293.0, 18296.3, 870, 1080, 1040),
    (18303.2, 18305.783, 1000, 960, 960),
    (18305.783, 18307.067, 1000, 1000, 1000), (18307.067, 18308.0, 800, 1060, 1060), (18308.0, 18309.1, 870, 960, 960),
    (18309.1, 18311.467, 716, 960, 960), (18311.467, 18313.7, 870, 960, 960)]
FINAL = {"A": [(18313.7, 18319.5, 870, 900, 760)],
         "B": [(18327.9, 18333.65, 1000, 960, 1020)]}
MUDO = 18332.55                           # aquí entra la canción de los créditos: desde este segundo, sin sonido del juego
TIROS = (18306.0, 18315.2)                # primer y último disparo que se oyen
TONO = (18287.2, 18306.0)                 # filtro semioscuro: de "Solos tú y yo" al primer disparo se va haciendo más oscuro y frío
ACLARAR = {18160.367: 1.45, 18176.35: 1.2, 18293.0: 1.15, 18303.2: 1.2, 18222.05: 1.12, 18227.45: 1.12, 18283.95: 1.1, 18286.95: 1.1}      # planos con la cara a contraluz: gamma antes del filtro
AVISO = ("Spoiler del final", 2.5)        # pequeño y discreto bajo el título, solo al principio (Albert)
SUBIDON = (18293.0, 18306.0)              # casi se besan + él sale con las manos en alto: la música, más alta
# pista: archivo, (segundo de la pista, segundo del original) que tienen que coincidir, y el acorde final (desde, hasta)
PISTAS = {"1E": ("1E_violin_solo.mp3", (50.8, 18303.2), (55.86, 61.4))}         # golpes en "Tú y yo solos" y en él saliendo del coche

TITULO = "Después de 100 horas jugando llegas a este final"
# subtítulos del propio juego, partidos en grupos de una línea; tiempos de Scribe sobre las voces
SUBS = [(18155.1, 18156.4, "Algo no va bien."), (18160.55, 18161.15, "Hay que irse."), (18161.15, 18162.1, "J•der."),
        (18177.0, 18177.52, "Unidad dos,"), (18177.52, 18178.28, "aquí la central."), (18178.28, 18178.82, "Los sospechosos"), (18178.82, 18179.45, "andan por la zona."),
        (18192.55, 18193.7, "Demasiado tarde."), (18193.75, 18194.4, "Han avisado"), (18194.4, 18195.1, "a la policía."),
        (18218.45, 18219.1, "¿Qué coj•••s"), (18219.1, 18219.6, "vamos a hacer,"), (18219.6, 18220.15, "Jay?"),
        (18222.2, 18223.5, "Aún tenemos esto."), (18223.65, 18224.6, "Puedes usarlo."),
        (18225.2, 18226.1, "Dijo que el trato"), (18226.1, 18227.35, "era solo para mí."),
        (18227.85, 18228.3, "Bueno, al menos"), (18228.3, 18228.8, "uno de los dos"), (18228.8, 18229.45, "se librará."),
        (18231.15, 18232.17, "¡Fuera del vehículo"), (18232.17, 18233.0, "con las manos"), (18233.0, 18233.85, "en alto!"),
        (18237.1, 18238.3, "Somos un equipo,"), (18238.35, 18239.35, "hasta el final."), (18241.32, 18241.72, "No nos vamos"), (18241.72, 18242.55, "a rendir."),
        (18284.25, 18284.82, "A la mi•••a"), (18284.82, 18285.5, "los demás, Lu."), (18287.2, 18288.5, "Solos tú y yo."), (18289.65, 18291.1, "Tú y yo solos."),
        (18304.4, 18305.6, "¡Lleva un arma!"), (18309.12, 18309.9, "¡Jay!"), (18330.95, 18332.1, "Sí, ha muerto.")]


def rotulo(texto, tam, color, ancho, fondo=False):
    """RGBA de 1080 de ancho con el texto centrado; fondo = mancha oscura suave detrás."""
    f = fuente(tam)
    while fondo and f.getlength(texto) > ancho:
        tam -= 2
        f = fuente(tam)
    lin = [""]
    for p in texto.split():
        t = (lin[-1] + " " + p).strip()
        if f.getlength(t) > ancho and lin[-1]:
            lin.append(p)
        else:
            lin[-1] = t
    al = int(tam * 1.25)
    im = Image.new("RGBA", (1080, al * len(lin) + 60), (0, 0, 0, 0))
    if fondo:
        a = np.zeros((im.height, 1080), np.uint8)
        w = int(f.getlength(texto) / 2 + 30)
        a[30:-30, 540 - w:540 + w] = 125
        im.putalpha(Image.fromarray(cv2.GaussianBlur(a, (0, 0), 14)))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lin):
        d.text((540, 30 + i * al + al // 2), l, font=f, fill=color, stroke_width=6, stroke_fill=(0, 0, 0), anchor="mm")
    if fondo and tam < 82:
        print("AVISO letra menor de 82:", tam, repr(texto))
    return np.array(im)


def pegar(img, r, y):
    a = r[..., 3:4].astype(np.float32) / 255
    z = img[y:y + r.shape[0]]
    z[:] = (z * (1 - a) + r[..., 2::-1] * a).astype(np.uint8)


def componer(im, ancho, cx):
    x0 = min(max(cx - ancho / 2, 0), 1920 - ancho)
    h = int(round(1080 * ALTO / ancho / 2)) * 2
    e = 1080 / ancho
    v = cv2.warpAffine(im, np.float32([[e, 0, -x0 * e], [0, e, -Y0 * e]]), (1080, h), flags=cv2.INTER_CUBIC)
    p = cv2.resize(im[Y0:Y0 + ALTO, 710:1210], (135, 240), interpolation=cv2.INTER_AREA)
    s = (cv2.resize(cv2.GaussianBlur(p, (0, 0), 6), (1080, 1920)) * 0.42).astype(np.uint8)
    y = CENTRO - h // 2
    s[y:y + h] = v
    return s


def filtro():
    """Tono triste: menos brillo y color, sombras azuladas, contraste suave y viñeta. fuerza 0 = principio, 1 = final."""
    yy, xx = np.mgrid[0:1920, 0:1080].astype(np.float32)
    d = np.sqrt(((xx - 540) / 760) ** 2 + ((yy - CENTRO) / 1150) ** 2)
    v = np.clip((d - 0.45) / 0.75, 0, 1) ** 1.6
    vin = [cv2.merge([1 - k * v] * 3) for k in (0.32, 0.45)]
    x = np.arange(256) / 255
    luts = {}

    def aplicar(im, fuerza, gamma=1.0):
        q = round(fuerza * 40) / 40
        if (q, gamma) not in luts:
            sat, bri = 0.74 - 0.16 * q, 0.86 - 0.10 * q
            m = np.array([[0.114, 0.587, 0.299]] * 3) * (1 - sat) + np.eye(3) * sat
            y = x ** (1 / gamma)
            y = (y * 0.75 + (3 * y ** 2 - 2 * y ** 3) * 0.25) * bri          # contraste suave
            som = (1 - x) ** 2                                              # cuánto es sombra
            fr = 1 + 0.6 * q
            lut = np.stack([y * (1 + 0.05 * fr) + 0.028 * fr * som, y + 0.008 * fr * som, y * (1 - 0.06 * fr)], 1)      # B, G, R
            luts[(q, gamma)] = m, np.clip(lut * 255 + 0.5, 0, 255).astype(np.uint8)[None]
        m, lut = luts[(q, gamma)]
        im = cv2.LUT(cv2.transform(im, m), lut)
        return cv2.multiply(im, vin[0] * (1 - q) + vin[1] * q if 0 < q < 1 else vin[int(q)], dtype=cv2.CV_8U)
    return aplicar


def tono(var):
    """Función (fotograma, segundo de salida, segundo del original del plano) -> fotograma con el filtro."""
    ap, a, b = filtro(), salida(var, TONO[0]), salida(var, TONO[1])
    gam = {round((k - OFF) * FPS): g for k, g in ACLARAR.items()}
    return lambda im, t, f0: ap(im, float(np.clip((t - a) / (b - a), 0, 1)), gam.get(f0, 1.0))


def aviso():
    f, fe = fuente(34), ImageFont.truetype("C:/Windows/Fonts/seguiemj.ttf", 34)
    im = Image.new("RGBA", (1080, 60), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    w = f.getlength(AVISO[0])
    x = (1080 - w - 50) / 2
    d.text((x, 30), "⚠️", font=fe, embedded_color=True, anchor="lm")
    d.text((x + 50, 30), AVISO[0], font=f, fill=(255, 255, 255), stroke_width=2, stroke_fill=(0, 0, 0), anchor="lm")
    r = np.array(im)
    r[..., 3] = (r[..., 3] * 0.72).astype(np.uint8)
    return r


def planos(var):
    """Planos en fotogramas: (f0 del original, n, ancho, cx0, cx1, segundo de salida)."""
    sal, t = [], 0
    for a, b, w, c0, c1 in COMUN + FINAL[var]:
        f0, f1 = round((a - OFF) * FPS), round((b - OFF) * FPS)
        sal.append((f0, f1 - f0, w, c0, c1, t / FPS))
        t += f1 - f0
    return sal, t / FPS


def salida(var, s):
    """Segundo del vídeo final en que cae el segundo s del original."""
    for f0, n, *_, t in planos(var)[0]:
        ini = OFF + f0 / FPS
        if ini - 1e-3 <= s < ini + n / FPS:
            return t + s - ini


def subs(var):
    pl, _ = planos(var)
    sal = []
    for a, b, txt in SUBS:
        tr = []
        for f0, n, *_, t in pl:
            ini = OFF + f0 / FPS
            i, f = max(a, ini), min(b, ini + n / FPS)
            if f > i + 0.01:
                tr.append((t + i - ini, t + f - ini))
        if tr:
            sal.append((tr[0][0], tr[-1][1], txt))
    return sal


def leer(src):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", src, "-map", "0:a:0", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    return np.frombuffer(p, np.float32).reshape(-1, 2).copy()


def lufs(wav):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-i", wav, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True, encoding="utf8").stderr
    return float(re.findall(r"I:\s+(-?[\d.]+) LUFS", r)[-1])


def guardar(x, wav, af="anull"):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", af, "-c:a", "pcm_s24le", "-ar", str(SR), wav],
                   input=x.astype(np.float32).tobytes(), check=True)


def rms(x):
    return 20 * np.log10(np.sqrt(np.mean(x ** 2)) + 1e-9)


def curva(N, tramos, base, ramp):
    """Ganancia en dB a lo largo del vídeo: base salvo en los tramos (t0, t1, dB), con rampas suaves."""
    g = np.full(N // 480 + 2, base, np.float32)
    for a, b, v in tramos:
        g[max(0, int(a * 100)):int(b * 100)] = v
    k = max(1, int(ramp * 100))
    g = np.convolve(np.pad(g, k, "edge"), np.ones(k) / k, "same")[k:-k]
    return 10 ** (np.interp(np.arange(N) / 480, np.arange(len(g)), g) / 20)[:, None]


def frases(var):
    fr = []
    for a, b, _ in subs(var):
        if fr and a - fr[-1][1] < 0.45:
            fr[-1][1] = b
        else:
            fr.append([a, b])
    return fr


def sonido(src, var, tmp, musica=None, carpeta=None):
    pl, dur = planos(var)
    todo = leer(src)
    m = int((MUDO - OFF) * SR)
    todo[m - SR // 4:m] *= np.linspace(1, 0, SR // 4)[:, None]
    todo[m:] = 0
    N = int(round(dur * SR))
    x = np.zeros((N, 2), np.float32)
    bl = []                                # planos seguidos en el original = un solo bloque de sonido
    for f0, n, *_, t in pl:
        if bl and bl[-1][0] + bl[-1][1] == f0:
            bl[-1][1] += n
        else:
            bl.append([f0, n, t])
    abierto = round((18327.9 - OFF) * FPS)
    for i, (f0, n, t) in enumerate(bl):
        c0 = 0 if i == 0 else 0.35 if f0 == abierto else CRUCE      # los disparos se apagan sobre el plano abierto
        c1 = 0 if i == len(bl) - 1 else 0.35 if bl[i + 1][0] == abierto else CRUCE
        s = todo[int((f0 / FPS - c0) * SR):int(((f0 + n) / FPS + c1) * SR)].copy()
        if c0:
            k = int(2 * c0 * SR); s[:k] *= np.sin(np.linspace(0, np.pi / 2, k))[:, None]
        if c1:
            k = int(2 * c1 * SR); s[-k:] *= np.cos(np.linspace(0, np.pi / 2, k))[:, None]
        p = int(round((t - c0) * SR))
        q = min(p + len(s), N)
        x[p:q] += s[:q - p]
    t1 = salida(var, TIROS[0])
    t2 = salida(var, TIROS[1]) or salida(var, 18327.9)
    x *= curva(N, [(t1 - 0.05, t2 + 0.1, -5)], 0, 0.1)               # los disparos, algo más bajos para que las voces suban
    fr = frases(var)
    if musica:
        arch, (mp, orig), (ac0, ac1) = PISTAS[musica]
        mu = leer(os.path.join(carpeta, arch))
        entra = mp - salida(var, orig)
        voz = lambda a, b: np.percentile([rms(x[i:i + SR // 10]) for i in range(int(a * SR), int(b * SR) - SR // 10, SR // 20)], 85)
        ref = np.mean([voz(a, b) for a, b in fr])                    # nivel de las voces cuando suenan
        guardar(mu, os.path.join(tmp, "m.wav"))
        mu *= 10 ** ((-23 - lufs(os.path.join(tmp, "m.wav"))) / 20)
        final = mu[int(ac0 * SR):int(ac1 * SR)].copy()
        final *= 10 ** (5 * np.arange(len(final)) / SR / 20)[:, None]                         # se apaga más despacio que en la pista
        mw = np.zeros((N, 2), np.float32)
        guardar(x, os.path.join(tmp, "g.wav"), "highpass=f=140,highpass=f=140")                # antes de los tiros, sin el zumbido grave ni el colchón del juego
        k = int((t1 - 0.15) * SR); q = SR // 10
        y = leer(os.path.join(tmp, "g.wav"))[:N]
        m = np.zeros((N, 1), np.float32); m[:k] = 1; m[k:k + q, 0] = np.linspace(1, 0, q)
        x = y * m + x * (1 - m)
        c = int((t1 + 0.15) * SR)                                    # hasta el primer disparo
        z = mu[int(entra * SR):int(entra * SR) + c].copy()
        k = int(0.25 * SR); z[-k:] *= np.linspace(1, 0, k)[:, None]
        k = int(0.4 * SR); z[:k] *= np.linspace(0, 1, k)[:, None]
        mw[:len(z)] = z
        p = int((t2 + 0.15) * SR)                                    # el acorde final, tras el último disparo
        z = final[:N - p].copy()
        k = int(0.02 * SR); z[:k] *= np.linspace(0, 1, k)[:, None]
        k = int(1.5 * SR); z[-k:] *= np.linspace(1, 0, k)[:, None]
        mw *= 10 ** ((ref - 3 - np.percentile([rms(mw[i:i + SR // 2]) for i in range(0, int(t1 * SR) - SR, SR // 2)], 85)) / 20)
        z *= 10 ** ((ref + 1 - rms(z[:SR])) / 20)
        mw[p:p + len(z)] += z
        baja = []
        for a, b in fr:
            if t1 < a < t2:
                continue
            A, B = int(a * SR), int(b * SR)
            baja.append((a - 0.15, b + 0.15, min(0.0, voz(a, b) - 11 - rms(mw[A:B]))))
        s0, s1 = salida(var, SUBIDON[0]), salida(var, SUBIDON[1])
        mw *= curva(N, [(s0, s1 + 0.3, 4)] + baja, 0, 0.3)
        juego = curva(N, [(a - 0.2, b + 0.25, 0) for a, b in fr] + [(t1 - 0.3, dur, 0)], -8, 0.35)    # el juego lleva un colchón de música: abajo sin diálogo
        x = x * juego
        for a, b in fr:
            A, B = int(a * SR), int(b * SR)
            print(f"  voz {voz(a, b):.1f}  música {rms(mw[A:B]):.1f}  en {a:.1f}-{b:.1f}")
        print(f"  música {musica}: entra por su segundo {entra:.2f}; corte en {t1:.2f}; acorde final en {t2 + 0.15:.2f}")
        x = x + mw
    k = int((1.2 if musica else 0.6) * SR)
    x[-k:] *= np.linspace(1, 0, k)[:, None]
    out = os.path.join(tmp, f"mezcla_{var}_{musica}.wav")
    g = 0.0
    for _ in range(6):                     # -14 LUFS con el limitador puesto
        guardar(x * 10 ** (g / 20), out, "aresample=192000,alimiter=limit=0.8:attack=3:release=150:level=false,aresample=48000")
        l = lufs(out)
        g += -14 - l
        if abs(l + 14) < 0.15:
            break
    return out


def rotulos(var):
    return (rotulo(TITULO, 70, (255, 210, 63), 980), aviso()), [(a, b, rotulo(t, 84, (255, 255, 255), 780, True)) for a, b, t in subs(var)]


def pintar(im, t, tit, ss):
    pegar(im, tit[0], 105)
    if t < AVISO[1]:
        pegar(im, tit[1], 322)
    for a, b, r in ss:
        if a <= t < b:
            pegar(im, r, 1500 - r.shape[0] // 2)
    return im


def imagen(src, sal, var):
    """Solo la imagen, una vez por final; el sonido se pega después sin volver a comprimirla."""
    tmp = os.path.join(sal, "_final"); os.makedirs(tmp, exist_ok=True)
    pl, _ = planos(var)
    tit, ss = rotulos(var)
    tn = tono(var)
    out = os.path.join(tmp, f"imagen_{var}.mp4")
    enc = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1080x1920", "-r", "60", "-i", "-",
                            "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-threads", "6",
                            "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", out], stdin=subprocess.PIPE)
    for f0, n, w, c0, c1, t in pl:
        d = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{(f0 - 0.5) / FPS:.4f}", "-i", src, "-an", "-frames:v", str(n), "-vf", "scale=in_color_matrix=bt709",
                              "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
        for i in range(n):
            im = np.frombuffer(d.stdout.read(1920 * 1080 * 3), np.uint8).reshape(1080, 1920, 3)
            enc.stdin.write(pintar(tn(componer(im, w, c0 + (c1 - c0) * i / n), t + i / FPS, f0), t + i / FPS, tit, ss).tobytes())
        d.stdout.close(); d.wait()
    enc.stdin.close()
    if enc.wait():
        raise RuntimeError("falló el render")


def preview(src, sal, var):
    pl, dur = planos(var)
    tit, ss = rotulos(var)
    tn = tono(var)
    cel = []
    for f0, n, w, c0, c1, t in pl:
        for q in (0.03, 0.5, 0.97):
            i = int(n * q)
            b = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{(f0 + i - 0.5) / FPS:.4f}", "-i", src, "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
            im = pintar(tn(componer(np.frombuffer(b, np.uint8).reshape(1080, 1920, 3), w, c0 + (c1 - c0) * q), t + i / FPS, f0), t + i / FPS, tit, ss)
            im = cv2.resize(im, (210, 374), interpolation=cv2.INTER_AREA)
            cv2.putText(im, f"{t + i / FPS:.1f} {OFF + (f0 + i) / FPS:.1f}", (4, 12), 0, 0.42, (0, 255, 255), 1)
            cel.append(im)
    while len(cel) % 9:
        cel.append(np.zeros_like(cel[0]))
    M = np.vstack([np.hstack(cel[i:i + 9]) for i in range(0, len(cel), 9)])
    for k in range(0, M.shape[0], 374 * 5):
        cv2.imwrite(os.path.join(sal, f"prev_{var}_{k // (374 * 5)}.jpg"), M[k:k + 374 * 5])
    print(var, round(dur, 2), "s")


if __name__ == "__main__":
    a = sys.argv[1:]
    mus = carp = None
    if "--musica" in a:
        i = a.index("--musica"); mus, carp = a[i + 1:i + 3]
        del a[i:i + 3]
    prev = "--preview" in a
    src, sal, *var = [x for x in a if x not in ("--preview", "--imagen")]
    for v in var or ["A", "B"]:
        if prev:
            preview(src, sal, v)
            continue
        img = os.path.join(sal, "_final", f"imagen_{v}.mp4")
        if not os.path.exists(img) or "--imagen" in sys.argv:       # --imagen: volver a hacerla si cambian planos o textos
            imagen(src, sal, v)
        out = os.path.join(sal, f"gta6_final_{v}{'_musica' + mus if mus else '_sin_musica'}.mp4")
        wav = sonido(src, v, os.path.dirname(img), mus, carp)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", img, "-i", wav, "-map", "0:v", "-map", "1:a", "-t", f"{planos(v)[1]:.3f}", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], check=True)
        print(out, round(planos(v)[1], 2), "s")
        for p in planos(v)[0]:
            print(f"{p[5]:6.2f}  {OFF + p[0] / FPS:.2f}-{OFF + (p[0] + p[1]) / FPS:.2f}")
        for s in subs(v):
            print(f"{s[0]:6.2f}-{s[1]:.2f}  {s[2]}")
