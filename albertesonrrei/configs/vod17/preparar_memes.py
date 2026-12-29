"""Recopilaciones de Lucía (v3) y de conducción (v2) CON MEMES y música de fondo bajita (17 dic, petición de Albert:
"le faltan memes que representen lo que pasa y alguna música de fondo bajita"). Boceto aprobado: texto meme arriba,
congelados con golpe de zoom, cámara lenta y sonidos famosos (vine boom, bruh, disco rayado, trauma, K.O., aura),
todo generado (ElevenLabs sound-generation y /v1/music; las webs de memes están bloqueadas en el entorno).

Uso:  CRUDO_RAIZ=carpeta_con_h0.mkv_h1.mkv_c1-c5.mp4  python3 preparar_memes.py SFX_DIR [lucia|cond]
SFX_DIR: boom, bruh, scratch, trauma, ko, lento, aura (.mp3) y musica_lucia.mp3 / musica_cond.mp3 (ver equipo/archivo/APRENDIZAJES_hasta_29dic.md).
Prompts (ElevenLabs /v1/sound-generation, prompt_influence 0.8): boom "Vine boom meme sound effect: a single very deep
heavy bass thud with a short reverb tail" 1,5 s · bruh "A man saying the word 'bruh' in a low, flat, disappointed voice,
internet meme sound" 1,2 s · scratch "Vinyl record scratch, abrupt rewind scratch meme sound" 1 s · trauma "Sudden heavy
distorted deep bass boom hit, then eerie high-pitched ear ringing tinnitus, creepy and traumatizing, horror sting" 3 s ·
ko "Fighting video game announcer, deep booming epic male voice shouting 'K.O.!' with big hall echo" 2 s · lento "Slow
motion effect: deep whoosh as time slows down, pitch dropping, cinematic" 1,5 s · aura "Anime power-up aura sound:
shimmering magical sparkle rising with a bright chime, epic" 2 s. Música (/v1/music): musica_lucia "Dark aggressive phonk
instrumental, menacing cowbell melody, distorted heavy 808 bass, hard drums, villain femme fatale vibe, no vocals" 50 s ·
musica_cond "Fast drift phonk instrumental, catchy cowbell melody, punchy distorted 808, energetic drums, street racing
vibe, no vocals" 24 s.
Escribe memes.json y los PNG de los textos en SFX_DIR y llama a crudo.py (salida en SFX_DIR/salida/).
"""
import json, os, subprocess, sys

from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
RAIZ = os.path.abspath(os.path.join(AQUI, "..", "..", ".."))
F_MEME = os.path.join(RAIZ, "fonts", "InterDisplay-BlackItalic.otf")
F_EMOJI = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"
Y_ARRIBA = 170        # franja de arriba (la partida va de y=555 a y=1365 en el 1080x1920)
Y_PARTIDA = 760       # encima de la partida, para el "DOUBLE K.O.!"


