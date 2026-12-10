"""Clip "¿ROCKSTAR?" (v1-v2: "ESTO ES LO QUE ME PASA CUANDO ESTOY JUGANDO SOLO") (grabación de solo gameplay del 9 dic, c_22-16-12.mkv).
Idea de Albert (10 dic): el avión comercial que había robado se queda colgado en el aire; coge una avioneta, se acerca,
se tira en paracaídas para quedarse encima, aterriza en el morro del avión ya caído y, al llegar a la pista, el avión
ha desaparecido de la nada. Sin su voz ni cámara: sonido del juego en estéreo + efectos famosos (rayada de disco,
"¿eh?", vine boom), sin narrador (Albert: "de momento no le pondremos ninguna frase").

Ejecutar en el directorio de trabajo (con raw/c_22-16-12.mkv un nivel por encima):
   python3 RUTA/preparar_avion.py            -> fotogramas, wav y cfg.json
   python3 albertesonrrei/compilacion.py --dir . --salida salida --config cfg.json
   python3 RUTA/preparar_avion.py audio      -> audio estéreo (juego + efectos) y clip final con -c:v copy"""
import json, os, subprocess, sys
import numpy as np

SRC = "../raw/c_22-16-12.mkv"
SFX = "sfx"   # boom.wav, scratch.wav, huh.wav (ElevenLabs /v1/sound-generation)


def M(id_, s0, s1, cx, **extra):
    sf = round(s0 - 0.2, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras="vacio.json", stt=0.0, s0=s0, s1=s1, graves=[], stickers=[], zooms=[], sin_cam=True,
             crop_x=[[s0, cx]])
    m.update(extra)
    if not os.path.isdir(m["frames"]):
        os.makedirs(m["frames"])
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-i", SRC, "-t", f"{s1 - sf + 0.6:.2f}",
                        "-vf", "scale=1280:720:flags=lanczos,fps=60", "-q:v", "2", m["frames"] + "/f_%05d.jpg"], check=True)
    if not os.path.exists(m["wav"]):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf - 1:.3f}", "-i", SRC, "-t", f"{s1 - sf + 3:.2f}",
                        "-map", "0:a:0", "-vn", "-ac", "2", "-ar", "48000", m["wav"]], check=True)
    return m


# "?" encima del avión colgado en el aire mientras va en la avioneta (Albert, v4): posición del avión en el 1280x720
# original cada 0,5 s (segundo del vídeo, x, y), leída a mano en mosaicos con rejilla
AVION_AIRE = [(4167.0, 600, 401), (4167.5, 566, 414), (4168.0, 526, 393), (4168.5, 516, 372), (4169.0, 518, 347),
              (4169.5, 554, 304), (4170.0, 558, 306), (4170.5, 592, 313), (4171.0, 621, 313), (4171.5, 663, 355),
              (4172.0, 619, 353), (4172.5, 568, 353), (4173.0, 537, 342), (4173.5, 528, 213), (4174.0, 632, 228)]


