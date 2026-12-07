"""Clip "Rápidos y Furiosos" rehecho (8.º directo). Albert (7 dic): SIN el brillo (se veía rojizo); que empiece ya
subiendo por el parking con el coche negro, se vea el salto, corte justo al caer al suelo con su "¡pum!" y "nos vamos
tranquilamente", y que acabe tras "esa sí que es de Rápidos y Furiosos". Título suyo: "Atracas un banco y la
escapada sale de cine".
Trabaja con el trozo del VOD 1150-1400 s (yt-dlp --download-sections "*1150-1400" -f 720p60-1 -o video.mp4) y su
transcripción de Scribe (transcribir.py video.mp4 tr). Ejecutar en ese directorio:
   python3 RUTA/preparar_rapidos.py && python3 albertesonrrei/compilacion.py --dir . --salida salida --config cfg_rapidos.json"""
import json, os, subprocess

OFF = 1150.0      # el trozo empieza en este segundo del directo
D = lambda t: round(t - OFF, 2)


def M(id_, s0, s1, graves=()):
    sf = round(s0 - 0.3, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras="tr/t_00.json", stt=0.0, s0=s0, s1=s1, graves=[list(g) for g in graves], stickers=[], zooms=[])
    if not os.path.isdir(m["frames"]):
        os.makedirs(m["frames"])
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 0.6:.2f}",
                        "-q:v", "3", m["frames"] + "/f_%05d.jpg"], check=True)
    if not os.path.exists(m["wav"]):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf - 1:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 3:.2f}",
                        "-vn", "-ac", "1", "-ar", "48000", m["wav"]], check=True)
    return m


momentos = [
    # sube el parking con el Mustang negro, "yo nunca estoy encerrado… yo merezco vivir", el salto y "¡pum!" al caer
    M("rp1", D(1270.45), D(1295.3), graves=[(D(1284.65), D(1286.45))]),   # "Yo nunca estoy encerrado, cabrón" (grave)
    # "Y nos vamos tranquilamente, como el que no quiere la cosa, cabrón."
    M("rp2", D(1298.75), D(1302.6)),
    # cinco estrellas, el coche contra la tienda: "Esa sí que es de Rápidos y Furiosos" (x2)
    M("rp3", D(1318.85), D(1327.5)),
]
cfg = {"efecto": "aplastar", "titulos": ["ATRACAS UN BANCO Y LA", "ESCAPADA SALE DE CINE"], "formato": "juego",
       "cam": [45, 221, 261, 384], "cam_entera": True, "cara": [0.45, 0.34], "momentos": momentos}   # sin "brillo"
json.dump(cfg, open("cfg_rapidos.json", "w"), ensure_ascii=False, indent=1)
tot = sum(m["s1"] - m["s0"] + sum(b - a for a, b in m["graves"]) * (1 / 0.78 - 1) for m in momentos)
print(f"duración ≈ {tot:.1f} s")
