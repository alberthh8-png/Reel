"""Clips 1, 3, 4 y 5 de la Play, aprobados por Albert el 31 dic. Se montan con montar.py (ver su cabecera).
Los subtítulos son el texto en español del propio juego; los tiempos, de Scribe sobre el audio original en inglés."""
from montar import C, LUZ, T

ORIGEN = "C:/Albert/Grabaciones/ps_app"
ENTREGA = "C:/Albert/Reel/entrega_clips_play"
V20, V05, V27, V13 = "1a2c8cb018c40", "1a2c8beff9a64", "1a2c8cf60d474", "1a2c8c6a4e064"
Z, Y = 1.317, 470          # ventana y=60-880: sin subtítulos del juego ni minimapa
Zc, Yc = 1.22, 505         # cinemática con 1 línea: y=62-947
SOMBRA = "eq=gamma=1.3:saturation=1.06"
LUNA = "hqdn3d=2:1.5:4:4,eq=gamma=1.4:contrast=1.04:saturation=1.1"      # interior del coche, a contraluz


def g(*p):                 # puntos (s, x) con el zoom normal de juego
    return [[s, Z, x, Y, *r] for s, x, *r in p]


def g1(*p):                # más cerrado: la brújula llega a y≈70 y, si hay objetivo, los metros ("432 m") a y≈95
    return [[s, 1.4, x, 486, *r] for s, x, *r in p]


def g2(*p):                # sin objetivo en la brújula
    return [[s, 1.36, x, 477, *r] for s, x, *r in p]


def cc(*p):                # puntos (s, x) en cinemática
    return [[s, Zc, x, Yc, *r] for s, x, *r in p]


