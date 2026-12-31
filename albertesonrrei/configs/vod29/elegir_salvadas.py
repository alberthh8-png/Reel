"""Vídeos en bruto para que Albert elija salvadas de Rocket League (31 dic): los trozos seguidos, con número, su cámara y el chat tapado.
    python elegir_salvadas.py [A1 A3 …] [--hoja CARPETA]      sin nombres: todas. --hoja: solo un fotograma por salvada, sin renderizar.
Datos: C:/Albert/Grabaciones/salvadas/salvadas.json. Sonido: micro (pista 2) y juego (pista 3), sin la música del directo."""
import argparse, hashlib, json, os, re, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFont

DATOS, SALIDA = "C:/Albert/Grabaciones/salvadas/salvadas.json", "C:/Albert/Grabaciones/bocetos/elegir_salvadas"
SR, FPS = 48000, 30
CHAT = (0, 564, 530, 490)                       # x, y, ancho, alto en 1080p
SIN_MICRO = {"S03": [(393.54, 399)], "S16": [(311, 320)], "S17": [(7448.34, 7448.88)], "S24": [(6219, 6231)]}      # y un nombre en S17
SIN_JUEGO = {"S21", "S25"}                    # OBS no grabó el sonido del juego en ese rato: de fondo, la música del directo (pista 4)
BAJO = {"S14": 0.2}                             # la frase queda partida: micro bajito