def momentos():
    # v2 (10 dic, Albert: "hazlo más largo, desde que voy conduciendo el propio avión hasta que me tiro y sin tanto
    # corte, dejando los cachos largos"). La v1 (14,4 s) eran 6 cortes de 1,4-3,4 s desde 4172.
    return [
        # pilotando el avión comercial: los cazas al lado, el giro loco y "Motor dañado"
        # v3 (10 dic): empieza 2,7 s antes, con el caza pegado al avión (Albert: "empezar el clip un poco antes")
        M("a0", 4047.8, 4069.35, 640, alejar=1.2),
        # se tira (el fundido a negro de 4069.4-4069.6 fuera): sale junto a la cola y abre el paracaídas
        M("a1", 4069.65, 4076.0, 640, alejar=1.2),
        # coge la avioneta del hangar
        M("a2", 4104.3, 4107.5, 640, ganancia=3.0),
        # tramo largo seguido: vuela hacia el avión colgado en el aire, casi lo roza, se tira, abre el paracaídas, el avión
        # cae en vertical a su lado, aterriza ENCIMA del morro, lo pierde de vista y se estampa contra el hangar
        # (v3, Albert: "que se vea bien cuando pierdo de repente el avión de vista… me estrello contra un edificio")
        # v5 (Albert): zoom hacia el avión estático en el aire mientras va en la avioneta ("zoom_sigue" lo sigue)
        M("a3", 4166.0, 4212.6, 640, alejar=1.2, ganancia=1.0,
          crop_x=[[4166, 640], [4172, 620], [4176, 640], [4178, 680], [4185, 640], [4193, 700], [4207.6, 700],
                  [4208.6, 640]],
          zoom_sigue=[{"puntos": [[t, x, y - 45] for t, x, y in AVION_AIRE], "zoom": 2.0, "rampa": 0.8}]),
        # llega a la pista… y el avión ya no está
        M("a5", 4217.2, 4219.6, 540, zooms=[4218.1], ganancia=5.0,
          stickers=[dict(tipo="texto", s=4218.1, hasta=4219.6, lineas=["¿¿Y EL AVIÓN??"])]),
        # v3 (Albert): "ahí ya sí que pones la parte viral": se para la imagen en la pista vacía y parpadean la silueta
        # discontinua del avión donde debería estar y una "?" encima de Jason, con sonido de misterio tipo Expediente X
        # (overlay en audio()). Fuera el trozo de su cara con el vine boom (v1-v2), para acabar con lo viral.
        M("a7", 4219.6, 4222.6, 540, congelar=4219.6, ganancia=0.0),
    ]


def discontinua(d, pts, color, ancho, raya=26, hueco=14):
    """Línea discontinua por una lista de puntos."""
    import math
    resto, pinta = raya, True
    for (xa, ya), (xb, yb) in zip(pts, pts[1:]):
        seg = math.hypot(xb - xa, yb - ya)
        t = 0.0
        while t < seg:
            paso = min(resto, seg - t)
            if pinta:
                k0, k1 = t / seg, (t + paso) / seg
                d.line([(xa + (xb - xa) * k0, ya + (yb - ya) * k0), (xa + (xb - xa) * k1, ya + (yb - ya) * k1)],
                       fill=color, width=ancho)
            t += paso
            resto -= paso
            if resto <= 1e-6:
                pinta = not pinta
                resto = raya if pinta else hueco


