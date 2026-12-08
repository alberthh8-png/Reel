"""Porro con Lucía y Jason inmortal, REHECHOS el 8 dic con las reglas del 7 dic (Albert: "con lo último que hemos
aprendido y con los títulos que más están funcionando"). Antes duraban 39 y 42 s; ahora ~22 s:
fotograma 0 con el conflicto, ningún hueco de más de ~2 s, corte al acabar su reacción, final que engancha con el
principio, pantalla partida con el vórtice fijo, 3 voces graves y títulos "Cuando…" (los que mejor arrancan:
"Cuando te desahogas con los CICLISTAS en GTA 6", 110 visitas/hora). Chat encima SOLO en lo más relevante (Albert, 8 dic):
"Pero hijo puta mataste al Jason" cuando Jason "muere". En el porro no hay mensaje del chat que venga a cuento.

Trozos del VOD v2950413591 (yt-dlp --download-sections "*INI-FIN" -f 720p60-1 -o video.mp4) y su transcripción
(transcribir.py video.mp4 tr); los tiempos de abajo son segundos DENTRO del trozo:
   porro: 10330-10440 s   ·   jason: 10550-10640 s
Ejecutar dentro del directorio de cada trozo:
   python3 RUTA/preparar_lucia_v2.py porro && python3 albertesonrrei/compilacion.py --dir . --salida salida --config cfg.json"""
import json, os, subprocess, sys


def M(id_, s0, s1, graves=(), **extra):
    sf = round(s0 - 0.3, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras="tr/t_00.json", stt=0.0, s0=s0, s1=s1, graves=[list(g) for g in graves], stickers=[], zooms=[])
    m.update(extra)
    if not os.path.isdir(m["frames"]):
        os.makedirs(m["frames"])
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 0.6:.2f}",
                        "-q:v", "3", m["frames"] + "/f_%05d.jpg"], check=True)
    if not os.path.exists(m["wav"]):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf - 1:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 3:.2f}",
                        "-vn", "-ac", "1", "-ar", "48000", m["wav"]], check=True)
    return m


LUCIA = [200, 145, 830, 720]   # 630x575, la proporción del bloque de la partida


def porro():
    momentos = [
        # fotograma 0: el juego le ofrece "PASAR EL PORRO" (zoom al menú): "¿Le puedo pasar el porro? Le puedo pasar el porro."
        # Lucía está a la izquierda (x ~280-390), fuera del recorte normal: encuadre desplazado (Lucía, Jason y el menú)
        M("po1", 32.6, 36.75, box_partida=LUCIA, zoom_punto=[[32.7, 2.6, 640, 330, 1.25]]),
        # se lo pasa: "Toma, Lucía, dale un poquito, dale un poquito." + "No sé por qué te noto un poquito así jodidita, ¿eh?"
        M("po2", 38.15, 41.1, box_partida=LUCIA),
        M("po3", 43.05, 45.35, box_partida=LUCIA),
        # "quítate esa puta cara, tío, que me das asco" (grave)
        M("po4", 58.3, 60.4, graves=[(58.5, 60.2)]),
        # "Parecemos un par de colegas como cuando tenía" · "17 años y lo único que hacía es estar en el parque
        # fumando porrillos (grave), tío, ¿eh?" + "Toma, guapetón, toma un poco de porrete" (grave) y corte
        M("po5", 85.6, 87.98),
        M("po6", 89.0, 96.3, graves=[(91.15, 92.95), (94.0, 96.0)]),
    ]
    return {"titulo_vs": [["CUANDO LUCÍA SE ENFADA"], None, "CONTIGO EN GTA 6:"], "momentos": momentos, "cara": [0.44, 0.42]}


def jason():
    momentos = [
        # fotograma 0: Lucía salta del helicóptero, paracaídas y el helicóptero de Jason explota: "¡No… Jason!" (grave)
        M("ja1", 21.0, 25.7, graves=[(23.45, 24.4)]),
        # el helicóptero ardiendo: "Bueno, pues Lucía está soltera, chavales (grave). Si a alguien le interesa…" + risa,
        # con el mensaje del chat de ese momento
        M("ja2", 45.0, 49.3, graves=[(45.3, 47.2)],
          stickers=[dict(tipo="chat", s=45.4, hasta=49.3, texto="ALOPRO3462: Pero hijo p•ta mataste al Jason", y=1660)]),
        # Jason aparece andando al fondo (zoom a la partida) y "¿Qué?"
        M("ja3", 55.0, 58.0, zoom_punto=[[55.0, 3.0, 930, 300, 1.9]]),
        # "Y se rasca la barba como si no hubiera pasado nada. Qué coño se ha matado, si el hijo de puta es
        # Terminator (grave)" + risa y corte
        M("ja4", 62.1, 70.6, graves=[(67.8, 69.65)], zoom_punto=[[62.1, 3.6, 620, 330, 1.5]]),
    ]
    return {"titulo_vs": [["CUANDO TU COLEGA SE ESTRELLA", "CON EL HELICÓPTERO"], None, "EN GTA 6:"],
            "momentos": momentos, "cara": [0.47, 0.32]}


cual = sys.argv[1]
cfg = {"porro": porro, "jason": jason}[cual]()
cfg = dict({"efecto": "vortice", "efecto_fijo": 1.0, "formato": "partida", "cam": [45, 221, 261, 384],
            "cam_entera": True, **cfg})
json.dump(cfg, open("cfg.json", "w"), ensure_ascii=False, indent=1)
tot = sum(m["s1"] - m["s0"] + sum(b - a for a, b in m["graves"]) * (1 / 0.78 - 1) for m in cfg["momentos"])
print(f"{cual}: duración ≈ {tot:.1f} s")
