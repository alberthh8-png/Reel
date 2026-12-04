"""Vídeo largo de GTA 6 del 7.º directo (30 nov). Ejecutar dentro del directorio del VOD:
   python3 RUTA/preparar_gta.py && python3 albertesonrrei/largo_directo.py gta/ salida_gta/"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vod6"))
from comun import preparar

segs = [
    ("Un cadáver en el maletero y 12 cervezas", 369, 454.8),
    ("", 259, 289.5),                                               # saludo (después del 1.er capítulo, regla del 3 dic)
    ("El lanzamiento de cerveza más épico", 640, 700),
    ("Me llevo una cabra muerta", 940, 990),
    ("Secuestro a un pana", 1150, 1215),
    ("Atraco una joyería a puñetazos", 1760, 1790),
    ("", 1883, 1950),
    ("Qué puto comunismo me he comido", 2121, 2160),
    ("Mi primer atraco a un banco", 2506, 2545),
    ("", 2655, 2700),
    ("", 2825, 2838),
    ("Atraco un banco con un LANZAGRANADAS", 3007, 3070),
    ("Me viene el ejército… y exploto", 3976, 4060),
    ("Lo vuelvo a atracar y escapo a pie", 4087, 4115),
    ("", 4280, 4300),
    ("Me encuentro a Bigfoot", 5170, 5214),
    ("El coche militar que Rockstar no me deja tener", 5655, 5700),
    ("", 6027, 6050),
]
avance = [(3039.5, 3043.1), (5183.8, 5186.5), (4024.0, 4030.6)]   # ~12 s (regla del 3 dic); el ejército hasta "ELIMINADO", sin la pantalla negra
graves = [(376, "cállate", "casa"), (451, "tengo", "mal"), (956, "me", "noche"), (1166, "ahora", "puta"),
          (1897, "me", "arma"), (2836, "pero", "atropellarlo"), (3022, "al", "puta"), (6045, "putos", "asquerosos")]
chat = []
preparar(segs, avance, graves, chat, "ATRACO UN BANCO CON UN LANZAGRANADAS",
         "GTA 6: cadáveres, una cabra, Bigfoot y el ejército detrás de mí",
         "marco_gta6.png", "gta")
