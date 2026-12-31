"""Miniserie de 3 partes «El Jeison despues de pasarte el juego» (Albert, 31 dic; momentos 7, 8, 9, 10, 11 y 13 de la Play).
Sale de plan_miniserie.json, con los cortes ajustados al sonido (espectrograma) y a la hora de los subtítulos del juego.
Se monta con montar.py (ver su cabecera). Los subtítulos son los del propio juego; lo que no se oye no se escribe."""
import os
import subprocess

from montar import C, T, dur

ORIGEN = "C:/Albert/Grabaciones/ps_app"
ENTREGA = "C:/Albert/Reel/entrega_clips_play"
MEMES = "C:/Albert/Grabaciones/memes/bajado/"
V10, V17, V25, V28, V29, V30 = "1a2c8c4a12e57", "1a2c8c9ce1a30", "1a2c8ce48728", "1a2c8d0136275", "1a2c8d0a9e024", "1a2c8d26ce937"
TITULO = "El Jeison despues de\npasarte el juego\nParte "
NOCHE = "hqdn3d=3:2:5:5,eq=gamma=1.9:contrast=1.08:saturation=0.95,colorbalance=rm=-0.03:bm=0.03"     # farolas naranjas: sube la luz y enfría un poco
TARDE = "eq=gamma=1.2:contrast=1.03:saturation=1.05"
OCASO = "eq=gamma=1.4:contrast=1.08:saturation=1.12"


def p(*pts, z=1.4, y=486):          # (s, x) o (s, x, "corte"): ventana y=100-872, sin brújula ni minimapa
    return [[s, z, x, y, *r] for s, x, *r in pts]


def sin_letrero(t0, *cajas):         # (ini, fin, x, y, ancho, alto) del original: borra "L1 CUCHILLO" donde no se puede dejar fuera de la ventana
    return ",".join(f"delogo=x={x}:y={y}:w={w}:h={h}:enable='between(t,{a - t0:.3f},{b - t0:.3f})'" for a, b, x, y, w, h in cajas) + ","


def fabricar():
    """El meme WASTED sobre la muerte del juego (el original es letra sobre negro) y su golpe de sonido. Solo la primera vez."""
    d = os.path.join(ENTREGA, "capas")
    os.makedirs(d, exist_ok=True)
    v, a = os.path.join(d, "meme_wasted.mp4"), os.path.join(d, "meme_wasted.wav")
    if not os.path.exists(v):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "170.3", "-t", "1.5", "-i", f"{ORIGEN}/{V28}.mp4", "-ss", "4", "-t", "0.04", "-i", MEMES + "09_wasted.mp4",
                        "-filter_complex", "[0:v]fps=60,scale=1920:1080,hue=s=0.35,eq=brightness=-0.06,format=gbrp[f];"
                        "[1:v]scale=2300:-2,crop=1920:1080,format=gbrp,loop=-1:1,fps=60,setpts=N/60/TB,colorchannelmixer=rr=1.25,trim=duration=1.5[w];"
                        "[f][w]blend=all_mode=screen:enable='gte(t,0.25)':shortest=1,scale=out_color_matrix=bt709,format=yuv420p[v]", "-map", "[v]", "-an",
                        "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", v], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "3.28", "-t", "2.2", "-i", MEMES + "09_wasted.mp4", "-vn", "-af", "afade=t=out:st=1.2:d=1", "-ar", "48000", a], check=True)
    return v, a


def cuando(trozos, i, mas=0.0):     # segundo del clip en el que empieza el trozo i
    return sum(dur(t) for t in trozos[:i]) + mas


WASTED, WASTED_WAV = fabricar()
KURT, GATO = MEMES + "04_kurt_angle.mp4", MEMES + "05_gato_huh.mp4"

