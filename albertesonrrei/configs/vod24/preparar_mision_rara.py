"""G27 "La misión más rara que he hecho" (título de Albert, 29 dic). Solo la discusión y el piedra, papel o tijera:
fuera los primeros planos del puzle, y el mural y la estantería, desenfocados. Zoom al subtítulo del juego cuando alguien habla.
Uso: CRUDO_RAIZ=carpeta_con_n4 python preparar_mision_rara.py SALIDA [--preview PASO]
"""
import os, subprocess, sys
import cv2, numpy as np

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
import preparar_clips2 as p2
from preparar_clips import T, crudo
import preparar_clips as p1

K = "gta6_mision_mas_rara"
TROZOS = [(4008.7, 4021.3), (4022.4, 4024.4), (4030.6, 4033.6), (4368.9, 4371.9)]
HABLA = [(4009.2, 4011.9), (4012.2, 4013.9), (4014.2, 4016.95), (4017.3, 4018.7), (4019.1, 4021.3), (4022.4, 4023.9), (4031.2, 4033.6), (4368.9, 4371.2)]


def tapar(src, a, b, out):
    """Desenfoca lo dorado (mural) y las luces de color de la estantería; las personas (oscuras) y el texto quedan nítidos."""
    n = int(round((b - a) * 60))
    e = subprocess.Popen(["ffmpeg", "-v", "error", "-threads", "3", "-ss", f"{a:.3f}", "-t", f"{b - a + .1:.3f}", "-i", src, "-an", "-frames:v", str(n), "-vf",
                          "fps=60,scale=1920:1080:in_color_matrix=bt709", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE)
    s = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "60", "-i", "-",
                          "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", src, "-map", "0:v", "-map", "1:a:0", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
                          "-c:v", "libx264", "-preset", "veryfast", "-crf", "14", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-c:a", "pcm_s16le", out],
                         stdin=subprocess.PIPE)
    for _ in range(n):
        r = e.stdout.read(1920 * 1080 * 3)
        if len(r) < 1920 * 1080 * 3:
            break
        f = np.frombuffer(r, np.uint8).reshape(1080, 1920, 3)
        p = cv2.resize(f, (480, 270), interpolation=cv2.INTER_AREA)
        h, sa, v = cv2.split(cv2.cvtColor(p, cv2.COLOR_BGR2HSV))
        m = ((v > 34) & (sa > 70) & ((h < 108) | (h > 135))).astype(np.uint8) * 255
        m[228:262, 130:345] = 0                                         # la franja de los subtítulos
        m = cv2.dilate(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)), np.ones((5, 5), np.uint8))
        m = cv2.resize(cv2.GaussianBlur(m, (0, 0), 2.5), (1920, 1080)).astype(np.float32)[..., None] / 255
        bl = cv2.resize(cv2.GaussianBlur(p, (0, 0), 9), (1920, 1080), interpolation=cv2.INTER_LINEAR)
        s.stdin.write((f * (1 - m) + bl * m).astype(np.uint8).tobytes())
    s.stdin.close(); e.stdout.close(); e.wait(); s.wait()


def camino(a, b):
    c = [[0, 1.12, 930, 520]]
    for i, f in HABLA:
        if a - .01 <= i < b:
            i, f = i - a, min(f, b) - a
            c += [[max(0, i - .15), *c[-1][1:]], [i + .2, 1.65, 960, 753], [f - .1, 1.65, 960, 753], [f + .25, 1.12, 930, 520]]
    return c


if __name__ == "__main__":
    sal = os.path.abspath(sys.argv[1]); tmp = os.path.join(sal, "g27"); os.makedirs(tmp, exist_ok=True)
    src = os.path.join(os.environ["CRUDO_RAIZ"], "n4.mkv")
    tr = []
    for i, (a, b) in enumerate(TROZOS):
        o = os.path.join(tmp, f"t{i}.mkv")
        if not os.path.exists(o):
            tapar(src, a, b, o)
        d = T("x", 0, b - a, camino(a, b), filtro="eq=gamma=1.35:contrast=1.05"); d["src"] = o; tr.append(d)
    tot = sum(t["t1"] for t in tr); print(K, round(tot, 1), "s")
    p1.CLIPS = {K: tr}
    if "--preview" in sys.argv:
        p1.preview(K, sal, float(sys.argv[sys.argv.index("--preview") + 1])); sys.exit()
    png = os.path.join(tmp, "titulo.png"); p2.rotulo("La misión más rara que he hecho", "", png, tam=80, color=(255, 210, 63), ancho=800)
    crudo.clip(K, {"trozos": tr, "textos": [[0, tot, png, 290]]}, sal); p1.mosaico(K, sal)
