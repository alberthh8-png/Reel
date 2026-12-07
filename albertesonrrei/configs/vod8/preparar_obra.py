"""Clip "Tu colega cuando se pone a chambear por primera vez" (8.º directo, capítulo final del largo "Así se paran
las obras"). Albert (7 dic): la pelea COMPLETA con su primer comentario ("lo mejor va a ser coger la pala y ponerse a
chambear"), con varias voces graves, en pantalla partida, con el VÓRTICE fijo en su cámara todo el clip y sin narrador.
Trabaja con el trozo del VOD 11250-11450 s (yt-dlp --download-sections "*11250-11450" -f 720p60-1 -o video.mp4)
y su transcripción de Scribe (transcribir.py video.mp4 tr). Ejecutar en ese directorio:
   python3 RUTA/preparar_obra.py && python3 albertesonrrei/compilacion.py --dir . --salida obra_partida --config cfg_obra_partida.json"""
import json, os, subprocess

OFF = 11250.0     # el trozo empieza en este segundo del directo
D = lambda t: round(t - OFF, 2)


def M(id_, s0, s1, graves=(), efectos=()):
    sf = round(s0 - 0.3, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras="tr/t_00.json", stt=0.0, s0=s0, s1=s1, graves=[list(g) for g in graves],
             efectos=list(efectos), stickers=[], zooms=[])
    if not os.path.isdir(m["frames"]):
        os.makedirs(m["frames"])
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 0.6:.2f}",
                        "-q:v", "3", m["frames"] + "/f_%05d.jpg"], check=True)
    if not os.path.exists(m["wav"]):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf - 1:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 3:.2f}",
                        "-vn", "-ac", "1", "-ar", "48000", m["wav"]], check=True)
    return m


momentos = [
    # coge la pala de la carretilla: "Lo mejor va a ser coger la pala y ponerse a chambear, ¿vale?"
    M("ob1", D(11353.4), D(11357.4)),
    # la pelea entera (fuera solo lo que lee del chat: "tal vez algún juego o algo digital, papu")
    # hasta "Y así se paran las obras, por eso se suelen tardar tanto." (Albert, 7 dic: "alárgalo hasta ahí")
    M("ob2", D(11360.1), D(11388.66),       # hasta el silencio antes de "Vale": "tanto" suena hasta ~11388.6
      graves=[(D(11367.65), D(11369.65)),    # "Y me peleo con todos los obreros, chaval"
              (D(11377.75), D(11379.55)),    # "No hay casco que te salve de esta pala"
              (D(11385.25), D(11388.66))]),  # "Y así se paran las obras, por eso se suelen tardar tanto" (Albert)
]
# al acabar "…tardar tanto" el juego abre el menú de guardar partida: la imagen se queda quieta justo antes
momentos[-1]["congelar"] = D(11387.95)
base = {"efecto": "vortice", "efecto_fijo": 1.0, "titulo_vs": [["TODO EL MUNDO ACABANDO", "LA HISTORIA DE GTA 6"], "VS", "LO QUE YO ME DEDICO A HACER:"],
        "cam": [45, 221, 261, 384], "cam_entera": True, "cara": [0.45, 0.34], "momentos": momentos}
json.dump(dict(base, formato="partida"), open("cfg_obra_partida.json", "w"), ensure_ascii=False, indent=1)
tot = sum(m["s1"] - m["s0"] + sum(b - a for a, b in m["graves"]) * (1 / 0.78 - 1) for m in momentos)
print(f"duración ≈ {tot:.1f} s")
