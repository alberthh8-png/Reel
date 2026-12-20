#!/usr/bin/env python3
"""Recopilatorio vertical para Albertesonrrei: "El directo más pobre de Twitch".

Une varios momentos de un directo (cámara arriba, partida/menú en el centro, karaoke con su voz),
con voz grave y lenta + zoom en las expresiones malsonantes, stickers por momento y transiciones.

La configuración (momentos, tiempos, stickers) está en MOMENTOS. Uso:
    python3 albertesonrrei/compilacion.py --dir DIR_TWITCH --salida salida/albertesonrrei/pobre [--preview 1 5 9]
DIR_TWITCH contiene frB/ frC→fr/ frD/ (JPG a 60 fps), segB.wav, segC.wav, segD.wav y tB/tC/tD.json.
"""
import argparse
import json
import math
import os
import subprocess
import sys
import wave
from multiprocessing import Pool

import numpy as np
from PIL import ImageEnhance, Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from albertesonrrei.efectos import VEL_GRAVE, frase_lenta, voz_grave  # noqa: E402
from reel import ajustar_fuente, clamp, ease_out_back, ease_out_cubic, fuente, pegar_centrado, texto_con_estilo  # noqa: E402

W, H, FPS = 1080, 1920, 60
CAM = (46, 230, 314, 378)
CAM_ENTERA = False
JUEGO = (335, 0, 1145, 720)
Y_CAM, H_CAM = 300, 597
Y_JUEGO, H_JUEGO = 900, 960
LENTO = VEL_GRAVE
TRANS = 0.3
ROSA, AMARILLO, BLANCO, OSCURO, VERDE = (255, 61, 139), (255, 210, 63), (255, 255, 255), (12, 8, 24), (60, 230, 120)
MALSONANTES = {"culo", "mierda", "puta", "puto", "putas", "putos", "joder", "coño", "polla", "pinga", "verga",
               "cabrón", "cabron", "cabrones", "cabronazo", "gilipollas", "hostia", "hostias", "cago"}
CENSURA = {"culo": "c•lo", "mierda": "m•••da", "puta": "p•ta", "puto": "p•to", "joder": "j•der", "coño": "c•ño",
           "polla": "p•lla", "pinga": "p•nga", "verga": "v•rga", "cabrón": "c•brón", "gilipollas": "g•lipollas",
           "hostia": "h•stia", "hostias": "h•stias", "cabrones": "c•brones", "cabronazo": "c•bronazo",
           "pinga": "p•nga", "cago": "c•go"}

# s = segundo dentro de cada tramo descargado (segX.mp4); stt = desplazamiento para pasar de la transcripción a s
MOMENTOS = [
    dict(id="novia", frames="frD", s_frames=10.5, wav="segD.wav", palabras="tD.json", stt=9230 - 9405,
         s0=11.0, s1=31.0,
         stickers=[dict(tipo="chat", s=13.9, hasta=19.0, texto="Alberte, tengo novia, tiene 86 años, es millonaria")],
         zooms=[]),
    dict(id="ventilador", frames="frB", s_frames=7.0, wav="segB.wav", palabras="tB.json", stt=4680 - 4685,
         s0=7.4, s1=25.7,
         stickers=[dict(tipo="ventilador", s=11.2)],
         zooms=[18.2]),
    dict(id="var", frames="fr", s_frames=112.0, wav="segC.wav", palabras="tC.json", stt=6020 - 6045,
         s0=131.0, s1=150.6,
         stickers=[dict(tipo="var", s=144.3)], golpe=134.0, zooms=[133.8]),
]


TITULOS = ("EL DIRECTO MÁS POBRE", "DE TWITCH")
TITULO_VS = None   # [[líneas amarillas], "VS", "línea blanca"]: título tipo "esto VS lo otro" (Albert, 7 dic)


FORMATO = "camara"   # "camara": cámara grande arriba · "juego": la partida ocupa casi todo y la cámara va pequeña
# formato "juego" (pedido por Albert el 20 nov): partida 4:5 a todo el ancho, cámara en miniatura y subtítulos debajo
Y_J2, H_J2 = 290, 1350
JUEGO2 = (352, 0, 928, 720)          # 576x720 del centro de la partida (sin el chat de la izquierda)
PIP_W, PIP_H, PIP_X, PIP_Y = 330, 186, 1080 - 330 - 28, 290 + 26
Y_SUBS2 = 1785
# formato "partida" (pantalla partida para TikTok/Instagram, 3 dic): su cámara GRANDE arriba y la partida debajo
Y_PC, H_PC = 290, 640                 # bloque de la cámara (1080x640)
Y_PJ = Y_PC + H_PC + 6                # la partida ocupa el resto (1080x984)
H_PJ = H - Y_PJ
JUEGO_P = (345, 0, 1135, 720)         # 790x720 del centro de la partida (proporción del bloque de abajo)
Y_SUBS_P = Y_PJ + 120


DEFORMAR = 0.0          # 0 = sin efecto · 0.45 = medio · 0.7 = fuerte (cara hinchada en los zooms de reacción)
VORTICE = 0.32          # vueltas del vórtice en las reacciones (Albert lo pidió algo más suave que 0.45, 4 dic)
CARA = (0.40, 0.42)     # centro de la cara dentro de la cámara (fracción del ancho y alto)


def deformar(img, k, cara=None):
    """Efecto meme de cara hinchada (bulto) en el centro de la cara; k entre 0 y ~0.8."""
    if k <= 0.01:
        return img
    import cv2
    a = np.asarray(img)
    h, w = a.shape[:2]
    fx, fy = cara or CARA
    cx, cy, R = w * fx, h * fy, w * 0.30
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = xx - cx, yy - cy
    r = np.sqrt(dx * dx + dy * dy) / R
    f = np.where(r < 1, 1 - k * (1 - r ** 2) ** 2, 1).astype(np.float32)
    out = cv2.remap(a, (cx + dx * f).astype(np.float32), (cy + dy * f).astype(np.float32), cv2.INTER_CUBIC,
                    borderMode=cv2.BORDER_REFLECT)
    return Image.fromarray(out)


def vortice(img, k, cara=None, radio=0.42):
    """Efecto vórtice (la cara se retuerce en espiral), el de los streamers; k = vueltas aprox. (0-1.5)."""
    if k <= 0.01:
        return img
    import cv2
    a = np.asarray(img)
    h, w = a.shape[:2]
    fx, fy = cara or (0.5, 0.5)
    cx, cy, R = w * fx, h * fy, min(w, h) * radio
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = xx - cx, yy - cy
    r = np.sqrt(dx * dx + dy * dy)
    ang = np.where(r < R, k * 2 * math.pi * (1 - r / R) ** 2, 0).astype(np.float32)
    ca, sa = np.cos(ang), np.sin(ang)
    mx, my = cx + dx * ca - dy * sa, cy + dx * sa + dy * ca
    return Image.fromarray(cv2.remap(a, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_CUBIC,
                                     borderMode=cv2.BORDER_REFLECT))