def interrogacion(tam, angulo=-8):
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    from PIL import Image
    from compilacion import texto_con_estilo, fuente, AMARILLO, OSCURO
    q = texto_con_estilo("?", fuente(tam), AMARILLO + (255,), borde=max(8, tam // 18), color_borde=OSCURO)
    return q.rotate(angulo, expand=True, resample=Image.BICUBIC)


def silueta(fotograma, salida="silueta.png", salida_q="interrogacion.png", salida_q2="interrogacion_avion.png"):
    """v4 (Albert: "una silueta grande, pero del avión visto de frente… que se alargue todo el plano"): avión comercial
    de frente a todo el ancho, discontinuo, sobre la pista vacía y POR DETRÁS de Jason (se le recorta con GrabCut en el
    fotograma congelado). Coordenadas del vídeo final 1080x1920. También la "?" de encima de Jason y la del avión."""
    import math
    import cv2
    from PIL import Image, ImageDraw, ImageFilter
    cx, dy = 540, -237   # dy: ruedas en la pista justo delante del bosque (y≈905) y el resto por encima de los árboles

    def circulo(x, y, r, n=48):
        return [(x + r * math.cos(2 * math.pi * k / n), y + r * math.sin(2 * math.pi * k / n)) for k in range(n + 1)]

    def espejo(pts):
        return [(2 * cx - x, y) for x, y in pts]

    ala = [(462, 935), (22, 858), (22, 876), (470, 968), (462, 935)]
    winglet = [(22, 858), (12, 795), (26, 795), (34, 862)]
    estab = [(522, 822), (330, 790), (328, 804), (522, 840)]
    piezas = [circulo(cx, 900, 96), circulo(cx, 900, 60),                       # fuselaje y parabrisas/morro
              [(530, 806), (535, 596), (545, 596), (550, 806)],                   # deriva
              [(cx, 1000), (cx, 1108)], circulo(cx, 1122, 16),                    # tren delantero
              ]
    for lado in (lambda p: p, espejo):
        piezas += [lado(ala), lado(winglet), lado(estab),
                   lado(circulo(cx - 250, 990, 56)), lado(circulo(cx - 250, 990, 30)),   # motor y ventilador
                   lado([(cx - 112, 962), (cx - 112, 1108)]),                            # tren principal
                   lado([(cx - 134, 1108), (cx - 134, 1142), (cx - 90, 1142), (cx - 90, 1108), (cx - 134, 1108)])]
    piezas = [[(x, y + dy) for x, y in pts] for pts in piezas]
    img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    fantasma = Image.new("RGBA", img.size, (0, 0, 0, 0))   # relleno blanco muy suave: se lee como un avión "fantasma"
    df = ImageDraw.Draw(fantasma)
    for pts in piezas:
        if len(pts) > 3:
            df.polygon(pts, fill=(255, 255, 255, 55))
    img.alpha_composite(fantasma)
    for color, ancho in (((0, 0, 0, 200), 19), ((255, 255, 255, 255), 11)):
        capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        for pts in piezas:
            discontinua(d, pts, color, ancho)
        if ancho > 11:
            capa = capa.filter(ImageFilter.GaussianBlur(2))
        img.alpha_composite(capa)
    # Jason por delante: GrabCut dentro de su recuadro y se borra la silueta donde está él
    fr = cv2.imread(fotograma)
    mask = np.zeros(fr.shape[:2], np.uint8)
    bgd, fgd = np.zeros((1, 65), np.float64), np.zeros((1, 65), np.float64)
    cv2.grabCut(fr, mask, (250, 760, 400, 900), bgd, fgd, 6, cv2.GC_INIT_WITH_RECT)
    jason = np.where((mask == cv2.GC_FGD) | (mask == cv2.GC_PR_FGD), 255, 0).astype(np.uint8)
    jason = cv2.morphologyEx(jason, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8))
    jason = cv2.GaussianBlur(cv2.dilate(jason, np.ones((5, 5), np.uint8)), (7, 7), 0)
    cv2.imwrite("mascara_jason.png", jason)
    a = np.array(img)
    a[:, :, 3] = (a[:, :, 3].astype(np.float32) * (1 - jason / 255.0)).astype(np.uint8)
    Image.fromarray(a).save(salida)
    lienzo = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    q = interrogacion(230)
    lienzo.alpha_composite(q, (405 - q.width // 2, 680 - q.height // 2))   # encima de Jason, sin tapar el morro
    lienzo.save(salida_q)
    interrogacion(190, angulo=8).save(salida_q2)


def pos_salida(m, s, x, y):
    """Punto del 1280x720 original -> vídeo final (formato "juego": "crop_x", "zoom_sigue" y "alejar" de compilacion.py)."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    import compilacion
    bx0, by0, bx1, by1 = compilacion.caja_juego(m, s)
    f = m.get("alejar", 1.0)
    cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
    bw, bh = min(1280, (bx1 - bx0) * f), min(720, (by1 - by0) * f)
    rx0, ry0 = min(max(cx - bw / 2, 0), 1280 - bw), min(max(cy - bh / 2, 0), 720 - bh)
    hh = min(1350, int(round(1080 * bh / bw)))
    return (x - rx0) * 1080 / bw, 290 + (1350 - hh) // 2 + (y - ry0) * hh / bh


def expr_tramos(puntos):
    """Expresión de ffmpeg que interpola linealmente [(t, v), ...] según t."""
    e = f"{puntos[-1][1]:.1f}"
    for (ta, va), (tb, vb) in reversed(list(zip(puntos, puntos[1:]))):
        e = f"if(lt(t,{tb:.3f}),{va:.1f}+({vb - va:.1f})*(t-{ta:.3f})/{tb - ta:.3f},{e})"
    return e


def cfg():
    json.dump({"words": []}, open("vacio.json", "w"))
    c = {"titulos": ["¿ROCKSTAR?", " "], "formato": "juego", "momentos": momentos()}
    json.dump(c, open("cfg.json", "w"), indent=1, ensure_ascii=False)
    print("cfg.json listo")


def leer(ruta, canales=2):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-f", "s16le", "-ac", str(canales), "-ar", "48000", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.int16).astype(np.float32).reshape(-1, canales) / 32768


def audio():
    sr = 48000
    c = json.load(open("cfg.json"))
    trozos, u, pos = [], 0.0, {}
    for m in c["momentos"]:
        x = leer(m["wav"])
        a = int((m["s0"] - m["wav_inicio"]) * sr)
        seg = x[a:a + int(round((m["s1"] - m["s0"]) * sr))] * float(m.get("ganancia", 1.0))   # en tierra el juego suena muy bajo
        f = int(0.015 * sr)   # fundidos cortos para que no chasquee en los cortes
        seg[:f] *= np.linspace(0, 1, f)[:, None]
        seg[-f:] *= np.linspace(1, 0, f)[:, None]
        pos[m["id"]] = u
        trozos.append(seg)
        u += m["s1"] - m["s0"]
    out = np.concatenate(trozos) * 0.8
    N = len(out)

    def poner(nombre, t, vol):
        s = leer(os.path.join(SFX, nombre + ".wav"), 1)[:, 0] * vol
        i = int(t * sr)
        k = min(len(s), N - i)
        out[i:i + k] += s[:k, None]

    ms = {m["id"]: m for m in c["momentos"]}
    poner("huh", pos["a3"] + (4167.0 - ms["a3"]["s0"]), 0.5)              # "¿eh?" cuando sale la "?" del avión colgado
    poner("scratch", pos["a5"] - 0.05, 0.55)                              # corte a la pista vacía: rayada de disco
    poner("misterio1", pos["a7"] + 0.05, 0.3)                             # imagen parada: misterio tipo Expediente X
    out = out / (np.abs(out).max() + 1e-9) * 0.89
    crudo = "salida/mezcla_cruda.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", "48000", "-i", "-", crudo],
                   input=out.astype(np.float32).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", crudo, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "salida/audio_estereo.wav"], check=True)
    # fotograma congelado (sin efectos encima) para recortar a Jason
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{pos['a7'] + 1.0:.2f}", "-i", "salida/clip.mp4", "-frames:v", "1",
                    "congelado.png"], check=True)
    silueta("congelado.png")
    t0 = pos["a7"] + 0.12   # tras el destello del corte
    parpadeo = f"gte(t,{t0:.2f})*lt(mod(t-{t0:.2f},0.45),0.3)"   # 0,3 s encendida, 0,15 s apagada
    m3 = ms["a3"]
    muestras = []
    for k in range(int((AVION_AIRE[-1][0] - AVION_AIRE[0][0]) / 0.2) + 1):   # cada 0,2 s (con el zoom no es lineal)
        s_ = AVION_AIRE[0][0] + 0.2 * k
        x, y = np.interp(s_, [p_[0] for p_ in AVION_AIRE], [p_[1] for p_ in AVION_AIRE]), \
            np.interp(s_, [p_[0] for p_ in AVION_AIRE], [p_[2] for p_ in AVION_AIRE])
        muestras.append((s_, x, y))
    pts = [(pos["a3"] + s_ - m3["s0"],) + pos_salida(m3, s_, x, y) for s_, x, y in muestras]
    ta, tb = pts[0][0], pts[-1][0] + 0.15
    qx = expr_tramos([(t, x) for t, x, _ in pts])
    qy = expr_tramos([(t, y) for t, _, y in pts])
    # la "?" del avión: centrada encima (100 px por encima del avión, sin salirse arriba), con un pequeño bote
    ovq2 = (f"overlay=x='{qx}-overlay_w/2':y='max(300,{qy}-overlay_h-70+10*sin(9*(t-{ta:.2f})))':"
            f"enable='between(t,{ta:.2f},{tb:.2f})'")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "salida/clip.mp4", "-i", "silueta.png", "-i", "interrogacion.png",
                    "-i", "interrogacion_avion.png", "-i", "salida/audio_estereo.wav", "-filter_complex",
                    f"[0:v][1:v]overlay=0:0:enable='{parpadeo}'[a];[a][2:v]overlay=0:0:enable='{parpadeo}'[b];"
                    f"[b][3:v]{ovq2}[v]",
                    "-map", "[v]", "-map", "4:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                    "salida/avion_jugando_solo.mp4"], check=True)
    print("Listo: salida/avion_jugando_solo.mp4", round(N / sr, 2), "s")


if __name__ == "__main__":
    audio() if sys.argv[1:] == ["audio"] else cfg()
