"""Directo de Rocket del 28 dic: R1 (falla a puerta vacía) y R4 (el VAR), elegidos por Albert el 29 dic.
Ejecutar dentro de la carpeta del directo (video.mp4, audio.mp4 y tr/t_NN.json): python RUTA/preparar_clips.py
Deja los cfg en configs/vod28/clips/; luego: python albertesonrrei/compilacion.py --dir . --salida SAL/r1 --config …/cfg_r1.json
"""
import json, os, subprocess

CFG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clips")
BASE = {"formato": "juego", "titulos": [], "cam": [32, 235, 287, 377], "cam_entera": True, "cara": [0.48, 0.34]}


def M(id_, s0, s1, graves=(), **mas):
    c, sf = int(s0 // 1800), round(s0 - 0.3, 2)
    m = dict(id=id_, frames=f"p_{id_}", s_frames=sf, wav=f"w_{id_}.wav", wav_inicio=round(sf - 1, 2),
             palabras=f"tr/t_{c:02d}.json", stt=float(c * 1800), s0=s0, s1=s1, graves=list(graves), stickers=[], zooms=[], **mas)
    os.makedirs(m["frames"], exist_ok=True)
    clave, marca = f"{sf} {s1}", os.path.join(m["frames"], "inicio.txt")
    if not (os.path.exists(marca) and open(marca).read() == clave):
        for f in os.listdir(m["frames"]):
            os.remove(os.path.join(m["frames"], f))
        subprocess.run(["ffmpeg", "-v", "error", "-threads", "4", "-ss", f"{sf:.3f}", "-i", "video.mp4", "-t", f"{s1 - sf + 0.6:.2f}", "-an",
                        "-vf", "fps=60,scale=1280:720", "-q:v", "3", m["frames"] + "/f_%05d.jpg"], check=True)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{sf - 1:.3f}", "-i", "audio.mp4", "-t", f"{s1 - sf + 3:.2f}",
                        "-vn", "-ac", "1", "-ar", "48000", m["wav"]], check=True)
        open(marca, "w").write(clave)
    return m


CLIPS = {
    # "¡Qué pase, hijo de la…!" → falla solo → "Alberte, mereces la muerte" (grave) → marca Hugo y le da las gracias
    "r1_falla_a_puerta_vacia": dict(BASE, efecto="vortice", momentos=[
        M("r1a", 5583.85, 5597.95, [[5591.35, 5592.87]]), M("r1b", 5600.25, 5605.6)]),
    # Les marcan → abre el menú y quita el gol → "fuera de juego, clarísimo" (grave) → "el VAR ha hablado"
    "r4_el_var_soy_yo": dict(BASE, efecto="aplastar", momentos=[
        M("r4a", 7784.72, 7793.99, zoom_punto=[[7790.1, 3.4, 650, 345, 1.75]]),
        M("r4b", 7795.1, 7801.22, [[7799.45, 7801.16]]), M("r4c", 7806.5, 7811.0)]),
}
os.makedirs(CFG, exist_ok=True)
for k, c in CLIPS.items():
    json.dump(c, open(os.path.join(CFG, f"cfg_{k}.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(k, round(sum(m["s1"] - m["s0"] for m in c["momentos"]), 1), "s")
