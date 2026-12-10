"""Clip "CUANDO LUCÍA ACEPTA CUALQUIER PLAN PARA UNA CITA" (grabación de solo gameplay del 9 dic, c_22-16-12.mkv).
Idea de Albert (10 dic): empieza justo después de marcar en el mapa la Base aérea Mile Zero, con zoom a los subtítulos
(Jason: "¿Quieres ver este barrio?" / Lucía: "Me parece estupendo…"), corte en seco y CAOS TOTAL a cortes cortos:
el jet privado contra el caza, helicópteros reventando, misiles desde el tanque, explosiones… y "ELIMINADA" (bucle).
Sin narrador, sin música (Albert: "no le pongas música épica ni nada"), solo el sonido del juego + un golpe en el corte.

Ejecutar en el directorio de trabajo (con raw/c_22-16-12.mkv un nivel por encima y sfx/boom.wav):
   python3 RUTA/preparar_lucia_caos.py            -> fotogramas, wav y cfg.json
   python3 albertesonrrei/compilacion.py --dir . --salida salida --config cfg.json
   python3 RUTA/preparar_lucia_caos.py audio      -> audio estéreo del juego y clip final"""
import json, os, subprocess, sys
import numpy as np

SRC = "../raw/c_22-16-12.mkv"
SFX = "sfx"


def M(id_, s0, s1, cx, vf="scale=1280:720:flags=lanczos", **extra):
    """vf: recorte previo del 1080p (para el zoom a los subtítulos, sin ampliar el 720p y que quede borroso)."""
    sf = round(s0 - 0.2, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras="vacio.json", stt=0.0, s0=s0, s1=s1, graves=[], stickers=[], zooms=[], sin_cam=True,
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


# recorte 1280x720 del 1080p original a resolución nativa: los subtítulos (en 960,975 del 1080p) quedan en (640,615)
SUBS = "crop=1280:720:320:360"


def momentos():
    return [
        # 1. el mapa: destino marcado en la Base aérea Mile Zero
        M("m0", 1849.95, 1850.85, 560, alejar=1.3, ganancia=3.0),
        # 2-3. en la camioneta: zoom a los subtítulos. Jason: "¿Quieres ver este barrio?" (1852.2-1853.6);
        #      Lucía: "Me parece estupendo…" (1854.0-1854.65) -> corte en seco al irse el subtítulo
        M("d0", 1852.0, 1854.7, 640, vf=SUBS, ganancia=2.0,
          zoom_sigue=[{"puntos": [[1852.0, 640, 600], [1854.7, 640, 600]], "zoom": 1.7, "rampa": 0.5}]),
        # CAOS TOTAL. v2 (Albert, 10 dic): "que se alarguen un poco más las peleas con el tanque, hasta que el clip dure
        # unos 30 segundos" y el avión "que empiece un poquito más atrás, pilotando el avión, unos segundos"
        M("c1", 375.5, 379.9, 640),                       # 4. pilotando el jet de noche… y el caza contra él
        M("c2", 1076.6, 1079.35, 700),                    # 5. helicóptero encima del tanque: le da y estalla
        M("c3", 1165.0, 1167.9, 620),                     # 6. ráfaga de misiles desde el tanque
        M("c4", 1218.6, 1221.4, 760),                     # 7. coches de frente y explosión enorme con 6 estrellas
        M("c5", 1095.5, 1098.2, 620),                     # 8. el misil sube y revienta otro helicóptero
        M("c6", 1305.3, 1308.2, 780),                     # 9. coches ardiendo y explotando junto al tanque
        M("c7", 1318.3, 1320.9, 660),                     # 10. helicóptero derribado en el cielo naranja
        M("c8", 1398.2, 1400.6, 720, alejar=1.25,
          crop_x=[[1398.2, 640], [1398.8, 720], [1399.5, 880], [1400.6, 960]]),   # 11. explosión pegada al tanque
        M("c9", 1423.0, 1424.75, 640, alejar=1.2),        # 12. le dan al tanque…
        M("c10", 1426.65, 1428.25, 640, alejar=1.3, ganancia=1.5),      # 13. …"ELIMINADA"
    ]


def cfg():
    json.dump({"words": []}, open("vacio.json", "w"))
    c = {"titulos": ["CUANDO LUCÍA ACEPTA", "CUALQUIER PLAN PARA UNA CITA"], "formato": "juego", "momentos": momentos()}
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
    s = leer(os.path.join(SFX, "boom.wav"), 1)[:, 0] * 0.45   # golpe en el corte al caos
    i = int(pos["c1"] * sr)
    k = min(len(s), N - i)
    out[i:i + k] += s[:k, None]
    out = out / (np.abs(out).max() + 1e-9) * 0.89
    crudo = "salida/mezcla_cruda.wav"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ac", "2", "-ar", "48000", "-i", "-", crudo],
                   input=out.astype(np.float32).tobytes(), check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", crudo, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
                    "salida/audio_estereo.wav"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", "salida/clip.mp4", "-i", "salida/audio_estereo.wav",
                    "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest",
                    "-movflags", "+faststart", "salida/lucia_cita.mp4"], check=True)
    print("Listo: salida/lucia_cita.mp4", round(N / sr, 2), "s")


if __name__ == "__main__":
    audio() if sys.argv[1:] == ["audio"] else cfg()
