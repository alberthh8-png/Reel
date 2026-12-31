"""Clips 6, 12 y 14 de la Play, aprobados por Albert el 31 dic. Se montan con montar.py (ver su cabecera).
Textos: los del propio juego en español. Tiempos: Scribe sobre el audio original en inglés.
6: el micro de Albert suena ~20 dB por encima del juego; `son()` sube el juego, deja su voz como está y le pone lluvia debajo.
   En 127,2-132,7 y 136,55-137,0 se cambia el sonido por lluvia del mismo vídeo (límite de contenido, ver informe del montador).
12: del vídeo 21 solo entran ratos en los que no habla nadie en el micro."""
from montar import C, LUZ, T

ORIGEN = "C:/Albert/Grabaciones/ps_app"
ENTREGA = "C:/Albert/Reel/entrega_clips_play"
MEMES = "C:/Albert/Grabaciones/memes/bajado/"
V12, V14, V21, V22, V24 = "1a2c8c60c3137", "1a2c8c759ec1", "1a2c8cbc43730", "1a2c8cc721294", "1a2c8cda60231"
Z, Y = 1.317, 470          # ventana y=60-880: sin subtítulos del juego ni minimapa
LLUVIA = 151.0             # 1,6 s de lluvia sin voces en el vídeo 14
L6 = "eq=gamma=1.3:contrast=1.04:saturation=1.1"
L14 = "eq=gamma=1.2:contrast=1.04:saturation=1.1"


def g(*p, z=Z, y=Y):       # puntos (s, x) con el zoom normal de juego
    return [[s, z, x, y, *r] for s, x, *r in p]


