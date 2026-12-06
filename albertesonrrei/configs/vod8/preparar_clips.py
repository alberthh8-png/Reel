"""Clips del 8.º directo (5-6 dic, GTA 6 + RL). Ejecutar dentro del directorio del VOD (video.mp4, palabras.json,
completo/cN.json): python3 RUTA/preparar_clips.py -> cfg en RUTA/clips/ + fotogramas y audio de cada momento."""
import json, os, sys
import subprocess
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "vod6"))
from comun import corte, frase  # noqa: E402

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
    "avioneta": (["ATERRIZAJE FORZOSO EN GTA 6…", "Y ME SALVA UN CAMIÓN"], [   # el que eligió Albert (6 dic)
        M("v8_av1", 5034.0, 5053.4, [(5052, "aquí", "tontería")], antes=0.8, fin=5054.6),
        M("v8_av2", 5094.3, 5096.7, antes=0.3, fin=5097.6)], False),
    "gato": (["ME PONGO A ACARICIAR UN GATO", "EN MITAD DE UN ATRACO"], [
        M("v8_ga1", 1017.6, 1021.0, antes=0.3, fin=1022.4),
        M("v8_ga2", 1035.3, 1045.2, antes=0.3, fin=1045.7),
        M("v8_ga3", 1060.0, 1063.4, [(1060, "gilipollas", "atracando")], antes=0.5, fin=1065.2)], True),
    "npc_graba": (["UN NPC ME GRABA EL COCHE", "SIN PERMISO EN GTA 6"], [
        M("v8_np", 805.2, 821.7, [(818, "aparta", "mierda")], zooms=[817.0])], False),
    "caja_fuerte": (["ARRANCO UNA CAJA FUERTE", "CON EL COCHE EN GTA 6"], [
        M("v8_cf1", 6490.6, 6501.5, [(6499, "eso", "bici")], antes=0.3),
        M("v8_cf2", 6587.5, 6591.9, zooms=[6591.5], fin=6593.2)], False),
    "abrazados": (["ENTRO AL BANCO CON UN LANZAGRANADAS…", "Y ESTOS DOS MUEREN ABRAZADOS"], [
        M("v8_ab0", 7641.9, 7657.1, antes=0.4, fin=7658.2),
        M("v8_ab2", 7877.4, 7880.9, antes=0.3, despues=0.6),
        M("v8_ab3", 7886.8, 7893.1, [(7889, "estos", "secreto")], zooms=[7893.0], antes=0.3, fin=7895.5)], False),
    "perrito": (["LE PEGO SIN QUERER A UN PERRO", "EN GTA 6"], [
        M("v8_pe1", 9213.3, 9217.9, antes=0.5, despues=0.8),
        M("v8_pe2", 9223.1, 9229.7, antes=0.3, despues=0.6),
        M("v8_pe3", 9246.5, 9252.6, antes=0.3, fin=9253.2)], True),
    "lucia": (["DEJO TIRADA A LUCÍA", "PARA SALVAR EL DINERO"], [
        M("v8_lu1", 9950.1, 9956.7, antes=0.6, fin=9957.4),
        M("v8_lu2", 9979.2, 9986.7, [(9979, "bueno", "robado")], fin=9988.4)], False),
    "gallina": (["LE REGALO UNA GALLINA A LUCÍA", "Y ME PONEN ESTRELLAS"], [
        M("v8_gl1", 10473.5, 10479.7, despues=0.8),
        M("v8_gl2", 10489.6, 10502.6, [(10500, "mcdonalds", "fbi")], fin=10503.2)], False),
    "jason": (["JASON SE TIRA DEL HELICÓPTERO…", "Y SE LEVANTA COMO SI NADA"], [   # Albert: más largo, que se vea cómo aparece
        M("v8_ja1", 10570.0, 10574.0, antes=0.8, fin=10576.6),
        M("v8_ja2", 10595.1, 10628.4, [(10595, "bueno", "chavales")], antes=0.4, fin=10629.3)], False),
    # microclips (texto meme arriba, sin "POV:")
    "m_400h": (["CUANDO LLEVAS 400 HORAS", "EN GTA 6:"], [
        M("v8_m1", 4285.4, 4295.3, [(4290, "llevo", "tres")], antes=0.4, fin=4296.6)], False),
    "m_limpio": (["CUANDO POR FIN TE SALE", "UN ATRACO LIMPIO EN GTA 6:"], [
        M("v8_m2", 9850.3, 9860.6, [(9857, "no", "manchurrón")], antes=0.3, fin=9861.0)], False),
    "m_nunca": (["YO DESPUÉS DE MI DÉCIMO", "ATRACO FALLIDO EN GTA 6:"], [
        dict(M("v8_m3", 9164.3, 9175.0, [(9164, "nunca", "tío")], antes=0.5, fin=9175.4),
             reacciones=[[9167.4, 3.4, 0]])], False),
    "m_fakes": (["EL ÚNICO CONSEJO DE ROCKET", "QUE TE PUEDO DAR:"], [
        M("v8_m4", 12267.0, 12282.2, antes=0.3, fin=12283.0)], False),
}
# efecto de la cara en la voz grave: va cambiando de un clip a otro (Albert, 6 dic)
EFECTO = {"avioneta": "vortice", "gato": "aplastar", "npc_graba": "vortice_lado", "caja_fuerte": "bulto",
          "abrazados": "ondas", "lucia": "chupar", "gallina": "aplastar", "jason": "vortice_lado", "m_400h": "bulto",
          "m_limpio": "ondas", "m_nunca": "aplastar"}
NOCHE = {"caja_fuerte": 1.7, "npc_graba": 1.7, "perrito": 1.45}   # escenas de noche (gamma solo a la partida)
for n, (tit, moms, partida) in clips.items():
    for m in moms:
        if n in NOCHE:
            m["brillo"] = NOCHE[n]
    cfg = {"efecto": EFECTO.get(n, "vortice"), "titulos": tit, "formato": "juego", "cam": [45, 221, 261, 384], "cam_entera": True, "cara": [0.48, 0.38],
           "momentos": moms}
    json.dump(cfg, open(os.path.join(CFG, f"cfg_{n}.json"), "w"), ensure_ascii=False, indent=1)
    if partida:
        json.dump(dict(cfg, formato="partida"), open(os.path.join(CFG, f"cfg_{n}_partida.json"), "w"),
                  ensure_ascii=False, indent=1)
    tot = sum(m["s1"] - m["s0"] + sum(b - a for a, b in m["graves"]) * (1 / 0.78 - 1) for m in moms)
    print(f"{n:12s} {tot:5.1f} s", [m["graves"] for m in moms])
