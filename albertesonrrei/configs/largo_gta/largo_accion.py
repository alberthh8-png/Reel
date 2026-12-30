"""Largo de ACCIÓN de GTA 6 (Albert, 30 dic): los seis momentos de la muestra aprobada + los nº 1-32 menos 19 y 22 (veredicto_accion.json).
Mismo estilo que muestra_accion.py (se reutiliza su código): zooms, cámara lenta en el golpe, subtítulos con emoji y sonido del juego.
Uso (carpeta de trabajo en LARGO_TMP):
  python largo_accion.py --plan               tabla de tiempos y letras por segundo; escribe orden.json
  python largo_accion.py --prueba [m01 …]     hojas de encuadre sin renderizar
  python largo_accion.py --render [m01 …]     un vídeo mudo por momento (se saltan los que ya están; con nombre, los rehace)
  python largo_accion.py --unir SALIDA.mp4    sonido + unión sin recodificar la imagen
v2 (30 dic): correcciones de Albert y del crítico en los nº 1, 2, 4, 10, 13, 27 y la carrera; orden 24 -> 2 -> carrera -> 11 -> 9.
Tiempos en segundos del original; encuadre [t, zoom, x, y, "corte"?] en 1920x1080. Ventanas limpias: x>=340 deja fuera el mapa,
x<=1640 el marcador de las carreras, y<=922 los subtítulos del juego (y<=905 si pinta dos líneas).
"""
import json, os, subprocess, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import muestra_accion as M
from muestra_accion import P, C, W, H, FPS, SR, dur, ventana, rotulo, audio, orillas, lufs

M.SRC["v"] = M.R + "/2026-12-24 00-01-43.mkv"
SRC = M.SRC
T = os.environ.get("LARGO_TMP", "C:/Users/katia/AppData/Local/Temp/claude/s/714924011337/scratchpad/largo_accion")


def G(g):
    return f"lutyuv=y='16+219*pow(clip((val-16)/219,0,1),1/{g})':u='128+(val-128)*1.06':v='128+(val-128)*1.06'"


def pz(src, cam, *tr, g=1, son=None):
    """tr: (t0, t1) o (t0, t1, velocidad). son en la primera pieza sustituye al sonido de todo el momento."""
    f = G(g) if g > 1 else ""
    return [P(src, a, b, cam, v[0] if v else 1.0, f, None if son is None else (son if i == 0 else [])) for i, (a, b, *v) in enumerate(tr)]


L = [1.48, 990, 555]        # ventana limpia de las carreras: sin mapa, sin marcador y sin subtítulos del juego
L2 = [1.48, 990, 535]       # la misma cuando el juego pinta dos líneas
_npc, _hu = M.MOMENTOS["npc_me_odian"], M.MOMENTOS["huida_patinete_azotea"]
_ci = M.MOMENTOS["coche_inmortal"]
# la carrera empieza con el coche en marcha (sin la charla de dentro) y con la ventana fuera de los iconos de encima del mapa (x<242)
_X = {1245.0: 975, 1246.6: 975, 1312.5: 958, 1337.1: 990}
_ca = [{**p, "cam": [[k[0], k[1], _X.get(k[0], k[2]), *k[3:]] for k in p["cam"]]} for p in M.MOMENTOS["carrera"][1:-1]]
_ca += [{**M.MOMENTOS["carrera"][-1], "cam": [[1341.6, 1.35, 960, 470], [1343.4, 1.38, 960, 470]]}]

