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
        M("a3", 4166.0, 4212.6, 640, alejar=1.2, ganancia=1.0,
          crop_x=[[4166, 640], [4172, 620], [4176, 640], [4178, 680], [4185, 640], [4193, 700], [4207.6, 700],
                  [4208.6, 640]]),
        # llega a la pista… y el avión ya no está
        M("a5", 4217.2, 4219.6, 540, zooms=[4218.1], ganancia=5.0,
          stickers=[dict(tipo="texto", s=4218.1, hasta=4219.6, lineas=["¿¿Y EL AVIÓN??"])]),
        # v3 (Albert): "ahí ya sí que pones la parte viral": se para la imagen en la pista vacía y parpadean la silueta
        # discontinua del avión donde debería estar y una "?" encima de Jason, con sonido de misterio tipo Expediente X
        # (overlay en audio()). Fuera el trozo de su cara con el vine boom (v1-v2), para acabar con lo viral.
        M("a7", 4219.6, 4222.6, 540, congelar=4219.6, ganancia=0.0),
    ]


def silueta(salida="silueta.png", interrogacion="interrogacion.png"):
    """Silueta discontinua de un avión comercial de perfil sobre la pista (vacía) y una "?" encima de Jason, en
    coordenadas del vídeo final 1080x1920 (fotograma 4219.6 con el recorte 4:5 centrado en x=540)."""
    import math
    from PIL import Image, ImageDraw, ImageFilter
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    from compilacion import texto_con_estilo, fuente, AMARILLO, OSCURO
    L, x0, y0 = 460, 605, 1010         # largo del avión, morro (x) y techo del fuselaje (y): en la pista, a su derecha
    P = lambda pts: [(x0 + L * x, y0 + L * y) for x, y in pts]
    fuselaje = P([(0.0, 0.07), (0.01, 0.04), (0.03, 0.017), (0.07, 0.0), (0.80, 0.0), (0.86, -0.02), (0.92, -0.20),
                  (0.98, -0.20), (0.97, -0.01), (1.0, 0.0), (1.0, 0.03), (0.88, 0.08), (0.80, 0.11), (0.08, 0.11),
                  (0.03, 0.10), (0.0, 0.07)])
    ala = P([(0.36, 0.085), (0.50, 0.085), (0.60, 0.125), (0.55, 0.13), (0.36, 0.085)])
    motor = P([(0.40 + 0.06 * (1 + math.cos(a)) / 2 * 1.6 - 0.02, 0.135 + 0.025 * math.sin(a))
               for a in [k * math.pi / 12 for k in range(25)]])
    estab = P([(0.87, 0.025), (0.99, 0.015), (1.0, 0.035), (0.88, 0.04), (0.87, 0.025)])
    cabina = P([(0.035, 0.035), (0.06, 0.03)])
    tren = [P([(0.12, 0.11), (0.12, 0.15)]), P([(0.47, 0.15), (0.47, 0.175)]), P([(0.55, 0.11), (0.55, 0.175)])]

    def discontinua(d, pts, color, ancho, raya=24, hueco=13):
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

    img = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    for color, ancho in (((0, 0, 0, 190), 14), ((255, 255, 255, 255), 8)):
        capa = Image.new("RGBA", img.size, (0, 0, 0, 0))
        d = ImageDraw.Draw(capa)
        for pts in [fuselaje, ala, motor, estab, cabina] + tren:
            discontinua(d, pts, color, ancho)
        if ancho > 8:
            capa = capa.filter(ImageFilter.GaussianBlur(2))
        img.alpha_composite(capa)
    img.save(salida)
    q = texto_con_estilo("?", fuente(260), AMARILLO + (255,), borde=14, color_borde=OSCURO)
    lienzo = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    q = q.rotate(-8, expand=True, resample=Image.BICUBIC)
    lienzo.alpha_composite(q, (480 - q.width // 2, 660 - q.height // 2))   # encima de la cabeza de Jason
    lienzo.save(interrogacion)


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
    poner("huh", pos["a3"] + (4171.0 - ms["a3"]["s0"]), 0.5)              # "¿eh?" al ver el avión colgado en el aire
    poner("scratch", pos["a5"] - 0.05, 0.55)                              # corte a la pista vacía: rayada de disco
    poner("misterio1", pos["a7"] + 0.05, 0.3)                             # imagen parada: misterio tipo Expediente X
    out = out / (np.abs(out).max() + 1e-9) * 0.89
    crudo = "salida/mezcla_cruda.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", "48000", "-i", "-", crudo],
                   input=out.astype(np.float32).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", crudo, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "salida/audio_estereo.wav"], check=True)
    silueta()
    t0 = pos["a7"] + 0.12   # tras el destello del corte
    parpadeo = f"gte(t,{t0:.2f})*lt(mod(t-{t0:.2f},0.45),0.3)"   # 0,3 s encendida, 0,15 s apagada
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "salida/clip.mp4", "-i", "silueta.png", "-i", "interrogacion.png",
                    "-i", "salida/audio_estereo.wav", "-filter_complex",
                    f"[0:v][1:v]overlay=0:0:enable='{parpadeo}'[a];[a][2:v]overlay=0:0:enable='{parpadeo}'[v]",
                    "-map", "[v]", "-map", "3:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                    "salida/avion_jugando_solo.mp4"], check=True)
    print("Listo: salida/avion_jugando_solo.mp4", round(N / sr, 2), "s")


if __name__ == "__main__":
    audio() if sys.argv[1:] == ["audio"] else cfg()
