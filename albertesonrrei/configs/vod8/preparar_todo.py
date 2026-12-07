"""8.º directo: UN SOLO largo con lo mejor de todo el directo (Albert, 7 dic: "une todo el directo en un vídeo, unos
20-25 minutos, y quédate solo con las mejores partes"; sustituye a los dos largos). Ejecutar dentro del directorio del VOD:
   python3 RUTA/preparar_todo.py && python3 albertesonrrei/largo_directo.py todo/ salida_todo/
Cortes revisados frase a frase: ningún tramo empieza ni acaba a mitad de frase (errores del largo 1 corregidos)."""
import json, os, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "vod6"))
sys.path.insert(0, os.path.join(AQUI, "..", "..", ".."))
from comun import preparar  # noqa: E402

segs = [
    ("El atraco con purito y lanzagranadas", 891.0, 948.0),        # "¿saben cómo se atraca un banco?", el purito
    ("", 1029.0, 1065.5),                                           # el gato Christopher: "¿no ves que te estoy atracando?"
    ("Rápidos y Furiosos", 1284.5, 1305.0),                         # "yo soy libre… ¡bum!"
    ("", 1310.0, 1347.0),                                           # cinco estrellas, Toretto
    ("", 1354.0, 1367.5),                                           # "solo quería invitar a comer a mi mujer"
    ("Robo bancos en barco", 1855.0, 1871.0),                       # "tengo un plan", el carnet de barco
    ("", 2044.0, 2079.0),                                           # "toma un tiro en el culo, por culona"
    ("", 2168.0, 2204.5),                                           # escapa en barco
    ("El banco a 300 metros", 2776.0, 2788.5, 0.6),                      # "no tantas fisuras como mi ano"
    ("", 2835.0, 2868.5),                                           # el atraco
    ("", 3053.0, 3075.5),                                           # "¿dónde está el barco?", 200 balazos
    ("", 3198.0, 3224.0),                                           # los arrolla, "tengo el pito erecto"
    ("", 3587.3, 3621.5),                                           # Jason en círculos, salta
    ("", 3651.0, 3668.5),                                           # "se hunden como el Titanic"
    ("", 3719.6, 3743.5),                                           # le roban todas las bolsas
    ("Huimos en una avioneta de mierda", 4873.0, 4906.2, 0.6),           # "dispara, culona"
    ("Aterrizaje forzoso", 5020.3, 5065.5),                         # "aquí hay skills"
    ("Arranco una caja fuerte con un coche", 5792.5, 5800.6),       # "ve a la mansión del gilipollas"
    ("", 6329.0, 6361.0),                                           # el dos contra uno, el cuadro del culo
    ("", 6399.0, 6427.0),                                           # la arranca de la pared
    ("", 6436.0, 6501.5),                                           # 3.000 kg, los ciclistas (carteles)
    ("", 6588.0, 6607.0),                                           # el ciclista muerto a bordo
    ("", 6638.0, 6663.0),                                           # "esta misión no tiene puto sentido"
    ("Le meto el DeWalt", 6762.0, 6777.0),
    ("", 6788.0, 6809.0),                                           # "casi tan sensible como mi pito"
    ("El atraco limpio", 7622.6, 7660.5),                           # "saludos… al suelo, hijos de puta"
    ("", 7873.9, 7894.0),                                           # muertos abrazados, selfie
    ("Le pego sin querer a un perrito", 9211.0, 9258.8),
    ("Jason te hace replantearte tu sexualidad", 9512.4, 9563.4),
    ("El atraco del helicóptero", 9571.0, 9616.0),                  # "es para cometer crímenes indecentes", "olía a culo sucio"
    ("", 9628.7, 9675.5),                                           # su anécdota de fontanero con el helicóptero
    ("", 9704.5, 9741.0),                                           # "se puso el puto helicóptero encima de mí… a menos cuatro"
    ("", 9759.0, 9832.0),                                           # el atraco
    ("", 9850.0, 9904.0),                                           # "limpio como cuando vas a cagar", la persecución
    ("", 9916.0, 9994.0),                                          # revienta helicópteros, deja tirada a Lucía, la playa
    ("Jason es inmortal", 10565.0, 10633.0),
    ("Así se paran las obras", 11353.3, 11389.0),
]
graves = [(937, "todo", "suelo"), (1060, "gilipollas", "atracando"), (1361, "que", "mujer"),
          (1870, "no", "esto"), (2075, "toma", "culona"), (2786, "no", "parecer"), (3071, "el", "plan"),
          (3198, "buah", "culero"), (3220, "ay", "erecto"), (3667, "oh", "pobrecitos"),
          (3727, "quiero", "mismo"), (4902, "dispara", "culo"), (5052, "aquí", "tontería"),
          (7646, "al", "puta"), (7889, "estos", "secreto"),
          (6416, "me", "entera"), (6499, "eso", "bici"), (5799, "ve", "gilipollas"), (9600, "olía", "hombre"),
          (9852, "este", "manchurrón"), (9543, "te", "sexualidad"), (9979, "bueno", "robado"),
          (10595, "bueno", "chavales"), (11385, "y", "tanto")]