EFECTO = "vortice"      # efecto de la cara en la voz grave; Albert (6 dic) quiere que vaya cambiando de un clip a otro
EFECTO_FIJO = 0.0       # >0: el efecto de la cara va TODO el clip en su cámara, con esta intensidad (Albert, 7 dic)
EFECTOS = ("vortice", "aplastar", "vortice_lado", "bulto", "chupar", "ondas")


def efecto_cara(img, t, efecto=None, centro=(0.5, 0.45), radio=0.5):
    """Deforma su cara; t = intensidad 0-1 (sube y baja con la frase grave). Efectos:
    vortice (espiral en el centro) · vortice_lado (espiral descentrada: se retuerce media cara) ·
    aplastar (cara aplastada de arriba abajo y ensanchada) · bulto (cara hinchada, ojo de pez) ·
    chupar (cara chupada hacia dentro) · ondas (cara ondulando como en un espejo de feria) ·
    temblor (golpe de zoom girado y movido). Albert (20 dic): vortice/aplastar/bulto de normal; temblor solo si se enfada."""
    efecto = efecto or EFECTO
    if t <= 0.01:
        return img
    if efecto == "vortice":
        return vortice(img, VORTICE * t, centro, radio)
    if efecto == "vortice_lado":
        return vortice(img, 0.36 * t, (centro[0] - 0.15, centro[1] + 0.05), radio * 0.75)
    if efecto == "bulto":
        return deformar(img, 0.6 * t, centro)
    if efecto == "temblor":   # zoom con temblor (Albert, 20 dic): solo cuando se enfada / "me cago en la puta"
        import random, cv2
        w, h = img.size
        z = 1 + 0.45 * t
        cw, ch = w / z, h / z
        cx = min(max(w * centro[0] + random.uniform(-0.03, 0.03) * w * t, cw / 2), w - cw / 2)
        cy = min(max(h * centro[1] + random.uniform(-0.03, 0.03) * h * t, ch / 2), h - ch / 2)
        out = img.crop((int(cx - cw / 2), int(cy - ch / 2), int(cx + cw / 2), int(cy + ch / 2))).resize((w, h), Image.LANCZOS)
        out = out.rotate(random.uniform(-4, 4) * t, resample=Image.BICUBIC, fillcolor=(0, 0, 0))
        a = np.asarray(out, np.float32)
        k = np.full((1, 21), 1 / 21, np.float32)
        return Image.fromarray(np.clip(a * (1 - 0.4 * t) + cv2.filter2D(a, -1, k) * 0.4 * t, 0, 255).astype(np.uint8))
    import cv2
    a = np.asarray(img)
    h, w = a.shape[:2]
    cx, cy, R = w * centro[0], h * centro[1], min(w, h) * radio
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    dx, dy = xx - cx, yy - cy
    r = np.sqrt(dx * dx + dy * dy) / R
    g = np.where(r < 1, (1 - r ** 2) ** 2, 0).astype(np.float32)
    if efecto == "aplastar":
        mx, my = cx + dx * (1 - 0.4 * t * g), cy + dy * (1 + 1.1 * t * g)
    elif efecto == "chupar":
        f = 1 + 0.5 * t * g
        mx, my = cx + dx * f, cy + dy * f
    else:   # ondas
        fase = t * 6.0
        mx = xx + 0.05 * w * t * np.sin(yy / h * 2 * math.pi * 3 + fase) * (0.3 + g)
        my = yy + 0.02 * h * t * np.sin(xx / w * 2 * math.pi * 2 + fase) * (0.3 + g)
    return Image.fromarray(cv2.remap(a, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_CUBIC,
                                     borderMode=cv2.BORDER_REFLECT))


def cara_grande(src, p, cara=None, lado=None, zoom_base=0.85):
    """Recorte cuadrado de su cara (zoom) para las reacciones; p = progreso 0-1 del momento."""
    x0, y0, x1, y1 = CAM
    fx, fy = cara or CARA
    cx, cy = x0 + (x1 - x0) * fx, y0 + (y1 - y0) * fy
    zin = zoom_base - 0.15 * ease_out_cubic(min(1, p / 0.5))      # se va acercando
    l = (y1 - y0) * zin
    cx = min(max(cx, x0 + l / 2), x1 - l / 2)
    cy = min(max(cy, y0 + l / 2), y1 - l / 2)
    n = lado or W
    im = src.resize((n, n), Image.LANCZOS, box=(cx - l / 2, cy - l / 2, cx + l / 2, cy + l / 2))
    im = im.filter(ImageFilter.GaussianBlur(1.2)).filter(ImageFilter.UnsharpMask(radius=3, percent=90, threshold=2))
    return im


def zoom_punto(box, m, s):
    """"zoom_punto": [[s, dur, cx, cy, zoom]] (segundos del vídeo; centro en 1280x720): la partida se acerca a ese punto
    (p. ej. donde la caja fuerte aplasta al ciclista) con entrada y salida suaves (Albert, 7 dic)."""
    for s0, dur, zx, zy, zf in m.get("zoom_punto", []):
        if s0 <= s < s0 + dur:
            k = (s - s0) / dur
            env = ease_out_cubic(min(1, k / 0.2)) if k < 0.8 else 1 - ease_out_cubic((k - 0.8) / 0.2)
            z = 1 + (zf - 1) * env
            bx0, by0, bx1, by1 = box
            bw, bh = (bx1 - bx0) / z, (by1 - by0) / z
            mx = (bx0 + bx1) / 2 + (zx - (bx0 + bx1) / 2) * env
            my = (by0 + by1) / 2 + (zy - (by0 + by1) / 2) * env
            mx, my = min(max(mx, bw / 2), 1280 - bw / 2), min(max(my, bh / 2), 720 - bh / 2)
            return (mx - bw / 2, my - bh / 2, mx + bw / 2, my + bh / 2)
    return box


