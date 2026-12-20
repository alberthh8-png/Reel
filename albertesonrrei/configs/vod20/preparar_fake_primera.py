"""Directo del 20 dic: (1) recopilación de "FAKE" (Rocket League) y (2) "la primera vez" de Omar y Albert (Fortnite).
Bocetos aprobados por Albert el 20 dic. Reels del DIRECTO: su cámara + subtítulos + voz grave con efecto de cara; SIN
títulos (los pone él). Ejecutar dentro del directorio del VOD (video.mp4 → el .mkv, palabras.json en formato lista y
completo/cN.json): python3 RUTA/preparar_fake_primera.py  → deja los cfg en configs/vod20/clips/ y luego:
python3 albertesonrrei/compilacion.py --dir . --salida SAL/fakes --config configs/vod20/clips/cfg_fakes_partida.json

(1) FAKES (20-30 s): cada vez que dice "fake/fakeo/fakeamos" un tramo de ~2,5 s con la jugada (el coche junto al balón,
comprobado en fotogramas), en pantalla partida (su cámara arriba, el coche abajo CENTRADO) y la palabra en voz grave,
rotando vórtice / cara aplastada / cara hinchada. Acaba con "Y yo la veo. ¡Nooo, cabrón!" en seco.
(2) PRIMERA VEZ (~45 s): solo lo de Omar y Albert (adultos). Nada de freesavage37 ni de Hugo (tienen 16 años).
Zoom al chat de la pantalla con SOLO los mensajes de omar_fdez legibles (el resto desenfocado). Voz grave en
"corto, pero sabroso" con la cara hinchada. Versión "partida" (TikTok/IG) y "juego" (YouTube Shorts).
"""
import json, os, subprocess

CFG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clips")
CAM = [32, 235, 287, 377]          # cámara en 1280x720 (en el 1080p: x 48-431, y 352-565)
CARA = [0.48, 0.34]
P = [w for w in json.load(open("palabras.json")) if w[3] == "word"]
BOX_RL = [335, 80, 915, 608]       # coche de Rocket centrado (x 640), sin la cámara ni el chat de OBS; proporción 1080x984
BOX_FN = [335, 90, 945, 646]       # Fortnite: personaje centrado


def palabra(t, cerca=0.6):
    """[inicio, fin] de la palabra que empieza más cerca de t, alargado a la palabra de antes si va pegada ("qué fake")."""
    k = min(range(len(P)), key=lambda j: abs(P[j][0] - t))
    a, b = P[k][0], P[k][1]
    if k and a - P[k - 1][1] < 0.25 and b - P[k - 1][0] < cerca + 0.4 and not P[k - 1][2].endswith((".", ",", "?", "!")):
        a = P[k - 1][0]
    return [round(a - 0.05, 2), round(b + 0.08, 2)]


def M(id_, s0, s1, graves=(), efectos=None, box=None, zoom_chat=None):
    c = int(s0 // 1800)
    sf = round(s0 - 0.3, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras=f"completo/c{c}.json", stt=float(c * 1800), s0=s0, s1=s1, graves=list(graves),
             stickers=[], zooms=[])
    if efectos:
        m["efectos"] = efectos
    if box:
        m["box_partida"] = box
        m["box"] = [box[0] + (box[2] - box[0]) / 2 - 288 * (box[3] - box[1]) / 720, box[1],
                    box[0] + (box[2] - box[0]) / 2 + 288 * (box[3] - box[1]) / 720, box[3]]
    if zoom_chat:
        m["zoom_chat"] = zoom_chat
    marca = os.path.join(m["frames"], "inicio.txt")
    clave = f"{sf:.3f} {s1:.3f}"
    hay = len([f for f in os.listdir(m["frames"]) if f.endswith(".jpg")]) if os.path.isdir(m["frames"]) else 0
    if not (os.path.exists(marca) and open(marca).read() == clave and hay >= int((s1 - sf) * 60)):
        os.makedirs(m["frames"], exist_ok=True)
        for f in os.listdir(m["frames"]):
            os.remove(os.path.join(m["frames"], f))
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 0.6:.2f}",
                        "-vf", "scale=1280:720", "-q:v", "3", m["frames"] + "/f_%05d.jpg"], check=True)
        open(marca, "w").write(clave)
        if os.path.exists(m["wav"]):
            os.remove(m["wav"])
    for zc in zoom_chat or []:      # recortes del chat a 1080p (se lee mejor que ampliando el 720p)
        if zc.get("hd") and not os.path.exists(os.path.join(zc["hd"], "f_00001.jpg")):
            os.makedirs(zc["hd"], exist_ok=True)
            x0, y0, x1, y1 = [v * 1.5 for v in zc["box"]]
            subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 0.6:.2f}",
                            "-vf", f"crop={int(x1 - x0)}:{int(y1 - y0)}:{int(x0)}:{int(y0)}", "-q:v", "2",
                            zc["hd"] + "/f_%05d.jpg"], check=True)
    if not os.path.exists(m["wav"]):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf - 1:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 3:.2f}",
                        "-map", "0:a:0", "-vn", "-ac", "1", "-ar", "48000", m["wav"]], check=True)
    return m


