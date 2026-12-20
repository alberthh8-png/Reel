"""Clips de ROCKET LEAGUE del directo del 20 dic con la fórmula que petó en Instagram (17 dic: "Si Rocket League solo
fuera un juego" 48 K): la partida en vertical (crudo.py), su voz y el juego tal cual (pista 1), UNA sola línea arriba
en caja blanca con letra negra (como las suyas) y corte en seco. Sin subtítulos, emojis, efectos ni música.
La línea la propone Claude; Albert la puede cambiar (regla: "una sola línea arriba que pone él").
Fuente: 2026-12-20 01-09-05.mkv (escena entera de OBS: cámara y chat a la izquierda → recorte 4:3 con cx=1150).
Uso: CRUDO_RAIZ=carpeta_con_directo.mkv python3 preparar_rl_ig.py SALIDA_DIR [nombre…]
"""
import json, os, subprocess, sys

from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
F = os.path.join(RAIZ, "fonts", "Inter-ExtraBold.otf")
CX = 1150          # recorte 4:3 de x=430 a x=1870: deja fuera la cámara (x 48-431) y casi todo el chat


def linea_png(ruta, texto, tam=52):
    """Caja blanca redondeada con el texto negro centrado (estilo de sus reels), en 1080 de ancho."""
    f = ImageFont.truetype(F, tam)
    palabras, lineas, cur = texto.split(), [], ""
    for p in palabras:                       # parte en líneas de ~900 px
        prueba = (cur + " " + p).strip()
        if f.getlength(prueba) > 900 and cur:
            lineas.append(cur); cur = p
        else:
            cur = prueba
    lineas.append(cur)
    alto_l = int(tam * 1.25)
    ancho = int(max(f.getlength(l) for l in lineas)) + 70
    alto = alto_l * len(lineas) + 44
    im = Image.new("RGBA", (1080, alto + 10), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    x0 = (1080 - ancho) // 2
    d.rounded_rectangle([x0, 0, x0 + ancho, alto], radius=26, fill=(255, 255, 255, 255))
    for k, l in enumerate(lineas):
        d.text((540, 22 + alto_l * k + alto_l // 2), l, font=f, fill=(0, 0, 0, 255), anchor="mm")
    im.save(ruta)
    return alto


def T(t0, t1):
    return {"src": "directo.mkv", "t0": t0, "t1": t1, "cx": CX}


CLIPS = {
    # "qué fake más asombroso… predecimos el futuro… Llega Lugo y nos la mete… si es que soy un gilipollas"
    "rl_fake_asombroso": ("Yo creyéndome pro en Rocket League:", [T(389.8, 407.6)]),
    # "si eres bueno no lo pierdes… y si juegas seguido como yo, siempre serás malo. No tiene puto sentido"
    "rl_triste_realidad": ("La triste realidad de Rocket League:", [T(937.2, 952.4)]),
    # "Quítale veinte, Hugo. Me hiciste brujería… Hoy la acabo bajando a trescientos. Y si no, no cierro stream"
    "rl_brujeria": ("Cuando pierdes 20 puntos y la culpa es del rival:", [T(1196.8, 1220.0)]),
    # modo nuevo de aros: "para aprender a volar… récord del mapa: dos. Eso es triste… el creador de esta mierda…"
    "rl_aprender_a_volar": ("Intentando aprender a volar en Rocket League:", [
        # 13-21 s (fórmula del 17 dic): "yo que soy un gilipollas volando… récord del mapa: dos" + el creador de esta mierda
        T(1731.8, 1746.0), T(1763.5, 1769.3)]),
    # gol en propia: "Toma ahí, a tomar por culo… si te fijas, mi coche es rojo… es una habilidad especial"
    "rl_coche_rojo": ("Cuando metes gol en propia y te toca dar explicaciones:", [T(1977.6, 1999.6)]),
    # "Yo no sabía que los joysticks podían tener ese tamaño… ¿cuándo vas a aprender a volar, pedazo de mierda?"
    "rl_joystick": ("Mi pana con su mando de segunda mano:", [T(1096.3, 1109.0)]),
}

if __name__ == "__main__":
    sal = os.path.abspath(sys.argv[1])
    os.makedirs(sal, exist_ok=True)
    cuales = sys.argv[2:] or list(CLIPS)
    cfg = {}
    for k in cuales:
        linea, trozos = CLIPS[k]
        png = os.path.join(sal, f"linea_{k}.png")
        linea_png(png, linea)
        tot = sum(t["t1"] - t["t0"] for t in trozos)
        cfg[k] = {"trozos": trozos, "textos": [[0, round(tot, 3), png, 300]]}
        print(k, round(tot, 1), "s")
    ruta = os.path.join(sal, "rl_ig.json")
    json.dump(cfg, open(ruta, "w"), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, os.path.join(AQUI, "..", "vod13", "crudo.py"), ruta], check=True)
