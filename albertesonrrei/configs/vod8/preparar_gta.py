"""Vídeo largo de GTA 6 del 8.º directo (5-6 dic). Ejecutar dentro del directorio del VOD:
   python3 RUTA/preparar_gta.py && python3 albertesonrrei/largo_directo.py gta/ salida_gta/"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vod6"))
from comun import preparar

# Albert (6 dic): la parte de GTA da para DOS largos de ~13 min, cada uno con UNA historia (título y miniatura claros)
segs1 = [   # 1) "Robo 3 bancos y me escapo en barco" (~21 min): cada atraco con planteamiento, nudo y desenlace (Albert, 6 dic)
    ("El atraco con purito y lanzagranadas", 860.3, 975.5),        # hasta la tía campeando la puerta
    ("", 1017.6, 1065.2),                                           # el gato, dentro del mismo atraco
    ("", 1067.1, 1078.8),                                           # seguimos robando: la cajita fuerte
    ("", 1092.5, 1122.4),                                           # la bolsita para Lucía, el dinerito
    ("", 1148.1, 1172.0),                                           # "es el momento de irnos"
    ("", 1182.0, 1191.2),                                           # sube por el parking
    ("", 1204.4, 1225.6),                                           # "déjeme este coche… ¿ya me han visto?"
    ("", 1235.1, 1306.3),                                           # cambio de coche, la rampa: "soy libre… ¡bum!"
    ("", 1309.8, 1343.7),                                           # Rápidos y Furiosos
    ("", 1353.8, 1367.0),                                           # "solo quería invitar a comer a mi mujer"
    ("El plan del barco", 1855.4, 1870.0),                          # "tengo un plan" (bancos de la costa)
    ("", 1884.4, 1900.3),                                           # aparcarlo cerca del banco
    ("", 1968.7, 1983.6),                                           # la bici para ir al banco
    ("", 2029.1, 2041.1),                                           # Lucía en patinete
    ("", 2044.2, 2078.6),                                           # el atraco con la alarma (rápida)
    ("", 2168.0, 2203.8),                                           # escapa en bici, salta al barco
    ("El banco a 300 metros", 2776.0, 2788.2),                      # el plan del 3.er atraco
    ("", 2835.4, 2878.0),
    ("", 3040.1, 3064.1),                                           # los SWAT: "¿dónde está el barco?"
    ("", 3069.8, 3074.0),                                           # "recibir 200 balazos formaba parte del plan"
    ("", 3107.8, 3128.9),
    ("", 3177.5, 3231.9),                                           # los arrolla, "tengo el pito erecto"
    ("Albert, el escapista", 3344.0, 3386.0),
    ("", 3443.2, 3465.5),                                           # "no soy yo el que ha atracado dos bancos"
    ("", 3519.9, 3581.1),                                           # otro barco: Jason conduce en círculos
    ("Les hundo los barcos a la policía", 3587.7, 3621.4),
    ("", 3651.2, 3669.9),                                           # "se hunden como el Titanic"
    ("", 3720.1, 3743.9),                                           # le roban todas las bolsas
    ("Llega el escuadrón de la muerte", 4503.0, 4540.2),
    ("", 4546.0, 4576.9),
    ("Huimos en una avioneta de mierda", 4824.8, 4844.8),          # sin el primer intento (eliminado)
    ("", 4861.1, 4905.9),
    ("", 4957.8, 4968.4),                                           # revienta la gasolinera
    ("Aterrizaje forzoso", 5020.1, 5065.0),
    ("", 5094.3, 5096.7),
    ("El atraco limpio", 7622.7, 7672.0),                          # movido del largo 2 (Albert)
    ("", 7861.4, 7895.5),                                           # muertos abrazados, selfie
]
segs2 = [   # 2) "Arranco una caja fuerte y atraco un banco en helicóptero" (Albert, 6 dic: misión entera, sin el peluche,
            #    y el atraco del helicóptero más largo, con lo más épico)
    ("La misión de la caja fuerte", 5250.0, 5272.6),               # Raúl/Nicole: "por eso no podía entrar en la caja gorda"
    ("", 5470.4, 5480.0),                                           # la reunión
    ("", 5792.6, 5800.6),                                           # "ve a la mansión del gilipollas"
    ("", 5806.1, 5820.0),                                           # denunciado, "en Vice City no pasaba"
    ("", 5843.7, 5863.0),                                           # "si se dejan la puta puerta abierta", el seto
    ("", 5938.5, 5963.0),                                           # el hacha / "coméntaselo a la Lucía"
    ("", 6329.5, 6361.0),                                           # el dos contra uno, el cuadro del culo
    ("Arranco la caja fuerte de la pared", 6399.1, 6426.4),
    ("", 6436.0, 6501.5),                                           # huida con 2 toneladas, los ciclistas
    ("", 6587.5, 6619.0),                                           # "¿por qué llevo un ciclista muerto?", los caballos
    ("", 6637.9, 6667.0),                                           # "esta misión no tiene puto sentido"
    ("Le meto el DeWalt", 6762.2, 6778.0),                          # el taladro de las obras
    ("", 6787.9, 6811.0),
    ("", 6893.0, 6902.0),                                           # "se me acaban las fuerzas" (sin el peluche)
    ("", 7061.2, 7098.0),                                           # Lucía resentida por el dos pa uno
    ("Una hora huyendo de la policía", 8973.3, 8998.2),
    ("", 9164.3, 9175.0),                                           # "nunca me sale un atraco bien"
    ("Le pego sin querer a un perrito", 9211.0, 9258.0),
    ("Jason te hace replantearte tu sexualidad", 9506.4, 9559.6),
    ("El atraco del helicóptero", 9571.4, 9590.0),                  # "luego te lo devuelvo, es para cometer crímenes indecentes"
    ("", 9592.0, 9616.0),                                           # buscar banco donde aparcarlo, "atacar los dos a la vez"
    ("", 9628.7, 9670.0),                                           # helicópteros reales + su anécdota de fontanero
    ("", 9714.0, 9741.7),                                           # "el helicóptero encima de mí… a menos cuatro"
    ("", 9748.0, 9834.2),                                           # aterriza y el atraco entero
    ("", 9850.3, 10016.5),                                          # "limpio como cuando vas a cagar", persecución entre edificios,
                                                                    # revienta helicópteros, deja tirada a Lucía y escapa por la playa
    ("Le paso el porro a Lucía", 10357.4, 10425.5),
    ("Le regalo una gallina a Lucía", 10473.5, 10502.6),
    ("Jason es inmortal", 10568.3, 10636.8),
    ("Así se paran las obras", 11351.8, 11388.0),
]
graves = [(937, "todo", "suelo"), (1060, "gilipollas", "atracando"), (1361, "que", "mujer"),
          (1870, "no", "esto"), (2075, "toma", "culona"), (2786, "no", "parecer"), (3071, "el", "plan"),
          (3198, "buah", "culero"), (3220, "ay", "erecto"), (3553, "jason", "abierto"), (3667, "oh", "pobrecitos"),
          (3727, "quiero", "mismo"), (4575, "yo", "muerte"), (4902, "dispara", "culo"), (5052, "aquí", "tontería"),
          (7646, "al", "puta"), (7889, "estos", "secreto"),
          (6416, "me", "entera"), (6499, "eso", "bici"), (5799, "ve", "gilipollas"), (9600, "olía", "hombre"), (9852, "este", "manchurrón"), (9543, "te", "sexualidad"),
          (9979, "bueno", "robado"), (10388, "quítate", "asco"), (10497, "mcdonalds", "fbi"),
          (10595, "bueno", "chavales"), (11385, "y", "tanto")]


def de(segs):
    return [g for g in graves if any(a - 1 <= g[0] <= b for _, a, b in segs)]


# comienzo: el NARRADOR cuenta los planes (los capítulos) sobre cortes del vídeo, sin saludo ni avance (Albert, 6 dic)
preparar(segs1, [], de(segs1), [], "ROBO 3 BANCOS Y ME ESCAPO EN BARCO",
         "GTA 6: un puro, un gato, toda la policía de Leonida y una avioneta de mierda",
         "marco_gta6_oficial.png", "gta")


def con_narrador(dir_, intro):
    """Mete la intro del narrador y la tarjeta final (intro_narrador.py) en extras.json."""
    import json, os
    ruta = os.path.join(dir_, "extras.json")
    ex = json.load(open(ruta))
    ex["intro"] = os.path.abspath(os.path.join(intro, "intro.mp4"))
    ex["final"] = os.path.abspath(os.path.join(intro, "final.mp4"))
    json.dump(ex, open(ruta, "w"))


con_narrador("gta", "intro1")
preparar(segs2, [], de(segs2), [], "ARRANCO UNA CAJA FUERTE Y ATRACO UN BANCO EN HELICÓPTERO",
         "GTA 6: un ciclista muerto, un perrito, un porro con Lucía y Jason inmortal",
         "marco_gta6_oficial.png", "gta2")


# largo 2: narrador al principio y al final, frases del narrador entre capítulos y carteles (Albert, 6 dic)
con_narrador("gta2", "intro2")
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
from albertesonrrei.narrador_capitulos import insertos  # noqa: E402
insertos("gta2", "video.mp4", "marco_gta6_oficial.png", {
    "Arranco la caja fuerte de la pared": "Y como el Alberte no sabe abrir ni una lata de atún, decide arrancar la caja fuerte con un coche.",
    "Le meto el DeWalt": "Y ahora, lo único que este inútil sabe usar en la vida: un taladro.",
    "Una hora huyendo de la policía": "Una hora. Una puta hora huyendo de la policía, como un gilipollas.",
    "Le pego sin querer a un perrito": "Y aquí el Alberte demuestra que no tiene corazón.",
    "El atraco del helicóptero": "Y ahora, el plan más ambicioso de este mono: atracar un banco… en helicóptero.",
    "Jason es inmortal": "Y Jason… que no hay manera de matar a este cabrón.",
    "Así se paran las obras": "Y para terminar, el fontanero nos enseña cómo se trabaja de verdad en una obra.",
}, "narr2")


def carteles(dir_, lista):
    import json
    S = json.load(open(os.path.join(dir_, "segmentos.json")))
    ex = json.load(open(os.path.join(dir_, "extras.json")))
    ex["carteles"] = [[next(n for n, _, a, b in S if a <= t < b), t, d, txt] for t, d, txt in lista]
    json.dump(ex, open(os.path.join(dir_, "extras.json"), "w"), ensure_ascii=False, indent=1)


carteles("gta2", [(6436.5, 12, "CAJA FUERTE: 3.000 KG"), (6449.0, 6, "+ UN ARIETE EN EL OJETE"),
                  (6494.0, 8, "CICLISTAS ATROPELLADOS: TODOS"), (6588.0, 6, "CICLISTAS MUERTOS A BORDO: 1")])

