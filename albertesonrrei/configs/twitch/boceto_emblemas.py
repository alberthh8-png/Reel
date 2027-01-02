#!/usr/bin/env python3
"""Hoja de emblemas: coches (suscriptores) y escudos (bits). Uso: python .../boceto_emblemas.py CARPETA_TEMPORAL"""
import subprocess, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
sys.path.insert(0, str(Path(__file__).parent)); import dibujos as D
RAIZ = Path(__file__).resolve().parents[3]; TMP = Path(sys.argv[1]); TMP.mkdir(exist_ok=True); SAL = RAIZ/"albertesonrrei/marca/twitch"
EDGE = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
def captura(html, n, w, h):
    p = TMP/f"{n}.html"; p.write_text("<meta charset=utf8><body style='margin:0'>"+html, encoding="utf8"); o = TMP/f"{n}.png"
    subprocess.run([EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={TMP/'perfil'}", "--default-background-color=00000000", f"--window-size={w},{h}", f"--screenshot={o}", p.as_uri()], check=True, capture_output=True, timeout=90)
    return Image.open(o).convert("RGBA")
if __name__ == "__main__":
    T = 400; FI = [D.rango, D.escudo_cristal, D.escudo_blindado]
    R = captura("".join("<div style='display:flex'>"+"".join(D.svg(f(i), "-75 -62 325 325", T) for i in range(6))+"</div>" for k, f in enumerate(FI)), "emblemas", T*6, T*3)
    f = lambda t: ImageFont.truetype(str(RAIZ/"fonts/Inter-ExtraBold.otf"), t); G = (165, 165, 180)
    o = Image.new("RGB", (1200, 900), (24, 24, 27)); d = ImageDraw.Draw(o)
    def fila(r, y, noms, subs, t=223):
        for i in range(6):
            x = 105+i*198; im = R.crop((i*T, r*T, (i+1)*T, (r+1)*T)); m = im.resize((t, t), Image.LANCZOS); o.paste(m, (x-t//2-3, y-26), m)
            q = ImageOps.contain(im.crop(im.getbbox()), (18, 18), Image.LANCZOS); o.paste(q, (x-70, y+t-45), q)
            d.text((x+8, y+t-41), noms[i], font=f(14), fill="white", anchor="mm"); d.text((x+8, y+t-23), subs[i], font=f(12), fill=G, anchor="mm")
    d.text((40, 16), "SUSCRIPTORES · De la furgoneta al cohete", font=f(25), fill="white"); fila(0, 42, ["Furgoneta", "Tuneado", "Deportivo", "Bestia", "Supercoche", "Leyenda"], ["1 mes", "2 meses", "3 meses", "6 meses", "9 meses", "12 meses"])
    BI = ["1 bit", "100 bits", "1.000 bits", "5.000 bits", "10.000 bits", "25.000 bits"]
    d.text((40, 276), "BITS, ESTILO 1 · Escudos de cristal", font=f(25), fill="white"); fila(1, 312, BI, [""]*6)
    d.text((40, 566), "BITS, ESTILO 2 · Escudos blindados, con núcleo encendido", font=f(25), fill="white"); fila(2, 610, BI, [""]*6)
    d.text((40, 866), "BOCETO. El pequeño de al lado del nombre es el tamaño real en el chat (18 px).", font=f(15), fill=G)
    o.save(SAL/"boceto_emblemas_v3.jpg", quality=92)
