"""Clips "en crudo" de las grabaciones de solo gameplay (13 dic): SIN títulos ni textos (petición de Albert).
Vertical 1080x1920: la partida recortada a 4:3 (1440x1080 del 1080p, centrada en cx) ampliada a 1080x810 en el centro,
y de fondo la misma imagen ampliada, desenfocada y oscurecida. Sonido original del juego (pista 1) en estéreo, -14 LUFS,
con fundidos de 30 ms en los cortes. Efectos opcionales (vine boom…) en segundos del clip final.

Uso: python3 crudo.py CLIPS.json NOMBRE [NOMBRE…]   (sin NOMBRE: todos)
CLIPS.json: {"nombre": {"src": "ruta.mkv", "trozos": [[t0, t1, cx?, vel?], …], "sfx": [[t, "x.wav", vol], …],
             "ganancia": 1.0, "filtro": "eq=gamma=1.3"}}  (filtro opcional, p. ej. brillo de noche)
Recopilaciones de varios vídeos (17 dic): un trozo puede ser {"src", "t0", "t1", "cx"?, "vel"?, "filtro"?}
(su src y su filtro mandan sobre los del clip). Rutas relativas: desde la variable CRUDO_RAIZ si existe.
"""
import json, os, subprocess, sys

W, H, FG_H = 1080, 1920, 810


def clip(nombre, c, salida_dir):
    args, filtros, etiquetas = ["ffmpeg", "-v", "error", "-y"], [], []
    t_total = 0.0
    for i, tr in enumerate(c["trozos"]):
        if isinstance(tr, dict):
            t0, t1, cx, vel = tr["t0"], tr["t1"], tr.get("cx", 960), tr.get("vel", 1.0)
            src, filtro = tr.get("src", c.get("src")), tr.get("filtro", c.get("filtro"))
        else:
            t0, t1 = tr[0], tr[1]
            cx = tr[2] if len(tr) > 2 and tr[2] is not None else 960
            vel = tr[3] if len(tr) > 3 else 1.0
            src, filtro = c["src"], c.get("filtro")
        if os.environ.get("CRUDO_RAIZ") and not os.path.isabs(src):
            src = os.path.join(os.environ["CRUDO_RAIZ"], src)
        dur = t1 - t0
        args += ["-ss", f"{t0:.3f}", "-t", f"{dur:.3f}", "-i", src]
        x0 = int(min(max(cx - 720, 0), 1920 - 1440))
        pts = f"setpts=PTS/{vel}," if vel != 1.0 else ""
        extra = (filtro + ",") if filtro else ""
        filtros.append(
            f"[{i}:v]{pts}{extra}fps=60,split=2[a{i}][b{i}];"
            f"[a{i}]scale=-2:{H},crop={W}:{H},boxblur=25:2,eq=brightness=-0.12[bg{i}];"
            f"[b{i}]crop=1440:1080:{x0}:0,scale={W}:{FG_H}:flags=lanczos[fg{i}];"
            f"[bg{i}][fg{i}]overlay=0:{(H - FG_H) // 2},setsar=1[v{i}]")
        d_out = dur / vel
        atempo = f"atempo={vel}," if vel != 1.0 else ""
        filtros.append(f"[{i}:a:0]{atempo}aformat=sample_rates=48000:channel_layouts=stereo,"
                       f"afade=t=in:d=0.03,afade=t=out:st={d_out - 0.03:.3f}:d=0.03[a{i}x]")
        etiquetas.append(f"[v{i}][a{i}x]")
        t_total += d_out
    n = len(c["trozos"])
    filtros.append("".join(etiquetas) + f"concat=n={n}:v=1:a=1[v][acat]")
    ultimo = "acat"
    if c.get("ganancia", 1.0) != 1.0:
        filtros.append(f"[acat]volume={c['ganancia']}[ag]"); ultimo = "ag"
    sfx = c.get("sfx", [])
    if sfx:
        mezcla = [f"[{ultimo}]"]
        for k, (t, wav, vol) in enumerate(sfx):
            args += ["-i", wav]
            j = n + k
            filtros.append(f"[{j}:a]aformat=sample_rates=48000:channel_layouts=stereo,volume={vol},"
                           f"adelay={int(t * 1000)}|{int(t * 1000)}[s{k}]")
            mezcla.append(f"[s{k}]")
        filtros.append("".join(mezcla) + f"amix=inputs={len(mezcla)}:normalize=0:duration=first[am]")
        ultimo = "am"
    filtros.append(f"[{ultimo}]loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[a]")
    out = os.path.join(salida_dir, nombre + ".mp4")
    args += ["-filter_complex", ";".join(filtros), "-map", "[v]", "-map", "[a]",
             "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p", "-r", "60",
             "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out]
    subprocess.run(args, check=True)
    print(f"{out}  {t_total:.1f} s", flush=True)


if __name__ == "__main__":
    clips = json.load(open(sys.argv[1]))
    salida = os.path.join(os.path.dirname(os.path.abspath(sys.argv[1])), "salida")
    os.makedirs(salida, exist_ok=True)
    for nombre in (sys.argv[2:] or clips):
        clip(nombre, clips[nombre], salida)
