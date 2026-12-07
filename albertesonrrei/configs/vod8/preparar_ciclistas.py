"""Clip de los ciclistas y la caja fuerte (8.º directo). Albert (7 dic): que se vea cómo ve a los ciclistas al fondo,
cómo los atropella, cómo uno se queda en la caja de la pickup y, cuando cae, cómo lo aplasta la caja fuerte que lleva
atada detrás; zoom a su cara en ese momento y la cara de Mr. Increíble traumado de los edits. Pantalla partida con el
vórtice fijo en su cara todo el clip, como el de la obra. Título suyo: "Cuando estás cansado de que los ciclistas hagan lo que quieran y te desahogas en GTA 6".
Trabaja con el trozo del VOD 6420-6640 s (yt-dlp --download-sections "*6420-6640" -f 720p60-1 -o video.mp4), su
transcripción (transcribir.py video.mp4 tr), meme.png (Mr. Increíble traumado) y trauma.wav (sonido de tensión,
ElevenLabs sound-generation, 48 kHz mono). Ejecutar en ese directorio:
   python3 RUTA/preparar_ciclistas.py && python3 albertesonrrei/compilacion.py --dir . --salida salida --config cfg_ciclistas.json"""
import json, os, subprocess

OFF = 6420.0      # el trozo empieza en este segundo del directo
D = lambda t: round(t - OFF, 2)


def M(id_, s0, s1, graves=(), **extra):
    sf = round(s0 - 0.3, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras="tr/t_00.json", stt=0.0, s0=s0, s1=s1, graves=[list(g) for g in graves], stickers=[], zooms=[],
             **extra)
    if not os.path.isdir(m["frames"]):
        os.makedirs(m["frames"])
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 0.6:.2f}",
                        "-q:v", "3", m["frames"] + "/f_%05d.jpg"], check=True)
    if not os.path.exists(m["wav"]):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf - 1:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 3:.2f}",
                        "-vn", "-ac", "1", "-ar", "48000", m["wav"]], check=True)
    return m


momentos = [
    # con la caja fuerte atada detrás: "la policía es mejor que no se acerque a mí", los ciclistas al fondo,
    # "¡LOS CICLISTAS!", los atropella, uno cae en la caja de la pickup, se ríe
    M("ci1", D(6490.45), D(6502.4),
      graves=[(D(6499.55), D(6501.95))],       # "Eso por no ir en el carril bici" (grave)
      zoom_punto=[[D(6492.2), 4.3, 640, 345, 1.6]]),   # zoom a la pickup: los ciclistas, el atropello y el de la caja
    # "¿alguien me explica por qué llevo un ciclista muerto?", cae y la caja fuerte lo aplasta (6591.2-6592.3):
    # zoom a su cara en ese instante, luego Mr. Increíble traumado, y "No estaba muerto, pero ahora sí que lo está"
    M("ci2", D(6587.35), D(6597.45),
      graves=[(D(6595.05), D(6597.2))],        # "No estaba muerto, pero ahora sí que lo está" (grave)
      reacciones=[[D(6591.3), 1.1, 0]],        # zoom a su cara mientras lo aplasta
      zoom_punto=[[D(6590.9), 1.8, 745, 440, 1.9]],   # zoom de la partida al ciclista mientras le pasa la caja por encima
      memes=[{"s": D(6592.45), "dur": 2.5, "png": "meme.png", "wav": "trauma.wav", "volumen": 0.7, "llenar": False,
              "y": 0.5}]),
]
cfg = {"efecto": "vortice", "efecto_fijo": 1.0, "formato": "partida",
       "titulo_vs": [["CUANDO ESTÁS CANSADO DE QUE", "LOS CICLISTAS HAGAN LO QUE QUIERAN"], None,
                     "Y TE DESAHOGAS EN GTA 6:"],
       "cam": [45, 221, 261, 384], "cam_entera": True, "cara": [0.45, 0.34], "momentos": momentos}   # sin "brillo"
json.dump(cfg, open("cfg_ciclistas.json", "w"), ensure_ascii=False, indent=1)
tot = sum(m["s1"] - m["s0"] + sum(b - a for a, b in m["graves"]) * (1 / 0.78 - 1) for m in momentos)
print(f"duración ≈ {tot:.1f} s")
