"""Vídeo largo de Rocket League del 7.º directo (30 nov). Ejecutar dentro del directorio del VOD:
   python3 RUTA/preparar_rl.py && python3 albertesonrrei/largo_directo.py rl/ salida_rl/"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vod6"))
from comun import preparar

segs = [
    ("", 259, 289.5),                                               # saludo (pantalla de carga de GTA)
    ("", 6204, 6214),                                               # "los que estén activos para el Rocket…"
    ("Nos pegan un 0-5", 6519, 6560),
    ("", 6652, 6680),
    ("", 6724, 6745),
    ("Me hace una raid DJ Cortés", 6800, 6860),
    ("El primer gol: coman pinga", 7066, 7095),
    ("Han matado a mi hijo", 7184, 7214),
    ("Me equivoco de portería", 7347, 7411),
    ("200 de ping y 400 de pinga", 7908, 7948),
    ("Mi primer suscriptor del mes", 8098, 8195),
    ("Nos la mete un moro", 9029, 9060),
    ("Christopher, adicto al fentanitro", 9361, 9419),
    ("¿De qué trabajo? Fontanero", 10025, 10069),
    ("El Leito, secuestrado en mi sótano", 10222, 10277),
    ("Cuatro a cero, bananero", 10405, 10470),
]
avance = [(7394, 7397.8), (7189.3, 7191.8), (8114.9, 8124.8), (9049.6, 9052.1), (10454.1, 10456.2)]
graves = [(7349, "mamen", "verga"), (7191, "han", "hijo"), (9051.5, "nos", "moro"), (10041, "reparo", "culos"),
          (10227, "más", "sótano"), (10456, "cuatro", "bananero")]
chat = []
preparar(segs, avance, graves, chat, "PASO DE PERDER 0-5 A GANAR 4-0",
         "Rocket League con el Leito, una raid y mi primer suscriptor del mes",
         "marco_rocket_league.png", "rl",
         marco_tramos={"s00": "marco_sin_logo.png", "s01": "marco_sin_logo.png"})
