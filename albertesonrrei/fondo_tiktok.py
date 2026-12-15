"""Fondo del perfil de TikTok (1920x1080, petición de Albert del 15 dic) con la misma escena del banner de YouTube.

Uso: python3 fondo_tiktok.py FONDO.png PERSONAJES_VERDE.png salida.jpg [sin_texto]

- FONDO: la ilustración sin textos del banner (Higgsfield 2f804853…, atardecer neón, Andorra + ciudad tropical).
- PERSONAJES_VERDE: marca/albert_apolo_dibujo.jpg (Albert y Apolo sobre verde).
- El CENTRO se deja libre (el sol): ahí TikTok pone la foto de perfil. Albert y Apolo a la izquierda,
  textos a la derecha y nada importante en la franja de arriba (iconos de la app).
"""
import sys

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

from banner_youtube import AZUL, F_FINO, F_NOMBRE, F_TEXTO, MORADO, degradado_texto, recortar_verde, texto_neon

W, H = 1920, 1080


def main(fondo, personajes, salida, sin_texto=False):
    base = Image.open(fondo).convert("RGB")
    s = max(W / base.width, H / base.height)
    base = base.resize((round(base.width * s), round(base.height * s)), Image.LANCZOS)
    x, y = (base.width - W) // 2, (base.height - H) // 2
    base = base.crop((x, y, x + W, y + H)).convert("RGBA")

    # Albert y Apolo a la izquierda, con los pies fundidos en el agua
    duo = recortar_verde(Image.open(personajes))
    alto = 500
    duo = duo.resize((round(duo.width * alto / duo.height), alto), Image.LANCZOS)
    al = np.asarray(duo.getchannel("A")).astype(np.float32)
    fundido = np.clip((alto - np.arange(alto)) / 110.0, 0, 1)[:, None]
    duo.putalpha(Image.fromarray((al * fundido).astype(np.uint8)))
    px, py = 30, 880 - alto
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    sombra.paste((150, 70, 255, 210), (px, py), duo.getchannel("A"))
    base.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(24)))
    base.alpha_composite(duo, (px, py))

    if not sin_texto:
        x0, x1 = 1225, 1860  # bloque de texto a la derecha
        # velo oscuro suave detrás del texto para que se lea sobre los edificios
        velo = Image.new("L", (W, H), 0)
        ImageDraw.Draw(velo).rounded_rectangle((x0 - 40, 300, x1 + 40, 760), radius=60, fill=150)
        base.paste(Image.new("RGBA", (W, H), (10, 6, 34, 255)), (0, 0), velo.filter(ImageFilter.GaussianBlur(40)))
        d = ImageDraw.Draw(base)
        hueco = x1 - x0

        def ajustar(ruta, tam, txt, grosor=0):
            while True:
                f = ImageFont.truetype(ruta, tam)
                if d.textlength(txt, font=f) + 2 * grosor <= hueco:
                    return f
                tam -= 2

        nombre = "ALBERTESONRREÍ"
        degradado_texto(base, (x0, 400), nombre, ajustar(F_NOMBRE, 110, nombre, 8), AZUL, (255, 120, 220))
        lema = "GTA 6 · ROCKET LEAGUE · CACHONDEO"
        texto_neon(base, (x0 + 4, 478), lema, ajustar(F_TEXTO, 40, lema, 4), (255, 255, 255), AZUL, grosor=4)
        d = ImageDraw.Draw(base)
        l1 = "DIRECTO VIE · SÁB · DOM · 23:00 🇪🇸".replace(" 🇪🇸", " ESP")
        fp = ajustar(F_TEXTO, 38, l1, 50)
        y1, w1 = 568, d.textlength(l1, font=fp)
        d.rounded_rectangle((x0, y1 - 34, x0 + 62 + w1 + 28, y1 + 34), radius=34, fill=(230, 30, 60, 255))
        d.ellipse((x0 + 22, y1 - 12, x0 + 46, y1 + 12), fill=(255, 255, 255))
        d.text((x0 + 62, y1), l1, font=fp, fill=(255, 255, 255), anchor="lm")
        l2 = "16:00 MÉX · 17:00 COL · 19:00 ARG"
        texto_neon(base, (x0 + 4, 645), l2, ajustar(F_FINO, 34, l2, 3), (255, 255, 255), MORADO, grosor=3)
        l3 = "twitch.tv/albertesonrrei"
        texto_neon(base, (x0 + 4, 700), l3, ajustar(F_TEXTO, 40, l3, 3), (255, 255, 255), MORADO, grosor=3)

    base.convert("RGB").save(salida, quality=94)
    print("ok", salida)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], len(sys.argv) > 4)