def zoom_sigue(box, m, s):
    """"zoom_sigue": [{"puntos": [[s, x, y], ...], "zoom": 1.9, "rampa": 0.7}]: la partida se acerca a algo que se mueve
    (p. ej. el avión colgado en el aire, Albert 10 dic) siguiendo sus posiciones en 1280x720, con entrada y salida suaves."""
    for zs in m.get("zoom_sigue", []):
        pts, zf, r = zs["puntos"], float(zs["zoom"]), float(zs.get("rampa", 0.7))
        if not (pts[0][0] <= s < pts[-1][0]):
            continue
        zx, zy = pts[-1][1], pts[-1][2]
        for (ta, xa, ya), (tb, xb, yb) in zip(pts, pts[1:]):
            if ta <= s < tb:
                k = (s - ta) / (tb - ta)
                zx, zy = xa + (xb - xa) * k, ya + (yb - ya) * k
        env = min(1.0, (s - pts[0][0]) / r, (pts[-1][0] - s) / r)
        env = (1 - math.cos(math.pi * max(0.0, env))) / 2
        z = 1 + (zf - 1) * env
        bx0, by0, bx1, by1 = box
        bw, bh = (bx1 - bx0) / z, (by1 - by0) / z
        mx = (bx0 + bx1) / 2 + (zx - (bx0 + bx1) / 2) * env
        my = (by0 + by1) / 2 + (zy - (by0 + by1) / 2) * env
        mx, my = min(max(mx, bw / 2), 1280 - bw / 2), min(max(my, bh / 2), 720 - bh / 2)
        return (mx - bw / 2, my - bh / 2, mx + bw / 2, my + bh / 2)
    return box


