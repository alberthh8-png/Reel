"""Microclip "ESTO ES LO QUE ME PASA CUANDO ESTOY JUGANDO SOLO" (grabación de solo gameplay del 9 dic, c_22-16-12.mkv).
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
        M("a0", 4050.5, 4069.35, 640, alejar=1.2),
        # se tira (el fundido a negro de 4069.4-4069.6 fuera): sale junto a la cola y abre el paracaídas
        M("a1", 4069.65, 4076.0, 640, alejar=1.2),
        # coge la avioneta del hangar
        M("a2", 4104.3, 4107.5, 640, ganancia=3.0),
        # tramo largo seguido: vuela hacia el avión colgado en el aire, casi lo roza, se tira, abre el paracaídas
        # y el avión cae en vertical a su lado hasta el suelo
        M("a3", 4166.0, 4197.0, 640, alejar=1.2,
          crop_x=[[4166, 640], [4172, 620], [4176, 640], [4178, 680], [4185, 640], [4193, 700]]),
        # aterriza ENCIMA del morro del avión
        M("a4", 4202.0, 4208.0, 700, ganancia=2.0),
        # llega a la pista… y el avión ya no está
        M("a5", 4217.2, 4221.5, 540, zooms=[4218.1], ganancia=5.0,
          stickers=[dict(tipo="texto", s=4218.1, hasta=4221.5, lineas=["¿¿Y EL AVIÓN??"])]),
        # mira al cielo buscándolo y su cara flipando; corte en seco
        M("a6", 4236.8, 4240.0, 300, zooms=[4239.0], golpes=[4239.0], ganancia=5.0),
    ]


def cfg():
    json.dump({"words": []}, open("vacio.json", "w"))
    c = {"titulos": ["ESTO ES LO QUE ME PASA", "CUANDO ESTOY JUGANDO SOLO"], "formato": "juego", "momentos": momentos()}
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
    poner("boom", pos["a6"] + (4239.0 - ms["a6"]["s0"]), 0.9)              # vine boom en su cara de flipar
    out = out / (np.abs(out).max() + 1e-9) * 0.89
    crudo = "salida/mezcla_cruda.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", "48000", "-i", "-", crudo],
                   input=out.astype(np.float32).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", crudo, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "salida/audio_estereo.wav"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "salida/clip.mp4", "-i", "salida/audio_estereo.wav", "-map", "0:v",
                    "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                    "salida/avion_jugando_solo.mp4"], check=True)
    print("Listo: salida/avion_jugando_solo.mp4", round(N / sr, 2), "s")


if __name__ == "__main__":
    audio() if sys.argv[1:] == ["audio"] else cfg()