MOM = {
    "coche_inmortal": dict(p=[{**_ci[0], "t0": 92.1}, *_ci[1:]]),
    "m30": dict(p=pz("n4", [
        [5249.6, 1.3, 1080, 505], [5250.5, 1.3, 1080, 505], [5252.05, 1.3, 1080, 505, C], [5252.8, 1.35, 1060, 510], [5253.5, 1.45, 1010, 550],
        [5255.4, 1.45, 1005, 560], [5256.2, 1.4, 1030, 600], [5257.5, 1.4, 1030, 620], [5258.25, 1.5, 985, 660]],
        (5249.6, 5250.5), (5252.05, 5255.55), (5255.55, 5256.0, .5), (5256.0, 5258.25),
        son=[("n4", 5249.6, 5250.05, 0, 0), ("n4", 5251.6, 5255.55, 0, .45), ("n4", 5255.55, 5256.45, 0, 4.4), ("n4", 5256.0, 5258.25, 0, 5.3)]),
        s=[("m", .5, 2.95, "Pero ¿qué c•ño intentas? ¿Entrar hasta el fondo? Lárgate…", "😠")]),
    "m18": dict(p=pz("v", [
        [551.3, *L], [553.0, *L], [553.6, 1.33, 1000, 440], [554.35, 1.33, 960, 440], [554.78, 1.48, 990, 535, C], [556.2, 1.55, 965, 545]],
        (551.3, 553.37), (553.37, 554.35, .5), (554.78, 556.2), g=1.55, son=[("v", 551.3, 556.75, 0, 0)]),
        s=[("a", 551.4, 553.95, "No, asere, sácale el dedo al gringo.", "🖕😂"), ("a", 554.0, 555.25, "¡Nos vemos en la meta!", "🏁"),
           ("a", 555.3, 556.75, "¡Venid a por nosotros, cabr•nes!", "🤬")]),
    "m01": dict(p=pz("v", [
        [13628.9, 1.3, 1080, 505], [13633.0, 1.33, 1055, 505], [13634.2, 1.4, 1030, 500], [13635.05, 1.4, 1000, 500],
        [13636.45, 1.3, 850, 464, C], [13637.6, 1.3, 850, 464], [13639.4, 1.3, 900, 440, C], [13641.2, 1.35, 850, 460], [13642.0, 1.35, 940, 460],
        [13643.4, 1.35, 1055, 522], [13645.0, 1.35, 1055, 522], [13645.8, 1.4, 1030, 640], [13646.8, 1.5, 985, 715]],
        (13628.9, 13634.55), (13634.55, 13635.05, .5), (13636.45, 13637.6), (13639.4, 13646.8)),
        s=[(13632.85, 13633.74, "¿Qué? ¿Qué pasa?", "😳"), (13633.76, 13635.05, "¡No, para! ¡No lo hagas!", "😱🚁"),
           (13640.95, 13642.65, "¡No! ¡No, no, no! ¡A mí no!", "😱")]),
    "m08": dict(base=846, p=pz("n2", [
        [174.2, 1.37, 960, 466], [175.2, 1.37, 960, 466], [175.9, 1.35, 840, 460], [176.6, 1.37, 860, 466], [177.6, 1.42, 960, 480]],
        (174.2, 175.2), (175.2, 175.65, .5), (175.65, 177.5)),
        s=[(175.85, 177.1, "¡Vete a comer p•••as!", "🖕😡")]),
    "m15": dict(p=pz("v", [
        [2772.7, 1.4, 1035, 535], [2776.0, 1.42, 1030, 540], [2787.3, 1.4, 1030, 535, C], [2788.3, 1.446, 1006, 548], [2792.0, 1.446, 1006, 548]],
        (2772.7, 2775.9), (2787.3, 2788.15), (2788.15, 2788.6, .5), (2788.6, 2791.95), g=1.55),
        s=[(2774.0, 2774.85, "¡Venga!", "😤"), (2788.5, 2789.72, "¡Me he quedado con tu matrícula!", "👀📝"),
           (2789.75, 2791.95, "¡Te he visto! Ya te llegará el karma.", "👆😠")]),
    "altavoz": dict(p=M.MOMENTOS["altavoz"], s=M.SUBS["altavoz"]),
    "m03": dict(p=pz("n4", [
        [6351.8, 1.3, 1080, 600], [6352.8, 1.3, 1040, 600], [6353.3, 1.35, 950, 600], [6353.9, 1.45, 920, 640], [6354.8, 1.45, 850, 640], [6355.8, 1.45, 850, 680],
        [6356.8, 1.4, 900, 620], [6357.5, 1.3, 900, 560], [6358.8, 1.3, 950, 540], [6360.0, 1.3, 960, 580], [6361.7, 1.35, 960, 600]],
        (6351.8, 6353.5), (6353.5, 6354.0, .5), (6354.0, 6361.6), g=1.3)),
    "m16": dict(p=pz("v", [
        [18079.85, 1.3, 1080, 500], [18082.0, 1.3, 1040, 500], [18083.2, 1.35, 1010, 515], [18083.27, 1.6, 1000, 540, C], [18084.4, 1.9, 990, 560],
        [18085.4, 1.95, 1000, 580], [18087.6, 1.3, 1000, 505, C], [18088.4, 1.3, 1080, 505], [18088.95, 1.32, 1070, 510]],
        (18079.85, 18083.22), (18083.27, 18085.4), (18087.62, 18088.95)),
        s=[(18079.95, 18081.2, "Estoy admirando las vistas.", "😍🌴"), (18081.35, 18083.9, "Muy bien, pero ¿quieres mirar a la carretera, por favor?", "🙄🚗")]),
    "m20": dict(p=pz("v", [[476.3, *L], [479.0, 1.48, 985, 555], [480.5, 1.52, 970, 565], [482.0, *L], [483.6, 1.55, 960, 570]], (476.3, 483.6), g=1.4),
        s=[(476.35, 478.3, "Ni siquiera puedes conducir tu propio coche,", "🤦"), (478.35, 480.25, "¡tú eres mantequilla!", "🧈😂"),
           (480.4, 483.6, "La próxima vez, mamalones, la próxima vez. J•der.", "😤")]),
    "m26": dict(amb="calle", p=pz("n4", [
        [7241.9, 1.35, 1060, 560], [7243.2, 1.4, 1030, 600], [7243.9, 1.5, 990, 640], [7245.0, 1.5, 985, 680], [7247.3, 1.5, 985, 660],
        [7249.0, 1.35, 1055, 640, C], [7250.4, 1.5, 985, 670]], (7241.9, 7243.4), (7243.4, 7244.1, .5), (7244.1, 7247.3), (7249.0, 7250.4), son=[]),
        hits=[(7243.45, "F", 0), (7243.75, "B", -3), (7244.05, "G", -3), (7244.9, "D", -8)]),
    "m12": dict(p=pz("n4", [
        [6416.6, 1.3, 1080, 505], [6418.3, 1.35, 1060, 515], [6419.2, 1.3, 1080, 505], [6421.0, 1.3, 1080, 505], [6422.2, 1.3, 1080, 490], [6425.7, 1.3, 1080, 490],
        [6426.5, 1.3, 1080, 490], [6428.5, 1.4, 1030, 515]], (6416.6, 6418.35), (6418.35, 6418.8, .5), (6418.8, 6428.5), g=1.25),
        s=[(6422.5, 6425.55, "Ay, Dios. ¡Ay, Dios! ¿Por qué me haces esto?", "😩🙏"), (6426.5, 6428.5, "¡Vas a espachurrar a alguien conduciendo así!", "😡")]),
    "m29": dict(amb="mar", p=pz("n4", [
        [6890.3, 1.35, 950, 520], [6891.7, 1.35, 950, 520], [6892.3, 1.35, 930, 560], [6893.4, 1.4, 1000, 570], [6893.9, 1.35, 1020, 590],
        [6896.3, 1.4, 920, 580, C], [6897.2, 1.45, 930, 590], [6898.5, 1.4, 960, 580], [6899.4, 1.35, 1000, 580],
        [6900.7, 1.3, 1060, 580, C], [6901.3, 1.4, 980, 580], [6902.0, 1.4, 980, 580], [6902.9, 1.35, 1010, 580], [6911.8, 1.4, 960, 560, C], [6912.9, 1.45, 960, 520], [6914.2, 1.4, 960, 520],
        [6929.8, 1.35, 900, 560, C], [6930.4, 1.4, 900, 540], [6931.3, 1.5, 930, 510], [6932.6, 1.4, 960, 540], [6933.4, 1.35, 900, 530],
        [6934.2, 1.4, 880, 620], [6934.6, 1.35, 780, 640], [6935.1, 1.3, 780, 640], [6935.5, 1.35, 980, 640], [6935.95, 1.45, 980, 700]],
        (6890.3, 6893.3), (6893.3, 6893.8, .5), (6896.3, 6899.4), (6900.7, 6901.05), (6901.05, 6901.45, .5), (6901.45, 6902.9),
        (6911.8, 6914.2), (6929.8, 6934.25), (6934.25, 6934.65, .5), (6934.65, 6935.95), son=[]),
        hits=[(6892.85, "G", -8), (6893.4, "B", 0), (6896.65, "C", -2), (6896.95, "G", -5), (6898.62, "D", -2), (6898.95, "A", -4), (6901.2, "F", 0),
              (6901.75, "G", -5), (6902.75, "C", -3), (6911.95, "A", -3), (6912.65, "G", -5), (6913.1, "C", -2), (6913.5, "B", -3), (6929.98, "A", -4), (6934.55, "F", 0)]),
    "m25": dict(p=pz("v", [
        [2118.85, 1.4, 1030, 530], [2120.5, 1.446, 1006, 548], [2121.5, 1.446, 1006, 530], [2123.2, 1.5, 985, 540],
        [2128.85, 1.446, 1006, 548, C], [2129.5, 1.446, 1006, 530], [2132.2, 1.42, 1020, 535],
        [2135.4, 1.42, 1020, 540, C], [2138.0, 1.446, 1006, 548], [2139.2, 1.5, 985, 545]],
        (2118.85, 2120.55), (2120.55, 2121.0, .5), (2121.0, 2123.25), (2128.85, 2132.2), (2135.4, 2139.22), g=1.55),
        s=[(2121.4, 2123.2, "¡Mi•••a! ¡Espera, espera!", "😱"), (2138.2, 2139.22, "P•to trabajo de mi•••a.", "😩")]),
    "npc1_m05": dict(p=[*[{**p, "cam": _npc[0]["cam"][:-1] + [[112.2, 1.35, 1010, 520]]} for p in _npc[:2]], *pz("n3", [
        [111.6, 1.5, 965, 560], [112.3, 1.35, 1010, 515], [113.2, 1.3, 1080, 505], [114.4, 1.3, 1060, 505], [115.4, 1.3, 1080, 505], [116.4, 1.33, 1065, 512], [118.7, 1.33, 1065, 512]],
        (111.6, 116.15), (116.15, 116.55, .5), (116.55, 118.4))],
        s=[(113.85, 115.35, "¿Es que quieres matar a alguien?", "😱💥")]),
    "m31": dict(p=pz("v", [
        [8644.5, 1.38, 760, 470], [8645.3, 1.38, 740, 470], [8645.9, 1.38, 700, 470], [8646.2, 1.38, 700, 470], [8648.6, *L, C], [8649.2, *L], [8650.0, 1.4, 1030, 535],
        [8651.3, 1.4, 1030, 560], [8652.05, 1.4, 1030, 670]], (8644.5, 8645.6), (8645.6, 8646.0, .5), (8646.0, 8646.2), (8648.6, 8650.85), (8650.85, 8651.25, .5), (8651.25, 8652.05))),
    "m21": dict(p=pz("v", [[331.2, *L2], [333.5, 1.5, 990, 540], [334.2, *L], [336.6, *L], [337.7, *L], [339.2, 1.5, 985, 600], [339.9, 1.45, 1005, 600]],
        (331.2, 333.55), (333.55, 334.0, .5), (334.0, 339.9), g=1.4),
        s=[(331.2, 332.02, "¡Hoy no! ¡Ni hablar!", "🚫"), (332.03, 333.6, "¡Así no se conduce!", "😤"), (334.1, 336.4, "Ya no habláis tanto, ¿eh?", "🤫")]),
    "m06": dict(p=pz("n2", [
        [59.0, 1.3, 1080, 520], [61.5, 1.3, 1080, 520], [62.3, 1.3, 1065, 540], [63.2, 1.32, 1070, 560], [64.5, 1.4, 1030, 640], [65.9, 1.5, 985, 680],
        [71.6, 1.3, 1080, 530, C], [73.1, 1.3, 1080, 530], [75.0, 1.3, 1080, 600], [76.4, 1.35, 1055, 580]], (59.0, 62.7), (62.7, 63.2, .5), (63.2, 65.9), (71.6, 76.4))),
    "pelea_familia_playa": dict(p=M.MOMENTOS["pelea_familia_playa"], s=M.SUBS["pelea_familia_playa"]),
    "m07": dict(p=[*pz("n2", [
        [246.4, 1.3, 1130, 505], [247.2, 1.35, 1102, 520], [248.4, 1.3, 1130, 505], [249.4, 1.3, 1110, 505], [250.0, 1.3, 1130, 520], [251.0, 1.35, 1102, 550], [252.4, 1.35, 1102, 550],
        [253.4, 1.38, 1088, 482]], (246.4, 246.75), (246.75, 247.2, .5), (247.2, 253.4)), *[{**p, "cam": [[252.4, 1.35, 1102, 550], [253.4, 1.38, 1088, 482]] + p["cam"][1:]} for p in _npc[15:18]]]),
    "m32": dict(p=[*pz("v", [[9296.7, 1.5, 800, 500], [9298.05, 1.8, 780, 470]], (9296.7, 9298.06), g=2.0), *pz("v", [
        [9298.06, 1.2, 960, 540], [9299.2, 1.25, 980, 600], [9299.8, 1.25, 980, 600], [9300.3, 1.12, 960, 520], [9301.4, 1.25, 960, 510]], (9298.06, 9301.4))]),
    "m14": dict(p=pz("v", [
        [13910.7, 1.3, 1080, 505], [13911.6, 1.3, 1080, 505], [13912.4, 1.35, 1055, 520], [13914.1, 1.3, 1080, 505],
        [13920.0, 1.62, 985, 580, C], [13921.0, 1.62, 985, 587], [13923.9, 1.62, 985, 587]], (13910.7, 13914.0), (13920.0, 13923.9)),
        s=[(13911.4, 13912.7, "Vale, nos vemos.", "📞"), (13920.35, 13921.85, "Cuando estemos listos, sí.", "😌"), (13921.9, 13922.65, "¿Y lo estamos?", "🤔"),
           (13922.7, 13923.6, "¡Mi•••a!", "💥😬")]),
    "m24": dict(p=pz("v", [
        [820.6, 1.35, 1060, 520], [821.8, 1.4, 1030, 535], [824.0, 1.4, 1030, 535], [826.3, 1.4, 1030, 535], [827.0, 1.4, 1030, 535], [828.5, 1.4, 1030, 535], [830.65, 1.6, 945, 580]],
        (820.6, 824.0), (824.0, 824.5, .5), (824.5, 830.65), g=1.65),
        s=[(820.7, 822.5, "Tú sí que sabes escuchar, colega.", "🥹"), (823.4, 826.25, "Sí… ¿Sabes qué?", "🤔"), (827.05, 829.3, "Tú sí que sabes escuchar, colega.", "💜😂"),
           (829.6, 830.65, "Gracias.", "😌")]),
    "m02": dict(p=pz("n2", [
        [286.4, 1.3, 1135, 520], [287.3, 1.3, 1135, 520], [288.5, 1.33, 1119, 520], [289.2, 1.3, 1080, 520], [290.4, 1.3, 1080, 520], [291.0, 1.33, 1080, 560],
        [291.9, 1.4, 1048, 640], [293.9, 1.33, 1082, 660], [294.6, 1.4, 1048, 690], [295.3, 1.6, 1080, 730], [296.8, 1.6, 1080, 700], [298.2, 1.6, 1085, 700], [298.9, 1.6, 1080, 690], [299.4, 1.6, 1080, 620], [299.9, 1.6, 1080, 520], [300.7, 1.65, 1070, 510]],
        (286.4, 300.7)),      # el aviso del juego llega a x=463 desde 295,6
        s=[(286.4, 289.5, "…operan en sótanos y hasta en túneles.", "📻"), (289.9, 292.76, "A Jennifer Cortez la operaron en una alcantarilla", ""),
           (292.8, 297.35, "y le pusieron un culo tan grande que se quedó atascada en una trampilla.", "🍑😂"),
           (297.6, 300.7, "Tuvieron que engrasarla para sacarla con un cabrestante.", "")]),
    "carrera": dict(p=_ca, s=[(1245.7, *M.SUBS["carrera"][3][1:]), *M.SUBS["carrera"][4:]]),
    "m11": dict(p=pz("v", [
        [3107.15, 1.3, 1080, 478], [3109.4, 1.3, 1080, 478], [3109.9, 1.3, 1090, 505], [3111.0, 1.3, 1080, 505], [3112.1, 1.3, 1090, 505], [3113.4, 1.3, 1130, 505], [3115.05, 1.35, 1102, 520]],
        (3107.15, 3111.4), (3111.4, 3111.85, .5), (3111.85, 3115.05), g=1.3),
        s=[(3107.3, 3110.3, "¿Te crees que la gente tiene que aguantar esta mi•••a?", "🤨"), (3110.35, 3111.9, "¡Cómeme los huevos!", "🖕😎"),
           (3112.6, 3115.0, "¡Buen trabajo, imbécil! ¡Ya puedes dejar tus datos!", "👏😡")]),
    "m09": dict(p=pz("n2", [
        [478.4, 1.35, 1060, 620], [480.2, 1.4, 1035, 620], [482.0, 1.5, 990, 690], [483.0, 1.5, 985, 690], [486.6, 1.4, 1030, 660, C], [488.4, 1.5, 985, 660],
        [489.3, 1.35, 1060, 600], [490.6, 1.4, 1030, 600], [491.0, 1.4, 1080, 640], [492.6, 1.35, 1080, 640]],
        (478.4, 481.35), (481.35, 481.85, .5), (481.85, 483.0), (486.6, 492.6), g=1.2)),
    "m10": dict(p=pz("n2", [
        [541.3, 1.3, 1080, 520], [543.5, 1.4, 1010, 495], [546.6, 1.5, 920, 500],
        [553.4, 1.3, 1085, 520, C], [554.6, 1.3, 1085, 520], [555.6, 1.3, 1120, 520], [556.5, 1.3, 1181, 520], [557.3, 1.3, 1100, 520], [558.75, 1.3, 1085, 520],
        [559.15, 1.95, 930, 652], [560.0, 1.95, 930, 652], [560.3, 1.95, 1015, 652], [560.9, 1.95, 975, 652], [561.7, 1.95, 1020, 652], [562.05, 1.36, 1212, 522], [565.1, 1.45, 1140, 678, C], [565.6, 1.45, 1140, 678], [565.85, 1.42, 1160, 540], [566.2, 1.42, 1160, 530],
        [566.7, 1.3, 1080, 520], [568.5, 1.35, 1060, 520], [569.2, 1.4, 1030, 640], [570.0, 1.35, 1060, 580], [572.3, 1.3, 1080, 520, C], [574.35, 1.35, 1060, 520]],
        (541.3, 546.8), (553.4, 565.2), (565.2, 565.6, .5), (565.6, 570.0), (572.3, 574.35), g=1.2),
        s=[(543.85, 546.3, "¡Casi me atropellas, inútil!", "😡"), (553.8, 556.7, "Mira, bajo a cuca, ¡ábrete, que me tienes harto!", "😤"),
           (557.4, 561.0, "¡Más vale que te vayas con tu cara arrugada de pasa lejos de aquí!", "👴😂"),
           (561.45, 565.0, "¡Pírate de aquí con ese cuello de viejo pellejo que tienes antes de que te dé una h•••ia!", "🐢👊"),
           (566.07, 568.6, "Uf, ¿pero a ti qué c•jones te pasa?", "🥴"), (572.4, 574.35, "Ya se ocupará la poli de ti. Yo me largo…", "🚓👋")]),
    "m17": dict(p=pz("v", [[509.4, *L], [511.1, *L], [511.7, 1.45, 975, 535], [512.4, 1.45, 975, 545], [513.3, *L], [515.1, 1.55, 962, 570], [517.85, *L, C], [521.7, 1.55, 962, 565]],
        (509.4, 511.1), (511.1, 512.35, .5), (512.35, 515.1), (517.85, 521.7), g=1.35, son=[("v", 509.4, 520.2, 0, 0)]),
        s=[("a", 510.5, 511.95, "¡Lo tenemos, uuh!", "🎉"), ("a", 513.4, 516.35, "Lo siento, ¡esa parte siempre me pilla por sorpresa!", "😅"),
           ("a", 516.5, 520.2, "Ey, centraos si no queréis acabar estampados contra un p•to muro.", "😡🧱")]),
    "npc_golpes": dict(p=_npc[3:15]),
    "m27": dict(amb="calle", p=pz("n4", [
        [7311.0, 1.35, 1060, 570], [7312.4, 1.3, 1080, 580], [7314.4, 1.3, 1080, 600], [7315.3, 1.35, 1060, 600],
        [7316.0, 1.4, 1030, 640], [7316.9, 1.5, 990, 680], [7317.9, 1.5, 985, 690], [7319.4, 1.4, 1030, 660, C], [7320.4, 1.5, 985, 670]],
        (7311.0, 7315.9), (7315.9, 7316.5, .5), (7316.5, 7317.9), (7319.4, 7320.4), son=[]),
        hits=[(7315.95, "F", 0), (7316.12, "D", -3), (7316.6, "B", -4), (7316.95, "G", -8)]),
    "m13": dict(p=pz("v", [
        [3300.4, 1.3, 1112, 560], [3301.6, 1.35, 1078, 620], [3303.0, 1.3, 1080, 580], [3303.3, 1.3, 1080, 580], [3305.0, 1.35, 1060, 550], [3305.8, 1.4, 1120, 560], [3306.6, 1.35, 1080, 540],
        [3312.4, 1.35, 1055, 490, C], [3314.6, 1.4, 1030, 510]],
        (3300.4, 3301.55), (3301.55, 3302.05, .5), (3302.05, 3306.6), (3312.4, 3314.6), g=1.35),
        s=[(3312.4, 3314.5, "¿Voy a tener que denunciarte?", "📝😡")]),
    "m28": dict(amb="mar2", p=pz("n4", [
        [6985.6, 1.2, 960, 540], [6986.9, 1.35, 1100, 580], [6987.6, 1.35, 1050, 580], [6988.3, 1.35, 960, 580], [6989.2, 1.35, 900, 580], [6991.3, 1.35, 900, 580],
        [6996.4, 1.25, 900, 580, C], [6997.4, 1.35, 850, 600], [6998.4, 1.25, 850, 580], [6999.9, 1.3, 900, 560], [7001.3, 1.3, 900, 560], [7002.2, 1.25, 900, 560], [7003.0, 1.35, 950, 600], [7003.9, 1.35, 930, 600],
        [7004.5, 1.35, 980, 480, C], [7005.4, 1.4, 920, 480], [7006.3, 1.45, 900, 520], [7007.3, 1.3, 950, 640, C], [7008.4, 1.35, 1100, 600], [7009.0, 1.4, 1150, 600], [7009.6, 1.35, 1150, 620], [7011.2, 1.25, 1080, 600]],
        (6985.6, 6991.3), (6996.4, 7003.9), (7004.5, 7006.3), (7007.3, 7008.65), (7008.65, 7009.2, .5), (7009.2, 7011.2), son=[]),
        hits=[(6986.92, "C", -2), (6988.25, "B", -1), (6989.0, "G", -5), (6990.3, "C", -3), (6990.95, "A", -4), (6996.62, "A", -3), (6997.42, "D", -1), (6998.95, "C", -3), (6999.75, "G", -3), (7001.15, "B", -1), (7001.5, "G", -4), (7003.25, "B", -2), (7003.6, "A", -4),
              (7004.7, "D", -1), (7005.4, "F", -1), (7005.9, "G", -5), (7007.7, "C", -2), (7008.3, "A", -3), (7008.75, "F", 0), (7009.4, "D", -4), (7009.7, "B", -3), (7010.8, "G", -6)]),
    "m23": dict(p=pz("v", [[696.4, *L], [700.6, *L], [701.0, 1.48, 990, 520], [701.9, 1.48, 990, 520], [711.15, *L, C], [713.2, *L], [713.9, 1.35, 900, 460], [715.2, 1.35, 880, 460], [716.2, 1.48, 990, 540]],
        (696.4, 701.9), (711.15, 713.35), (713.35, 713.7, .5), (713.7, 716.2), g=1.6),
        s=[(696.4, 697.85, "¡La h•••ia! Creo que había un poli.", "👮"), (697.95, 699.95, "¿Sí? ¿Nos ha visto?", "😨"), (700.15, 701.2, "Sí.", "🚨"), (711.2, 712.9, "Vale, atiende.", "👌")]),
    "m04": dict(p=pz("n2", [
        [868.9, 1.3, 1130, 520], [870.9, 1.3, 1130, 520], [872.0, 1.3, 1140, 520], [873.2, 1.3, 1130, 520], [874.7, 1.3, 1130, 520], [875.4, 1.3, 1080, 520], [876.2, 1.3, 1080, 520], [876.8, 1.3, 1130, 520],
        [879.4, 1.3, 1130, 520], [880.6, 1.4, 1076, 530]], (868.9, 872.1), (872.1, 872.55, .5), (872.55, 880.6)),
        s=[(874.5, 876.6, "Los hombres pensáis con la entrepierna.", "🍆🙄"), (878.25, 879.55, "¿Esto son formas?", "🤨")]),
    "huida_patinete_azotea": dict(p=_hu),
}
# golpes limpios del propio juego: peleas de n4 sin canción (segundo del impacto)
HITS = {"A": 5253.37, "B": 5254.84, "C": 5255.61, "D": 5257.58, "F": 6636.27, "G": 6646.18}
AMB = {"calle": (4878.4, 4884.9), "mar": (6596.0, 6609.5), "mar2": (6603.5, 6618.3)}     # ambiente limpio de n4, comprobado con espectro