def panel_chat(src, hd, zc, wp, hp):
    """"zoom_chat": [{"s", "hasta", "box": [x0, y0, x1, y1] (1280x720), "nitidos": [[x0, y0, x1, y1], ...], "hd": dir}]:
    la partida se cambia por el chat de la pantalla en grande; solo se leen las líneas "nitidos", el resto desenfocado
    (Albert, 20 dic). "hd": recortes del chat a 1080p (f_00001.jpg… con la misma numeración que los fotogramas)."""
    x0, y0, x1, y1 = zc["box"]
    reg = Image.open(hd).convert("RGB") if hd and os.path.exists(hd) else src.crop((int(x0), int(y0), int(x1), int(y1)))
    wr = wp - 60
    hr = int(round(reg.height * wr / reg.width))
    big = reg.resize((wr, hr), Image.LANCZOS).filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=2))
    if zc.get("realce", True):   # el HUD del juego (barras verdes) tapa el texto blanco: menos color y algo más oscuro
        big = ImageEnhance.Brightness(ImageEnhance.Color(big).enhance(0.35)).enhance(0.85)
        big = ImageEnhance.Contrast(big).enhance(1.35)
    mask = Image.new("L", (wr, hr), 0)
    d = ImageDraw.Draw(mask)
    kx, ky = wr / (x1 - x0), hr / (y1 - y0)
    for a, b, c, e in zc.get("nitidos", []):
        d.rectangle(((a - x0) * kx, (b - y0) * ky, (c - x0) * kx, (e - y0) * ky), fill=255)
    borroso = Image.eval(big.filter(ImageFilter.GaussianBlur(11)), lambda v: int(v * 0.55))
    comp = Image.composite(big, borroso, mask.filter(ImageFilter.GaussianBlur(3)))
    fondo = src.resize((wp, hp), Image.BILINEAR, box=JUEGO_P).filter(ImageFilter.GaussianBlur(28))
    fondo = Image.eval(fondo, lambda v: int(v * 0.4))
    marco = Image.new("RGB", (wr + 12, hr + 12), ROSA)
    marco.paste(comp, (6, 6))
    fondo.paste(marco, ((wp - marco.width) // 2, (hp - marco.height) // 2))
    return fondo


def caja_juego(m, s):
    """Recorte de la partida en el formato "juego" antes de "alejar": "box", "crop_x" y "zoom_sigue"."""
    box = tuple(m["box"]) if "box" in m else JUEGO2  # recorte fijo (x0, y0, x1, y1) en 1280x720
    if "crop_x" in m:  # clips de consola: el encuadre 4:5 sigue al personaje ([[t, x_centro], ...] en 1280x720)
        kx = m["crop_x"]
        cx = kx[0][1] if s <= kx[0][0] else kx[-1][1]
        for (ta, xa), (tb, xb) in zip(kx, kx[1:]):
            if ta <= s < tb:
                k = (s - ta) / (tb - ta)
                cx = xa + (xb - xa) * (1 - math.cos(math.pi * k)) / 2
        cx = min(max(cx, 288), 1280 - 288)
        box = (cx - 288, 0, cx + 288, 720)
    return zoom_sigue(box, m, s)


def cargar_config(ruta):
    """Lee momentos y títulos de un JSON (si no, se usan los de "El directo más pobre")."""
    global MOMENTOS, TITULOS, FORMATO, CAM, CAM_ENTERA, DEFORMAR, CARA, TITULO_VS
    TITULO_VS = None
    cfg = json.load(open(ruta))
    DEFORMAR = float(cfg.get("deformar", 0.0))
    global VORTICE, EFECTO, EFECTO_FIJO
    EFECTO_FIJO = float(cfg.get("efecto_fijo", 0.0))
    VORTICE = float(cfg.get("vortice", VORTICE))
    EFECTO = cfg.get("efecto", "vortice")
    if cfg.get("cara"):
        CARA = tuple(cfg["cara"])
    if cfg.get("cam"):  # posición de la cámara en el 1280x720 (cambia según la escena del directo)
        CAM = tuple(cfg["cam"])
    CAM_ENTERA = bool(cfg.get("cam_entera"))  # cámara con su forma real, sin recortar ni ampliar de más
    MOMENTOS = cfg["momentos"]
    if cfg.get("vortice_en_grave", True):
        # regla de Albert (4 dic): el vórtice va A LA VEZ que la frase con voz grave (su cara en grande + vórtice);
        # las reacciones en silencio sueltas se quitan, salvo las de "solo cara" (intensidad 0, juego en negro)
        for m in MOMENTOS:
            gr = [(a, b) for a, b in m.get("graves", []) if m["s0"] <= a < m["s1"]]
            if gr:
                # "efectos" (opcional): un efecto de cara por frase grave, en el mismo orden (Albert, 7 dic: que cambien)
                ef = dict(zip(map(tuple, m.get("graves", [])), m.get("efectos", [])))
                m["reacciones"] = [r for r in m.get("reacciones", []) if len(r) > 2 and r[2] == 0] + \
                    [[a, (min(b, m["s1"]) - a) / LENTO + 0.25] + ([VORTICE, ef[(a, b)]] if (a, b) in ef else [])
                     for a, b in gr]
    TITULO_VS = cfg.get("titulo_vs")
    TITULOS = tuple(cfg.get("titulos") or (" ", " "))
    FORMATO = cfg.get("formato", "camara")


def limpia(txt):
    return txt.lower().strip(".,;:!?¡¿«»\"'-")


class Linea:
    """Línea de tiempo: tramos (momento, s0, s1, velocidad) en orden, con transiciones."""

    def __init__(self, dir_):
        self.tramos = []
        self.lentos = []
        self.cortes = []
        self.palabras = {}
        u = 0.0
        for m in MOMENTOS:
            ws = [w for w in json.load(open(os.path.join(dir_, m["palabras"])))["words"] if w.get("type") == "word"]
            self.palabras[m["id"]] = ws
            feas = []
            for k, w in enumerate(ws):
                if limpia(w["text"]) not in MALSONANTES:
                    continue
                ini, fin, _, _ = frase_lenta(ws, k)  # la frase entera, no solo la palabra
                a = max(ini + m["stt"] - 0.04, m["s0"])
                b = min(fin + m["stt"] + 0.1, m["s1"])
                if a < b and m["s0"] <= a < m["s1"] and m["s0"] <= w["start"] + m["stt"] <= m["s1"]:
                    if feas and a < feas[-1][1]:
                        feas[-1] = (feas[-1][0], max(b, feas[-1][1]))
                    else:
                        feas.append((a, b))
            if "graves" in m:  # frases elegidas a mano: solo esas van con voz grave
                feas = [(max(a, m["s0"]), min(b, m["s1"])) for a, b in m["graves"] if m["s0"] <= a < m["s1"]]
            if self.tramos and not m.get("suave"):
                self.cortes.append(u)
            s = m["s0"]
            for a, b in feas:
                if a > s:
                    self.tramos.append((u, m, s, a, 1.0))
                    u += a - s
                self.tramos.append((u, m, a, b, LENTO))
                self.lentos.append((u, u + (b - a) / LENTO))
                u += (b - a) / LENTO
                s = b
            self.tramos.append((u, m, s, m["s1"], 1.0))
            u += m["s1"] - s
        self.total = u

    def en(self, u):
        for u0, m, s0, s1, v in reversed(self.tramos):
            if u >= u0:
                return m, min(s1, s0 + (u - u0) * v)
        u0, m, s0, s1, v = self.tramos[0]
        return m, s0

    def u_de(self, mid, s):
        for u0, m, s0, s1, v in self.tramos:
            if m["id"] == mid and s0 <= s <= s1:
                return u0 + (s - s0) / v
        return None


class Editor:
    def __init__(self, dir_):
        self.dir = dir_
        self.L = Linea(dir_)
        self.titulo1 = texto_con_estilo(TITULOS[0], ajustar_fuente(TITULOS[0], 940, 78, tam_min=48, borde=10), AMARILLO + (255,), borde=10,
                                        color_borde=OSCURO, brillo=ROSA)
        self.titulo2 = texto_con_estilo(TITULOS[1], ajustar_fuente(TITULOS[1], 940, 64, tam_min=40, borde=8), BLANCO + (255,), borde=8, color_borde=OSCURO)
        self.vs = None
        self.memes = {}
        if TITULO_VS:   # amarillo arriba (1-2 líneas), "VS" rosa en medio y la línea blanca debajo, separada
            arriba, vs, abajo = TITULO_VS
            tope = 62 if len(arriba) + (1 if isinstance(abajo, str) else len(abajo)) <= 3 else 54
            fa = min((ajustar_fuente(l, 960, tope, tam_min=40, borde=9) for l in arriba), key=lambda f: f.size)  # mismo tamaño
            self.vs = [texto_con_estilo(l, fa, AMARILLO + (255,), borde=9, color_borde=OSCURO, brillo=ROSA) for l in arriba]
            if vs:   # sin "VS": título de varias líneas, amarillo arriba y blanco debajo
                self.vs.append(texto_con_estilo(vs, fuente(54), ROSA + (255,), borde=8, color_borde=OSCURO))
            abajo = [abajo] if isinstance(abajo, str) else abajo
            self.vs_n_amarillas = len(arriba)
            for l in abajo:   # la parte blanca puede ir en una o dos líneas
                self.vs.append(texto_con_estilo(l, ajustar_fuente(l, 960, 58 if len(abajo) == 1 else 46, tam_min=34,
                                                                  borde=8), BLANCO + (255,), borde=8, color_borde=OSCURO))
        self.fondo = Image.new("RGB", (W, H), (13, 9, 24))
        d = ImageDraw.Draw(self.fondo)
        if FORMATO == "partida":
            d.rectangle((0, Y_PC - 6, W, Y_PC - 1), fill=ROSA)
            d.rectangle((0, Y_PJ - 6, W, Y_PJ - 1), fill=ROSA)
        elif FORMATO == "juego":
            d.rectangle((0, Y_J2 - 6, W, Y_J2 - 1), fill=ROSA)
            d.rectangle((0, Y_J2 + H_J2, W, Y_J2 + H_J2 + 5), fill=ROSA)
        else:
            d.rectangle((0, Y_CAM - 6, W, Y_CAM - 1), fill=ROSA)
            d.rectangle((0, Y_JUEGO - 3, W, Y_JUEGO + 2), fill=ROSA)
        mask = Image.new("L", (PIP_W, PIP_H), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, PIP_W - 1, PIP_H - 1), 22, fill=255)
        self.pip_mask = mask
        self.st = {"var": self._var(), "ventilador": self._ventilador()}
        self.chat = {}
        self.bloques = self._bloques()

    # --- stickers ---
    def _caja(self, w, h, relleno=(20, 20, 30, 255), borde=BLANCO):
        img = Image.new("RGBA", (w + 40, h + 50), (0, 0, 0, 0))
        sombra = Image.new("RGBA", img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sombra).rounded_rectangle((26, 30, w + 26, h + 30), radius=30, fill=(0, 0, 0, 160))
        img.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(10)))
        ImageDraw.Draw(img).rounded_rectangle((20, 20, w + 20, h + 20), radius=30, fill=relleno,
                                              outline=borde + (255,), width=5)
        return img

    def _var(self):
        img = self._caja(560, 150)
        d = ImageDraw.Draw(img)
        d.rounded_rectangle((45, 45, 165, 145), radius=12, outline=BLANCO + (255,), width=6)
        d.line((80, 145, 70, 160), fill=BLANCO + (255,), width=6)
        d.line((130, 145, 140, 160), fill=BLANCO + (255,), width=6)
        d.text((105, 95), "VAR", font=fuente(40), fill=AMARILLO + (255,), anchor="mm")
        d.text((195, 70), "VAR", font=fuente(56), fill=BLANCO + (255,), anchor="lm")
        d.text((195, 130), "REVISANDO", font=fuente(44), fill=(255, 80, 80, 255), anchor="lm")
        return img

    def _ventilador(self):
        img = self._caja(820, 150, relleno=(255, 255, 255, 255), borde=(20, 20, 30))
        d = ImageDraw.Draw(img)
        cx, cy = 100, 95  # ventilador dibujado
        d.ellipse((cx - 55, cy - 55, cx + 55, cy + 55), outline=(20, 20, 30, 255), width=6)
        for k in range(3):
            a = math.radians(k * 120)
            d.ellipse((cx + 28 * math.cos(a) - 18, cy + 28 * math.sin(a) - 18, cx + 28 * math.cos(a) + 18,
                       cy + 28 * math.sin(a) + 18), fill=(45, 120, 255, 255))
        d.ellipse((cx - 8, cy - 8, cx + 8, cy + 8), fill=(20, 20, 30, 255))
        d.text((180, 70), "CÁMARA APOYADA", font=fuente(50), fill=(20, 12, 30, 255), anchor="lm")
        d.text((180, 128), "EN UN VENTILADOR", font=fuente(50), fill=(45, 120, 255, 255), anchor="lm")
        return img

    def _texto(self, lineas):
        k = tuple(lineas)
        if k not in self.chat:
            img = self._caja(820, 40 + 66 * len(lineas), relleno=(255, 255, 255, 255), borde=(20, 20, 30))
            d = ImageDraw.Draw(img)
            for i, l in enumerate(lineas):
                d.text((430, 75 + 66 * i), l, font=fuente(54), fill=((20, 12, 30) if i == 0 else (230, 40, 70)) + (255,),
                       anchor="mm")
            self.chat[k] = img
        return self.chat[k]

    def _numero(self, txt):
        """Número grande de la cuenta atrás del Top 3 (amarillo con brillo rosa)."""
        k = ("num", txt)
        if k not in self.chat:
            self.chat[k] = texto_con_estilo(txt, fuente(330), AMARILLO + (255,), borde=18, color_borde=OSCURO, brillo=ROSA)
        return self.chat[k]

    def _chat(self, texto):
        if texto not in self.chat:
            f = fuente(44)
            lineas, act = [], ""
            for p in texto.split():
                prueba = (act + " " + p).strip()
                if f.getbbox(prueba)[2] > 760:
                    lineas.append(act)
                    act = p
                else:
                    act = prueba
            lineas.append(act)
            img = self._caja(860, 90 + 58 * len(lineas), relleno=(24, 22, 38, 245), borde=(145, 70, 255))
            d = ImageDraw.Draw(img)
            d.text((60, 62), "CHAT", font=fuente(36), fill=(145, 70, 255, 255), anchor="lm")
            for k, l in enumerate(lineas):
                d.text((60, 115 + 58 * k), l, font=f, fill=BLANCO + (255,), anchor="lm")
            self.chat[texto] = img
        return self.chat[texto]

    # --- subtítulos ---
    def _bloques(self):
        bloques = []
        for m in MOMENTOS:
            act = []
            for w in self.L.palabras[m["id"]]:
                s0, s1 = w["start"] + m["stt"], w["end"] + m["stt"]
                if s0 < m["s0"] - 0.1 or s0 > m["s1"]:
                    continue
                txt = w["text"].strip()
                base = limpia(txt)
                if not base:  # signos sueltos de la transcripción (".", "¿") fuera
                    continue
                if base in CENSURA:
                    txt = txt.lower().replace(base, CENSURA[base])
                u0 = self.L.u_de(m["id"], max(s0, m["s0"]))
                u1 = self.L.u_de(m["id"], min(s1, m["s1"]))
                if u0 is None or u1 is None:
                    continue
                act.append((txt, u0, u1))
                if len(act) >= 3 or txt.endswith((".", "?", "!", ",")):
                    bloques.append(act)
                    act = []
            if act:
                bloques.append(act)
        return bloques

    def _subs(self, frame, u):
        bloque = None
        for k, b in enumerate(self.bloques):
            sig = self.bloques[k + 1][0][1] if k + 1 < len(self.bloques) else self.L.total + 1
            if b[0][1] - 0.03 <= u < min(b[-1][2] + 0.4, sig - 0.03):
                bloque = b
        if bloque is None:
            return
        f = fuente(72)
        palabras = [p.upper() for p, _, _ in bloque]
        anchos = [f.getbbox(p, stroke_width=8)[2] for p in palabras]
        esp = 22
        total = sum(anchos) + esp * (len(palabras) - 1)
        esc = min(1.0, (W - 200) / total)
        x = (W - total * esc) / 2
        for (p, a, b), txt, w in zip(bloque, palabras, anchos):
            ac = a <= u < b + 0.05
            capa = texto_con_estilo(txt, f, (AMARILLO if ac else BLANCO) + (255,), borde=9, color_borde=(0, 0, 0))
            ys = Y_SUBS2 if FORMATO == "juego" else Y_SUBS_P if FORMATO == "partida" else 1400
            pegar_centrado(frame, capa, x + w * esc / 2, ys - (6 if ac else 0), escala=esc * (1.1 if ac else 1.0))
            x += (w + esp) * esc

    # --- fotograma ---
    def render(self, n):
        u = n / FPS
        m, s = self.L.en(u)
        # "congelar": desde ese segundo se queda la imagen quieta (p. ej. si el juego abre un menú mientras habla)
        i = max(1, int(round((min(s, m.get("congelar", s)) - m["s_frames"]) * FPS)) + 1)
        ruta = os.path.join(self.dir, m["frames"], f"f_{i:05d}.jpg")
        while not os.path.exists(ruta) and i > 1:
            i -= 1
            ruta = os.path.join(self.dir, m["frames"], f"f_{i:05d}.jpg")
        src = Image.open(ruta).convert("RGB")
        zoom = 1.0
        for a, b in self.L.lentos:
            if a - 0.05 <= u < b + 0.15:
                zoom = max(zoom, 1 + 0.3 * ease_out_cubic((u - a + 0.05) / 0.12))
        kdef = 0.0
        for sz in m.get("zooms", []):
            uz = self.L.u_de(m["id"], sz)
            if uz is not None and uz <= u < uz + 2.5:
                k = (u - uz) / 2.5
                env = math.sin(min(k * 4, 1) * math.pi / 2) * (1 - max(0, (k - 0.75) / 0.25))
                zoom = max(zoom, 1 + 0.22 * env)
                kdef = max(kdef, env)
        kdef *= float(m.get("deformar", DEFORMAR))
        cara_m = tuple(m["cara"]) if m.get("cara") else None
        x0, y0, x1, y1 = CAM
        cw, ch = (x1 - x0) / zoom, (y1 - y0) / zoom
        cx, cy = (x0 + x1) / 2 + 10 * (zoom - 1) / 0.22, (y0 + y1) / 2 - 8 * (zoom - 1) / 0.22
        cam = src.resize((W, H_CAM), Image.LANCZOS, box=(cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2))
        frame = self.fondo.copy()
        if FORMATO == "juego":
            box = caja_juego(m, s)
            if (m.get("sin_cam") or m.get("zoom_juego")) and zoom > 1:  # zoom sobre la partida (sin cámara, o pedido)
                bx0, by0, bx1, by1 = box
                mx, my, hw, hh = (bx0 + bx1) / 2, (by0 + by1) / 2 - 40 * (zoom - 1), (bx1 - bx0) / 2 / zoom, (by1 - by0) / 2 / zoom
                box = (mx - hw, my - hh, mx + hw, my + hh)
            if m.get("alejar"):  # se ve más de la partida: recorte más ancho y relleno arriba/abajo con la misma imagen desenfocada
                f = m["alejar"]
                bx0, by0, bx1, by1 = box
                cx, cy = (bx0 + bx1) / 2, (by0 + by1) / 2
                bw, bh = min(1280, (bx1 - bx0) * f), min(720, (by1 - by0) * f)
                bx0 = min(max(cx - bw / 2, 0), 1280 - bw)
                by0 = min(max(cy - bh / 2, 0), 720 - bh)
                region = (bx0, by0, bx0 + bw, by0 + bh)
                fondo_j = src.resize((W, H_J2), Image.BILINEAR, box=box).filter(ImageFilter.GaussianBlur(28))
                fondo_j = Image.eval(fondo_j, lambda v: int(v * 0.55))
                hh = min(H_J2, int(round(W * bh / bw)))
                fondo_j.paste(src.resize((W, hh), Image.LANCZOS, box=region), (0, (H_J2 - hh) // 2))
                juego = fondo_j
            else:
                juego = src.resize((W, H_J2), Image.LANCZOS, box=box)
            if m.get("brillo"):  # escenas muy oscuras: se aclara solo la partida (gamma + algo de color)
                g = float(m["brillo"])
                lut = [min(255, int(round(255 * (v / 255) ** (1 / g)))) for v in range(256)]
                juego = ImageEnhance.Color(juego.point(lut * 3)).enhance(1.15)
            for zc in m.get("zoom_chat", []):
                if zc["s"] <= s < zc["hasta"]:
                    juego = panel_chat(src, os.path.join(self.dir, zc["hd"], f"f_{i:05d}.jpg") if zc.get("hd") else None, zc, W, H_J2)
            frame.paste(juego.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2)), (0, Y_J2))
        if FORMATO == "juego" and not m.get("sin_cam"):
            # cámara en miniatura; crece un poco en las reacciones (voz grave / zoom)
            x0, y0, x1, y1 = CAM
            if CAM_ENTERA:
                # cámara entera con su forma real (sin recortar arriba/abajo), poca ampliación y limpieza suave
                esc = 1 + 0.15 * min(1.0, (zoom - 1) / 0.22)
                pw = int(PIP_W * 0.92 * esc); ph = int(pw * (y1 - y0) / (x1 - x0))
                pip = src.crop((x0 + 1, y0 + 1, x1 - 1, y1 - 1)).filter(ImageFilter.GaussianBlur(0.45))
                pip = pip.resize((pw, ph), Image.LANCZOS)
                r, g, b = pip.split()  # piel menos rojiza
                pip = Image.merge("RGB", (r.point(lambda v: int(v * 0.95)), g, b.point(lambda v: min(255, int(v * 1.03)))))
                pip = ImageEnhance.Contrast(pip).enhance(1.05)
            else:
                esc = 1 + 0.45 * min(1.0, (zoom - 1) / 0.22)
                pw, ph = int(PIP_W * esc), int(PIP_H * esc)
                pip = src.resize((pw, ph), Image.LANCZOS, box=(x0, y0 + (y1 - y0 - (x1 - x0) * PIP_H / PIP_W) / 2,
                                                             x1, y0 + (y1 - y0 + (x1 - x0) * PIP_H / PIP_W) / 2))
            pip = deformar(pip, kdef, cara_m)
            borde = Image.new("RGB", (pw + 12, ph + 12), ROSA)
            mk = self.pip_mask.resize((pw + 12, ph + 12))
            px, py = W - pw - 28 - 6, Y_J2 + 20
            frame.paste(borde, (px, py), mk)
            nit = ImageFilter.UnsharpMask(radius=1.4, percent=40, threshold=3) if CAM_ENTERA else \
                ImageFilter.UnsharpMask(radius=2, percent=80, threshold=2)
            frame.paste(pip.filter(nit), (px + 6, py + 6),
                        self.pip_mask.resize((pw, ph)))
        elif FORMATO == "partida":
            # cámara grande arriba, con su proporción (se recorta un poco arriba y abajo) y zoom en las reacciones
            x0, y0, x1, y1 = CAM
            cw = (x1 - x0) / zoom
            ch = cw * H_PC / W
            cx = (x0 + x1) / 2
            cy = min(max(y0 + (y1 - y0) * 0.45, y0 + ch / 2), y1 - ch / 2)
            camp = src.crop((int(x0), int(y0), int(x1), int(y1))).filter(ImageFilter.GaussianBlur(0.5))
            bx0, by0 = max(0.0, cx - cw / 2 - int(x0)), max(0.0, cy - ch / 2 - int(y0))
            bx1, by1 = min(camp.width, bx0 + cw), min(camp.height, by0 + ch)
            camp = camp.resize((W, H_PC), Image.LANCZOS, box=(bx0 + 1, by0 + 1, bx1 - 1, by1 - 1))
            camp = deformar(ImageEnhance.Contrast(camp).enhance(1.05), kdef, cara_m)
            if EFECTO_FIJO:   # el mismo efecto todo el rato en su cámara, centrado en su cara
                fx, fy = cara_m or CARA
                cen = ((x0 + (x1 - x0) * fx - int(x0) - bx0) / (bx1 - bx0), (y0 + (y1 - y0) * fy - int(y0) - by0) / (by1 - by0))
                camp = efecto_cara(camp, EFECTO_FIJO, centro=cen, radio=0.55)
            frame.paste(camp.filter(ImageFilter.UnsharpMask(radius=2.4, percent=70, threshold=3)), (0, Y_PC))
            box = zoom_punto(tuple(m["box_partida"]) if "box_partida" in m else JUEGO_P, m, s)
            juego = src.resize((W, H_PJ), Image.LANCZOS, box=box)
            if m.get("brillo"):
                g = float(m["brillo"])
                lut = [min(255, int(round(255 * (v / 255) ** (1 / g)))) for v in range(256)]
                juego = ImageEnhance.Color(juego.point(lut * 3)).enhance(1.15)
            for zc in m.get("zoom_chat", []):
                if zc["s"] <= s < zc["hasta"]:
                    juego = panel_chat(src, os.path.join(self.dir, zc["hd"], f"f_{i:05d}.jpg") if zc.get("hd") else None, zc, W, H_PJ)
            frame.paste(juego.filter(ImageFilter.UnsharpMask(radius=1.6, percent=60, threshold=2)), (0, Y_PJ))
        elif FORMATO != "juego":
            frame.paste(cam.filter(ImageFilter.UnsharpMask(radius=2.2, percent=90, threshold=2)), (0, Y_CAM))
            juego = src.resize((W, H_JUEGO), Image.LANCZOS, box=JUEGO)
            frame.paste(juego.filter(ImageFilter.UnsharpMask(radius=1.4, percent=50, threshold=2)), (0, Y_JUEGO))
        for reac in m.get("reacciones", []):  # reacción en silencio: zoom a su cara + vórtice
            sr, dur = reac[0], reac[1]
            kmax = reac[2] if len(reac) > 2 else VORTICE   # 0 = solo su cara en grande (p. ej. si el juego se queda en negro)
            ef_r = reac[3] if len(reac) > 3 else None       # efecto propio de esta frase grave (si no, el del clip)
            ur = self.L.u_de(m["id"], sr)
            if ur is None or not (ur <= u < ur + dur):
                continue
            p = (u - ur) / dur
            kv = kmax * (ease_out_cubic(min(1, p / 0.7)) if p < 0.85 else (1 - p) / 0.15)
            if EFECTO_FIJO:   # con el efecto fijo, la intensidad no cambia en la reacción (solo se acerca su cara)
                kv = EFECTO_FIJO * (VORTICE or 1)
            if FORMATO == "partida":
                lado = W
                cg = cara_grande(src, p, cara_m, lado, zoom_base=0.95).crop((0, (W - H_PC) // 2, W, (W - H_PC) // 2 + H_PC))
                frame.paste(efecto_cara(cg, kv / VORTICE if VORTICE else 0, centro=(0.5, 0.5), radio=0.75, efecto=ef_r), (0, Y_PC))
            else:
                y_ini, alto = (Y_J2, H_J2) if FORMATO == "juego" else (Y_JUEGO, H_JUEGO)
                lado = min(W, alto)
                cg = efecto_cara(cara_grande(src, p, cara_m, lado), kv / VORTICE if VORTICE else 0, centro=(0.5, 0.45), radio=0.5, efecto=ef_r)
                pop = ease_out_back(min(1, p / 0.12), 1.6)
                if pop < 0.999:
                    cg = cg.resize((max(2, int(lado * pop)), max(2, int(lado * pop))), Image.LANCZOS)
                frame.paste(cg, ((W - cg.width) // 2, y_ini + (alto - cg.height) // 2))
        for mm in m.get("memes", []):   # imagen de meme (p. ej. Mr. Increíble traumado) tapando su cámara (Albert, 7 dic)
            um = self.L.u_de(m["id"], mm["s"])
            if um is None or not (um <= u < um + mm["dur"]):
                continue
            if mm["png"] not in self.memes:
                self.memes[mm["png"]] = Image.open(os.path.join(self.dir, mm["png"])).convert("RGB")
            img = self.memes[mm["png"]]
            y0, alto = (Y_PC, H_PC) if FORMATO == "partida" else (Y_J2, H_J2) if FORMATO == "juego" else (Y_JUEGO, H_JUEGO)
            zoom = 1 + 0.10 * (u - um) / mm["dur"]          # se va acercando poco a poco
            esc = max(W / img.width, alto / img.height) * zoom if mm.get("llenar", True) else alto / img.height * zoom
            im = img.resize((int(img.width * esc), int(img.height * esc)), Image.LANCZOS)
            caja = Image.new("RGB", (W, alto), (0, 0, 0))
            caja.paste(im, ((W - im.width) // 2, int((alto - im.height) * mm.get("y", 0.4))))
            frame.paste(caja, (0, y0))
        frame = frame.convert("RGBA")
        if self.vs:
            n = len(self.vs)
            y_a, y_b = (52, 250) if n > 4 else (56, 244) if n == 4 else (64, 228)
            ys = [y_a + k * (y_b - y_a) / (n - 1) for k in range(n)] \
                if FORMATO == "partida" else \
                [70 + k * (300 - 70) / (n - 1) for k in range(n)]
            for k, (img, y) in enumerate(zip(self.vs, ys)):
                if k < self.vs_n_amarillas:   # las líneas amarillas laten un poco, como el título normal
                    pegar_centrado(frame, img, W / 2, y, escala=1 + 0.02 * max(0, math.sin(u * 5)), angulo=-1.5)
                else:
                    pegar_centrado(frame, img, W / 2, y)
        else:
            pegar_centrado(frame, self.titulo1, W / 2, 125, escala=1 + 0.03 * max(0, math.sin(u * 5)), angulo=-2)
            pegar_centrado(frame, self.titulo2, W / 2, 222)
        for st in m["stickers"]:
            us = self.L.u_de(m["id"], st["s"])
            uh = self.L.u_de(m["id"], st["hasta"]) if st.get("hasta") else None
            if us is None or u < us or (uh is not None and u > uh):
                continue
            b = u - us
            if st["tipo"] == "chat":
                pegar_centrado(frame, self._chat(st["texto"]), W / 2, st.get("y", 1080), escala=ease_out_back(b / 0.3, 2.0),
                               angulo=-2)
            elif st["tipo"] == "ventilador":
                giro = 1 + 0.04 * math.sin(b * 8)
                pegar_centrado(frame, self.st["ventilador"], W / 2, 1060, escala=ease_out_back(b / 0.35, 2.2) * giro,
                               angulo=-3)
            elif st["tipo"] == "texto":
                pegar_centrado(frame, self._texto(st["lineas"]), W / 2, 1060,
                               escala=ease_out_back(b / 0.35, 2.2) * (1 + 0.04 * math.sin(b * 8)), angulo=-3)
            elif st["tipo"] == "numero":
                sale = 1 - max(0.0, (b - (st.get("hasta", st["s"] + 1.8) - st["s"] - 0.25)) / 0.25)
                pegar_centrado(frame, self._numero(st["texto"]), W / 2, 1000,
                               escala=ease_out_back(b / 0.3, 2.4) * max(0.01, sale), angulo=-4)
            elif st["tipo"] == "var":
                pegar_centrado(frame, self.st["var"], W / 2, 1060,
                               escala=ease_out_back(b / 0.35, 2.2) * (1 + 0.05 * math.sin(b * 9)), angulo=-4)
        self._subs(frame, u)
        rgb = frame.convert("RGB")
        flash, sac, glitch = 0.0, 0.0, 0.0
        for g in ([m["golpe"]] if m.get("golpe") else []) + m.get("golpes", []):
            ug = self.L.u_de(m["id"], g)
            b = u - ug if ug is not None else -1
            if 0 <= b < 0.3:
                flash, sac = 0.28 * (1 - b / 0.3) ** 2, 26 * (1 - b / 0.3)
        for c in self.L.cortes:
            if 0 <= u - c < TRANS:
                glitch = 1 - (u - c) / TRANS
                flash = max(flash, 0.35 * glitch ** 2)
        arr = None
        if sac > 0:
            arr = np.roll(np.roll(np.asarray(rgb), int(math.cos(u * 77) * sac), 0), int(math.sin(u * 90) * sac), 1)
        if glitch > 0 or flash > 0.01:
            arr = (np.asarray(rgb) if arr is None else arr).astype(np.int16)
            if glitch > 0:
                off = int(30 * glitch)
                arr[:, :, 0] = np.roll(arr[:, :, 0], off, axis=1)
                arr[:, :, 2] = np.roll(arr[:, :, 2], -off, axis=1)
            arr = arr + int(170 * flash)
        if arr is not None:
            rgb = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        return rgb.tobytes()


def leer_wav(ruta):
    with wave.open(ruta) as w:
        sr, ch = w.getframerate(), w.getnchannels()
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    return x.reshape(-1, ch).mean(1), sr


def audio(ed, salida):
    L = ed.L
    sr = 48000
    N = int(L.total * sr)
    out = np.zeros(N, np.float32)
    cache = {}
    for u0, m, s0, s1, v in L.tramos:
        if m["wav"] not in cache:
            cache[m["wav"]] = leer_wav(os.path.join(ed.dir, m["wav"]))[0]
        x = cache[m["wav"]]
        w0 = m.get("wav_inicio", 0.0)
        seg = x[int((s0 - w0) * sr):int((s1 - w0) * sr)]
        if v != 1.0:
            seg = voz_grave(seg, sr)
        i = int(u0 * sr)
        k = min(len(seg), N - i)
        if k > 0:
            out[i:i + k] += seg[:k]
    rng = np.random.default_rng(4)
    for c in L.cortes:  # whoosh en cada corte
        Lw = int(0.35 * sr)
        t = np.arange(Lw) / sr
        r = rng.standard_normal(Lw)
        wv = np.convolve(r, np.ones(30) / 30, "same") * np.sin(np.pi * t / 0.35) ** 2 * 0.5
        i = int((c - 0.2) * sr)
        out[i:i + Lw] += wv[:max(0, N - i)]
    for m in MOMENTOS:
        for g in ([m["golpe"]] if m.get("golpe") else []) + m.get("golpes", []):
            ug = L.u_de(m["id"], g)
            Lb = int(0.6 * sr)
            tb = np.arange(Lb) / sr
            boom = np.sin(2 * np.pi * (45 * tb + 30 * (1 - np.exp(-tb * 8)))) * np.exp(-tb * 6) * 0.5
            i = int(ug * sr)
            out[i:i + Lb] += boom[:max(0, N - i)]
        for mm in m.get("memes", []):   # sonido del meme (pitido / tensión)
            if mm.get("wav"):
                xs = leer_wav(os.path.join(ed.dir, mm["wav"]))[0] * float(mm.get("volumen", 0.6))
                i = int(L.u_de(m["id"], mm["s"]) * sr)
                k = min(len(xs), N - i)
                if k > 0:
                    out[i:i + k] += xs[:k]
        for st in m["stickers"]:  # "ding" al aparecer cada sticker
            us = L.u_de(m["id"], st["s"])
            Ld = int(0.5 * sr)
            td = np.arange(Ld) / sr
            i = int(us * sr)
            out[i:i + Ld] += ((np.sin(2 * np.pi * 1320 * td) + 0.5 * np.sin(2 * np.pi * 1760 * td))
                              * np.exp(-td * 7) * 0.13)[:max(0, N - i)]
    clic = int(0.004 * sr)
    out[:clic] *= np.linspace(0, 1, clic)
    out[-clic:] *= np.linspace(1, 0, clic)
    out = out / (np.max(np.abs(out)) + 1e-9) * 0.9
    crudo = salida + ".crudo.wav"
    with wave.open(crudo, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(sr)
        w.writeframes((out * 32767).astype(np.int16).tobytes())
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", crudo, "-af",
                    "highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=3,acompressor=threshold=-20dB:ratio=3:attack=5:release=150,"
                    "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", "48000", "-ac", "2", salida], check=True)
    os.remove(crudo)


_E = None


def _init(dir_, config=None):
    global _E
    if config:
        cargar_config(config)
    _E = Editor(dir_)


def _render(n):
    return _E.render(n)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--salida", required=True)
    ap.add_argument("--preview", type=float, nargs="*")
    ap.add_argument("--config")
    a = ap.parse_args()
    if a.config:
        cargar_config(a.config)
    os.makedirs(a.salida, exist_ok=True)
    ed = Editor(a.dir)
    print(f"Duración: {ed.L.total:.1f} s · lentos: {[(round(x, 2), round(y, 2)) for x, y in ed.L.lentos]}")
    if a.preview:
        for u in a.preview:
            Image.frombytes("RGB", (W, H), ed.render(int(u * FPS))).save(os.path.join(a.salida, f"prev_{u:05.2f}.jpg"),
                                                                         quality=88)
        return
    wav = os.path.join(a.salida, "audio.wav")
    audio(ed, wav)
    out = os.path.join(a.salida, "clip.mp4")
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                           "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                           "-pix_fmt", "yuv420p", "-profile:v", "high", "-movflags", "+faststart", "-c:a", "aac",
                           "-b:a", "192k", "-shortest", out], stdin=subprocess.PIPE)
    with Pool(os.cpu_count(), initializer=_init, initargs=(a.dir, a.config)) as pool:
        for datos in pool.imap(_render, range(int(ed.L.total * FPS)), chunksize=8):
            ff.stdin.write(datos)
    ff.stdin.close()
    ff.wait()
    if ff.returncode:
        sys.exit(f"ffmpeg falló: {ff.returncode}")
    Image.frombytes("RGB", (W, H), ed.render(int(0.5 * FPS))).save(os.path.join(a.salida, "portada.jpg"), quality=92)
    print("Listo:", out)


if __name__ == "__main__":
    main()
