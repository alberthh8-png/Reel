"""Clips del 6.º directo (todos < 25 s; microclips POV ~15 s). Ejecutar dentro del directorio del VOD:
   python3 RUTA/preparar_clips.py  -> escribe cfg en RUTA/clips/ y saca fotogramas y audio de cada momento
   python3 albertesonrrei/compilacion.py --dir VOD --salida salida_clips/NOMBRE --config RUTA/clips/cfg_NOMBRE.json"""
import json, os, subprocess, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comun import corte, frase

CFG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clips")
os.makedirs(CFG, exist_ok=True)


def M(id_, t0, t1, graves=(), zooms=()):
    s0, s1 = corte(t0, t1)
    c = int(s0 // 1800)
    sf = round(s0 - 0.3, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras=f"completo/c{c}.json", stt=float(c * 1800), s0=s0, s1=s1,
             graves=[frase(*g) for g in graves], stickers=[], zooms=list(zooms))
    if not os.path.isdir(m["frames"]):
        os.makedirs(m["frames"])
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 0.6:.2f}",
                        "-q:v", "3", m["frames"] + "/f_%05d.jpg"], check=True)
    if not os.path.exists(m["wav"]):
        subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{sf - 1:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 3:.2f}",
                        "-vn", "-ac", "1", "-ar", "48000", m["wav"]], check=True)
    return m


clips = {
    "palabrotas": (["EL CHAT ME PROHÍBE LAS PALABROTAS…", "Y BANEAN AL QUE NO ERA"], [
        M("v6_pa1", 2268.6, 2274.6, [(2271.5, "el", "baneado")]),
        M("v6_pa2", 2494.2, 2504.6, zooms=[2499.6])]),
    "saltar": (["POV: SALTAS A POR EL BALÓN", "Y A MITAD DE CAMINO TE ARREPIENTES"], [
        M("v6_sa1", 5330.7, 5342.3, [(5336, "qué", "tengo")], zooms=[5339.3])]),
    "rankeds": (["POV: LLEVAS 2 HORAS EN RANKEDS", "Y SIGUES EN PLATINO"], [
        M("v6_ra1", 6060.5, 6074.3, zooms=[6066.5])]),
    "sixseven": (["CUANDO EL CHAT SOLO SABE DECIR", "\"SIX SEVEN\""], [
        M("v6_sx1", 3277.9, 3300.6, [(3301.5, "vaya", "estúpido")], zooms=[3286.6])]),
    "ritual": (["EL RITUAL SECRETO PARA QUE TE TOQUE", "EL TOKEN DE FORTNITE"], [
        M("v6_ri1", 8906.2, 8920.9),
        M("v6_ri2", 8929.2, 8933.0, zooms=[8930.5]),
        M("v6_ri3", 8992.9, 8995.3, [(8995, "hostia", "ventana")])]),
    "ia": (["LE PREGUNTO A LA IA CÓMO CONSEGUIR", "EL TOKEN DE FORTNITE"], [
        # 2 dic (Albert): la respuesta de la IA a la 1.ª pregunta, pero solo la parte que se oye bien
        # (la parte en catalán está 20-25 dB por debajo de su voz en el directo y no se entiende)
        M("v6_ia1", 9330.9, 9338.4),
        M("v6_ia1d", 9366.8, 9371.4),
        M("v6_ia2", 9374.0, 9384.2, [(9376, "y", "homosexuales")], zooms=[9380.4])]),
    "token67000": (["POV: TE DICEN QUE EL TOKEN SALE", "1 DE CADA 67.000 COFRES"], [
        M("v6_to1", 7947.6, 7960.9, [(7954, "coger", "arrancármelo")], zooms=[7956.0])]),
    "apolo": (["MI PERRO APOLO TAMBIÉN JUEGA", "A FORTNITE… Y TIENE MIEDO"], [
        M("v6_ap1", 7596.7, 7616.2, zooms=[7616.0])]),
}
for n, (tit, moms) in clips.items():
    cfg = {"titulos": tit, "formato": "juego", "cam": [45, 221, 261, 384], "cam_entera": True, "momentos": moms}
    json.dump(cfg, open(os.path.join(CFG, f"cfg_{n}.json"), "w"), ensure_ascii=False, indent=1)
    tot = sum(m["s1"] - m["s0"] + sum(b - a for a, b in m["graves"]) * (1 / 0.78 - 1) for m in moms)
    print(f"{n:11s} {tot:5.1f} s", [m["graves"] for m in moms])