def plan():
    t, out = 0.0, []
    for m, d in MOM.items():
        ps, tm, tab = d["p"], 0.0, []
        for p in ps:
            tab.append((tm, dur(p), p))
            tm += dur(p)
        subs = []
        for s in d.get("s", []):
            if s[0] == "a":                    # reloj del sonido (seguido desde la primera pieza)
                o = ps[0]["son"][0][1]
                subs.append((s[1] - o, s[2] - o, s[3], s[4]))
            elif s[0] == "m":
                subs.append(s[1:])
            else:
                a, b, x, e = s
                v = [(ti + (max(a, p["t0"]) - p["t0"]) / p["vel"], ti + (min(b, p["t1"]) - p["t0"]) / p["vel"]) for ti, _, p in tab if min(b, p["t1"]) - max(a, p["t0"]) > 0.01]
                if v:
                    subs.append((v[0][0], v[-1][1], x, e))
        for ti, _, p in tab:
            if p["son"] is M.RADIO:
                subs += [(ti + a - 7218.42, ti + b - 7218.42, x, e) for a, b, x, e in M.RADIO_SUBS]
        out.append(dict(m=m, t=t, d=tm, tab=tab, subs=[(a, min(b, tm), x, e) for a, b, x, e in subs]))
        t += tm
    return t, out