def lluvia(d, v):
    """Lluvia sin voces que se SUMA a lo que venga detrás: el hueco de duración negativa devuelve el reloj a su sitio."""
    n = max(1, int(-(-d // 1.5)))
    return [(V14, LLUVIA, d / n, v)] * n + [(None, 0, -d, 0)]


def son(a, t0, t1, juego, *cambios):
    """Sonido del trozo: el juego a volumen `juego` y, en cada (ini, fin, vol), otro volumen con la lluvia debajo para que no se hunda.
    vol None = solo lluvia."""
    sal, t = [], t0
    for i, f, v in list(cambios) + [(t1, t1, None)]:
        if i > t:
            sal.append((a, t, i - t, juego))
        if f > i:
            sal += lluvia(f - i, juego if v is None else juego * 1.3)
            sal.append((None, 0, f - i, 0) if v is None else (a, i, f - i, v))
        t = f
    return sal


def t21(t0, t1, camino, luz):
    return T(V21, t0, t1, camino, filtro=f"hqdn3d=2:1.5:4:4,eq=gamma={luz}:contrast=1.05:saturation=1.1", audio=[(V21, t0, t1 - t0, 7.0)])


CLIPS = {
    "06_cajero": {
        "titulo": None,
        "trozos": [
            T(V14, 76.95, 84.05, g((76.95, 890), (84.05, 900), z=1.6, y=530), filtro=L6, audio=son(V14, 76.95, 84.05, 4)),
            T(V14, 85.45, 90.0, g((85.45, 910), (90.0, 890), z=1.6, y=530), filtro=L6, audio=son(V14, 85.45, 90.0, 4, (89.0, 90.0, 1))),
            T(V14, 92.45, 93.95, g((92.45, 900), (93.95, 900), z=1.75, y=510), filtro=L6, audio=son(V14, 92.45, 93.95, 4)),
            T(V14, 94.45, 101.0, g((94.45, 890), (101.0, 890), z=1.6, y=530), filtro=L6, audio=son(V14, 94.45, 101.0, 4, (97.2, 98.05, 1.6), (98.05, 99.7, 1))),
            T(V14, 103.3, 106.87, g((103.3, 760), (104.2, 940), (106.87, 900), z=1.5, y=520), filtro=L6, audio=son(V14, 103.3, 106.87, 4, (105.25, 106.0, 1.2), (106.35, 106.55, 1.5))),
            T(V14, 113.2, 125.8, [[113.2, 1.5, 900, 520], [114.4, 1.5, 900, 520], [115.6, 1.5, 800, 520], [117, 1.6, 890, 530], [120.3, 1.6, 910, 530],
                                  [121.1, 1.7, 930, 520], [121.3, 2.1, 950, 470], [125.8, 2.1, 930, 470]], filtro=L6,
              audio=[(V14, 106.87, 0.08, 4), (None, 0, -0.08, 0)] + son(V14, 113.2, 125.8, 4, (118.65, 119.8, 1))),
            T(V14, 127.2, 128.1, g((127.2, 930), (128.1, 930), z=2.1, y=470), filtro=L6, audio=[(V14, 125.8, 0.17, 4), (None, 0, -0.17, 0)] + son(V14, 127.2, 128.1, 4, (127.2, 128.1, None))),
            T(V14, 131.15, 139.7, [[131.15, 1.75, 890, 510], [136.6, 1.75, 900, 510], [137.2, 1.6, 880, 530], [139.7, 1.6, 900, 550]], filtro=L6,
              audio=son(V14, 131.15, 139.7, 4, (131.15, 132.72, None), (132.8, 133.22, 1), (134.48, 134.68, 1), (136.53, 137.02, None))),
            T(V14, 145.55, 147.75, [[145.55, 1.7, 900, 555], [147.75, 1.7, 890, 555]], filtro=L6, audio=son(V14, 145.55, 147.75, 4)),
            T(V14, 159.75, 161.36, [[159.75, 1.35, 840, 480], [160.1, 1.35, 840, 480], [161.36, 1.75, 930, 520]], filtro=L6, audio=son(V14, 159.75, 161.36, 4)),
            T(V14, 161.36, 162.1, [[161.36, 1.75, 930, 520], [161.55, 1.35, 860, 480], [162.1, 1.35, 860, 480]], vel=0.4, filtro=L6,
              audio=son(V14, 161.36, 163.21, 4)),
            T(V14, 162.1, 163.08, g((162.1, 830), (163.08, 700), z=1.35), filtro=L6, audio=son(V14, 163.21, 164.19, 4)),
            T(V14, 163.85, 165.6, g((163.85, 760), (165.6, 860), z=1.45, y=500), filtro=L6, audio=son(V14, 164.19, 165.94, 4))],
        "subs": [
            (76.95, 78.8, "Ey, ¿puedo hablar contigo un momento?", "👋"), (80.1, 80.95, "¿Qué hay?", "🤠"),
            (81.4, 84.05, "He visto que acabas de usar… eh… ese cajero de ahí.", "🏧"),
            (85.5, 86.85, "Y… y… eh…", "😅"), (86.9, 88.95, "¿Podrías pasarme unos 50 pavos o así?", "💵"), (92.5, 93.9, "¿Para qué c•ño los quieres?", "🤨"),
            (94.5, 96.95, "Oh. Es que se me está rebelando la parienta,", "😤"), (96.95, 98.6, "así que tengo que llevármela de cita;", "🍝"), (98.6, 99.95, "me entiendes, ¿no?", "😏"),
            (100.05, 101.0, "Échame un cable.", "🙏"), (104.0, 104.88, "¡Ey! Te lo digo a ti…", "👉"), (104.9, 106.2, "Claro, venga.", "👍"),
            (115.78, 117.4, "Sí, vale…", "💵"), (117.75, 119.7, "Vale… Gracias.", "😊"), (120.05, 123.3, "Vale, pues… dame el resto, venga.", "🔫"),
            (123.8, 128.1, "¡Ey, a ver! ¡Dame toda la pasta que tengas! ¡Venga!", "😡"),
            (131.25, 132.3, "Toma, para ti.", "😒"), (132.75, 134.5, "Ey, muchas gracias.", "😏"),
            (134.55, 135.7, "Hay que echarle un par,", "🥚🥚"), (135.7, 137.0, "¿me entiendes lo que te digo?", "😏"),
            (137.25, 139.2, "¿Qué coj•••s? ¡Anda y que te den! ¡Me largo!", "😱")],
        "sfx": [(V14, 121.18, MEMES + "11_vine_boom.mp3", 0.35)]},
    "12_megamundo": {
        "titulo": "colandome en el edificio megamundo",
        "trozos": [
            t21(92.7, 95.6, g((92.7, 850), (93.4, 850), (93.8, 940), (94.4, 820), (95.2, 700), (95.6, 760)), 1.5),
            t21(105.4, 107.4, g((105.4, 950), (106.1, 900), (107.4, 870)), 1.5),
            t21(132.3, 133.8, g((132.3, 900), (133.8, 930)), 1.25),
            t21(148.0, 150.35, g((148.0, 940), (148.6, 1060), (149.8, 1080), (150.35, 1080)), 1.4),
            T(V22, 4.6, 11.45, g((4.6, 770), (9.8, 770), (10.3, 1190), (10.75, 1020), (11.1, 930), (11.45, 900), z=1.45, y=490), filtro=LUZ),
            T(V22, 19.6, 23.93, g((19.6, 700), (21.6, 700), (22.7, 760), (23.1, 1000), (23.93, 960)), filtro=LUZ),
            T(V22, 39.5, 42.75, g((39.5, 600), (42.75, 600), z=1.8, y=430), filtro=LUZ),
            T(V22, 46.1, 50.6, g((46.1, 780), (47.5, 780), (48.6, 960), (50.6, 1000)), filtro=LUZ),
            T(V22, 59.9, 63.2, g((59.9, 930), (62.3, 930), (63.2, 850)), filtro=LUZ),
            T(V22, 126.2, 129.5, g((126.2, 900), (129.5, 860), z=1.6, y=500), filtro=LUZ.replace("1.5:con", "1.1:con")),
            T(V24, 163.2, 165.7, [[163.2, Z, 860, Y], [165.7, Z, 830, Y]], filtro=LUZ),
            # la granada: la tira, se la sigue hasta Lucía y revienta (el golpe, a cámara lenta)
            T(V24, 166.8, 168.9, [[166.8, 1.6, 830, 480], [167.4, 1.6, 860, 540], [167.65, 1.7, 900, 600], [167.8, 2.2, 973, 650], [168.0, 2.3, 990, 605],
                                  [168.2, 2.5, 1010, 490], [168.6, 3.0, 1100, 430], [168.9, 3.2, 1104, 412]], filtro=LUZ),
            T(V24, 171.2, 171.4, g((171.2, 1000), (171.4, 1035), z=1.9, y=480), vel=0.5, filtro=LUZ, audio=[(V24, 171.0, 0.4, 1.0)]),
            T(V24, 171.4, 171.6, [[171.4, 1.9, 1035, 480], [171.5, 2.6, 1035, 495], [171.6, 2.6, 1035, 495]], vel=0.25, filtro=LUZ, audio=[(V24, 171.4, 0.8, 1.4)]),
            T(V24, 171.62, 176.4, g((171.62, 960), (172.1, 900), (172.6, 960), (176.4, 950)), filtro=LUZ, audio=[(V24, 172.2, 4.78, 1.2)])],
        "subs": [
            (93.7, 94.7, "¿Qué c•ño…?", "😳", V21), (22.15, 22.9, "¡Están detrás!", "😱", V22),
            (9.0, 9.95, "¡Atrás!", "🚨", V22), (39.55, 41.0, "¡Agente abatido!", "🚔", V22), (41.05, 41.65, "¡Mi•••a, j•der!", "🤬", V22),
            (41.7, 42.75, "¡Agente abatido!", "🚨", V22), (163.3, 164.7, "¡Ve por tu cuenta!", "👉", V24), (164.72, 165.6, "¡Oído!", "🫡", V24)]},
    "14_avioneta": {
        "titulo": None,
        "trozos": [
            T(V12, 142.95, 146.3, g((142.95, 960), (146.3, 975), z=1.7, y=620), filtro=L14),
            T(V12, 149.7, 152.05, [[149.7, 1.5, 985, 590], [150.9, 1.5, 985, 590], [150.93, 2.1, 1575, 470, C], [152.05, 2.1, 1575, 470]], filtro=L14),
            T(V12, 164.65, 170.15, [[164.65, 1.45, 990, 580], [167.5, 1.6, 965, 600], [170.15, 2.0, 985, 650]], filtro=L14),
            T(MEMES + "02_willem_dafoe.mp4", 6.0, 7.1, [[6.0, 1.2, 960, 510], [7.1, 1.4, 960, 500]], audio=[(V12, 144.0, 1.1, 0.7)]),
            T(V12, 174.05, 174.2, g((174.05, 1020), (174.2, 1010), z=2.0, y=660), filtro=L14, audio=[(V12, 174.05, 0.15, 1.8)]),
            T(V12, 174.2, 174.641, g((174.2, 1010), (174.3, 990), (174.641, 990), z=2.0, y=620), vel=0.35, filtro=L14, audio=[(V12, 174.2, 1.26, 1.8)]),
            T(V12, 174.66, 175.33, g((174.66, 960), (175.33, 960)), audio=[(V12, 175.46, 0.67, 1.5)]),
            T(V12, 176.13, 177.78, g((176.13, 960), (177.78, 960)), audio=[(V12, 176.13, 1.65, 1.5)])],
        "subs": [],
        "sfx": [(MEMES + "02_willem_dafoe.mp4", 6.0, MEMES + "11_vine_boom.mp3", 0.11)]},
}
for _c in CLIPS.values():      # los golpes de sonido se escriben en segundos del original; montar.py los quiere del clip final
    _s = []
    for _a, _t, _w, _v in _c.get("sfx", []):
        _f = 0.0
        for _tr in _c["trozos"]:
            if _tr["archivo"] == _a and _tr["t0"] <= _t < _tr["t1"]:
                _s.append((_f + (_t - _tr["t0"]) / _tr["vel"], _w, _v))
                break
            _f += (_tr["t1"] - _tr["t0"]) / _tr["vel"]
    _c["sfx"] = _s
