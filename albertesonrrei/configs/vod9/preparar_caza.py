"""Reel 4 "CREYÉNDOME TOP GUN" (grabación de solo gameplay del 9 dic, c_22-16-12.mkv).
Petición de Albert (10 dic): el caza que ha robado en la base vuela rozando el mar; título "Creyéndome Top Gun" y luego
se repite esa parte a cámara lenta con música épica. Sin narrador.
   - a2: vuela pegado al mar, gira y pasa rozando el agua con el ala (velocidad real, sonido del juego)
   - l1: lo mismo a cámara lenta ×0,5 (fotogramas duplicados con setpts=2*PTS) sin el sonido del juego (chasquea al
         ralentizarlo) y con música épica (ElevenLabs /v1/music); sonido de rebobinar en el corte.
   - e1 (v3): corte y el último misil le revienta el avión (sonido del juego; la música se corta en seco).

Ejecutar en el directorio de trabajo (con raw/c_22-16-12.mkv un nivel por encima y sfx/musica_epica.mp3, rebobinar.mp3):
   python3 RUTA/preparar_caza.py            -> fotogramas, wav y cfg.json
   python3 albertesonrrei/compilacion.py --dir . --salida salida --config cfg.json
   python3 RUTA/preparar_caza.py audio      -> audio estéreo y clip final"""
import json, os, subprocess, sys
import numpy as np

SRC = "../raw/c_22-16-12.mkv"
SFX = "sfx"
LENTO = 2.0   # cámara lenta ×0,5


def M(id_, s0, s1, cx, lento=1.0, **extra):
    """Con lento>1 los tiempos s0/s1 del cfg son "virtuales": los fotogramas se estiran desde sf."""
    sf = round(s0 - 0.2, 2)
    v0, v1 = (sf + lento * (s0 - sf), sf + lento * (s1 - sf)) if lento != 1 else (s0, s1)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras="vacio.json", stt=0.0, s0=round(v0, 3), s1=round(v1, 3), graves=[], stickers=[], zooms=[],
             sin_cam=True, crop_x=[[round(v0, 3), cx]], lento=lento, real=[s0, s1])
    m.update(extra)
    if not os.path.isdir(m["frames"]):
        os.makedirs(m["frames"])
        vf = "scale=1280:720:flags=lanczos" + (f",setpts={lento}*PTS" if lento != 1 else "") + ",fps=60"
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-t", f"{s1 - sf + 0.6:.2f}", "-i", SRC,
                        "-vf", vf, "-q:v", "2", m["frames"] + "/f_%05d.jpg"], check=True)
    if not os.path.exists(m["wav"]):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf - 1:.3f}", "-i", SRC, "-t", f"{s1 - sf + 3:.2f}",
                        "-map", "0:a:0", "-vn", "-ac", "2", "-ar", "48000", m["wav"]], check=True)
    return m


def momentos():
    return [
        # v2 (Albert, 10 dic): fuera el picado del principio (v1: a1 4483.6-4489.0) y el rasante seguido, sin cortes,
        # 2,5 s antes (vuela recto pegado al agua) y hasta que sube y se nivela (a 4526.7 sale la rueda de armas)
        M("a2", 4515.3, 4526.55, 640, alejar=1.25),   # vuela pegado al mar, gira y pasa rozando el agua con el ala
        M("l1", 4519.8, 4524.0, 640, lento=LENTO, alejar=1.25),   # otra vez, a cámara lenta y con música épica
        # v3 (Albert, 10 dic): "luego corte y salga cuando el último misil me revienta el avión": las estelas de los
        # misiles, el impacto, el fogonazo y los trozos; acaba justo antes del "ELIMINADO" (4531.5)
        M("e1", 4528.0, 4531.4, 640, alejar=1.25),
    ]


def cfg():
    json.dump({"words": []}, open("vacio.json", "w"))
    c = {"titulos": ["CREYÉNDOME TOP GUN", " "], "formato": "juego", "momentos": momentos()}
    json.dump(c, open("cfg.json", "w"), indent=1, ensure_ascii=False)
    print("cfg.json listo")


def leer(ruta, canales=2):
    out = subprocess.run(["ffmpeg", "-v", "error", "-i", ruta, "-f", "s16le", "-ac", str(canales), "-ar", "48000", "-"],
                         capture_output=True, check=True).stdout
    return np.frombuffer(out, np.int16).astype(np.float32).reshape(-1, canales) / 32768


def rms(x):
    return float(np.sqrt((x ** 2).mean()) + 1e-9)


def audio():
    sr = 48000
    c = json.load(open("cfg.json"))
    trozos, u, pos, juego = [], 0.0, {}, []
    for m in c["momentos"]:
        n = int(round((m["s1"] - m["s0"]) * sr))
        if m.get("lento", 1) != 1:
            seg = np.zeros((n, 2), np.float32)          # sin el sonido del juego en la cámara lenta
        else:
            x = leer(m["wav"])
            a = int((m["s0"] - m["wav_inicio"]) * sr)
            seg = x[a:a + n] * float(m.get("ganancia", 1.0))
            juego.append(seg)
            f = int(0.012 * sr)
            seg[:f] *= np.linspace(0, 1, f)[:, None]
            seg[-f:] *= np.linspace(1, 0, f)[:, None]
        pos[m["id"]] = u
        trozos.append(seg)
        u += m["s1"] - m["s0"]
    out = np.concatenate(trozos) * 0.8
    N = len(out)
    ref = rms(np.concatenate(juego) * 0.8)

    def poner(nombre, t, vol, hasta=None, fundido=0.0):
        s = leer(os.path.join(SFX, nombre))
        i = int(t * sr)
        k = min(len(s), N - i, int((hasta - t) * sr) if hasta else len(s))
        s = s[:k] * vol
        if fundido:
            f = min(k, int(fundido * sr))
            s[-f:] *= np.linspace(1, 0, f)[:, None]
        out[i:i + k] += s

    ms = {m["id"]: m for m in c["momentos"]}
    t_lento = pos["l1"]
    mus = leer(os.path.join(SFX, "musica_epica.mp3"))
    poner("musica_epica.mp3", t_lento, ref / rms(mus) * 1.25, hasta=pos["e1"], fundido=0.04)   # se corta en seco en el misil
    poner("rebobinar.mp3", t_lento - 0.35, ref / rms(leer(os.path.join(SFX, "rebobinar.mp3"))) * 0.7)
    out = out / (np.abs(out).max() + 1e-9) * 0.89
    crudo = "salida/mezcla_cruda.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", "48000", "-i", "-", crudo],
                   input=out.astype(np.float32).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", crudo, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "salida/audio_estereo.wav"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "salida/clip.mp4", "-i", "salida/audio_estereo.wav",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", "salida/creyendome_top_gun.mp4"], check=True)
    print("Listo: salida/creyendome_top_gun.mp4", round(N / sr, 2), "s", "· cámara lenta desde", round(t_lento, 2), "s",
          {k: round(v, 2) for k, v in pos.items()}, ms["l1"]["real"])


if __name__ == "__main__":
    audio() if sys.argv[1:] == ["audio"] else cfg()
