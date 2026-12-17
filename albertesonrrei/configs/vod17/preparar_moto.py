"""Clip de la MOTO (17 dic, petición de Albert: "el mejor momento conduciendo en moto, 15-20 s"): la huida en moto con
la caja fuerte al atardecer (h0 2:47). Gancho: se estampan y salen volando (1,8 s, vine boom + texto) y corte a la
huida entre el tráfico: furgoneta a cámara lenta "POR LOS PELOS", autobús, taxi y "AURA +1000". Drift phonk bajito.
Uso: CRUDO_RAIZ=carpeta_con_h0.mkv python3 preparar_moto.py SFX_DIR   (mismos sonidos que preparar_memes.py)"""
import json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preparar_memes import AQUI, Y_ARRIBA, montar, png_texto

sd = os.path.abspath(sys.argv[1])
png_texto(f"{sd}/t_moto.png", ["CUANDO TE DICEN QUE", "NO SABES LLEVAR MOTO:"], tam=78)
png_texto(f"{sd}/t_pelos.png", ["POR LOS PELOS"], emoji="😳")
png_texto(f"{sd}/t_aura.png", ["AURA +1000"], tam=120, color=(255, 214, 0))
cfg = {"moto_v1": montar("moto_v1", [
    {"src": "h0.mkv", "t0": 10028.8, "t1": 10030.6,
     "ev": [("texto", 0.0, 1.8, "t_moto.png", Y_ARRIBA - 20), ("sfx", 0.9, "boom.mp3", 1.0)]},
    {"src": "h0.mkv", "t0": 10039.0, "t1": 10042.2},
    {"src": "h0.mkv", "t0": 10042.2, "t1": 10043.2, "vel": 0.5,
     "ev": [("sfx", 0.0, "lento.mp3", 0.7), ("texto", 0.0, 2.0, "t_pelos.png", Y_ARRIBA)]},
    {"src": "h0.mkv", "t0": 10043.2, "t1": 10052.0,
     "ev": [("sfx", 6.3, "aura.mp3", 0.9), ("texto", 6.3, 8.8, "t_aura.png", Y_ARRIBA + 60)]},
], "musica_cond.mp3", sd)}
ruta = os.path.join(sd, "moto.json")
json.dump(cfg, open(ruta, "w"), indent=1, ensure_ascii=False)
subprocess.run([sys.executable, os.path.join(AQUI, "..", "vod13", "crudo.py"), ruta], check=True)
