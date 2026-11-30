"""Vídeo largo de Rocket League del 6.º directo. Ejecutar dentro del directorio del VOD:
   python3 RUTA/preparar_rl.py && python3 albertesonrrei/largo_directo.py rl/ salida_rl/"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import preparar

segs = [
    ("", 255.8, 268.6),                                          # saludo (desde que se ve la cámara)
    ("Me meto DOS en propia… y quiero remontar", 474, 540),
    ("", 900, 945),
    ("Joaquín juega desde una cueva", 1392, 1448),
    ("Me cae una RAID de 9 personas", 2038, 2095),
    ("El chat me PROHÍBE las palabrotas", 2246, 2290),
    ("", 2456, 2530),
    ("", 2590, 2620),
    ("", 2716, 2745),
    ("", 3178, 3215),
    ("Six seven", 3264, 3340),
    ("4 contra 4: solo veo coches flipantes", 3439, 3471),
    ("Mueve la costilla", 3883, 3920),
    ("El mapa de Hot Wheels", 4383, 4462),
    ("Rankeds: me humillan", 5884, 5935),
    ("", 6010, 6090),
    ("", 6130, 6175),
]
avance = [(528, 534.5), (2496.5, 2502.2), (3323, 3329), (6066, 6074.5), (3276.5, 3283)]   # empieza con "gonorrea" (pedido de Albert)
graves = [(528, "alberte", "mierda"), (2057, "arriba", "cabrones"), (2271.5, "el", "baneado"),
          (2603, "el", "nazi"), (3301.5, "vaya", "estúpido"), (3325, "te", "1930"),
          (4457, "toma", "mano"), (6021, "me", "ano")]
chat = [(2265.5, 4.5), (2499.5, 4.0), (2604.5, 4.0), (3297.0, 3.5)]
preparar(segs, avance, graves, chat, "EL ALBERTE CREA UN MODO INJUGABLE",
         "en Rocket League: si dices una palabrota, te banean",
         "marco_rocket_league.png", "rl")
