"""Clips de las grabaciones de GTA del 20 y 23 dic, aprobados por Albert el 28 dic (1-6, con el 4 y el 12 unidos).
En crudo vertical (vod13/crudo.py), SIN textos, memes ni música, con la cámara siguiendo la acción ("camino").
Fuentes (en CRUDO_RAIZ): n2.mkv, n3.mkv, n4.mkv.
Uso: CRUDO_RAIZ=carpeta python preparar_clips.py SALIDA_DIR [nombre…]
     … --preview PASO : solo un mosaico del encuadre de cada clip (NOMBRE_prev.jpg), sin renderizar
     … --mosaico      : solo el mosaico de los mp4 ya hechos (NOMBRE_mosaico.jpg, cada 0,5 s)
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "vod13"))
import crudo

C = "corte"


def T(src, t0, t1, camino, vel=1.0, filtro=None):
    d = {"src": src + ".mkv", "t0": t0, "t1": t1, "camino": camino, "vel": vel}
    if filtro:
        d["filtro"] = filtro
    return d


# La hostia de la autopista: el mismo camino para los tres trozos (el de en medio, a cámara lenta)
HOSTIA = [
    [84.4, 1.15, 975, 590], [91.8, 1.15, 975, 590], [92.6, 1.12, 940, 580], [92.9, 1.2, 930, 600],
    [92.983, 1.65, 1060, 500, C], [93.4, 1.65, 900, 510], [93.7, 1.75, 900, 515], [94.0, 1.9, 930, 520], [94.6, 1.95, 930, 528], [95.6, 2.2, 930, 545],
    [96.8, 2.5, 960, 565], [97.25, 2.5, 970, 565],
    [97.283, 1.6, 1050, 690, C], [97.6, 1.6, 990, 640], [97.8, 1.6, 930, 660], [98.0, 1.6, 920, 720], [98.4, 1.6, 990, 730],
    [98.7, 1.6, 950, 700], [99.4, 1.6, 960, 730], [99.8, 1.6, 960, 720], [100.2, 1.7, 1010, 690], [101.4, 1.75, 960, 670],
    [102.3, 1.75, 960, 690], [102.9, 1.42, 960, 700], [106.2, 1.42, 985, 700], [107.0, 1.4, 1040, 700], [107.8, 1.3, 1040, 700],
    [108.6, 1.15, 960, 620], [109.4, 1.1, 960, 600]]

# El taxi que atropella: los tres trozos comparten camino (el golpe, a media velocidad)
TAXI = [
    [1555.5, 1.3, 800, 640], [1558.0, 1.3, 860, 620], [1558.5, 1.35, 900, 640], [1558.9, 1.65, 900, 740],
    [1559.3, 1.6, 880, 740], [1559.7, 1.25, 800, 660], [1561.5, 1.2, 870, 640], [1562.2, 1.28, 960, 620],
    [1562.8, 1.28, 990, 620], [1563.4, 1.15, 1200, 600], [1564.5, 1.1, 1220, 580], [1565.0, 1.1, 1250, 600], [1565.5, 1.15, 980, 600],
    [1566.0, 1.2, 980, 640], [1567.3, 1.25, 950, 640]]
NOCHE = "eq=gamma=1.4:contrast=1.1:saturation=1.15"

CLIPS = {
    # A · 4 + 12: conduzco bien → la hostia → a peor → el mecánico
    "gta6_coche_bien_mal_mecanico": [
        T("n2", 84.4, 97.25, HOSTIA), T("n2", 97.25, 98.7, HOSTIA, vel=0.5), T("n2", 98.7, 109.4, HOSTIA),
        T("n2", 284.8, 294.4, [
            [284.8, 1.3, 945, 650], [287.2, 1.3, 945, 650], [287.8, 1.2, 985, 610], [288.6, 1.2, 985, 610], [289.2, 1.15, 950, 620],
            [289.6, 1.05, 980, 540], [290.4, 1.05, 960, 540], [290.9, 1.15, 1030, 640], [291.4, 1.3, 1020, 760],
            [292.0, 1.4, 940, 760], [293.2, 1.5, 925, 760], [294.4, 1.3, 910, 740]]),
        T("n2", 478.7, 483.4, [
            [478.7, 1.35, 930, 720], [479.5, 1.4, 930, 700], [480.5, 1.45, 1000, 700], [481.5, 1.5, 990, 720], [483.4, 1.6, 1000, 740]],
          filtro="eq=gamma=1.25"),
        T("n2", 624.5, 631.05, [
            [624.5, 1.4, 990, 700], [626.8, 1.4, 1010, 700], [628.0, 1.4, 1000, 720], [629.0, 1.4, 940, 700], [630.2, 1.35, 890, 680],
            [631.05, 1.35, 885, 680]], filtro="eq=gamma=1.2"),
        T("n2", 922.4, 931.0, [
            [922.4, 1.15, 980, 600], [924.0, 1.2, 980, 630], [924.5, 1.42, 970, 700], [928.6, 1.42, 1000, 700], [929.1, 1.42, 1000, 700],
            [929.4, 1.6, 990, 565, C]]),
        T("n2", 934.0, 936.2, [[934.0, 1.55, 990, 540]]),   # lo arregla (el menú queda fuera del encuadre)
        T("n2", 939.6, 943.0, [
            [939.6, 1.1, 900, 600], [941.5, 1.2, 930, 640], [943.0, 1.35, 960, 690]]),
    ],
    # B · 1
    "gta6_taxi_te_atropella": [
        T("n3", 1549.2, 1551.05, [[1549.2, 1.15, 930, 540], [1551.05, 1.3, 930, 600]], filtro="eq=gamma=1.2"),
        T("n3", 1555.5, 1558.8, TAXI, filtro=NOCHE), T("n3", 1558.8, 1559.7, TAXI, vel=0.5, filtro=NOCHE),
        T("n3", 1559.7, 1567.3, TAXI, filtro=NOCHE),
    ],
    # C · 2
    "gta6_vuelta_de_campana": [
        T("n3", 86.2, 99.4, [
            [86.2, 1.15, 975, 580], [88.8, 1.15, 970, 580], [89.1, 1.15, 1000, 600], [89.45, 1.15, 930, 600],
            [89.5, 1.6, 930, 530, C], [90.0, 1.7, 920, 530], [91.0, 1.8, 930, 520], [91.5, 1.8, 1000, 530], [92.5, 1.9, 1030, 520],
            [93.1, 1.9, 990, 540],
            [93.2, 1.15, 960, 700, C], [94.0, 1.15, 1080, 700], [94.5, 1.35, 860, 640], [95.0, 1.4, 980, 690], [96.0, 1.4, 950, 700],
            [96.5, 1.4, 930, 730], [97.0, 1.5, 920, 740], [97.5, 1.6, 930, 760], [99.4, 1.6, 970, 760]]),
    ],
    # D · 3
    "gta6_tigre_gatito": [
        T("n4", 3838.0, 3849.25, [
            [3838.0, 1.35, 800, 450], [3838.6, 1.35, 790, 470], [3839.3, 1.35, 760, 490], [3840.2, 1.5, 1000, 420], [3841.0, 1.6, 690, 440], [3842.0, 1.65, 570, 450],
            [3842.5, 1.5, 560, 470], [3843.0, 1.2, 760, 600], [3845.0, 1.3, 800, 640], [3845.4, 1.42, 900, 700], [3846.1, 1.42, 900, 700],
            [3846.4, 1.15, 980, 480], [3847.0, 1.35, 880, 440], [3847.6, 1.4, 900, 430], [3848.0, 1.35, 850, 450],
            [3848.5, 1.2, 1200, 480], [3848.8, 1.3, 1080, 500], [3849.45, 1.35, 1150, 525]], filtro="eq=gamma=1.45:contrast=1.1:saturation=1.1"),
    ],
    # E · 5
    "gta6_huye_sol_azotea": [
        T("n4", 7168.0, 7174.0, [
            [7168.0, 1.1, 860, 600], [7169.3, 1.05, 800, 560], [7170.2, 1.05, 760, 560], [7171.0, 1.15, 850, 600], [7172.0, 1.25, 740, 660],
            [7174.0, 1.2, 800, 640]]),
        T("n4", 7217.0, 7223.2, [[7217.0, 1.4, 930, 600], [7221.0, 1.4, 940, 640], [7222.0, 1.4, 900, 640], [7222.7, 1.3, 720, 640], [7223.2, 1.2, 640, 600]]),
        T("n4", 7224.95, 7228.4, [[7224.95, 1.1, 660, 600], [7225.5, 1.15, 680, 600], [7226.9, 1.2, 800, 600], [7228.4, 1.2, 840, 640]]),
        T("n4", 7336.5, 7345.2, [
            [7336.5, 1.2, 860, 600], [7337.5, 1.15, 640, 600], [7338.9, 1.2, 740, 600], [7339.6, 1.25, 1000, 600], [7341.7, 1.3, 1020, 600],
            [7343.8, 1.25, 950, 620], [7345.2, 1.2, 1040, 620]], filtro="eq=gamma=1.3"),
        T("n4", 7486.8, 7492.2, [[7486.8, 1.05, 870, 540], [7489.5, 1.1, 880, 560], [7492.2, 1.2, 860, 600]]),
        T("n4", 7524.0, 7530.8, [[7524.0, 1.2, 880, 600], [7526.0, 1.15, 800, 600], [7530.8, 1.2, 760, 620]]),
        T("n4", 7610.0, 7617.2, [
            [7610.0, 1.4, 860, 600], [7612.0, 1.5, 840, 600], [7615.3, 1.5, 870, 640], [7615.8, 1.25, 860, 600], [7616.1, 1.3, 900, 620],
            [7616.15, 1.3, 1050, 720, C], [7617.2, 1.45, 1140, 760]]),
    ],
    # F · 6
    "gta6_golpe_y_pelea": [
        T("n3", 1003.5, 1008.0, [[1003.5, 1.05, 960, 580], [1005.5, 1.15, 1000, 600], [1006.2, 1.2, 1040, 640], [1006.9, 1.15, 1080, 640], [1008.0, 1.15, 930, 640]]),
        T("n3", 1018.0, 1022.3, [[1018.0, 1.1, 1000, 560], [1018.8, 1.15, 820, 580], [1020.5, 1.35, 900, 520], [1022.3, 1.4, 840, 480]], filtro="eq=gamma=1.15"),
        T("n3", 1023.65, 1036.6, [
            [1023.6, 1.25, 850, 640], [1025.5, 1.25, 850, 640], [1026.8, 1.25, 850, 640], [1027.9, 1.4, 900, 694], [1031.4, 1.4, 900, 694],
            [1032.1, 1.45, 910, 670], [1033.5, 1.45, 850, 650], [1034.2, 1.5, 880, 670], [1034.9, 1.45, 760, 690], [1035.6, 1.4, 800, 694],
            [1036.95, 1.4, 800, 680]], filtro="eq=gamma=1.15"),
    ],
}


def _fuente(src):
    return os.path.join(os.environ.get("CRUDO_RAIZ", ""), src)


def _hoja(cuadros, out, col, w, h):
    from PIL import Image, ImageDraw, ImageFont
    im = Image.new("RGB", (col * w, -(-len(cuadros) // col) * h))
    d, f = ImageDraw.Draw(im), ImageFont.truetype("arialbd.ttf", 18)
    for i, (a, txt) in enumerate(cuadros):
        x, y = i % col * w, i // col * h
        im.paste(a, (x, y))
        d.rectangle((x, y, x + 72, y + 20), fill=0)
        d.text((x + 2, y), txt, fill=(255, 255, 0), font=f)
    im.save(out, quality=88)
    print(out, len(cuadros))


def _leer(src, t0, dur, paso, w, h, filtro=""):
    import numpy as np
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t0:.3f}", "-t", f"{dur:.3f}", "-i", src, "-an", "-vf",
                        f"{filtro}select='isnan(prev_selected_t)+gte(t-prev_selected_t\\,{paso - 0.004})',scale={w}:{h}", "-fps_mode", "vfr",
                        "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(r, np.uint8).reshape(-1, h, w, 3)


def preview(nombre, sal, paso):
    import cv2
    from PIL import Image
    cu = []
    for t in CLIPS[nombre]:
        fr = _leer(_fuente(t["src"]), t["t0"], t["t1"] - t["t0"], paso, 1920, 1080, t.get("filtro", "") + ("," if t.get("filtro") else ""))
        ts = [t["t0"] + i * paso for i in range(len(fr))]
        z, x, y = crudo.ventanas(t["camino"], ts)
        for i, a in enumerate(fr):
            cu.append((Image.fromarray(cv2.resize(crudo.encuadrar(a, z[i], x[i], y[i]), (320, 240), interpolation=cv2.INTER_AREA)), f"{ts[i]:.1f}"))
    _hoja(cu, os.path.join(sal, nombre + "_prev.jpg"), 6, 320, 240)


def mosaico(nombre, sal):
    from PIL import Image
    fr = _leer(os.path.join(sal, nombre + ".mp4"), 0, 999, 0.5, 216, 384)
    _hoja([(Image.fromarray(a), f"{i * 0.5:.1f}") for i, a in enumerate(fr)], os.path.join(sal, nombre + "_mosaico.jpg"), 12, 216, 384)


if __name__ == "__main__":
    args = sys.argv[1:]
    paso = float(args.pop(args.index("--preview") + 1)) if "--preview" in args else None
    solo_mos = "--mosaico" in args
    args = [a for a in args if not a.startswith("--")]
    sal = os.path.abspath(args[0])
    os.makedirs(sal, exist_ok=True)
    for k in args[1:] or list(CLIPS):
        print(k, round(sum((t["t1"] - t["t0"]) / t["vel"] for t in CLIPS[k]), 1), "s", flush=True)
        if paso:
            preview(k, sal, paso)
            continue
        if not solo_mos:
            crudo.clip(k, {"trozos": CLIPS[k]}, sal)
            if k in ("gta6_huye_sol_azotea", "gta6_coche_bien_mal_mecanico"):   # suena la radio del juego: copia muda para que él ponga su audio
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(sal, k + ".mp4"), "-an", "-c:v", "copy",
                                "-movflags", "+faststart", os.path.join(sal, k + "_sin_audio.mp4")], check=True)
        mosaico(k, sal)
