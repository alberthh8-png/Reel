"""Vídeo largo de Fortnite del 6.º directo. Ejecutar dentro del directorio del VOD:
   python3 RUTA/preparar_fn.py && python3 albertesonrrei/largo_directo.py fn/ salida_fn/"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import preparar

segs = [
    ("", 256, 268.6),                                            # saludo (sin la parte de Rocket)
    ("", 6464, 6478),                                            # "a meterle bien duro a la fornicada épica"
    ("El hombre de los 20.000 cofres", 6567, 6613),
    ("Me cargo una squad con una escopeta que huele mal", 6953, 7012),
    ("Bailando en el coche… y nos matan", 7238, 7285),
    ("", 7435, 7475),
    ("Apolo tiene miedo", 7588, 7640),
    ("1 entre 67.000", 7932, 7990),
    ("Peor que la explotación infantil", 8441, 8496),
    ("El abuelo AloPro: ¿dónde está mi token?", 8694, 8745),
    ("", 8767, 8822),
    ("El ritual de la roca", 8902, 8995),
    ("Le pregunto a la IA", 9324, 9338),
    ("", 9371, 9430),
    ("La bóveda del token", 9590, 9650),
    ("Joaquín me roba la fruta", 9715, 9806),
    ("La muerte más manca de la historia", 10440, 10475),
    ("", 11019, 11050),
]
avance = [(9373.2, 9385.7), (8486, 8496), (8929, 8933.5), (7596.5, 7601), (6975.5, 6978)]   # empieza con la IA (pedido de Albert)
graves = [(6993, "quiero", "directo"), (7954, "coger", "tiro"), (8491, "peor", "nigeria"),
          (8732, "alopro", "persona"), (8813, "cuatro", "perú"), (8995, "hostia", "ventana"),
          (9376, "y", "homosexuales"), (9799, "joaquín", "peruano")]
chat = []
preparar(segs, avance, graves, chat, "HAGO UN RITUAL PARA QUE ME TOQUE EL TOKEN",
         "Fortnite con los panas: 1 entre 137.000 y un amigo con 20.000 cofres abiertos",
         "marco_fortnite.png", "fn",
         marco_tramos={"s00": "marco_sin_logo.png"})   # el saludo es de la parte de Rocket League
