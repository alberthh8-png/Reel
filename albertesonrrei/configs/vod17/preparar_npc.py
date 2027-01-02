"""Recopilación "Los NPC más random de GTA 6" en dos partes (19 dic, boceto aprobado por Albert: "Perfecto hazlo").
SIN textos, memes ni música: solo el sonido del juego y ZOOM a los subtítulos cuando hablan los NPC (×1,75 hacia la
franja de abajo: los subtítulos del juego ocupan como mucho ~750 px de ancho y hasta 3 líneas, de y≈880 a y≈990).
Momentos sacados con OCR de los subtítulos (ocr2.py, receta en .claude/skills/buscar-momentos/recetas.md) de las grabaciones del Drive
"13 diciembre": h0 = 2026-12-16 21-29-20.mkv, h1 = 2026-12-17 01-51-09.mkv, g2 = 2026-12-12 02-11-14.mkv,
g3 = 2026-12-11 11-21-23.mkv.

Uso: CRUDO_RAIZ=carpeta_con_h0_h1_g2_g3 python3 preparar_npc.py SALIDA_DIR [parte1|parte2]
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
Z = 1.75                                   # zoom a los subtítulos
ZY = 1005 - 540 / Z                        # centro vertical: el borde de abajo del recorte queda en y=1005
NOCHE = {"h0n": "eq=gamma=1.35", "g3n": "eq=gamma=1.25"}


def T(src, t0, t1, zoom=True, filtro=None):
    d = {"src": src + ".mkv", "t0": t0, "t1": t1}
    if zoom:
        d["zoom"] = [Z, 960, round(ZY, 1)]
    if filtro:
        d["filtro"] = filtro
    return d


PARTE1 = [
    # 1 · testigos del choque: "derbi de demolición", "deja una nota de disculpa", "qué irresponsable…"
    T("h0", 5299.0, 5301.8, zoom=False), T("h0", 5301.8, 5304.8), T("h0", 5322.5, 5328.8),
    # 2 · rehenes de la joyería: "¡Pagaré mis impuestos!", "¿Un poco de hierba?", "¡No me mates!"
    T("h0", 5607.5, 5611.8), T("h0", 5626.0, 5631.8),
    # 3 · la grúa y las cajas de caudales
    T("g2", 50.6, 53.9), T("g2", 59.5, 63.8), T("g2", 70.5, 73.9), T("h0", 10020.6, 10023.0),
    # 4 · el de la pickup tras estamparse con la moto
    T("h0", 9727.0, 9729.5, zoom=False, filtro="eq=gamma=1.15"), T("h0", 9735.5, 9738.5, filtro="eq=gamma=1.15"),
    T("h0", 9749.5, 9752.6, filtro="eq=gamma=1.15"), T("h0", 9766.6, 9768.6, filtro="eq=gamma=1.15"),
    # 5 · Lucía y el de los tirantes
    T("h1", 141.6, 146.0), T("h1", 147.6, 151.6), T("h1", 155.5, 157.8),
    # 6 · el porrero ("mi prescripción") y los polis imitándolo
    T("h0", 3052.8, 3057.6), T("h0", 3191.5, 3199.8),
    # 7 · "¡Tu estructura ósea me da ganas de potar!"
    T("h0", 10231.5, 10235.0),
    # 8 · el taxista: "¿Podemos pisarle un poco?" "¡Muy bien! ¡Le piso!" y el derrape
    T("h0", 5913.6, 5915.9), T("h0", 5929.6, 5931.6), T("h0", 5931.6, 5934.8, zoom=False),
]

PARTE2 = [
    # 9 · por la acera: "Si vas a apuñalar, ¡hazlo bien!", "hasta que me pidas disculpas"
    T("h1", 447.6, 452.8), T("h1", 457.5, 459.9), T("h1", 471.6, 475.6),
    # 10 · el rehén: "¡Paso de meterme ahí! ¡Es antihigiénico!"
    T("h0", 528.8, 535.8, filtro=NOCHE["h0n"]),
    # 11 · al volante: "¡Te voy a matar, imbécil!", "¿Tú es que no ves o qué?", "Cucaracha de mierda"
    T("h0", 3409.6, 3411.0, zoom=False), T("h0", 3411.0, 3413.8), T("h0", 3416.2, 3419.6), T("h0", 3497.0, 3502.6),
    # 12 · los atropellados de la moto
    T("g2", 807.6, 812.6), T("g2", 827.8, 836.7),
    # 13 · "¡Ey, que llego tarde al dentista!"
    T("g3", 354.0, 360.9, filtro=NOCHE["g3n"]),
    # 14 · "¡Q-que aún no he ganado mi primer millón!"
    T("g3", 2580.0, 2581.8, zoom=False), T("g3", 2581.8, 2583.8),
    # 15 · "¡Cómeme los huevos hasta que brillen!"
    T("h0", 2174.6, 2182.9),
    # 16 · "Pilla uno nuevo, guapa"
    T("g3", 3455.6, 3463.0, filtro="eq=gamma=1.3"),
    # 17 · "Mi novia no querrá que venda esto. Ni mi mujer…"
    T("h0", 9834.6, 9839.8, filtro="eq=gamma=1.2"),
    # 18 · "¡Das risa! ¡Alguien va a morir por tu culpa!" y "¿Puedo pasar? ¡Ay, ay, ay!"
    T("h0", 5401.6, 5404.8), T("h0", 5430.0, 5434.0, zoom=False), T("h0", 5434.0, 5438.4),
]

if __name__ == "__main__":
    sal = os.path.abspath(sys.argv[1])
    os.makedirs(sal, exist_ok=True)
    cuales = sys.argv[2:] or ["parte1", "parte2"]
    cfg = {}
    if "parte1" in cuales:
        cfg["npc_random_parte1"] = {"trozos": PARTE1}
    if "parte2" in cuales:
        cfg["npc_random_parte2"] = {"trozos": PARTE2}
    for k, v in cfg.items():
        print(k, round(sum(t["t1"] - t["t0"] for t in v["trozos"]), 1), "s")
    ruta = os.path.join(sal, "npc.json")
    json.dump(cfg, open(ruta, "w"), indent=1)
    subprocess.run([sys.executable, os.path.join(AQUI, "..", "vod13", "crudo.py"), ruta], check=True)
