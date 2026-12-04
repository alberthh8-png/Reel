"""Clips del 7.º directo (todos < 25 s; microclips ~15 s; sin "POV:" en el texto de arriba). Ejecutar dentro del directorio del VOD:
   python3 RUTA/preparar_clips.py  -> escribe cfg en RUTA/clips/ y saca fotogramas y audio de cada momento
   python3 albertesonrrei/compilacion.py --dir VOD --salida salida_clips/NOMBRE --config RUTA/clips/cfg_NOMBRE.json"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vod6"))
from comun import corte, frase

CFG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clips")
os.makedirs(CFG, exist_ok=True)


def M(id_, t0, t1, graves=(), zooms=(), antes=None, despues=None, fin=None):
    s0, s1 = corte(t0, t1, antes, despues)
    if fin:   # final fijado a mano (justo tras la última frase completa)
        s1 = fin
    c = int(s0 // 1800)
    sf = round(s0 - 0.3, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras=f"completo/c{c}.json", stt=float(c * 1800), s0=s0, s1=s1,
             graves=[frase(*g) for g in graves], stickers=[], zooms=list(zooms))
    # se vuelven a sacar si faltan, están incompletos (render cortado a medias) o el corte ha cambiado
    marca = os.path.join(m["frames"], "inicio.txt")
    clave = f"{sf:.3f} {s1:.3f}"
    hay = len([f for f in os.listdir(m["frames"]) if f.endswith(".jpg")]) if os.path.isdir(m["frames"]) else 0
    ok = os.path.exists(marca) and open(marca).read() == clave and hay >= int((s1 - sf) * 60)
    if not ok:
        if os.path.isdir(m["frames"]):
            for f in os.listdir(m["frames"]):
                os.remove(os.path.join(m["frames"], f))
        os.makedirs(m["frames"], exist_ok=True)
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 0.6:.2f}",
                        "-q:v", "3", m["frames"] + "/f_%05d.jpg"], check=True)
        open(marca, "w").write(clave)
        if os.path.exists(m["wav"]):
            os.remove(m["wav"])
    if not os.path.exists(m["wav"]):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf - 1:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 3:.2f}",
                        "-vn", "-ac", "1", "-ar", "48000", m["wav"]], check=True)
    return m


clips = {
    "lanzagranadas": (["ATRACO UN BANCO", "CON UN LANZAGRANADAS"], [
        M("v7_la1", 3012.1, 3021.6, [(3022, "al", "puta")], zooms=[3021.7]),
        M("v7_la2", 3037.4, 3043.6, antes=0.3, fin=3049.4)]),
    "cabra": (["GTA 6 TE DEJA METER", "UNA CABRA EN EL MALETERO"], [
        M("v7_ca1", 951.2, 967.6, [(956, "me", "noche")], zooms=[966.0], fin=972.6)]),
    "bigfoot": (["ME ENCUENTRO A BIGFOOT", "EN GTA 6"], [
        M("v7_bi0", 5167.0, 5170.4, antes=0.3, fin=5170.9),
        M("v7_bi1", 5174.3, 5186.3, [(5185, "el", "bigfoot")], zooms=[5184.0]),
        M("v7_bi2", 5192.6, 5194.5, antes=0.2, fin=5194.9)]),
    "registrar": (["GTA 6 TE DEJA HACER DE TODO…", "MENOS ESTO"], [
        M("v7_re1", 5677.6, 5698.6, [(5686, "por", "gente")], zooms=[5697.5])]),
    "veintemil": (["20.000 DÓLARES DE ATRACO…", "Y LA LÍO"], [
        M("v7_ve1", 4017.6, 4024.9),
        dict(M("v7_ve2", 4030.4, 4036.7, [(4031, "quiero", "suicidarme")], fin=4039.8),
             reacciones=[[4031.7, 5.6, 0]], cara=[0.48, 0.38])]),   # el juego se queda en negro: su cara en grande
    "porteria": (["CUANDO VAS A REMONTAR", "Y TE EQUIVOCAS DE PORTERÍA"], [
        M("v7_po1", 7388.9, 7401.1, [(7397, "me", "portería")], zooms=[7397.7], antes=0.3, fin=7409.6)]),
    "suscriptor": (["MI PRIMER SUSCRIPTOR", "DEL MES"], [
        M("v7_su1", 8103.1, 8124.6, zooms=[8124.0])]),
    "fontanero": (["¿DE QUÉ TRABAJAS?", "SOY FONTANERO"], [
        M("v7_fo1", 10034.8, 10053.0, [(10041, "reparo", "culos")], zooms=[10043.7], despues=0.8),
        M("v7_fo2", 10057.9, 10060.0, fin=10060.55)]),
}
for n, (tit, moms) in clips.items():
    cfg = {"titulos": tit, "formato": "juego", "cam": [45, 221, 261, 384], "cam_entera": True, "momentos": moms}
    json.dump(cfg, open(os.path.join(CFG, f"cfg_{n}.json"), "w"), ensure_ascii=False, indent=1)
    if n == "lanzagranadas":   # también en pantalla partida para TikTok e IG
        json.dump(dict(cfg, formato="partida", cara=[0.48, 0.38]), open(os.path.join(CFG, f"cfg_{n}_partida.json"), "w"),
                  ensure_ascii=False, indent=1)
    tot = sum(m["s1"] - m["s0"] + sum(b - a for a, b in m["graves"]) * (1 / 0.78 - 1) for m in moms)
    print(f"{n:13s} {tot:5.1f} s", [m["graves"] for m in moms])