def png_texto(ruta, lineas, tam=84, color=(255, 255, 255), borde=(0, 0, 0), emoji=None):
    """Texto meme centrado en 1080 de ancho, letras gordas con borde negro. emoji: carácter debajo del texto."""
    f = ImageFont.truetype(F_MEME, tam)
    alto_l = int(tam * 1.18)
    alto = alto_l * len(lineas) + (240 if emoji else 0) + 40
    im = Image.new("RGBA", (1080, alto), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for k, l in enumerate(lineas):
        c = color[k] if isinstance(color, list) else color
        d.text((540, 20 + alto_l * k + alto_l // 2), l, font=f, fill=c + (255,), anchor="mm",
               stroke_width=max(6, tam // 11), stroke_fill=borde + (255,))
    if emoji:
        e = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
        ImageDraw.Draw(e).text((8, 8), emoji, font=ImageFont.truetype(F_EMOJI, 109), embedded_color=True)
        e = e.crop(e.getbbox()).resize((220, 220), Image.LANCZOS)
        im.alpha_composite(e, (430, 20 + alto_l * len(lineas)))
    im.save(ruta)


def montar(nombre, trozos, musica, sfxdir):
    """trozos: dicts de crudo.py con "ev": [("texto", a, b, png, y) | ("sfx", a, mp3, vol)] en segundos del trozo."""
    t, textos, sfx, limpios = 0.0, [], [], []
    for tr in trozos:
        tr = dict(tr)
        ev = tr.pop("ev", [])
        dur = tr["congelar"] if tr.get("congelar") else (tr["t1"] - tr["t0"]) / tr.get("vel", 1.0)
        for e in ev:
            if e[0] == "texto":
                textos.append([round(t + e[1], 3), round(t + e[2], 3), os.path.join(sfxdir, e[3]), e[4]])
            else:
                sfx.append([round(t + e[1], 3), os.path.join(sfxdir, e[2]), e[3]])
        limpios.append(tr)
        t += dur
    print(f"{nombre}: {t:.1f} s")
    return {"trozos": limpios, "textos": textos, "sfx": sfx, "musica": [os.path.join(sfxdir, musica), -29]}


def lucia(sd):
    png_texto(f"{sd}/t_wick.png", ["JOHN WICK", "VIENDO ESTO:"], emoji="💀")
    png_texto(f"{sd}/t_ko.png", ["DOUBLE", "K.O.!"], tam=170, color=(255, 214, 0), borde=(170, 0, 20))
    png_texto(f"{sd}/t_poli.png", ["EL POLI EN", "0,1 SEGUNDOS:"])
    png_texto(f"{sd}/t_otravez.png", ["OTRA VEZ NO…"])
    png_texto(f"{sd}/t_calavera.png", [], emoji="💀")
    return montar("lucia_v3", [
        # 1) perro del tráiler: ataca a Jason (688,5) y Lucía lo mata (~694,5); congelado en el perro en el suelo
        {"src": "h0.mkv", "t0": 688.0, "t1": 696.3, "filtro": "eq=gamma=1.3"},
        {"src": "h0.mkv", "t0": 696.3, "congelar": 1.9, "zoom": [1.5, 330, 640], "filtro": "eq=gamma=1.3",
         "ev": [("sfx", 0.0, "boom.mp3", 1.0), ("texto", 0.0, 1.9, "t_wick.png", Y_ARRIBA)]},
        # 2) doble puñetazo junto a la pared: cámara lenta en el golpe y "DOUBLE K.O.!"
        {"src": "c3.mp4", "t0": 35.2, "t1": 37.1},
        {"src": "c3.mp4", "t0": 37.1, "t1": 38.1, "vel": 0.5,
         "ev": [("sfx", 0.0, "lento.mp3", 0.7), ("sfx", 0.6, "ko.mp3", 1.3), ("texto", 0.6, 3.6, "t_ko.png", Y_PARTIDA)]},
        {"src": "c3.mp4", "t0": 38.1, "t1": 40.6},
        # 3) Ferrari: congelado con zoom al policía justo antes de llevárselo (trauma), y sigue
        {"src": "c5.mp4", "t0": 8.5, "t1": 14.3, "cx": 1100},
        {"src": "c5.mp4", "t0": 14.3, "congelar": 1.8, "zoom": [1.8, 1480, 640], "gris": True,
         "ev": [("sfx", 0.0, "trauma.mp3", 0.9), ("texto", 0.0, 1.8, "t_poli.png", Y_ARRIBA)]},
        {"src": "c5.mp4", "t0": 14.3, "t1": 17.5, "cx": 1100},
        # 4) perro del jardín (va a por ella en 378,3) y pelea: tumba al de verde (389,5)
        {"src": "h1.mkv", "t0": 375.0, "t1": 392.0,
         "ev": [("sfx", 3.3, "scratch.mp3", 0.9), ("texto", 3.3, 5.6, "t_otravez.png", Y_ARRIBA),
                ("sfx", 14.5, "boom.mp3", 1.0), ("texto", 14.5, 17.0, "t_calavera.png", Y_ARRIBA + 40)]},
    ], "musica_lucia.mp3", sd)


def cond(sd):
    png_texto(f"{sd}/t_seguro.png", ["MI SEGURO", "VIENDO ESTO:"])
    png_texto(f"{sd}/t_pelos.png", ["POR LOS PELOS"], emoji="😳")
    png_texto(f"{sd}/t_taxi.png", ["EL TAXISTA CUANDO", "LE DICES QUE", "LLEGAS TARDE:"], tam=78)
    png_texto(f"{sd}/t_aura.png", ["AURA +1000"], tam=120, color=(255, 214, 0))
    return montar("conduccion_v2", [
        # 1) el SUV le roza echando chispas (17,2), se cuela junto al camión (22,2) y se come el poste (24,05)
        {"src": "c2.mp4", "t0": 15.8, "t1": 22.0,
         "ev": [("texto", 1.4, 3.6, "t_seguro.png", Y_ARRIBA), ("sfx", 1.9, "bruh.mp3", 1.3)]},
        {"src": "c2.mp4", "t0": 22.0, "t1": 22.8, "vel": 0.5,
         "ev": [("sfx", 0.0, "lento.mp3", 0.7), ("texto", 0.0, 1.6, "t_pelos.png", Y_ARRIBA)]},
        {"src": "c2.mp4", "t0": 22.8, "t1": 24.05},
        {"src": "c2.mp4", "t0": 24.05, "congelar": 0.9, "zoom": [1.4, 1200, 560],
         "ev": [("sfx", 0.0, "boom.mp3", 1.0)]},
        {"src": "c2.mp4", "t0": 24.05, "t1": 25.0},
        # 2) taxi con conductora derrapando en el cruce, la furgoneta amarilla por los pelos
        {"src": "h0.mkv", "t0": 5930.4, "t1": 5935.0,
         "ev": [("texto", 0.0, 4.6, "t_taxi.png", Y_ARRIBA - 40)]},
        # 3) entre la furgoneta blanca y el autobús, a cámara lenta
        {"src": "c2.mp4", "t0": 93.8, "t1": 94.6},
        {"src": "c2.mp4", "t0": 94.6, "t1": 95.8, "vel": 0.5,
         "ev": [("sfx", 0.0, "aura.mp3", 0.9), ("texto", 0.2, 3.6, "t_aura.png", Y_ARRIBA + 60)]},
        {"src": "c2.mp4", "t0": 95.8, "t1": 97.0},
    ], "musica_cond.mp3", sd)


if __name__ == "__main__":
    sd = os.path.abspath(sys.argv[1])
    cuales = sys.argv[2:] or ["lucia", "cond"]
    cfg = {}
    if "lucia" in cuales:
        cfg["lucia_v3"] = lucia(sd)
    if "cond" in cuales:
        cfg["conduccion_v2"] = cond(sd)
    ruta = os.path.join(sd, "memes.json")
    json.dump(cfg, open(ruta, "w"), indent=1, ensure_ascii=False)
    subprocess.run([sys.executable, os.path.join(AQUI, "..", "vod13", "crudo.py"), ruta], check=True)
