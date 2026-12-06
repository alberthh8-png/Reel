"""Vídeo largo de GTA 6 del 8.º directo (5-6 dic). Ejecutar dentro del directorio del VOD:
   python3 RUTA/preparar_gta.py && python3 albertesonrrei/largo_directo.py gta/ salida_gta/"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vod6"))
from comun import preparar

segs = [   # ~25 min (Albert, 6 dic): persecuciones enteras, con planteamiento y desenlace
    ("Un NPC me graba el coche sin permiso", 790.4, 822.0),
    ("", 263.4, 298.3),                                             # saludo (después del 1.er capítulo)
    ("El atraco con purito y lanzagranadas", 860.3, 975.5),        # hasta la tía campeando la puerta
    ("Un gato en mitad del atraco", 1017.6, 1065.0),
    ("Me escapo como en Rápidos y Furiosos", 1281.6, 1306.3),
    ("", 1309.8, 1343.7),
    ("", 1353.8, 1367.0),                                           # "solo quería dinero para invitar a comer a mi mujer"
    ("", 2058.0, 2078.6),                                           # la alarma, rápida (Albert: en el largo sí, como fragmento)
    ("Me escapo en barco", 2168.0, 2189.1),
    ("Persecución en barco", 3107.8, 3128.9),
    ("", 3177.5, 3223.0),                                           # "los arrollo, chaval… tengo el pito erecto"
    ("Albert, el escapista", 3344.0, 3366.3),
    ("Les hundo los barcos a la policía", 3587.7, 3621.4),
    ("", 3651.2, 3669.9),                                           # "se hunden como el Titanic"
    ("", 3720.1, 3743.9),                                           # le roban todas las bolsas
    ("Ya no tengo un coche, tengo un ñoche", 3905.1, 3950.1),
    ("Llega el escuadrón de la muerte", 4503.0, 4540.2),
    ("", 4546.0, 4576.9),                                           # "yo sí que soy el escuadrón de la muerte"
    ("Huimos en una avioneta de mierda", 4769.0, 4838.8),
    ("", 4861.1, 4905.9),                                           # tiroteo: "¡Diooos! Dispara, culona"
    ("", 4957.8, 4968.4),                                           # revienta la gasolinera
    ("Aterrizaje forzoso", 5020.1, 5065.0),
    ("", 5094.3, 5096.7),                                           # "el camión me ha salvado la puta vida"
    ("Arranco una caja fuerte con el coche", 6399.1, 6419.9),
    ("", 6484.6, 6501.5),                                           # los ciclistas
    ("", 6587.5, 6607.9),                                           # "¿por qué llevo un ciclista muerto?"
    ("Tres toneladas de caja fuerte… para esto", 6907.5, 6954.1),
    ("El atraco limpio", 7622.7, 7660.0),
    ("", 7861.4, 7893.1),                                           # muertos abrazados, selfie
    ("Una hora huyendo de la policía", 8973.3, 8998.2),
    ("", 9164.3, 9175.0),                                           # "nunca me sale un atraco bien"
    ("Le pego sin querer a un perrito", 9211.0, 9258.0),
    ("Jason te hace replantearte tu sexualidad", 9506.4, 9559.6),
    ("Huyo en helicóptero", 9825.4, 9834.2),
    ("", 9861.0, 9904.8),                                           # "hay que volar bajo… ojo al giro"
    ("Dejo tirada a Lucía", 9938.2, 9986.7),
    ("Le paso el porro a Lucía", 10357.4, 10425.5),
    ("Le regalo una gallina a Lucía", 10473.5, 10502.6),
    ("Jason es inmortal", 10568.3, 10636.8),
    ("Así se paran las obras", 11351.8, 11388.0),
]
# gancho: "Me voy a llevar tu puta casa entera" (voz grave), luego lo más bestia
avance = [(6416.4, 6418.6), (10595.0, 10597.0), (3942.3, 3946.2), (6492.0, 6495.5, False)]
graves = [(818, "aparta", "mierda"), (937, "todo", "suelo"), (1060, "gilipollas", "atracando"),
          (1361, "que", "mujer"), (2075, "toma", "culona"), (3198, "buah", "culero"), (3667, "oh", "pobrecitos"),
          (3727, "quiero", "mismo"), (3942, "joder", "coche"), (4575, "yo", "muerte"), (4817, "huele", "dentro"),
          (4902, "dispara", "culo"), (5052, "aquí", "tontería"), (6416, "me", "entera"), (6499, "eso", "bici"),
          (6947, "en", "toneladas"), (7889, "estos", "secreto"), (9543, "te", "sexualidad"), (9979, "bueno", "robado"),
          (10388, "quítate", "asco"), (10497, "mcdonalds", "fbi"), (10595, "bueno", "chavales"),
          (11385, "y", "tanto")]
preparar(segs, avance, graves, [], "ROBO 3 BANCOS Y ME ESCAPO EN BARCO",
         "GTA 6: un gato, un barco hundido, una caja fuerte de 2 toneladas y Jason inmortal",
         "marco_gta6_oficial.png", "gta")