P1 = [
    # puente: tira a los dos por la barandilla
    T(V17, 20.78, 22.7, p((20.78, 960), (21.5, 1000), (22.7, 1010)), filtro=TARDE),
    T(V17, 22.7, 23.3, p((22.7, 1010), (23.3, 1130)), vel=0.5, filtro=TARDE, audio=[(V17, 22.7, 0.6, 1), (V17, 22.1, 0.6, 1)]),
    T(V17, 23.3, 25.3, p((23.3, 1130), (23.8, 1080), (24.3, 960), (25.3, 960)), filtro=TARDE),
    T(V17, 29.75, 31.42, p((29.75, 900), (30.6, 860), (31.42, 820)), filtro=TARDE),
    T(V17, 45.2, 47.3, p((45.2, 800), (46.2, 860), (47.3, 860)), filtro=TARDE, audio=[(V17, 45.2, 2.1, 2)]),
    T(V17, 49.6, 51.1, p((49.6, 860), (51.1, 880)), filtro=TARDE, audio=[(V17, 49.6, 1.5, 2)]),
    T(V17, 51.1, 51.6, p((51.1, 880), (51.6, 900)), vel=0.5, filtro=TARDE, audio=[(V17, 51.1, 1.0, 2)]),
    T(V17, 51.6, 53.15, p((51.6, 900), (52.3, 880), (53.15, 900)), filtro=TARDE, audio=[(V17, 52.1, 0.4, 2), (V17, 52.0, 1.15, 1.7)]),
    # el gigantón
    T(V30, 17.7, 20.35, p((17.7, 850), (20.35, 900), z=1.5, y=420)),
    T(V30, 25.85, 32.62, [[25.85, 1.9, 930, 400], [32.62, 2.35, 960, 390]]),
    T(KURT, 2.6, 3.6, [[2.6, 1.4, 1060, 480], [3.6, 1.65, 1060, 470]], audio=[(V30, 24.6, 1.0, 1)]),
    T(V30, 36.75, 43.98, p((36.75, 960), (38, 940), (39.5, 960), (41.7, 930), (42.4, 850), (43.98, 860), z=1.55, y=440)),
    T(V30, 45.0, 46.95, p((45.0, 960), (46.95, 900), z=1.5, y=450)),
    T(V30, 51.6, 53.75, p((51.6, 980), (53.0, 960), (53.75, 1000), z=1.45, y=470)),
    T(V30, 55.95, 58.3, p((55.95, 960), (58.3, 1050), z=1.45, y=470)),
    T(V30, 64.7, 66.6, p((64.7, 960), (66.6, 960), z=1.4, y=486)),
    # el local; al final la música va seguida desde 149,9, donde ya no habla nadie
    T(V25, 86.32, 88.98, p((86.32, 940), (86.9, 940), (87.3, 960), (88.98, 1000), z=1.75, y=398), audio=[(V25, 86.2, 1.0, 1), (V25, 87.32, 1.66, 1)]),
    T(V25, 90.95, 92.05, p((90.95, 1000), (92.05, 960), z=1.75, y=420)),
    T(V25, 132.62, 135.6, p((132.62, 850), (133.6, 900), (134.2, 760), (135.6, 740)), audio=[(V25, 149.9, 2.98, 1)]),
    T(V25, 148.3, 154.1, [[148.3, 2.1, 640, 500], [149.5, 2.1, 640, 500], [150.7, 1.4, 960, 486], [154.1, 1.4, 960, 486]], audio=[(V25, 152.88, 5.8, 1)]),
    T(V25, 156.6, 159.3, [[156.6, 1.5, 760, 480], [157.6, 1.7, 800, 480], [159.3, 2.4, 860, 470]], audio=[(V25, 158.68, 2.7, 1)]),
]
S1 = [
    (18.0, 20.3, "Tú estabas en el equipo de baloncesto, ¿eh?", "🏀", V30), (26.0, 27.75, "¿Qué c•ño te daba de comer tu madre?", "🍼", V30),
    (28.8, 30.85, "Eso casi ha tenido gracia, ¿eh? ¡Casi, casi!", "😐", V30), (30.9, 32.62, "¿Y no vas a hacer nada, eh?", "🥱", V30),
    (37.0, 38.4, "Qué falta de respeto…", "😤", V30), (39.3, 39.95, "¡¿Qué c•ño?!", "😳", V30),
    (39.98, 41.6, "¡Voy a acabar contigo!", "👊", V30), (41.7, 42.82, "¡Terminarás en el hospital!", "🏥", V30), (42.86, 43.98, "¿Qué sabes hacer, idiota?", "🤨", V30),
    (86.32, 87.2, "¡Tengo papeles!", "📄", V25)]