graves = [g for g in graves if any(s[1] - 1 <= g[0] <= s[2] for s in segs)]

D = "todo"
preparar(segs, [], graves, [], "INTENTO SER EL MEJOR LADRÓN DE GTA 6",
         "5 bancos, una caja fuerte, un helicóptero robado y un perrito", "marco_gta6_oficial.png", D)

# comienzo y final con el narrador (intro_narrador.py, configs/vod8/intro_todo.json -> intro_todo/)
ex = json.load(open(os.path.join(D, "extras.json")))
ex["intro"] = os.path.abspath("intro_todo/intro.mp4")
ex["final"] = os.path.abspath("intro_todo/final.mp4")
json.dump(ex, open(os.path.join(D, "extras.json"), "w"), ensure_ascii=False, indent=1)

# el narrador entre capítulos, con mala leche (Albert, 7 dic)
from albertesonrrei.narrador_capitulos import insertos  # noqa: E402
insertos(D, "video.mp4", "marco_gta6_oficial.png", {
    "Robo bancos en barco": "Y como un banco no es suficiente para arruinarse la vida, el Alberte decide robar en barco. "
                            "Sin carnet. Sin cerebro. Sin nada.",
    "El banco a 300 metros": "Plan número tres: un banco a trescientos metros. Trescientos metros que este inútil va a "
                             "convertir en una guerra.",
    "Huimos en una avioneta de mierda": "Sin barco, sin balas y sin dignidad, el Alberte huye en la avioneta más "
                                        "asquerosa de todo Leónida.",
    "Arranco una caja fuerte con un coche": "Y como el Alberte no sabe abrir ni una lata de atún, decide arrancar la "
                                            "caja fuerte con un coche.",
    "Le meto el DeWalt": "Por fin algo que este inútil sabe usar: un taladro. Lo único que ha aprendido en siete años "
                         "de fontanero.",
    "Le pego sin querer a un perrito": "Y aquí el Alberte demuestra que no tiene corazón. Ni corazón, ni cerebro, "
                                       "ni vergüenza.",
    "El atraco del helicóptero": "Y ahora, el plan más ambicioso de este mono: atracar un banco… en helicóptero. "
                                 "¿Qué podría salir mal?",
    "Así se paran las obras": "Y para terminar, el fontanero nos enseña cómo se trabaja de verdad en una obra. A palazos.",
}, "narr_todo")

# carteles tipo videojuego en la huida con la caja fuerte
S = json.load(open(os.path.join(D, "segmentos.json")))
ex = json.load(open(os.path.join(D, "extras.json")))
ex["carteles"] = [[next(n for n, _, a, b in S if a <= t < b), t, d, txt] for t, d, txt in
                  [(6436.5, 12, "CAJA FUERTE: 3.000 KG"), (6449.0, 6, "+ UN ARIETE EN EL OJETE"),
                   (6494.0, 8, "CICLISTAS ATROPELLADOS: TODOS"), (6588.5, 6, "CICLISTAS MUERTOS A BORDO: 1")]]
json.dump(ex, open(os.path.join(D, "extras.json"), "w"), ensure_ascii=False, indent=1)
