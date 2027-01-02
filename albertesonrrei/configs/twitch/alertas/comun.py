"""Comun a las alertas: quitar el verde de un video, guardar fotogramas transparentes y sacar el WebM con transparencia y sonido."""
import subprocess
from pathlib import Path
import numpy as np
from PIL import Image
def verde(a): return np.median(a[:60, :].reshape(-1, 3), 0).astype(np.float32)        # el verde real de la parte de arriba
def croma(a, G=None):
    """a = RGB uint8. Devuelve RGBA: calcula cuanto verde se ve a traves de cada punto (el humo queda transparente) y lo quita del color."""
    f = a.astype(np.float32); G = verde(a) if G is None else G; ex = f[..., 1]-np.maximum(f[..., 0], f[..., 2]); eG = G[1]-max(G[0], G[2])
    t = np.clip((ex/eG-.13)/.72, 0, 1); al = 1-t; c = (f-t[..., None]*G*.94)/np.maximum(al, .06)[..., None]; mx = np.maximum(c[..., 0], c[..., 2]); c[..., 1] = np.minimum(c[..., 1], mx+4)
    gris = np.abs(c[..., 0]-c[..., 2]) < 34; c[..., 1] = np.where(gris, np.minimum(c[..., 1], (c[..., 0]+c[..., 2])/2+1), c[..., 1])     # humo sin tono verde
    fue = (al < .93) & (c[..., 0] > c[..., 2]+30); c[..., 1] = np.where(fue, np.minimum(c[..., 1], c[..., 0]*.66+c[..., 2]*.2), c[..., 1])     # fuego y chispas medio transparentes, sin borde verde
    return np.dstack([c, al*255]).clip(0, 255).astype(np.uint8)
def leer(v, w, h, fps=30, ini=0, dur=None):
    c = ["ffmpeg", "-v", "error", "-ss", str(ini)]+(["-t", str(dur)] if dur else [])+["-i", str(v), "-vf", f"fps={fps},scale={w}:{h}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    d = subprocess.run(c, capture_output=True, check=True).stdout; return np.frombuffer(d, np.uint8).reshape(-1, h, w, 3)
def webm(fr, sal, fps=30, audio=None, crf=34, vol=1.0):
    """fr = iterable de RGBA (numpy o PIL) del mismo tamano."""
    fr = iter(fr); p = np.asarray(next(fr)); h, w = p.shape[:2]
    c = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{w}x{h}", "-r", str(fps), "-i", "-"]+(["-i", str(audio)] if audio else [])
    c += ["-map", "0:v:0"]+(["-map", "1:a:0"] if audio else [])   # sin esto cogeria el video del archivo del sonido
    c += ["-c:v", "libvpx-vp9", "-pix_fmt", "yuva420p", "-b:v", "0", "-crf", str(crf), "-deadline", "good", "-cpu-used", "6", "-row-mt", "1", "-threads", "4", "-auto-alt-ref", "0", "-g", "60"]
    if audio: c += ["-c:a", "libopus", "-b:a", "112k", "-af", f"volume={vol},alimiter=limit=0.89,apad", "-shortest"]
    q = subprocess.Popen(c+[str(sal)], stdin=subprocess.PIPE); q.stdin.write(p.tobytes())
    for x in fr: q.stdin.write(np.asarray(x).tobytes())
    q.stdin.close(); assert q.wait() == 0; return Path(sal).stat().st_size/1e6
def en_paralelo(f, tiempos, n=3):
    """Dibuja los fotogramas con n procesos, en orden."""
    from multiprocessing import Pool
    with Pool(n) as p: yield from p.imap(f, tiempos, chunksize=4)