P2 = [
    T(V28, 128.42, 131.05, [[128.42, 1.45, 850, 470], [131.05, 1.6, 860, 455]], filtro=NOCHE),
    T(V28, 132.25, 135.1, [[132.25, 1.8, 920, 420], [135.1, 1.97, 900, 415]], filtro=NOCHE),         # fuera 1,2 s sin frase, con golpe de zoom
    T(V28, 136.3, 144.15, [[136.3, 1.55, 900, 440], [139.4, 1.55, 900, 440], [141.2, 1.6, 930, 440], [142.4, 1.6, 900, 440], [142.9, 1.7, 880, 400], [143.4, 1.75, 880, 370], [143.9, 1.75, 860, 332], [144.15, 1.75, 850, 330]],
      filtro=sin_letrero(136.3, (141.822, 141.874, 752, 690, 145, 34), (141.874, 141.907, 728, 721, 145, 34), (141.907, 141.945, 702, 760, 152, 34)) + NOCHE),
    T(V28, 151.15, 153.95, p((151.15, 900), (152.4, 900), (153.95, 900), z=1.5, y=470),
      filtro=sin_letrero(151.15, (153.405, 153.442, 500, 677, 168, 34), (153.442, 153.475, 484, 740, 152, 36), (153.475, 153.512, 436, 803, 158, 38)) + NOCHE),
    T(V28, 159.1, 161.65, p((159.1, 960), (161.65, 900), z=1.45, y=480), filtro=NOCHE),
    T(V28, 167.2, 170.3, p((167.2, 960), (168.3, 1000), (169.4, 1050), (169.9, 1050), (169.95, 1000, C), (170.3, 1000), z=1.4, y=486), filtro=NOCHE),
    T(WASTED, 0, 1.45, [[0, 1.4, 960, 520], [1.45, 1.5, 960, 530]], audio=[(V28, 170.3, 1.45, 1)]),
    T(V29, 56.68, 58.1, p((56.68, 760), (58.1, 760), z=1.4, y=400)),
    T(V29, 106.1, 108.05, p((106.1, 1590), (107.3, 1560), (108.05, 1540), z=2.2, y=520), filtro=TARDE),
    T(V29, 113.38, 125.72, [[113.38, 1.5, 960, 470], [117.0, 1.5, 960, 470], [121.8, 1.8, 940, 480], [122.4, 1.6, 940, 470], [123.4, 1.5, 880, 470], [124.0, 1.5, 1000, 470], [125.72, 1.5, 960, 470]], filtro=TARDE),
    T(V29, 130.7, 132.3, p((130.7, 900), (132.3, 880), z=1.45, y=480)),
    T(V29, 134.55, 136.38, p((134.55, 1000), (136.38, 960), z=1.45, y=480), filtro=TARDE),
    T(V29, 144.75, 148.55, p((144.75, 1000), (146.2, 900), (148.55, 800), z=1.45, y=470), filtro=TARDE),
    T(V29, 159.4, 165.9, [[159.4, 1.45, 960, 480], [161.2, 1.45, 900, 480], [162.0, 1.7, 940, 400], [162.8, 1.93, 980, 370], [164.2, 1.93, 980, 365], [164.6, 1.95, 980, 325], [165.6, 1.95, 980, 325], [165.9, 1.9, 965, 345]], filtro=TARDE),
]
S2 = [
    (128.5, 130.9, "Camina, gilip•llas. Venga.", "😠", V28), (132.3, 133.7, "Pues no sé, me lo paso bien.", "🤷", V28), (133.85, 135.1, "Se te acaba el tiempo.", "⏳", V28),
    (136.85, 139.1, "¿Crees que me gusta este vertedero? ¿Ahora qué?", "🗑️", V28), (139.9, 140.85, "Mira, que le den…", "🙄", V28), (142.7, 144.2, "Necesito ayuda ya.", "📞", V28),
    (159.5, 161.6, "Te voy a matar, j•der.", "💀", V28), (106.25, 107.95, "¿Tú sabes dónde te has metido?", "📍", V29),
    (113.5, 114.75, "¡Vete a la mi•••a!", "🖕", V29), (115.0, 116.75, "¿No querías movida? Pues eso.", "😤", V29),
    (117.25, 119.0, "Tú lo has querido, caramierda.", "👊", V29), (119.5, 121.75, "El jambo este se va a cagar encima.", "💩", V29),
    (123.25, 124.1, "¡Tranqui! J•der.", "😰", V29), (124.15, 125.6, "¡Ey, para ya, j•der!", "🛑", V29), (146.75, 148.4, "¿Todavía quieres seguir?", "😏", V29),
    (160.1, 165.95, "¡Por Dios, que la violencia no es la respuesta!", "🕊️", V29)]

