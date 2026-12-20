"""Clips de FORTNITE del directo del 20 dic (2026-12-20 01-09-05.mkv, grabación local de OBS en 1080p con la escena
entera). Formato "juego" para YouTube Shorts (+ "partida" para TikTok/IG en alguno), con UNA frase en voz grave y el
vórtice en su cara a la vez (compilacion.py). Ejecutar dentro del directorio del VOD (video.mp4 → el .mkv,
palabras.json en formato lista y completo/cN.json = trozos de Scribe): python3 RUTA/preparar_clips.py
Los fotogramas se sacan a 1280x720 (compilacion.py trabaja en coordenadas de 1280x720)."""
import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vod6"))
from comun import corte, frase  # noqa: E402

CFG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clips")
os.makedirs(CFG, exist_ok=True)
CAM = [32, 235, 287, 377]          # cámara en 1280x720 (en el 1080p: x 48-431, y 352-565)
CARA = [0.48, 0.34]


def M(id_, t0, t1, graves=(), zooms=(), antes=None, despues=None, fin=None):
    s0, s1 = corte(t0, t1, antes, despues)
    if fin:
        s1 = fin
    c = int(s0 // 1800)
    sf = round(s0 - 0.3, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras=f"completo/c{c}.json", stt=float(c * 1800), s0=s0, s1=s1,
             graves=[frase(*g) for g in graves], stickers=[], zooms=list(zooms))
    marca = os.path.join(m["frames"], "inicio.txt")
    clave = f"{sf:.3f} {s1:.3f}"
    hay = len([f for f in os.listdir(m["frames"]) if f.endswith(".jpg")]) if os.path.isdir(m["frames"]) else 0
    if not (os.path.exists(marca) and open(marca).read() == clave and hay >= int((s1 - sf) * 60)):
        if os.path.isdir(m["frames"]):
            for f in os.listdir(m["frames"]):
                os.remove(os.path.join(m["frames"], f))
        os.makedirs(m["frames"], exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 0.6:.2f}",
                        "-vf", "scale=1280:720", "-q:v", "3", m["frames"] + "/f_%05d.jpg"], check=True)
        open(marca, "w").write(clave)
        if os.path.exists(m["wav"]):
            os.remove(m["wav"])
    if not os.path.exists(m["wav"]):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf - 1:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 3:.2f}",
                        "-map", "0:a:0", "-vn", "-ac", "1", "-ar", "48000", m["wav"]], check=True)
    return m


clips = {
    # bots, "un John Wick", "mátalo, Joaquín"… "¡Nooo! Me quitaron el infinito estos culeros" (voz grave)
    "infinito": (["CUANDO ESTÁS A UNA PARTIDA", "DEL NIVEL INFINITO EN FORTNITE:"], [
        M("f20_inf", 5847.9, 5886.6, [(5884, "me", "culeros")], antes=0.4, fin=5887.4)], True),
    # creativo: "¿Qué han hecho con el GTA?… ¿Por qué estoy viendo el GTA 6?… ¿esto qué es?"
    "gta6": (["CUANDO BUSCAS UN MAPA EN FORTNITE", "Y TE SALE EL GTA 6:"], [
        M("f20_gta", 4131.5, 4151.4, [(4138, "por", "6")], antes=0.6, fin=4152.6)], False),
    # "Joaquín, ¿me explicas por qué estás volando?… está en el puto cielo" (voz grave)
    "volando": (["CUANDO LE PIDES A TU COLEGA", "QUE TE REVIVA EN FORTNITE:"], [
        M("f20_vol", 4764.0, 4789.5, [(4783, "joaquín", "cielo")], antes=0.4, fin=4790.4)], False),
    # chat: las 200 pestañas del Alo Pro, "y mucho porno abierto, ¿eh?" (voz grave)
    "pestanas": (["CUANDO TU COLEGA TE PASA", "UNA FOTO DE SU ORDENADOR:"], [
        M("f20_pes", 9142.0, 9177.5, [(9175, "y", "eh")], antes=0.4, fin=9178.0)], True),
}
EFECTO = {"infinito": "vortice", "gta6": "aplastar", "volando": "vortice_lado", "pestanas": "vortice"}
for n, (tit, moms, partida) in clips.items():
    cfg = {"efecto": EFECTO.get(n, "vortice"), "titulos": tit, "formato": "juego", "cam": CAM, "cam_entera": True,
           "cara": CARA, "momentos": moms}
    json.dump(cfg, open(os.path.join(CFG, f"cfg_{n}.json"), "w"), ensure_ascii=False, indent=1)
    if partida:
        json.dump(dict(cfg, formato="partida", efecto_fijo=1.0), open(os.path.join(CFG, f"cfg_{n}_partida.json"), "w"),
                  ensure_ascii=False, indent=1)
    tot = sum(m["s1"] - m["s0"] + sum(b - a for a, b in m["graves"]) * (1 / 0.78 - 1) for m in moms)
    print(f"{n:12s} {tot:5.1f} s", [m["graves"] for m in moms])