def base(m, p):
    if m == "carrera":
        return 860 if p["t0"] > 1240 else H
    return 860 if p["cam"] is M.PATIN2 else MOM[m].get("base", H)


def marco(img, z, x, y):
    import cv2
    return cv2.warpAffine(img, np.float32([[z, 0, W / 2 - z * x], [0, z, H / 2 - z * y]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)


def lector(p, fps=FPS):
    return subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{p['t0']:.4f}", "-t", f"{p['t1'] - p['t0'] + .2:.4f}", "-i", SRC[p["src"]], "-an", "-vf",
                             f"fps={fps}:round={'near' if fps == FPS else 'up'}," + (p["filtro"] + "," if p["filtro"] else "") + "scale=in_color_matrix=bt709", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)


def pon(f, rot, t):
    for a, b, (y0, col, res) in rot:
        if a <= t < b:
            f[y0:H] = (f[y0:H] * res + col).astype(np.uint8)
    return f


def render(q):
    m = q["m"]
    rot = [(a, b, rotulo(x, e)) for a, b, x, e in q["subs"]]
    out = f"{T}/mom/{m}.mp4"
    s = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-vf", "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "20M", "-bufsize", "40M", "-bf", "2", "-g", "120",
                          "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-video_track_timescale", "15360", out + ".tmp.mp4"], stdin=subprocess.PIPE)
    for t, d, p in q["tab"]:
        n = round(d * FPS)
        ts = p["t0"] + np.arange(n) * p["vel"] / FPS
        z, x, y = ventana(p["cam"], ts, base=base(m, p))
        r, img, leido = lector(p), None, -1
        for i in range(n):
            while leido < int(i * p["vel"] + 1e-6):
                b = r.stdout.read(W * H * 3)
                if len(b) == W * H * 3:
                    img = np.frombuffer(b, np.uint8).reshape(H, W, 3)
                leido += 1
            s.stdin.write(pon(marco(img, z[i], x[i], y[i]), rot, t + i / FPS).tobytes())
        r.stdout.close()
        r.wait()
    s.stdin.close()
    if s.wait():
        raise SystemExit("ffmpeg ha fallado en " + m)
    os.replace(out + ".tmp.mp4", out)
    print(m, round(q["d"], 2), "s", flush=True)