P3 = [
    # momento 13: de pecho para arriba siempre
    T(V30, 127.98, 130.55, p((127.98, 930), (130.55, 900), z=2.15, y=360)),
    T(V30, 136.05, 139.6, [[136.05, 2.1, 930, 345], [137.4, 2.1, 930, 340], [137.8, 2.2, 830, 290], [138.45, 2.2, 810, 290], [138.8, 2.1, 850, 335], [139.6, 2.1, 850, 345]]),
    T(V30, 140.45, 143.1, p((140.45, 690), (143.1, 680), z=2.5, y=368)),
    T(V30, 146.9, 148.1, p((146.9, 1000), (148.1, 990), z=2.3, y=385)),
    T(V30, 148.95, 150.1, p((148.95, 970), (150.1, 960), z=2.3, y=385)),
    T(V30, 160.2, 162.9, p((160.2, 960), (162.9, 900), z=2.0, y=410)),
    T(V30, 162.9, 163.4, p((162.9, 900), (163.4, 800), z=2.0, y=430), vel=0.5, audio=[(V30, 162.9, 1.0, 1)]),
    T(V30, 163.4, 166.3, [[163.4, 2.0, 800, 440], [164.2, 2.1, 720, 600], [165.4, 2.1, 720, 580], [166.3, 2.1, 780, 480]], audio=[(V30, 163.9, 2.9, 1)]),
    T(GATO, 0.4, 1.4, [[0.4, 1.4, 820, 540], [1.4, 1.6, 820, 520]], audio=[(GATO, 0.4, 1.0, 0.75)]),
    T(V30, 168.5, 170.2, p((168.5, 940), (169.6, 920), (170.2, 830), z=2.3, y=340)),       # y gana Jason
    T(V30, 170.2, 170.5, [[170.2, 2.3, 830, 340], [170.35, 2.0, 900, 370], [170.5, 2.0, 900, 370]], vel=0.5, audio=[(V30, 170.2, 0.6, 1)]),
    T(V30, 170.5, 171.05, [[170.5, 2.0, 900, 370], [170.8, 2.0, 880, 400], [171.05, 2.0, 870, 400]], audio=[(V30, 170.8, 0.55, 1)]),
    # momento 9: el Conch King
    T(V10, 97.75, 99.65, p((97.75, 900), (98.6, 960), (99.65, 900), z=1.45, y=470), filtro=OCASO),
    T(V10, 100.4, 103.15, p((100.4, 800), (101.4, 800), (103.15, 880), z=1.45, y=470), filtro=OCASO),
    T(V10, 104.5, 105.82, p((104.5, 900), (105.82, 900), z=1.75, y=450), filtro=OCASO),
    T(V10, 108.85, 113.78, p((108.85, 800), (110.9, 800), (112.0, 720), (112.9, 850), (113.78, 800), z=1.45, y=470), filtro=OCASO),
    T(V10, 118.95, 122.5, p((118.95, 900), (122.5, 900), z=1.45, y=480), filtro=OCASO),
    T(V10, 128.75, 131.57, p((128.75, 850), (130.7, 850), (131.0, 1040), (131.57, 1170), z=1.6, y=388),
      filtro=sin_letrero(128.75, (129.12, 129.208, 832, 626, 145, 42), (129.208, 129.242, 832, 658, 148, 36), (129.242, 129.275, 830, 691, 152, 36), (129.275, 129.309, 824, 716, 152, 36)) + OCASO),
    # seguido: le pega, la cámara gira hacia 135,9 y el de rayas acaba en el suelo
    T(V10, 134.6, 137.04, [[134.6, 1.6, 900, 434], [134.8, 1.6, 900, 434], [135.0, 1.6, 1000, 434], [135.35, 1.6, 1190, 520], [135.55, 1.6, 1160, 520], [135.75, 1.6, 880, 500], [135.95, 1.6, 750, 375],
                           [136.2, 1.55, 870, 430], [136.5, 1.5, 920, 590], [136.75, 1.5, 920, 640], [137.04, 1.5, 1000, 640]],
      filtro=sin_letrero(134.6, (134.86, 134.91, 1248, 770, 155, 38), (134.91, 134.942, 1250, 758, 155, 38), (134.942, 134.975, 1238, 745, 155, 38), (134.975, 135.045, 1218, 712, 160, 56),
                         (135.51, 135.63, 948, 636, 172, 38), (135.63, 135.73, 945, 632, 165, 36), (135.73, 135.84, 922, 622, 165, 38)) + OCASO),
    T(V10, 144.25, 146.75, p((144.25, 960), (146.75, 960)), filtro=OCASO),
    T(V10, 156.6, 159.95, p((156.6, 800), (158.6, 760), (159.95, 900), z=1.55, y=440), filtro=OCASO),
    T(V10, 166.7, 168.18, p((166.7, 900), (168.18, 860)), filtro=OCASO),
    T(V10, 169.3, 171.5, p((169.3, 860), (169.7, 860), (170.5, 960), (171.3, 900), (171.5, 910)), filtro=OCASO),
]
S3 = [
    (128.05, 129.33, "Lo que faltaba.", "🙄", V30), (129.36, 130.55, "¡Vuelve a decir eso, venga!", "😡", V30),
    (136.15, 137.65, "Si quieres ver lo chunga que soy,", "😤", V30), (137.7, 139.5, "ya puedes ir preparándote…", "👊", V30),
    (140.55, 141.75, "Vienes aquí de macarra…", "😒", V30), (141.78, 143.1, "¿Pero tú quién c•ño te crees?", "🤨", V30),
    (147.0, 148.1, "¡A la mi•••a con esto!", "💢", V30), (164.0, 166.3, "Uy, ni hablar… Vámonos. ¡Deprisa!", "🏃", V30),
    (97.95, 99.5, "Ey, qué asco dais.", "🤮", V10), (100.5, 103.1, "Ey, ¿cómo dices? ¿No vas a retirarlo?", "😳", V10), (104.6, 105.8, "Me suda la p•lla quién seas.", "🥱", V10),
    (108.95, 110.5, "Has metido la pata hasta el fondo.", "🫠", V10), (112.6, 113.78, "Pues nos damos, j•der.", "👊", V10),
    (128.95, 131.57, "¿Hola, policía? ¡Sí, necesito ayuda aquí!", "📞", V10), (144.35, 146.25, "¡Quítame las p•tas manos de encima!", "✋", V10),
    (156.85, 159.6, "Déjanos en paz, ¡no nos andamos con tonterías!", "🙏", V10)]

CLIPS = {
    "jeison_parte1": {"titulo": TITULO + "1", "trozos": P1, "subs": S1},
    "jeison_parte2": {"titulo": TITULO + "2", "trozos": P2, "subs": S2, "sfx": [(cuando(P2, 6, 0.2), WASTED_WAV, 0.5)], "limite": 0.72},
    "jeison_parte3": {"titulo": TITULO + "3", "trozos": P3, "subs": S3},
}