def pista(f, a, d, p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{d:.4f}", "-i", f, "-map", f"0:{p}", "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    x, n = np.frombuffer(r, np.float32).reshape(-1, 2), round(d * SR)
    return np.pad(x, ((0, max(0, n - len(x))), (0, 0)))[:n].copy()


def lufs(x, af=None, sal=None):
    e = ["-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-"]
    t = subprocess.run(["ffmpeg", "-hide_banner", *e, "-af", (af + "," if af else "") + "ebur128=peak=true", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode("utf8", "replace")
    if sal:
        subprocess.run(["ffmpeg", "-v", "error", "-y", *e, *(["-af", af] if af else []), "-c:a", "pcm_s16le", sal], input=x.astype(np.float32).tobytes(), check=True)
    return float(re.findall(r"I:\s+(-?[\d.]+|-?inf) LUFS", t)[-1])


def sonido(tramos, wav):
    """Micro a -17 LUFS y juego 8 dB por debajo, salvada a salvada (sin micro, el juego a -19)."""
    ids, out = list(dict.fromkeys(i for i, *_ in tramos)), []
    for i in ids:
        T = [t for t in tramos if t[0] == i]
        mic, jue = [], []
        for _, f, a, d in T:
            m, j = pista(f, a, d, 2), pista(f, a, d, 4 if i in SIN_JUEGO else 3)
            t = a + np.arange(len(m)) / SR
            for a0, b0 in SIN_MICRO.get(i, []):
                m *= np.clip(np.maximum(a0 - t, t - b0) / 0.02, 0, 1)[:, None]
            r = np.minimum(1, np.minimum(np.arange(len(m)), np.arange(len(m))[::-1]) / (0.02 * SR))[:, None]
            mic.append(m * r); jue.append(j * r)
        m, j = np.concatenate(mic), np.concatenate(jue)
        lm, lj = lufs(m), lufs(j)
        voz = lm > -50
        g = lambda l, o: 10 ** (np.clip(o - l, -10, 34) / 20)
        out.append(m * (g(lm, -17) if voz else 0) * BAJO.get(i, 1) + j * g(lj, -25 if voz else -19))
        print(f"  {i}: micro {lm:.1f}, juego {lj:.1f} LUFS" + ("" if voz else "  SIN MICRO"))
    x, gan = np.concatenate(out), 0.0
    for _ in range(5):
        af = f"acompressor=threshold=-22dB:ratio=2.5:attack=10:release=200,volume={gan:.2f}dB,alimiter=limit=0.75:level=0:attack=4:release=80"
        l = lufs(x, af)
        if abs(l + 14) < .15:
            break
        gan += -14 - l
    lufs(x, af, wav)


def cabecera(n, texto, png):
    im = Image.new("RGBA", (854, 480), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    f = lambda t: ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf", t)
    d.text((38, 21), str(n), font=f(38), fill=(255, 235, 0), anchor="lm")
    d.text((100, 21), texto, font=f(24), fill=(255, 255, 255), anchor="lm")
    im.save(png)


FILTRO = (f"split[a][b];[b]crop={CHAT[2]}:{CHAT[3]}:{CHAT[0]}:{CHAT[1]},scale=6:5:flags=area,scale={CHAT[2]}:{CHAT[3]}:flags=bicubic[c];"
          f"[a][c]overlay={CHAT[0]}:{CHAT[1]},scale=778:438:flags=area,pad=854:480:38:42")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cuales", nargs="*")
    ap.add_argument("--hoja")
    a = ap.parse_args()
    d = json.load(open(DATOS, encoding="utf8"))
    S = {s["id"]: s for s in d["salvadas"]}
    os.makedirs(SALIDA, exist_ok=True)
    for r in d["recopilaciones"]:
        if a.cuales and r["id"] not in a.cuales:
            continue
        tramos = [(i, S[i]["archivo"], x, round((y - x) * FPS) / FPS) for i in r["orden"] for x, y in S[i]["trozos"]]
        sal, tmp = f"{SALIDA}/{r['id']}.mp4", os.path.join(a.hoja or SALIDA, "tmp_" + r["id"])
        ent, fil, eti, npng = [], [], [], {}
        for n, i in enumerate(r["orden"], 1):
            npng[i] = f"{tmp}_{n}.png"
            cabecera(n, f"{r['id']} · {r['tema']}", npng[i])
        if a.hoja:
            for i in r["orden"]:
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(S[i]["toque"]), "-i", S[i]["archivo"], "-i", npng[i], "-filter_complex", f"[0:v]{FILTRO}[v];[v][1:v]overlay",
                                "-frames:v", "1", f"{tmp}_{i}.jpg"], check=True)
            continue
        print(r["id"], r["tema"])
        sonido(tramos, tmp + ".wav")
        for k, (i, f, x, du) in enumerate(tramos):
            ent += ["-ss", f"{x:.3f}", "-t", f"{du + .2:.3f}", "-i", f, "-i", npng[i]]
            fil.append(f"[{2 * k}:v]fps={FPS}:start_time=0,trim=end_frame={round(du * FPS)},{FILTRO.replace('[a]', f'[a{k}]').replace('[b]', f'[b{k}]').replace('[c]', f'[c{k}]')}[p{k}];"
                       f"[p{k}][{2 * k + 1}:v]overlay=format=auto,setsar=1,format=yuv420p[v{k}]")
            eti.append(f"[v{k}]")
        subprocess.run(["ffmpeg", "-v", "error", "-y", *ent, "-i", tmp + ".wav", "-filter_complex", ";".join(fil) + ";" + "".join(eti) + f"concat=n={len(tramos)}:v=1:a=0[v]",
                        "-map", "[v]", "-map", f"{2 * len(tramos)}:a", "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p", "-colorspace", "bt709",
                        "-color_primaries", "bt709", "-color_trc", "bt709", "-r", str(FPS), "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", sal], check=True)
        for f in [tmp + ".wav", *npng.values()]:
            os.remove(f)
        e = subprocess.run(["ffmpeg", "-hide_banner", "-i", sal, "-filter_complex", "[0:v]crop=778:438:38:42,freezedetect=n=0.001:d=0.5,blackdetect=d=0.2:pix_th=0.06[v];[0:a]ebur128=peak=true[a]",
                            "-map", "[v]", "-map", "[a]", "-f", "null", "-"], capture_output=True, text=True, encoding="utf8", errors="replace").stderr
        du = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=duration", "-of", "csv=p=0", sal], capture_output=True, text=True).stdout.split()
        print("  v/a", du, re.findall(r"I:\s+(-?[\d.]+) LUFS", e)[-1], "LUFS | pico", re.findall(r"Peak:\s+(-?[\d.]+)", e)[-1], "| md5", hashlib.md5(open(sal, "rb").read()).hexdigest(),
              "|", re.findall(r"(?:freeze_start|black_start)[:=] ?[\d.]+", e) or "sin congelados ni negros", flush=True)
