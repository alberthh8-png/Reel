#!/usr/bin/env python3
"""Marco neón de la cámara de Albert (azul eléctrico -> morado, logo de Twitch y su usuario).

Genera un PNG transparente para poner encima de la cámara en el vídeo largo.
Uso: python3 albertesonrrei/marco_cam.py ANCHO ALTO salida.png [--escala 4] [--logo logo.png]
  ANCHO x ALTO = tamaño del hueco de la cámara en el vídeo final (p. ej. 324 245).
  El PNG sale con margen alrededor (MARGEN * escala) para el brillo; colocarlo en (x - MARGEN, y - MARGEN).
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageChops

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FUENTE = os.path.join(RAIZ, "fonts", "Inter-ExtraBold.otf")
AZUL, MORADO, TWITCH = (0, 190, 255), (150, 60, 255), (145, 70, 255)
MARGEN = 30          # px (a escala 1) de margen para el brillo y la etiqueta
USUARIO = "albertesonrrei"


def degradado(w, h):
    """Degradado diagonal azul -> morado (RGBA)."""
    import numpy as np
    y, x = np.mgrid[0:h, 0:w]
    t = ((x / max(w - 1, 1)) * 0.6 + (y / max(h - 1, 1)) * 0.4)[..., None]   # 0 arriba-izq, 1 abajo-der
    rgb = np.array(AZUL) * (1 - t) + np.array(MORADO) * t
    a = np.full((h, w, 1), 255)
    return Image.fromarray(np.concatenate([rgb, a], axis=2).astype("uint8"), "RGBA")


def glitch(t):
    """Logo de Twitch (bocadillo con dos barras) de t x t px, blanco sobre transparente."""
    im = Image.new("RGBA", (t, t), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u = t / 12
    d.polygon([(1 * u, 0), (11 * u, 0), (11 * u, 7 * u), (8 * u, 10 * u), (5.5 * u, 10 * u),
               (3.5 * u, 12 * u), (3.5 * u, 10 * u), (1 * u, 10 * u)], fill=(255, 255, 255, 255))
    d.polygon([(2.2 * u, 1.2 * u), (9.8 * u, 1.2 * u), (9.8 * u, 6.5 * u), (7.5 * u, 8.8 * u),
               (2.2 * u, 8.8 * u)], fill=(0, 0, 0, 0))
    d.rectangle((5 * u, 3 * u, 6 * u, 6 * u), fill=(255, 255, 255, 255))
    d.rectangle((7.6 * u, 3 * u, 8.6 * u, 6 * u), fill=(255, 255, 255, 255))
    return im


def marco(w, h, escala=4, logo=None, logo_alto=0.23):
    s = escala
    M, W, H = MARGEN * s, w * s, h * s
    TW, TH = W + 2 * M, H + 2 * M
    r, grosor = 14 * s, 6 * s
    # máscara del borde (anillo redondeado)
    anillo = Image.new("L", (TW, TH), 0)
    d = ImageDraw.Draw(anillo)
    d.rounded_rectangle((M - grosor // 2, M - grosor // 2, M + W + grosor // 2, M + H + grosor // 2),
                        radius=r, fill=255)
    d.rounded_rectangle((M + grosor // 2, M + grosor // 2, M + W - grosor // 2, M + H - grosor // 2),
                        radius=max(r - grosor, 2), fill=0)
    color = degradado(TW, TH)
    out = Image.new("RGBA", (TW, TH), (0, 0, 0, 0))
    # brillo neón: dos capas desenfocadas del anillo
    for rad, alfa in ((22 * s, 0.9), (8 * s, 1.0)):
        glow = anillo.filter(ImageFilter.GaussianBlur(rad)).point(lambda v: int(min(255, v * 2.2 * alfa)))
        capa = color.copy()
        capa.putalpha(glow)
        out.alpha_composite(capa)
    # borde nítido + filo blanco interior para que "brille"
    borde = color.copy()
    borde.putalpha(anillo)
    out.alpha_composite(borde)
    filo = Image.new("L", (TW, TH), 0)
    ImageDraw.Draw(filo).rounded_rectangle((M - s, M - s, M + W + s, M + H + s), radius=r, outline=170, width=s)
    blanco = Image.new("RGBA", (TW, TH), (255, 255, 255, 255))
    blanco.putalpha(filo)
    out.alpha_composite(blanco)
    # el hueco de la cámara queda totalmente transparente (sin brillo encima de la cara)
    hueco = Image.new("L", (TW, TH), 0)
    ImageDraw.Draw(hueco).rounded_rectangle((M + grosor // 2, M + grosor // 2, M + W - grosor // 2,
                                             M + H - grosor // 2), radius=max(r - grosor, 2), fill=255)
    out.putalpha(ImageChops.subtract(out.getchannel("A"), hueco))
    # etiqueta abajo a la izquierda: logo de Twitch + usuario, sobre píldora morada
    eh = int(max(26, h * 0.13) * s)
    fuente = ImageFont.truetype(FUENTE, int(eh * 0.52))
    tw = int(fuente.getlength(USUARIO))
    ew = eh + tw + int(eh * 0.55)
    ex, ey = M + int(10 * s), M + H - eh // 2
    pild = Image.new("RGBA", (ew, eh), (0, 0, 0, 0))
    ImageDraw.Draw(pild).rounded_rectangle((0, 0, ew - 1, eh - 1), radius=eh // 2, fill=TWITCH + (255,),
                                           outline=(255, 255, 255, 230), width=max(2, s))
    sombra = Image.new("RGBA", (ew + 40 * s, eh + 40 * s), (0, 0, 0, 0))
    sm = Image.new("L", sombra.size, 0)
    ImageDraw.Draw(sm).rounded_rectangle((20 * s, 20 * s, 20 * s + ew, 20 * s + eh), radius=eh // 2, fill=200)
    sombra.putalpha(sm.filter(ImageFilter.GaussianBlur(8 * s)))
    out.alpha_composite(sombra, (ex - 20 * s, ey - 20 * s + 2 * s))
    gl = glitch(int(eh * 0.62))
    pild.alpha_composite(gl, (int(eh * 0.28), (eh - gl.height) // 2 + max(1, s // 2)))
    ImageDraw.Draw(pild).text((int(eh * 1.02), eh // 2), USUARIO, font=fuente, fill="white", anchor="lm")
    out.alpha_composite(pild, (ex, ey))
    if logo:
        # logo del juego arriba a la derecha, montado sobre el borde, con sombra para que se lea
        lg = Image.open(logo).convert("RGBA")
        lh = int(h * logo_alto * s)   # 0.23 para logos alargados; ~0.40 para logos cuadrados como el de GTA VI
        lw = int(lg.width * lh / lg.height)
        if lw > W * 0.55:
            lw = int(W * 0.55)
            lh = int(lg.height * lw / lg.width)
        lg = lg.resize((lw, lh), Image.LANCZOS)
        # bajado (30 nov): antes sobresalía por arriba del PNG y se cortaba la parte de arriba de las letras
        lx, ly = M + W - lw - int(8 * s), max(int(5 * s), M - int(lh * 0.42))
        sh = Image.new("RGBA", (lw + 40 * s, lh + 40 * s), (0, 0, 0, 0))
        sa = Image.new("L", sh.size, 0)
        sa.paste(lg.getchannel("A"), (20 * s, 20 * s))
        sh.putalpha(sa.filter(ImageFilter.GaussianBlur(5 * s)).point(lambda v: int(v * 0.85)))
        out.alpha_composite(sh, (lx - 20 * s, ly - 20 * s + 2 * s))
        out.alpha_composite(lg, (lx, ly))
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("ancho", type=int)
    ap.add_argument("alto", type=int)
    ap.add_argument("salida")
    ap.add_argument("--escala", type=int, default=4)
    ap.add_argument("--logo", help="PNG transparente del logo del juego (va arriba a la derecha)")
    ap.add_argument("--logo_alto", type=float, default=0.23, help="alto del logo respecto al marco")
    a = ap.parse_args()
    marco(a.ancho, a.alto, a.escala, a.logo, a.logo_alto).save(a.salida)
    print(a.salida)
