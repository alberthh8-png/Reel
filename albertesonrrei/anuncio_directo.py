#!/usr/bin/env python3
"""Imagen para anunciar un directo de Twitch (vertical 1080x1920, para historias / estados / posts).

Fondo: ilustración generada (con la cara de Albert). Encima: "EN DIRECTO", horas por país,
logo de Twitch y el canal, con los colores del marco (azul eléctrico -> morado).
Uso: python3 albertesonrrei/anuncio_directo.py fondo.png salida.jpg "23:00" "16:00" "17:00" "19:00" [--titulo "EN DIRECTO"]
     (horas de España, México, Colombia y Argentina)
"""
import argparse, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from marco_cam import AZUL, MORADO, TWITCH, degradado, glitch  # noqa: E402

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F_BOLD = os.path.join(RAIZ, "fonts", "Inter-ExtraBold.otf")
W, H = 1080, 1920


def texto_brillo(txt, tam, relleno=None, borde=8):
    """Texto grande con relleno en degradado (o color), borde oscuro y brillo neón."""
    f = ImageFont.truetype(F_BOLD, tam)
    x0, y0, x1, y1 = f.getbbox(txt)
    pad = 40
    w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
    m = Image.new("L", (w, h), 0)
    ImageDraw.Draw(m).text((pad - x0, pad - y0), txt, font=f, fill=255)
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    glow = degradado(w, h)
    glow.putalpha(m.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(min(255, v * 1.6))))
    out.alpha_composite(glow)
    bm = m.filter(ImageFilter.MaxFilter(borde * 2 + 1))
    b = Image.new("RGBA", (w, h), (10, 6, 28, 255))
    b.putalpha(bm)
    out.alpha_composite(b)
    c = degradado(w, h) if relleno is None else Image.new("RGBA", (w, h), relleno + (255,))
    c.putalpha(m)
    out.alpha_composite(c)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("fondo")
    ap.add_argument("salida")
    ap.add_argument("horas", nargs=4)
    ap.add_argument("--titulo", default="EN DIRECTO")
    ap.add_argument("--cabeza", help="PNG transparente con su cabeza recortada tal cual (va en el centro)")
    ap.add_argument("--cuadrado", action="store_true",
                    help="la IA dio un cuadrado nítido centrado con relleno borroso: usar solo el cuadrado")
    a = ap.parse_args()
    src = Image.open(a.fondo).convert("RGB")
    if a.cuadrado:
        lado = src.width
        sq = src.crop((0, (src.height - lado) // 2, lado, (src.height - lado) // 2 + lado)).resize((W, W), Image.LANCZOS)
        # fondo: el mismo cuadrado muy desenfocado y oscuro; encima el cuadrado con bordes fundidos
        fondo = sq.resize((H, H), Image.LANCZOS).crop(((H - W) // 2, 0, (H - W) // 2 + W, H))
        fondo = fondo.filter(ImageFilter.GaussianBlur(40)).point(lambda v: int(v * 0.35)).convert("RGBA")
        y0 = 175
        mask = Image.new("L", (W, W), 255)
        dm = ImageDraw.Draw(mask)
        for i in range(160):
            v = int(255 * i / 160)
            dm.line([(0, i), (W, i)], fill=v)
            dm.line([(0, W - 1 - i), (W, W - 1 - i)], fill=v)
        sqa = sq.convert("RGBA")
        sqa.putalpha(mask)
        fondo.alpha_composite(sqa, (0, y0))
        im = fondo
    else:
        s = max(W / src.width, H / src.height)
        im = src.resize((int(src.width * s), int(src.height * s)), Image.LANCZOS)
        im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
        im = im.convert("RGBA")
    # degradados oscuros arriba y abajo para que el texto se lea
    sombra = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(sombra)
    for y in range(H):
        a_ = 0
        if y < 430:
            a_ = int(200 * (1 - y / 430))
        elif y > 1180:
            a_ = int(235 * min(1, (y - 1180) / 380))
        d.line([(0, y), (W, y)], fill=(8, 4, 22, a_))
    im.alpha_composite(sombra)

    if a.cabeza:
        # su cara tal cual: solo luz cálida suave para que encaje con el fondo, sombra y halo neón detrás
        from PIL import ImageEnhance
        cab = Image.open(a.cabeza).convert("RGBA")
        cw = 900
        cab = cab.resize((cw, int(cab.height * cw / cab.width)), Image.LANCZOS)
        rgb = ImageEnhance.Brightness(cab.convert("RGB")).enhance(1.06)
        r, g, b = rgb.split()
        rgb = Image.merge("RGB", (r.point(lambda v: min(255, int(v * 1.04))), g, b.point(lambda v: int(v * 0.94))))
        cab = Image.merge("RGBA", (*rgb.split(), cab.getchannel("A")))
        cx, cy = (W - cw) // 2, 1240 - cab.height
        halo = degradado(cab.width + 200, cab.height + 200)
        ha = Image.new("L", halo.size, 0)
        ha.paste(cab.getchannel("A"), (100, 100))
        halo.putalpha(ha.filter(ImageFilter.GaussianBlur(45)).point(lambda v: int(v * 0.8)))
        im.alpha_composite(halo, (cx - 100, cy - 100))
        im.alpha_composite(cab, (cx, cy))

    # título
    t = texto_brillo(a.titulo, 118, relleno=(255, 255, 255))
    if t.width > W - 40:
        t = t.resize((W - 40, int(t.height * (W - 40) / t.width)), Image.LANCZOS)
    im.alpha_composite(t, ((W - t.width) // 2, 70))

    # bloque de horas
    paises = [("ESPAÑA", a.horas[0]), ("MÉXICO", a.horas[1]), ("COLOMBIA", a.horas[2]), ("ARGENTINA", a.horas[3])]
    hora = texto_brillo(a.horas[0], 230)
    im.alpha_composite(hora, ((W - hora.width) // 2, 1225))
    esp = texto_brillo("HORA ESPAÑOLA", 58, relleno=(255, 255, 255), borde=6)
    im.alpha_composite(esp, ((W - esp.width) // 2, 1450))
    f = ImageFont.truetype(F_BOLD, 44)
    caja = Image.new("RGBA", (W - 90, 112), (0, 0, 0, 0))
    ImageDraw.Draw(caja).rounded_rectangle((0, 0, caja.width - 1, caja.height - 1), radius=28,
                                           fill=(14, 8, 40, 215), outline=AZUL + (255,), width=3)
    dc = ImageDraw.Draw(caja)
    col = caja.width / 3
    for i, (p, h_) in enumerate(paises[1:]):
        cx = int(col * i + col / 2)
        dc.text((cx, 34), p, font=ImageFont.truetype(F_BOLD, 30), fill=(170, 205, 255), anchor="mm")
        dc.text((cx, 78), h_, font=f, fill="white", anchor="mm")
    im.alpha_composite(caja, (45, 1560))

    # pie: logo de Twitch + canal
    pie_h = 96
    ft = ImageFont.truetype(F_BOLD, 46)
    txt = "twitch.tv/albertesonrrei"
    tw = int(ft.getlength(txt))
    pw = pie_h + tw + 70
    pie = Image.new("RGBA", (pw, pie_h), (0, 0, 0, 0))
    ImageDraw.Draw(pie).rounded_rectangle((0, 0, pw - 1, pie_h - 1), radius=pie_h // 2, fill=TWITCH + (255,),
                                          outline=(255, 255, 255, 230), width=3)
    g = glitch(int(pie_h * 0.6))
    pie.alpha_composite(g, (int(pie_h * 0.3), (pie_h - g.height) // 2 + 2))
    ImageDraw.Draw(pie).text((int(pie_h * 1.05), pie_h // 2), txt, font=ft, fill="white", anchor="lm")
    im.alpha_composite(pie, ((W - pw) // 2, 1725))
    im.convert("RGB").save(a.salida, quality=93)
    print(a.salida)


if __name__ == "__main__":
    main()
