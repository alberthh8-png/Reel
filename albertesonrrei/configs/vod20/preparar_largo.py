"""Vídeo largo del directo del 20 dic: ROCKET LEAGUE (primera hora; el Fortnite va en clips). Reglas de CLAUDE.md:
UN largo de ~20-25 min con lo mejor, comienzo con el NARRADOR (intro_narrador.py), capítulos con planteamiento y
desenlace, ~12 frases en voz grave con vórtice, marco neón con el logo de Rocket y tarjeta final.
Fuente: 2026-12-20 01-09-05.mkv (1080p, escena entera de OBS; cámara en x 48-431, y 352-565).
Fuera a propósito: el chiste de Ceuta (2990-3060, humor sexual con menores) y lo de los marroquíes (3660-3700, 3829+).
Ejecutar dentro del directorio del VOD (video.mp4 → el .mkv, palabras.json en formato lista):
   python3 RUTA/preparar_largo.py && python3 albertesonrrei/largo_directo.py rl/ salida_rl/
"""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "vod6"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", ".."))
from comun import frase, preparar  # noqa: E402

segs = [
    ("Un mago de Oz en la portería", 297.0, 345.0),                 # "tengo al mismísimo mago de Oz", "siendo mujer, pero me la metiste"
    ("", 388.6, 407.0),                                              # "qué fake más asombroso… si es que soy un gilipollas"
    ("Lomar, el abusador", 469.0, 560.0),                            # 170 de ping, "¡bum! ahí al 20", "perdónanos el retraso mental"
    ("El mando de Andrea", 710.0, 775.0),                            # el joystick padre y el joystick bebé
    ("Si juegas mucho, siempre serás malo", 937.0, 1000.0),          # "si eres bueno no lo pierdes… y si juegas seguido como yo"
    ("", 1043.0, 1110.0),                                            # la bachata, "¿cuándo vas a aprender a volar, pedazo de mierda?"
    ("", 1115.0, 1160.0),                                            # "cómo están los fakes últimamente", el café
    ("Me hiciste brujería", 1168.0, 1222.0),                         # "me hago unas veinte… hoy la acabo bajando a 300"
    ("", 1225.0, 1260.0),                                            # la insignia sabrosona, "mírame ahí encima en un drop"
    ("3.000 horas y no aprendo", 1293.0, 1375.0),                    # 3K horas, Radiactivo Man, "estoy llorando"
    ("", 1395.0, 1450.0),                                            # duelo de aviones, accidente aéreo, Pedro Navaja
    ("", 1541.0, 1562.0),                                            # "vuelvo a mi portería y mato a alguien"
    ("Intento aprender a volar", 1618.0, 1660.0),                    # el modo nuevo de los aros
    ("", 1668.0, 1700.0),
    # los tramos largos con graves se parten (con la fuente en 1080p, uno de 88-114 s se come la memoria al renderizar)
    ("", 1715.0, 1747.6),                                            # "récord del mapa: dos… déjame un momentito"
    ("", 1752.5, 1800.0),                                            # "el creador de esta mierda"
    ("Gol en propia", 1976.0, 2000.0),                               # "mi coche es rojo, puedo ir con los dos equipos"
    ("Rocket con perreo", 2060.0, 2135.0),                           # pelo en pecho, el cocoteo, "yo pido perreo", el fake
    ("", 2200.0, 2232.0),                                            # "mi más sincero pésame… hemos ganado ya"
    ("Drop shot", 2420.0, 2460.0),                                   # "parece que es un gol, pero es una alto salvada"
    ("", 2487.0, 2523.5),                                            # Hugo eyectado, "me estoy poniendo nervioso, Hugo"
    ("", 2526.7, 2566.0),                                            # "¿por qué tu coche corre más, brujo?", el balón en el cielo
    ("", 2570.5, 2600.0),                                            # el golazo de Omar
    ("", 2702.0, 2760.0),                                            # "una patada al diccionario"
    ("Nos meten 200 goles", 3372.0, 3410.0),
    ("", 3439.0, 3500.0),                                            # "la salvo con el tornado, me teleporta"
    ("Pregunta seria", 3500.0, 3535.0),                              # la diarrea explosiva
    ("", 3625.0, 3660.0),                                            # "tres a tres en el 0:33, esto es una señal"
]
avance = [(403.2, 406.8), (1214.4, 1219.6), (1741.9, 1745.9), (1359.0, 1366.0)]
graves_cand = [(405, "si", "gilipollas"), (945, "y", "malo"), (1106, "pero", "mierda"), (1203, "me", "brujería"),
               (1214, "hoy", "trescientos"), (1359, "qué", "ojos"), (1732, "uf", "volando"),
               (1764, "alguien", "cosas"), (1992, "mi", "rojo"), (2557, "por", "cielo"), (3392, "yo", "goles"),
               (3500, "alguna", "explosiva"), (2543, "pero", "brujo")]
graves = []
for g in graves_cand:
    try:
        a, b = frase(*g)
        if b - a < 7 and any(s[1] - 1 <= a <= s[2] for s in segs):
            graves.append(g)
        else:
            print("grave descartado (largo o fuera):", g, a, b)
    except StopIteration:
        print("grave no encontrado:", g)

D = "rl"
preparar(segs, avance, graves, [], "ME HAGO 20 PARTIDAS Y ACABO LLORANDO EN ROCKET LEAGUE",
         "Fakes asombrosos, brujería, goles en propia y un modo para aprender a volar", "marco_rl.png", D,
         cam=(32, 235, 287, 377), cara=(0.48, 0.34))

ex = json.load(open(os.path.join(D, "extras.json")))
ex["marco"] = {"png": os.path.abspath("marco_rl.png"), "x": 18, "y": 322}
ex["intro"] = os.path.abspath("intro_rl/intro.mp4")
ex["final"] = os.path.abspath("intro_rl/final.mp4")
json.dump(ex, open(os.path.join(D, "extras.json"), "w"), ensure_ascii=False, indent=1)

from albertesonrrei.narrador_capitulos import insertos  # noqa: E402
insertos(D, "video.mp4", "marco_rl.png", {
    "Si juegas mucho, siempre serás malo": "Año y medio jugando a esto. Miles de horas. Y el Alberte sigue igual de "
                                           "malo que el primer día. Hay cosas que no se arreglan.",
    "Me hiciste brujería": "Y cuando este mono pierde, la culpa nunca es suya. Es brujería. Siempre es brujería.",
    "Intento aprender a volar": "Y aquí el Alberte descubre un modo para aprender a volar. Spoiler: no aprende.",
    "Pregunta seria": "Y para cerrar, el Alberte comparte con su comunidad una reflexión profunda. Prepárate.",
}, "narr_rl")
