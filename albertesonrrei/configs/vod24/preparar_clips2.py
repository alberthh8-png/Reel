"""2.ª tanda de las grabaciones de GTA del 20 y 23 dic (pedida por Albert el 29 dic tras ver los cortes en bruto).
G4+G12 rehecho (5 s conduciendo → choque → cámara lenta → corte → entra al garaje reventado), G10 (cascos → Cocoteo FM →
playa → peleas), G17 (carrera) y G19 con SUBTÍTULOS GRANDES + EMOJI al final (lo pidió él: excepción a "sin emojis"),
G21, y montaje de choques G22+G23 con SU frase escrita arriba (excepción a "sin textos", solo en ese clip).
Uso: CRUDO_RAIZ=carpeta_con_n2_n3_n4 python preparar_clips2.py SALIDA [nombre…] [--preview PASO | --mosaico]
"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
sys.path.insert(0, os.path.join(AQUI, "..", "..", ".."))
import preparar_clips as p1
from preparar_clips import T, C, HOSTIA, crudo
from reel import fuente

V1 = p1.CLIPS
EMOJI = "C:/Windows/Fonts/seguiemj.ttf"
CARRERA = "eq=gamma=1.3:contrast=1.05:saturation=1.05"
NOCHE = "eq=gamma=1.5:contrast=1.08:saturation=1.05"


def fijo(a, z, x, y, *mas):
    return [[a, z, x, y]] + [list(m) for m in mas]


GARAJE = [[923.6, 1.3, 980, 630], [924.0, 1.42, 970, 700], [924.4, 1.85, 965, 780], [928.6, 1.85, 975, 780],   # zoom a lo que le dicen
          [929.0, 1.6, 990, 740], [929.4, 1.6, 990, 565, C]]
CAIDA = V1["gta6_coche_bien_mal_mecanico"][3]["camino"]
RADIO0 = 7208.7


def radio_seguida():
    """El sonido va seguido; la imagen tapa el menú de armas (7213,03-7213,95) y las hojas (7223,35-7224,45) con lo de justo antes a cámara lenta."""
    raiz = os.environ["CRUDO_RAIZ"]
    out = os.path.join(raiz, "radio.mkv")
    if os.path.exists(out):
        return
    pz = [(7208.7, 7211.0, 1), (7211.0, 7213.03, 2.03 / 2.95), (7213.95, 7221.9, 1), (7221.9, 7223.35, 1.45 / 2.55), (7224.45, 7230.4, 1)]
    f = "".join(f"[0:v]trim={a - RADIO0:.3f}:{b - RADIO0:.3f},setpts=(PTS-STARTPTS)/{v:.4f}[p{i}];" for i, (a, b, v) in enumerate(pz))
    f += "".join(f"[p{i}]" for i in range(len(pz))) + f"concat=n={len(pz)}:v=1:a=0,fps=60[v]"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(RADIO0), "-t", "21.8", "-i", os.path.join(raiz, "n4.mkv"), "-filter_complex", f,
                    "-map", "[v]", "-map", "0:a:0", "-c:v", "libx264", "-preset", "veryfast", "-crf", "13", "-c:a", "pcm_s16le", out], check=True)



CLIPS = {
    "gta6_choque_y_garaje": [
        T("n2", 88.0, 95.0, HOSTIA),          # Albert: cortar justo en el segundo 7, para que el coche reventado sea la sorpresa
        T("n2", 923.6, 930.9, GARAJE)],
    "gta6_playa_cocoteo": [
        T("n4", 6804.95, 6807.3, fijo(6804.95, 1.75, 1080, 380, [6806.25, 1.75, 1080, 380], [6806.6, 1.15, 900, 560])),
        T("n4", 6816.9, 6821.4, fijo(6816.9, 1.75, 960, 309, [6819.4, 1.75, 960, 309], [6819.8, 1.15, 900, 560], [6821.4, 1.2, 880, 580])),
        T("n4", 6940.5, 6947.3, fijo(6940.5, 1.2, 860, 520, [6943.5, 1.2, 880, 480], [6947.3, 1.2, 930, 470])),
        T("n4", 6972.35, 6984.0, fijo(6972.35, 1.15, 900, 600, [6974.5, 1.15, 930, 600], [6976, 1.2, 1020, 610], [6979, 1.2, 1060, 620], [6980.2, 1.2, 1000, 620], [6981, 1.2, 1060, 620], [6983, 1.2, 880, 620], [6984, 1.2, 880, 620])),
        T("n4", 6999.5, 7010.0, fijo(6999.5, 1.15, 850, 610, [7002, 1.15, 920, 610], [7005, 1.15, 950, 600], [7006, 1.2, 890, 600], [7010, 1.2, 950, 620])),
        T("n4", 7012.0, 7017.0, fijo(7012, 1.2, 1050, 620, [7017, 1.2, 1070, 620])),
        T("n4", 7030.0, 7037.5, fijo(7030, 1.2, 1060, 600, [7032, 1.2, 1000, 600], [7034, 1.25, 1050, 630], [7037.5, 1.25, 980, 640])),
        T("n4", 7046.3, 7050.0, fijo(7046.3, 1.2, 1080, 600, [7048, 1.2, 1040, 610], [7050, 1.15, 1080, 610]))],
    "gta6_carrera_subtitulos": [
        T("n3", 1217.25, 1233.9, fijo(1217.25, 1.2, 900, 452, [1225.6, 1.2, 900, 452], [1226.5, 1.2, 960, 452]), filtro=CARRERA),
        T("n3", 1244.5, 1256.3, fijo(1244.5, 1.2, 1060, 452, [1247, 1.2, 920, 452], [1249, 1.2, 980, 452], [1250.2, 1.2, 1080, 452], [1251.5, 1.2, 1020, 452], [1253, 1.2, 970, 452]), filtro=CARRERA),
        T("n3", 1261.5, 1267.0, fijo(1261.5, 1.2, 1060, 452, [1264, 1.2, 1020, 452], [1267, 1.2, 950, 452]), filtro=CARRERA),
        T("n3", 1274.5, 1280.0, fijo(1274.5, 1.2, 960, 452), filtro=CARRERA),
        T("n3", 1301.5, 1312.5, fijo(1301.5, 1.2, 950, 452, [1310.5, 1.2, 960, 452], [1312.5, 1.2, 880, 452]), filtro=CARRERA),
        T("n3", 1323.3, 1328.5, fijo(1323.3, 1.2, 960, 452), filtro=CARRERA),
        T("n3", 1334.5, 1341.0, fijo(1334.5, 1.2, 960, 452), filtro=CARRERA)],
    "gta6_bolsa_en_directo": [
        T("n2", 4302.8, 4306.9, fijo(4302.8, 1.15, 900, 540, [4305, 1.15, 860, 520], [4306.5, 1.15, 1000, 540]), filtro=NOCHE),
        T("n2", 4311.4, 4319.8, fijo(4311.4, 1.15, 1010, 560, [4314, 1.15, 960, 600], [4315.5, 1.25, 900, 640], [4317, 1.25, 800, 640], [4319.8, 1.25, 830, 600]), filtro=NOCHE),
        T("n2", 4325.95, 4337.1, fijo(4325.95, 1.27, 900, 430, [4331, 1.27, 900, 430], [4333, 1.27, 970, 430], [4334.5, 1.27, 920, 430], [4337.1, 1.27, 900, 430]), filtro=NOCHE),
        T("n2", 4339.1, 4345.9, fijo(4339.1, 1.27, 880, 430, [4341, 1.27, 800, 430], [4343, 1.27, 740, 430], [4345.9, 1.27, 800, 430]), filtro=NOCHE)],
    "gta6_porrazo_patinete": [               # seguido, para no cortar la radio (es lo importante, Albert); ver radio_seguida()
        T("radio", 0, 21.55, [[k[0] - RADIO0, *k[1:]] for k in [
            [7208.7, 1.25, 960, 600], [7211, 1.3, 960, 600], [7216, 1.35, 950, 600], [7217, 1.35, 920, 600], [7218, 1.35, 900, 600], [7219.5, 1.35, 950, 610],
            [7221.9, 1.35, 950, 610], [7222.6, 1.25, 930, 600], [7224.2, 1.2, 960, 620], [7224.45, 1.15, 740, 600, C], [7225.4, 1.2, 700, 610],
            [7226.2, 1.25, 780, 620], [7227.2, 1.3, 860, 620], [7229.0, 1.35, 940, 620], [7230.25, 1.35, 950, 620]]])],
    "gta6_npc_me_odian": [
        T("n3", 110.2, 112.5, fijo(110.2, 1.15, 960, 600)),
        T("n3", 124.1, 126.9, fijo(124.1, 1.15, 980, 590, [125.2, 1.0, 1080, 540], [126.9, 1.0, 1160, 540])),
        T("n3", 141.9, 143.9, fijo(141.9, 1.1, 960, 600, [143.0, 1.0, 960, 540], [143.9, 1.0, 860, 540])),
        T("n2", 146.1, 148.5, fijo(146.1, 1.1, 960, 600, [147.0, 1.05, 1040, 560], [148.5, 1.05, 1060, 560])),
        T("n2", 164.7, 167.1, fijo(164.7, 1.1, 980, 580, [166.0, 1.1, 1080, 580], [167.1, 1.05, 1080, 560])),
        T("n2", 253.4, 256.0, fijo(253.4, 1.05, 900, 560, [254.5, 1.05, 860, 560], [256.0, 1.1, 940, 600])),
        T("n2", 287.3, 292.4, CAIDA)],
}

# (inicio, fin, texto, emojis) en segundos del original; los tiempos salen de los subtítulos del propio juego
SUBS = {
    "gta6_playa_cocoteo": [(6945.3, 6947.2, "Dais mucha pena, ¿lo sabíais?", "😂")],
    "gta6_carrera_subtitulos": [
        (1217.1, 1219.9, "¿Tienes la chancla en el acelerador, blanquito?", "🩴😏"), (1219.9, 1221.5, "No, mis Ugglies.", "😎"),
        (1221.5, 1223.6, "¿Perdona? ¿Ese horror?", "🤨🤮"), (1223.7, 1225.8, "¡Oye! ¡Apaga esa mi•••a! ¡Vamos!", "🔇😡"),
        (1232.5, 1233.9, "¡Sí! ¡Buena esa!", "🔥"), (1245.5, 1249.9, "Yago, pero ¿cuánto humo vas a comer? ¿Y sigues con hambre?", "💨😂"),
        (1251.9, 1253.9, "¡Sí, comepinga, estoy partido del hambre!", "🍔😤"), (1253.9, 1256.3, "Ya lo has oído, tío. Que no le falte.", "😈"),
        (1261.8, 1262.4, "¡Pedazo de anormal!", "🤬"), (1262.4, 1263.5, "¡Comepinga!", "😡"), (1264.2, 1265.6, "¡Llegó papá!", "👑😎"),
        (1301.7, 1304.3, "¡Esto te viene grande, chiqui!", "🤏😂"), (1308.9, 1311.1, "¿Todavía por aquí, matado?", "💀"),
        (1311.1, 1312.5, "¿Es que te gusto?", "😘"), (1324.1, 1325.8, "¡Mira cómo me has dejado el coche!", "🚗💥"),
        (1327.1, 1328.4, "¿No ves o qué?", "👀"), (1337.1, 1340.8, "Coño, ¡tengo que parar! ¡El coche se va a la mi•••a!", "😭💨")],
    "gta6_bolsa_en_directo": [
        (4325.95, 4326.85, "¿Estás grabando?", "📹"), (4326.85, 4328.9, "¿Sí? ¿Y ahora qué?", "🤷"),
        (4329.8, 4333.3, "¡Es una bolsa muy bonita! ¡Creo que me quedaría de lujo!", "👜😏"),
        (4335.3, 4337.1, "¡Sí, eso es! ¡Estamos en directo! ¡Luces, cámara, acción y esas mi•••as! ¡Venga!", "🎬📸"),
        (4339.2, 4340.9, "¡Objetivo equivocado, imbécil!", "🤬"), (4343.3, 4343.95, "Deja de tocarme los coj•••s.", "😤"),
        (4343.95, 4345.9, "Paso. ¡A la mi•••a ya!", "🚶💨")],
}
SUBS["gta6_porrazo_patinete"] = [        # lo que dice la radio (Scribe, dos pasadas)
    (7209.1, 7210.85, "Mambo, más hits.", "📻💃"), (7210.85, 7213.55, "Baila con un desconocido al ritmo de Cocoteo.", "🕺"),
    (7213.55, 7215.1, "Cocoteo FM.", "🥥📻"), (7218.4, 7219.75, "Cocoteo FM.", "🥥📻"),
    (7219.75, 7221.35, "Y yo tengo una pregunta para ti, Gata.", "🤔"), (7221.35, 7221.9, "Dime.", "👀"),
    (7221.9, 7224.35, "Cuando tú estás sola en tu casa, ¿tú perreas?", "💃😏"), (7224.35, 7226.45, "Eh, en casa mismo y en todos lados,", "😌"),
    (7226.45, 7228.5, "si ya nadie saca a uno a bailar, ¿eh?", "😩"), (7228.5, 7230.25, "No, eso está malo. Eso está malo.", "😂")]
SUBS["gta6_porrazo_patinete"] = [(a - RADIO0, b - RADIO0, t, e) for a, b, t, e in SUBS["gta6_porrazo_patinete"]]
# títulos de Albert (29 dic), fijos arriba
ANCHO = {"gta6_playa_cocoteo": 880}
TITULOS = {"gta6_playa_cocoteo": "A veces solo me apetece ponerme los cascos y dar un paseo",
           "gta6_choque_y_garaje": "Cada vez que tengo que ir a cualquier sitio en GTA 6", "gta6_carrera_subtitulos": "Mi carrera promedio:"}
SUBS["gta6_carrera_subtitulos"] = [(a, b, t.replace("Coño", "C•ño"), e) for a, b, t, e in SUBS["gta6_carrera_subtitulos"]]


def rotulo(texto, emojis, out, tam=66, color=(255, 255, 255), ancho=980):
    """Texto centrado en líneas, blanco con borde negro, y los emojis pegados al final de la última línea."""
    f, fe = fuente(tam), ImageFont.truetype(EMOJI, int(tam * 1.05))
    d0 = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    an = lambda s: d0.textlength(s, font=f)
    ae = d0.textlength(emojis, font=fe) + 14 if emojis else 0
    lin = [""]
    pal = texto.split()
    for i, w in enumerate(pal):
        t = (lin[-1] + " " + w).strip()
        if an(t) + (ae if i == len(pal) - 1 else 0) > ancho and lin[-1]:
            lin.append(w)
        else:
            lin[-1] = t
    al = int(tam * 1.28)
    im = Image.new("RGBA", (1080, al * len(lin) + 30), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, l in enumerate(lin):
        ult = i == len(lin) - 1
        x = (1080 - an(l) - (ae if ult else 0)) / 2
        d.text((x, 8 + i * al), l, font=f, fill=color, stroke_width=7, stroke_fill=(0, 0, 0))
        if ult and emojis:
            d.text((x + an(l) + 14, 20 + i * al), emojis, font=fe, embedded_color=True)
    im.save(out)
    return im.height


def textos(k, tmp):
    os.makedirs(tmp, exist_ok=True)
    sal, t = [], 0.0
    for tr in CLIPS[k]:
        for j, (a, b, txt, e) in enumerate(SUBS.get(k, [])):
            i, f = max(a, tr["t0"]), min(b, tr["t1"])
            if f - i > 0.2 and T_src(tr, a):
                png = os.path.join(tmp, f"{k}_{j}.png")
                rotulo(txt, e, png)
                sal.append([t + (i - tr["t0"]) / tr["vel"], t + (f - tr["t0"]) / tr["vel"] - 0.06, png, 1395])
        t += (tr["t1"] - tr["t0"]) / tr["vel"]
    if k in TITULOS:
        a = os.path.join(tmp, f"{k}_titulo.png")
        h = rotulo(TITULOS[k], "", a, tam=70, color=(255, 210, 63), ancho=ANCHO.get(k, 980))
        sal.append([0, t, a, 520 - h])
    if k == "gta6_npc_me_odian":        # la frase de Albert, fija arriba desde el primer fotograma
        a, b = os.path.join(tmp, "npc1.png"), os.path.join(tmp, "npc2.png")
        h = rotulo("No sé por qué los NPC me odian tanto en GTA 6", "", a, tam=70)
        rotulo("Yo conduciendo:", "", b, tam=76, color=(255, 210, 63))
        sal += [[0, t, a, 235], [0, t, b, 235 + h + 8]]
    return sal


def T_src(tr, a):
    return tr["t0"] - 5 < a < tr["t1"]


if __name__ == "__main__":
    args = sys.argv[1:]
    paso = float(args.pop(args.index("--preview") + 1)) if "--preview" in args else None
    solo = "--mosaico" in args
    args = [a for a in args if not a.startswith("--")]
    sal = os.path.abspath(args[0])
    os.makedirs(sal, exist_ok=True)
    p1.CLIPS = CLIPS
    if "gta6_porrazo_patinete" in (args[1:] or CLIPS):
        radio_seguida()
    for k in args[1:] or list(CLIPS):
        print(k, round(sum((t["t1"] - t["t0"]) / t["vel"] for t in CLIPS[k]), 1), "s", flush=True)
        if paso:
            p1.preview(k, sal, paso)
            continue
        if not solo:
            crudo.clip(k, {"trozos": CLIPS[k], "textos": textos(k, os.path.join(sal, "rotulos"))}, sal)
        p1.mosaico(k, sal)