CLIPS = {
    "01_coche_secuestra": {
        "titulo": None,
        "trozos": [
            T(V20, 107.3, 150.7, g1((107.3, 860), (108.2, 980), (111.8, 985), (113.2, 985), (114.8, 1000), (116.2, 985), (117.8, 990), (119.2, 1100), (120.8, 1020),
                                   (122.2, 990), (125.2, 950), (128.2, 990), (132.8, 1040), (134.2, 990), (141.8, 1020), (144.8, 900), (146.0, 760), (147.0, 760),
                                   (147.8, 780), (149.2, 860), (150.7, 870))),
            T(V20, 160.65, 164.45, [[160.65, 1.5, 800, 480], [162.8, 1.5, 800, 480], [163.5, 1.6, 860, 480], [164.45, 1.6, 860, 480]]),
            T(V20, 165.2, 173.25, [[165.2, 1.4, 760, 486], [166.5, 1.4, 760, 486], [168, 1.4, 700, 486], [172, 1.4, 700, 486], [173.25, 1.4, 860, 486]]),
            T(V20, 173.25, 174.05, [[173.25, 1.4, 900, 486], [173.4, 1.7, 1230, 430], [173.6, 2.6, 1070, 330], [174.05, 3.0, 1085, 310]], vel=0.35),
            T(V20, 174.05, 175.05, [[174.05, 1.4, 760, 486], [175.05, 1.4, 740, 486]], audio=[(V20, 175.55, 1.0, 1.0)])],
        "subs": [
            (109.32, 110.45, "Robo detectado.", "🚨"), (110.45, 113.05, "Autonomía de Navegación Optimizada activada.", "🤖"),
            (113.08, 114.95, "Siéntese y disfrute de la experiencia A.N.O.", "🍑"), (114.95, 116.6, "Venga ya, ¿en serio?", "🤨"),
            (116.75, 119.9, "Lo siento. Puertas y ventanas cerradas por seguridad.", "🔒"),
            (120.1, 121.6, "Permanezca sentado.", "🪑"), (121.65, 122.95, "¡Desbloquea el p•to volante!", "🤬"),
            (122.95, 124.4, "Se ha informado a las autoridades.", "🚔"), (124.4, 126.1, "Abróchese el cinturón durante el viaje", "💺"),
            (126.1, 127.7, "al punto de encuentro.", "📍"), (128.0, 129.1, "Lo siento.", "🤖"),
            (129.2, 132.95, "Se ha desactivado el control manual por su seguridad.", "🙃"),
            (133.15, 135.1, "Le ruego que no toque el volante", "☝️"), (135.1, 137.2, "mientras el protocolo antirrobo esté activado.", "🚫"),
            (137.44, 140.4, "El uso de la fuerza puede dañar el tejido.", "😌"), (140.55, 143.3, "¡Su p•ta madre! ¡Qué mi•••a, j•der!", "🤬"),
            (145.9, 147.6, "Permanezca en la zona.", "🤖"), (147.85, 150.7, "La policía llegará en breve.", "🚓"),
            (163.7, 166.3, "Mantenga la calma.", "🔥"), (167.0, 169.0, "Mantenga la calma.", "🔥😌"), (171.15, 172.3, "¡Que alguien pida ayuda!", "🆘")]},
    "03_buen_amigo": {
        "titulo": "Cuando por fin tienes un buen amigo en GTA 6",
        "trozos": [
            T(V05, 21.55, 25.3, g1((21.55, 960), (25.3, 960)), filtro=LUZ),
            T(V05, 29.6, 33.6, [[29.6, Z, 860, Y], [31.9, Z, 860, Y], [31.93, Z, 900, Y, C], [33.6, Z, 900, Y]], filtro=LUZ),
            T(V05, 52.6, 60.1, [[52.6, 1.53, 685, 490], [55, 1.53, 685, 490], [59, 1.53, 675, 490], [60.1, 1.53, 675, 490]], filtro=LUZ),
            T(V05, 61.7, 66.45, cc((61.7, 1000), (63.2, 1000), (63.22, 990, C), (66.45, 990)), filtro=LUZ),
            T(V05, 69.3, 76.95, cc((69.3, 860), (71.0, 820), (71.02, 840, C), (76.95, 840)), filtro=LUZ),
            T(V05, 77.55, 87.4, cc((77.55, 1060), (81.2, 1060), (81.23, 1060, C), (84.3, 1080), (85.5, 1200), (87.4, 1200)), filtro=LUZ),
            T(V05, 87.45, 91.7, cc((87.45, 880), (90.35, 880), (90.37, 1050, C), (91.7, 1050)), filtro=LUZ),
            T(V05, 93.4, 95.45, cc((93.4, 1080), (95.45, 1080)), filtro=LUZ),
            T(V05, 96.2, 99.95, cc((96.2, 1030), (99.95, 1030)), filtro=LUZ),
            T(V05, 118.6, 121.6, cc((118.6, 960), (121.6, 900)), filtro=LUZ),
            T(V05, 122.4, 125.78, cc((122.4, 1130), (125.78, 1130)), filtro=LUZ),
            T(V05, 131.9, 134.0, cc((131.9, 1130), (134.0, 1130)), filtro=LUZ),
            T(V05, 134.45, 136.95, g((134.45, 1130), (134.9, 1130), (135.6, 960), (136.95, 960)), filtro=LUZ),
            T(V05, 139.9, 148.2, g((139.9, 850), (143.0, 850), (144.5, 800), (148.2, 760)), filtro=LUZ)],
        "subs": [
            (21.6, 23.45, "Hostia p•ta… ¡Yago!", "😱"), (23.9, 25.3, "¡Jason! ¡Estoy aquí!", "🆘"), (31.5, 33.6, "Ayúdame a salir, tío.", "🙏"),
            (52.75, 54.65, "Escúchame, Jason. Te tengo que contar una cosa.", "😟"), (54.7, 56.2, "Espera, j•der, déjame…", "😤"),
            (56.25, 57.2, "Para. Escúchame.", "✋"), (57.25, 58.7, "J•der, esta p•ta mi•••a…", "😤"), (58.75, 60.1, "Jason, soy madero.", "👮"),
            (62.0, 63.2, "¿Qué?", "😳"), (64.0, 66.45, "Tenía que arrestar a todo dios, tú incluido.", "🚔"),
            (69.55, 70.95, "¿Qué c•ño me estás contando, tío?", "🤯"), (71.05, 72.9, "Jugársela a los demás me daba igual,", "🤷"),
            (72.9, 74.6, "porque eran unos p•tos gilip•llas,", "🖕"), (75.2, 76.95, "pero no podía jugártela a ti.", "🥺"),
            (77.65, 79.2, "Cuando me enviaron de infiltrado,", "🕵️"), (79.4, 81.2, "me prepararon para un montón de mi•••a…", "💩"),
            (82.0, 85.2, "Pero… no para conocer a un hermano,", "🫂"), (86.1, 87.4, "ni para enamorarme de él…", "❤️"),
            (87.8, 89.9, "Ay, la hostia, pero ¿qué estás diciendo?", "😳"), (90.4, 91.7, "Te quiero, tío.", "🥹"),
            (93.5, 95.45, "Lo hemos pasado bastante bien, ¿no?", "🥲"), (96.35, 99.95, "La vida pasa muy rápido… a 150 km/h.", "🚗💨"),
            (118.75, 121.5, "Coge el dinero y llévate mi coche…", "💰🚗"), (122.5, 124.4, "Si ganas aunque sea una carrera con él,", "🏁"), (124.4, 125.75, "quizá me perdones.", "🥺"),
            (132.0, 133.95, "Sí… Bueno, al menos lo pasamos bien, ¿no?", "🥲"), (134.55, 136.9, "¡Nunca te olvidaré, Jason!", "😭"),
            (144.2, 146.4, "¡J•der! ¡No!", "💔")]},
    "04_pasajero": {
        "titulo": "Creo que no le gusto mucho secuestrarme?",
        "trozos": [
            T(V27, 42.02, 43.56, g2((42.02, 850), (43.56, 850))),
            T(V27, 43.61, 48.4, [[43.61, 1.8, 1070, 370], [48.4, 1.8, 1070, 370]], filtro=LUNA),
            T(V27, 53.7, 67.6, g2((53.7, 930), (57, 960), (59, 960), (62.55, 960), (62.58, 960, C), (67.6, 960))),
            T(V27, 72.35, 76.5, g2((72.35, 960), (76.5, 980))),
            T(V27, 78.6, 82.4, g2((78.6, 1000), (80, 960), (81, 900), (82.4, 900))),
            T(V27, 102.9, 108.0, g1((102.9, 1026), (105, 940), (107, 920), (108.0, 950)), filtro=LUZ),
            T(V27, 128.85, 133.6, g1((128.85, 960), (130, 960), (130.9, 1000), (133.6, 960)), filtro=SOMBRA),
            T(V27, 142.65, 162.6, [[142.65, 1.8, 1000, 370], [147.9, 1.8, 1000, 370], [148.4, 2.3, 1080, 340], [150.7, 2.3, 1080, 340], [151.2, 1.8, 1000, 370],
                                   [162.6, 1.8, 1000, 370]], filtro=LUNA),
            T(V27, 163.75, 167.6, g2((163.75, 850), (167.6, 850)), filtro=SOMBRA)],
        "subs": [
            (42.0, 43.05, "¡Que te muevas, imbécil!", "😠"), (43.05, 43.7, "¿Qué coj•••s?", "😳"), (43.7, 45.2, "Cálmate y conduce.", "😎"),
            (45.5, 46.35, "¿Y tú quién eres?", "🤨"), (46.4, 48.4, "Mantén la calma y conduce.", "😎"),
            (53.75, 55.2, "Oye, tranquilízate, tío.", "✋"), (55.8, 57.95, "Yo que tú me callaría la boca.", "🤐"), (58.3, 59.4, "Buen chico…", "🐶"),
            (59.6, 60.6, "¿Cómo te llamas?", "🤔"), (60.7, 61.9, "Jason…", "😒"), (62.1, 65.3, "Jason. Necesito un poco de tu tiempo.", "⏱️"),
            (65.5, 67.6, "Tranquilo, no tardaremos mucho.", "😏"), (72.35, 74.5, "Vale, sáltate un semáforo en rojo a toda velocidad.", "🚦"),
            (74.5, 76.5, "Cualquier semáforo en rojo. Vamos.", "🔴"), (79.3, 82.3, "Vale, eso es. No ha sido tan difícil, ¿no?", "👏😏"),
            (104.95, 106.3, "Para de llamar la atención.", "🤦"), (106.85, 107.55, "Pche, imbécil.", "🙄"),
            (128.95, 131.0, "Ya casi estamos. Primera a la izquierda.", "⬅️"),
            (131.1, 132.75, "Te lo has pasado, inútil.", "🤬"), (132.8, 133.6, "Vuelve.", "🔙"),
            (142.7, 143.85, "Este es el tema:", "☝️"), (143.85, 146.0, "este coche sale en todas las cámaras de tráfico", "📹"), (146.0, 147.9, "de los últimos ocho kilómetros,", "🛣️"),
            (148.0, 150.9, "con tu cara en primer plano.", "📸😳"), (151.1, 155.8, "En un par de minutos, esto se llenará de polis.", "🚓🚓"),
            (156.6, 158.6, "Y no será por una infracción de tráfico.", "😈"), (158.65, 160.6, "Lo dices como si tuviera que largarme de aquí.", "😰"),
            (161.1, 162.6, "Gracias por el viaje.", "👋😎")]},
    "05_chimpance": {
        "titulo": "No se a que programador le toco hacer esta escena XD",
        "trozos": [
            T(V13, 76.3, 83.6, cc((76.3, 780), (77.6, 800), (78.5, 950), (79.6, 950), (81, 760), (83, 830), (83.6, 830)), filtro=LUZ),
            T(V13, 88.6, 95.65, cc((88.6, 900), (90, 950), (91.5, 1000), (93.5, 1040), (94.6, 860), (95.65, 800)), filtro=LUZ),
            T(V13, 108.4, 111.9, cc((108.4, 850), (111.9, 850)), filtro=LUZ),
            T(V13, 118.1, 128.65, cc((118.1, 1000), (119.75, 1000), (119.8, 930, C), (123, 930), (125, 980), (128.65, 970)), filtro=LUZ),
            T(V13, 128.7, 129.9, cc((128.7, 1060), (129.9, 1060)), filtro=LUZ),
            T(V13, 131.9, 133.35, cc((131.9, 1080), (133.35, 1080)), filtro=LUZ),
            T(V13, 134.4, 146.35, cc((134.4, 930), (136.1, 930), (136.15, 900, C), (139.7, 900), (139.75, 930, C), (141.5, 930), (141.52, 950, C), (142.7, 950),
                                     (142.77, 950, C), (144, 950), (145, 900), (146.35, 900)), filtro=LUZ),
            T(V13, 146.9, 148.05, cc((146.9, 880), (148.05, 880)), filtro=LUZ),
            T(V13, 151.6, 172.6, [[151.6, Zc, 1050, Yc], [153, Zc, 1200, Yc], [155.25, Zc, 1200, Yc], [155.27, Zc, 1080, Yc, C], [158.55, Zc, 1080, Yc],
                                  [158.58, Z, 900, Y, C], [161, Z, 950, Y], [163, Z, 850, Y], [163.8, Z, 850, Y], [163.85, Z, 1060, Y, C], [165.1, Z, 1060, Y],
                                  [165.15, Z, 850, Y, C], [167.7, Z, 850, Y], [167.75, Z, 1090, Y, C], [170.6, Z, 1090, Y], [170.65, Z, 1150, Y, C],
                                  [172.6, Z, 1000, Y]], filtro=LUZ,
              audio=[(V13, 151.6, 20.3, 1.0), (V13, 163.0, 0.7, 1.0)])],
        "subs": [
            (76.7, 78.85, "¿Qué c•ño estáis haciendo con ese chimpancé?", "🐒"), (78.9, 80.6, "¡Pero míralo, Jeremy!", "😍"), (80.8, 83.4, "¡No deja de bailar el floss!", "🕺"),
            (88.7, 90.4, "Necesito ponerme a su altura.", "🧘"), (90.85, 92.55, "Hablar con él como el animal", "🐒"), (92.55, 94.25, "inteligente y profundo que es.", "🧠"),
            (94.35, 95.65, "Y-ya se le pasará.", "🤞"), (108.45, 110.9, "Eres Clive, ¿no? Sí…", "🐵"), (111.0, 111.9, "Ya puedes salir.", "🚪"),
            (118.9, 119.75, "Guau.", "🤩"), (120.8, 122.2, "Vale…", "😅"), (122.8, 124.1, "No, no, no.", "✋"),
            (124.1, 126.35, "O-oye, mira, ya no hace falta que hagas eso, Clive.", "🕺"), (126.45, 128.2, "Venga, s-s-se acabó.", "🛑"),
            (128.3, 129.7, "¡Basta ya!", "😡"), (132.0, 133.35, "¡No! ¡Ya vale!", "😤"), (134.5, 135.9, "Tú.", "👉🐒"), (136.6, 138.2, "Listo.", "🧠"),
            (138.4, 139.7, "Como yo.", "😌"), (142.2, 144.6, "J•der, tío. ¡Te lo he dicho!", "🤯"), (144.6, 146.3, "¡Es un genio!", "🎓🐵"),
            (147.0, 148.05, "¿Qué está haciendo?", "🤨"), (151.6, 153.75, "Oh, no, debe de estar teniendo una pequeña…", "😬"),
            (153.75, 155.4, "crisis de identidad.", "🐵❓"), (156.0, 157.5, "Esto, no creo que…", "😟"),
            (157.55, 160.3, "S-sé que… ser libre es un gran cambio,", "🕊️"), (160.4, 163.0, "pero ahora puedes hacer lo que quieras.", "😇"),
            (164.6, 168.2, "Ay, ay, ¡ay, Dios!", "😱"), (169.6, 170.8, "¡Ah, mis ojos!", "👀🩸"),
            (170.9, 172.6, "Pero ¿qué…? ¿Qué c•ño hacemos ahora?", "😳")]},
}
