"""Vídeo largo de GTA 6 del 7.º directo (30 nov). Ejecutar dentro del directorio del VOD:
   python3 RUTA/preparar_gta.py && python3 albertesonrrei/largo_directo.py gta/ salida_gta/"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vod6"))
from comun import preparar

segs = [
    # cada capítulo empieza con el planteamiento y acaba con el desenlace (regla del 4 dic)
    ("Un cadáver en el maletero y 12 cervezas", 357.0, 454.8),     # desde "¿y esta señora que está llorando?"
    ("", 259, 289.5),                                               # saludo (después del 1.er capítulo)
    ("El lanzamiento de cerveza más épico", 640, 700),
    ("Me llevo una cabra muerta", 940, 990),
    ("Atraco una joyería a puñetazos", 1669.7, 1698.5),             # "nos tapamos la carita, entramos aquí…"
    ("", 1760, 1790),
    ("", 1883, 1950),
    ("Raúl se vuelve comunista por culpa del chat", 2121, 2160),
    ("Mi primer atraco a un banco", 2506, 2545),
    ("", 2655, 2700),
    ("", 2819.8, 2838),                                             # se ve el atropello antes de "el negro este"
    ("Atraco un banco con un LANZAGRANADAS", 2990.2, 3070),         # entra al banco con el lanzagranadas
    ("Me viene el ejército… y exploto", 3976, 4060),
    ("Lo vuelvo a atracar y escapo a pie", 4087, 4119.5),           # hasta "puedo entrar en un banco y llevarme pasta"
    ("", 4213, 4300),                                               # contexto: escapo a pie y cambio de coche
    ("Me encuentro a Bigfoot", 5151, 5214),                         # desde "¿escuchan un pedazo de rugido?"
    ("El coche militar que Rockstar no me deja tener", 5655, 5700),
    ("", 6027, 6050),
]
# gancho: empieza con "tengo un cadáver en el maletero y doce cervezas" (voz grave), luego lo más bestia
avance = [(450.4, 454.7), (3039.5, 3043.1), (5183.8, 5186.5), (4026.0, 4030.6, False)]
graves = [(376, "cállate", "casa"), (383, "pedazo", "puta"), (451, "tengo", "mal"), (649.3, "toma", "asqueroso"),
          (956, "me", "noche"), (1697, "abre", "puerta"), (1897, "me", "arma"), (2672, "mando", "mandy"),
          (2836, "pero", "atropellarlo"), (3022, "al", "puta"), (5174.3, "qué", "aquí"), (6045, "putos", "asquerosos")]
chat = [(426.8, 4.0)]                                               # "Antes de que se enfríe" y se ríe
zoom_juego = [(649.4, 3.4, 760, 330, 1.8),                          # el lanzamiento de la cerveza a lo lejos
              (1934.4, 3.0, 600, 420, 1.9)]                         # "qué culo acaba de salir del coche"
reacciones = [(4030.0, 2.4)]                                        # explota y acerca la cara a la cámara: vórtice
preparar(segs, avance, graves, chat, "ATRACO UN BANCO CON UN LANZAGRANADAS",
         "GTA 6: cadáveres, una cabra, Bigfoot y el ejército detrás de mí",
         "marco_gta6_oficial.png", "gta", zoom_juego=zoom_juego, reacciones=reacciones)