def prueba(q, paso=0.5, col=5, w=320):
    """Hoja de encuadres (sin cámara lenta) con el segundo del original y los subtítulos puestos."""
    import cv2
    from PIL import Image, ImageDraw, ImageFont
    rot = [(a, b, rotulo(x, e)) for a, b, x, e in q["subs"]]
    F = []
    for t, d, p in q["tab"]:
        r, k = lector(p, 1 / paso), 0
        while True:
            b = r.stdout.read(W * H * 3)
            tt = k * paso
            if len(b) < W * H * 3 or tt >= p["t1"] - p["t0"] - .01:
                break
            z, x, y = ventana(p["cam"], np.array([p["t0"] + tt]), base=base(q["m"], p))
            f = pon(marco(np.frombuffer(b, np.uint8).reshape(H, W, 3), z[0], x[0], y[0]), rot, t + tt / p["vel"])
            F.append((p["t0"] + tt, cv2.resize(f, (w, w * 9 // 16), interpolation=cv2.INTER_AREA)[..., ::-1]))
            k += 1
        r.stdout.close()
        r.wait()
    h = w * 9 // 16
    im = Image.new("RGB", (col * w, -(-len(F) // col) * h))
    d, f = ImageDraw.Draw(im), ImageFont.truetype("arialbd.ttf", 14)
    for i, (t, a) in enumerate(F):
        im.paste(Image.fromarray(a), (i % col * w, i // col * h))
        d.text((i % col * w + 3, i // col * h + 1), f"{t:.1f}", font=f, fill="yellow", stroke_width=2, stroke_fill="black")
    im.save(f"{T}/h/p_{q['m']}.jpg", quality=88)
    print(q["m"], im.size, flush=True)


def ambiente(k, n):
    """Ambiente limpio de la propia grabación, alargado con fundidos cruzados de 0,6 s."""
    a, b = AMB[k]
    x, f = audio("n4", a, b - a), int(SR * .6)
    out, r = x.copy(), np.sin(np.linspace(0, np.pi / 2, f))[:, None]
    while len(out) < n:
        out = np.concatenate([out[:-f], out[-f:] * r[::-1] + x[:f] * r, x[f:]])
    return out[:n]


def sonido_momento(q):
    n = int(round(q["d"] * SR))
    mez, m = np.zeros((n, 2), np.float32), MOM[q["m"]]

    def mete(t, x):
        i = max(0, int(round(t * SR)))
        x = x[:max(0, n - i)]
        mez[i:i + len(x)] += x
    if m.get("amb"):
        x = ambiente(m["amb"], n)
        mete(0, orillas(x * 10 ** ((-24 - lufs(x)) / 20), .05))
        for t, k, g in m["hits"]:
            tm = next(ti + (t - p["t0"]) / p["vel"] for ti, _, p in q["tab"] if p["t0"] - 1e-6 <= t < p["t1"])
            x = orillas(audio("n4", HITS[k] - .04, .34), .012)
            fin = int(SR * .15)
            x[-fin:] *= np.linspace(1, 0, fin)[:, None]
            mete(tm - .04, x * (.75 / max(np.abs(x).max(), 1e-3)) * 10 ** (g / 20))
        obj = -20 if m["amb"] == "calle" else -19      # solo ambiente y golpes: más bajo, como el mar de la muestra
    elif q["m"] == "huida_patinete_azotea":
        for ti, _, p in q["tab"]:              # como en la muestra: el mar, a -20, y un golpe del juego en la caída
            for s, a, b, g, r in p["son"]:
                x = audio(s, a, b - a)
                mete(ti + r, orillas(x * 10 ** (((-20 if a == M.MAR else -16) - lufs(x)) / 20), .06))
            if p["t0"] == 7616.147:
                x = orillas(audio(M.GOLPE[0], M.GOLPE[1], M.GOLPE[2] - M.GOLPE[1]), .02)
                mete(ti - .03, x * (.7 / max(np.abs(x).max(), 1e-3)))
        obj = None
    else:
        for i, (ti, d, p) in enumerate(q["tab"]):
            if p["son"] is None:
                ant = q["tab"][i - 1][2] if i else None
                sig = ant and ant["src"] == p["src"] and abs(ant["t1"] - p["t0"]) < 1e-3
                mete(ti, orillas(audio(p["src"], p["t0"], p["t1"] - p["t0"], p["vel"])[:int(round(d * SR))], .006 if sig else .03))
            for s, a, b, g, r in p["son"] or []:
                mete(ti + r, orillas(audio(s, a, b - a) * 10 ** (g / 20), .03))
        obj = -16
    if obj:
        mez *= 10 ** (min(obj - lufs(mez), 14) / 20)
    return orillas(mez, .02)


def limita(x):
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "alimiter=limit=0.8:level=false:release=120", "-f", "f32le", "-"],
                       input=x.astype(np.float32).tobytes(), capture_output=True, check=True).stdout
    return np.frombuffer(r, np.float32).reshape(-1, 2).copy()


def unir(q, out):
    X = []
    for k in q:
        x = limita(sonido_momento(k))
        v = lufs(x)
        if k["m"] != "huida_patinete_azotea" and not MOM[k["m"]].get("amb") and v < -16.7:      # lo que se come el limitador se repone una vez
            x = limita(x * 10 ** (min(-16 - v, 4) / 20))
        X.append(x)
        print(f"sonido {k['m']}: {lufs(x):.1f} LUFS, pico {np.abs(x).max():.2f}", flush=True)
    x = np.concatenate(X)
    n = int(SR * .5)
    x[-n:] *= np.linspace(1, 0, n)[:, None]
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", f"{T}/mezcla.wav"], input=x.tobytes(), check=True)
    open(f"{T}/lista.txt", "w").write("".join(f"file '{T}/mom/{k['m']}.mp4'\n" for k in q))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{T}/lista.txt", "-i", f"{T}/mezcla.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out], check=True)


if __name__ == "__main__":
    a = sys.argv[1:]
    os.makedirs(T + "/mom", exist_ok=True)
    total, q = plan()
    nom = [x for x in a[1:] if x in MOM]
    assert all(x in MOM or a[0] == "--unir" for x in a[1:]), "momento desconocido"
    if a[0] == "--plan":
        J, mal = [], 0
        for k in q:
            r = round(k["t"], 1)
            mi = f"{int(r // 60)}:{r % 60:04.1f}"
            print(f"{mi} {k['d']:5.1f} {k['m']}")
            for x0, x1, x, e in k["subs"]:
                v = len(x) / (x1 - x0)
                if v > 25:
                    print(f"      ! {v:.1f} l/s  {x}")
            J.append(dict(minuto=mi, inicio=round(k["t"], 3), fin=round(k["t"] + k["d"], 3), momento=k["m"], origen=[dict(archivo=os.path.basename(SRC[p["src"]]), t0=round(p["t0"], 3), t1=round(p["t1"], 3), velocidad=p["vel"]) for _, _, p in k["tab"]],
                          subtitulos=[dict(desde=round(k["t"] + x0, 2), hasta=round(k["t"] + x1, 2), texto=x, emoji=e, letras_s=round(len(x) / (x1 - x0), 1)) for x0, x1, x, e in k["subs"]]))
        json.dump(J, open(T + "/orden_v2.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
        print(f"total {total:.2f} s = {int(total // 60)}:{total % 60:04.1f}, {len(q)} momentos")
    elif a[0] == "--prueba":
        for k in q:
            if not nom or k["m"] in nom:
                prueba(k)
    elif a[0] == "--render":
        for k in q:
            if k["m"] in nom or not nom and not os.path.exists(f"{T}/mom/{k['m']}.mp4"):
                render(k)
    elif a[0] == "--unir":
        unir(q, a[1])
