"""Banner de YouTube (2560x1440) de Albertesonrrei.

Uso: python3 banner_youtube.py FONDO.png PERSONAJES_VERDE.png salida.jpg

- FONDO: ilustración 16:9 (atardecer neón, Andorra + ciudad tropical).
- PERSONAJES_VERDE: Albert y Apolo en dibujo sobre fondo verde #00FF00 (se recorta aquí).
- Todo lo importante va en la zona segura del móvil: 1546x423 en el centro.
- Los textos se escriben aquí (no con la IA) para que no salgan con letras mal.
"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 2560, 1440
SEG = (507, 508, 2053, 931)  # zona segura (todas las pantallas)
F_NOMBRE = "/usr/share/fonts/opentype/inter/InterDisplay-BlackItalic.otf"
F_TEXTO = "/usr/share/fonts/opentype/inter/Inter-ExtraBold.otf"
F_FINO = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
AZUL = (40, 200, 255)
MORADO = (190, 80, 255)


def recortar_verde(im):
    a = np.asarray(im.convert("RGB")).astype(np.int16)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    verde = (g > 120) & (g - r > 50) & (g - b > 50)
    alfa = np.where(verde, 0, 255).astype(np.uint8)
    # quitar el reflejo verde de los bordes
    rgb = a.copy()
    rgb[..., 1] = np.minimum(g, np.maximum(r, b) + 10)
    out = Image.fromarray(np.dstack([rgb.clip(0, 255).astype(np.uint8), alfa]), "RGBA")
    m = out.getchannel("A").filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
    out.putalpha(m)
    return out.crop(out.getbbox())


def texto_neon(base, xy, txt, fuente, relleno, brillo, ancla="lm", grosor=0, borde=(10, 10, 40)):
    capa = Image.new("RGBA", base.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    d.text(xy, txt, font=fuente, fill=brillo + (255,), anchor=ancla, stroke_width=grosor + 10, stroke_fill=brillo + (255,))
    capa = capa.filter(ImageFilter.GaussianBlur(18))
    base.alpha_composite(capa)
    d = ImageDraw.Draw(base)
    d.text(xy, txt, font=fuente, fill=relleno, anchor=ancla, stroke_width=grosor, stroke_fill=borde)


def degradado_texto(base, xy, txt, fuente, c1, c2, ancla="lm", grosor=8):
    # sombra/brillo
    texto_neon(base, xy, txt, fuente, (0, 0, 0, 0), MORADO, ancla, grosor)
    mask = Image.new("L", base.size, 0)
    ImageDraw.Draw(mask).text(xy, txt, font=fuente, fill=255, anchor=ancla)
    x0, y0, x1, y1 = mask.getbbox()
    grad = Image.new("RGBA", base.size)
    g = np.zeros((base.size[1], base.size[0], 4), np.uint8)
    t = np.clip((np.arange(base.size[0]) - x0) / max(1, x1 - x0), 0, 1)[None, :, None]
    g[..., :3] = (np.array(c1) * (1 - t) + np.array(c2) * t).astype(np.uint8)
    g[..., 3] = 255
    grad = Image.fromarray(g, "RGBA")
    contorno = Image.new("L", base.size, 0)
    ImageDraw.Draw(contorno).text(xy, txt, font=fuente, fill=255, anchor=ancla, stroke_width=grosor)
    base.paste(Image.new("RGBA", base.size, (12, 8, 40, 255)), (0, 0), contorno)
    base.paste(grad, (0, 0), mask)


def main(fondo, personajes, salida):
    base = Image.open(fondo).convert("RGB")
    # rellenar 2560x1440 sin deformar
    s = max(W / base.width, H / base.height)
    base = base.resize((round(base.width * s), round(base.height * s)), Image.LANCZOS)
    x = (base.width - W) // 2
    y = (base.height - H) // 2
    base = base.crop((x, y, x + W, y + H)).convert("RGBA")

    # franja central oscura para que se lean los textos
    velo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    dv = ImageDraw.Draw(velo)
    for i in range(SEG[1] - 40, SEG[3] + 40):
        d = min(i - (SEG[1] - 40), (SEG[3] + 40) - i)
        dv.line([(0, i), (W, i)], fill=(8, 6, 30, int(min(1, d / 60) * 120)))
    base.alpha_composite(velo)

    # Albert y Apolo a la izquierda de la zona segura (la parte de abajo se funde)
    duo = recortar_verde(Image.open(personajes))
    alto = 470
    duo = duo.resize((round(duo.width * alto / duo.height), alto), Image.LANCZOS)
    al = np.asarray(duo.getchannel("A")).astype(np.float32)
    fundido = np.clip((alto - np.arange(alto)) / 90.0, 0, 1)[:, None]
    duo.putalpha(Image.fromarray((al * fundido).astype(np.uint8)))
    px, py = SEG[0] + 10, SEG[3] + 45 - alto
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sombra.paste((150, 70, 255, 200), (px, py), duo.getchannel("A"))
    sombra = sombra.filter(ImageFilter.GaussianBlur(22))
    base.alpha_composite(sombra)
    base.alpha_composite(duo, (px, py))

    # textos, siempre dentro de la zona segura
    tx = px + duo.width + 25
    hueco = SEG[2] - 15 - tx
    d = ImageDraw.Draw(base)

    def ajustar(ruta, tam, txt, grosor=0):
        while True:
            f = ImageFont.truetype(ruta, tam)
            if d.textlength(txt, font=f) + 2 * grosor <= hueco:
                return f
            tam -= 2

    nombre = "ALBERTESONRREÍ"
    fn = ajustar(F_NOMBRE, 150, nombre, 8)
    degradado_texto(base, (tx, 600), nombre, fn, AZUL, (255, 120, 220))
    lema = "GTA 6 · ROCKET LEAGUE · Y MUCHO CACHONDEO"
    texto_neon(base, (tx + 6, 692), lema, ajustar(F_TEXTO, 50, lema, 4), (255, 255, 255), AZUL, grosor=4)

    # píldora del directo + horarios
    d = ImageDraw.Draw(base)
    l1 = "DIRECTO VIE · SÁB · DOM · 23:00 ESP"
    fp = ajustar(F_TEXTO, 46, l1, 55)
    y1 = 785
    w1 = d.textlength(l1, font=fp)
    caja = (tx, y1 - 38, tx + 70 + w1 + 30, y1 + 38)
    d.rounded_rectangle(caja, radius=38, fill=(230, 30, 60, 255))
    d.ellipse((tx + 26, y1 - 13, tx + 52, y1 + 13), fill=(255, 255, 255))
    d.text((tx + 70, y1), l1, font=fp, fill=(255, 255, 255), anchor="lm")
    l2 = "16:00 MÉX · 17:00 COL · 19:00 ARG  ·  twitch.tv/albertesonrrei"
    ff = ajustar(F_FINO, 40, l2, 3)
    texto_neon(base, (tx + 6, 872), l2, ff, (255, 255, 255), MORADO, grosor=3)
    fin = tx + 6 + d.textlength(l2, font=ff)

    base.convert("RGB").save(salida, quality=93)
    print("ok", salida, "texto hasta x =", int(max(fin, caja[2])), "límite", SEG[2])


if __name__ == "__main__":
    main(*sys.argv[1:4])
