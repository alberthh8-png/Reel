"""Reel 6 "CUANDO PONEN BACHATA EN GTA 6 Y TE ACUERDAS DE TU EX" (grabación de solo gameplay del 9 dic, c_22-16-12.mkv).
Boceto aprobado por Albert (10 dic): en la avioneta biplano cambia de emisora y cae en una bachata en español justo en
"si te engañan duele"; tirabuzón sobre el mar, "llorarás y llorarás…", "¡te lo juro que sí! ¡Bandolera!" y remate:
"Adiós. Bye." y se tira en paracaídas dejando el avión solo (como quien deja a la ex). Corte en seco.
Subtítulos karaoke con la letra (palabras de Scribe, letra.json). Sin narrador ni música añadida (la bachata es la música).

Ejecutar en el directorio de trabajo (con raw/c_22-16-12.mkv y tr_c/t_2.json un nivel por encima):
   python3 RUTA/preparar_bachata.py            -> fotogramas, wav, letra.json y cfg.json
   python3 albertesonrrei/compilacion.py --dir . --salida salida --config cfg.json
   python3 RUTA/preparar_bachata.py audio      -> audio estéreo del juego y clip final"""
import json, os, subprocess, sys
import numpy as np

SRC = "../raw/c_22-16-12.mkv"
SFX = "sfx"


def M(id_, s0, s1, cx, vf="scale=1280:720:flags=lanczos", **extra):
    """vf: recorte previo del 1080p (para el zoom a los subtítulos, sin ampliar el 720p y que quede borroso)."""
    sf = round(s0 - 0.2, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras="letra.json", stt=0.0, s0=s0, s1=s1, graves=[], stickers=[], zooms=[], sin_cam=True,
             crop_x=[[s0, cx]])
    m.update(extra)
    if not os.path.isdir(m["frames"]):
        os.makedirs(m["frames"])
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-i", SRC, "-t", f"{s1 - sf + 0.6:.2f}",
                        "-vf", vf + ",fps=60", "-q:v", "2", m["frames"] + "/f_%05d.jpg"], check=True)
    if not os.path.exists(m["wav"]):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf - 1:.3f}", "-i", SRC, "-t", f"{s1 - sf + 3:.2f}",
                        "-map", "0:a:0", "-vn", "-ac", "2", "-ar", "48000", m["wav"]], check=True)
    return m


def letra():
    """Palabras de la canción y de Jason (Scribe en inglés, trozo 2 = +3600 s) con el tiempo del vídeo original."""
    ws = [dict(w, start=w["start"] + 3600, end=w["end"] + 3600)
          for w in json.load(open("../tr_c/t_2.json"))["words"] if w.get("type") == "word"]
    json.dump({"words": [w for w in ws if 4300 < w["start"] < 4380]}, open("letra.json", "w"), ensure_ascii=False)


def momentos():
    return [
        # 1. la rueda de la radio cambiando de emisora… se cierra y suena "así te darás cuenta que si te engañan, duele"
        M("b1", 4311.0, 4317.4, 640, alejar=1.2),
        # 2. tirabuzón del biplano sobre el mar turquesa (la guitarra de la bachata)
        M("b2", 4318.0, 4322.0, 640, alejar=1.25),
        # 3. "Llorarás y llorarás sin nadie que te consuele."
        M("b3", 4348.0, 4351.9, 640, alejar=1.2),
        # 4. "¡Te lo juro que sí! ¡Bandolera!" (golpe de zoom en "Bandolera")
        M("b4", 4360.6, 4363.0, 640, alejar=1.2, zooms=[4361.9]),
        # 5. "Adiós. Bye." y se tira en paracaídas: el avión sigue solo -> corte en seco
        M("b5", 4373.3, 4377.6, 640, alejar=1.2),
    ]


def cfg():
    letra()
    c = {"titulos": ["CUANDO PONEN BACHATA EN GTA 6", "Y TE ACUERDAS DE TU EX"], "formato": "juego",
         "momentos": momentos()}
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
        seg = x[a:a + int(round((m["s1"] - m["s0"]) * sr))] * float(m.get("ganancia", 1.0))
        f = int(0.012 * sr)
        seg[:f] *= np.linspace(0, 1, f)[:, None]
        seg[-f:] *= np.linspace(1, 0, f)[:, None]
        pos[m["id"]] = u
        trozos.append(seg)
        u += m["s1"] - m["s0"]
    out = np.concatenate(trozos) * 0.8
    N = len(out)
    out = out / (np.abs(out).max() + 1e-9) * 0.89
    crudo = "salida/mezcla_cruda.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", "48000", "-i", "-", crudo],
                   input=out.astype(np.float32).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", crudo, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "salida/audio_estereo.wav"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "salida/clip.mp4", "-i", "salida/audio_estereo.wav",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", "salida/bachata.mp4"], check=True)
    print("Listo: salida/bachata.mp4", round(N / sr, 2), "s")


if __name__ == "__main__":
    audio() if sys.argv[1:] == ["audio"] else cfg()
