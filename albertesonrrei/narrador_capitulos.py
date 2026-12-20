"""Frases del NARRADOR en medio del vídeo largo (Albert, 6 dic): antes de algunos capítulos, el narrador (Leónidas)
suelta una frase corta con mala leche sobre el primer fotograma del capítulo congelado (zoom lento y algo oscuro).

Uso desde preparar_*.py, después de preparar():
    from albertesonrrei.narrador_capitulos import insertos
    insertos("gta2", "video.mp4", "marco_gta6_oficial.png", {"Título del capítulo": "frase", ...}, "narr2")
Escribe los mp4 en SAL y los apunta en DIR/extras.json -> "insertos": {nombre_tramo: mp4}.
"""
import json, os, subprocess, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from intro_narrador import ENC, FPS, H, W, dur, musica, tts  # noqa: E402


def insertos(dir_, vod, marco, frases, sal):
    os.makedirs(sal, exist_ok=True)
    S = json.load(open(os.path.join(dir_, "segmentos.json")))
    ruta = os.path.join(dir_, "extras.json")
    ex = json.load(open(ruta))
    fondo = os.path.join(sal, "musica_tension.mp3")
    musica("Tense cinematic documentary sting, low strings and soft drums, instrumental, no vocals", 12, fondo)
    ins = {}
    for k, (n, tit, a, b) in enumerate(S):
        if tit not in frases:
            continue
        mp3 = os.path.join(sal, f"f{k:02d}.mp3")
        tts(frases[tit], mp3)
        d = dur(mp3) + 0.7
        out = os.path.join(sal, f"ins_{n}.mp4")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a + 0.3:.2f}", "-i", vod, "-i", marco, "-i", mp3,
                        "-i", fondo, "-filter_complex",
                        f"[0:v]trim=end_frame=1,scale={W}:{H}:flags=lanczos[f];[f][1:v]overlay={os.environ.get("MARCO_XY", "37:300")},"
                        f"loop=loop=-1:size=1,trim=duration={d:.2f},setpts=PTS-STARTPTS,"
                        f"scale=3840:2160,zoompan=z='1+0.0009*on':d=1:fps={FPS}:s={W}x{H}:"
                        f"x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2',eq=brightness=-0.06:saturation=0.8,"
                        f"fade=t=in:d=0.12,fade=t=out:st={d - 0.12:.2f}:d=0.12,format=yuv420p[v];"
                        f"[2:a]aresample=48000,volume=1.6,adelay=250|250[n];"
                        f"[3:a]aresample=48000,volume=0.18,afade=t=out:st={d - 0.4:.2f}:d=0.4[m];"
                        f"[n][m]amix=inputs=2:normalize=0,atrim=0:{d:.2f}[a]",
                        "-map", "[v]", "-map", "[a]", "-t", f"{d:.2f}"] + ENC + [out], check=True)
        ins[n] = os.path.abspath(out)
        print("inserto", n, tit, round(d, 1), "s")
    ex["insertos"] = ins
    json.dump(ex, open(ruta, "w"), ensure_ascii=False, indent=1)