ROTA = ["vortice", "aplastar", "bulto"]

# (1) FAKES: (inicio, fin, [segundos de cada "fake" del tramo])
fakes = [(390.4, 394.0, [391.86, 393.0]),       # "qué fake, por favor, qué fake más asombroso"
         (395.8, 399.2, [397.34]),              # "Fakeamos asombrosamente"
         (1007.8, 1010.1, [1009.39]),           # "Fakeo."
         (1115.0, 1117.4, [1116.49]),           # "cómo están los fakes últimamente"
         (1547.8, 1550.1, [1549.38]),           # "ahí va un fake"
         (1554.5, 1556.7, [1556.08]),           # "Fake."
         (2129.8, 2132.1, [2131.34]),           # "ojo la jugadita. Fakeo."
         (2136.3, 2138.8, [2137.86]),           # "fakeamos de nuevo"
         (2785.3, 2787.6, [2786.81]),           # "Fakeo."
         (2855.5, 2857.9, [2857.05]),           # "Fakeo."
         (2965.4, 2968.0, [2966.83])]           # "Fakeamos."
moms, n = [], 0
for k, (a, b, ts) in enumerate(fakes):
    gr = [palabra(t) for t in ts]
    moms.append(M(f"fk{k:02d}", a, b, gr, [ROTA[(n + j) % 3] for j in range(len(gr))], BOX_RL))
    n += len(gr)
moms.append(M("fk11", 2970.3, 2973.0, box=BOX_RL))     # "Y yo la veo. ¡Nooo, cabrón!" (corte en seco)
base = {"efecto": "vortice", "titulos": [], "cam": CAM, "cam_entera": True, "cara": CARA}
json.dump(dict(base, formato="partida", momentos=moms), open(os.path.join(CFG, "cfg_fakes_partida.json"), "w"),
          ensure_ascii=False, indent=1)
print("fakes", round(sum(m["s1"] - m["s0"] for m in moms), 1), "s,", n, "graves")

# (2) PRIMERA VEZ (solo Omar y Albert)
CHAT = [55, 640, 320, 692]                      # chat de la pantalla (1280x720)
OMAR = [[28, 647, 312, 686]]                    # sus dos líneas: "la mía fue como un minuto" / "y el segundo round como 20"
pv = [M("pv0", 6582.1, 6589.0, box=BOX_FN),                       # "Yo recuerdo que mi primera vez fueron… treinta segundos."
      M("pv1", 6592.4, 6594.4, box=BOX_FN),                       # "No sé si llegué a los treinta segundos."
      M("pv2", 6640.7, 6644.4, box=BOX_FN),                       # "Estábamos hablando de la primera vez que chingamos…"
      M("pv3", 6646.4, 6656.7, box=BOX_FN,                        # chat de Omar → "¿cuál era el segundo round?… yo ni segundo round tuve"
        zoom_chat=[{"s": 6646.5, "hasta": 6651.4, "box": CHAT, "nitidos": OMAR, "hd": "p_pv3_chat"}]),
      M("pv4", 6719.0, 6732.6, box=BOX_FN),                       # "mi único asalto… como la pelea del Andoni contra el otro."
      M("pv5", 6739.4, 6744.6, [[6741.5, 6744.25]], ["bulto"], BOX_FN)]   # "fue eso, corto, pero, pero sabroso" (grave)
for fmt in ("partida", "juego"):
    json.dump(dict(base, formato=fmt, efecto="bulto", momentos=pv), open(os.path.join(CFG, f"cfg_primera_vez_{fmt}.json"), "w"),
              ensure_ascii=False, indent=1)
print("primera vez", round(sum(m["s1"] - m["s0"] for m in pv), 1), "s")
