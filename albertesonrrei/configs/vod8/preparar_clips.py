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
    # clips de ACCIÓN (Albert, 6 dic): persecuciones y tiroteos, con planteamiento y desenlace aunque duren más
    "puro": (["ATRACO UN BANCO FUMANDO UN PURO…", "Y CON UN LANZAGRANADAS"], [   # lo pidió Albert (6 dic)
        M("v8_pu1", 890.6, 904.2, antes=0.6, despues=1.0),
        M("v8_pu2", 906.7, 922.5, antes=0.3, despues=0.6),
        M("v8_pu3", 923.5, 939.0, [(937, "todo", "suelo")], antes=0.3, despues=0.8),
        M("v8_pu4", 948.8, 955.6, antes=0.3, despues=0.6),
        M("v8_pu5", 965.5, 975.5, antes=0.3, fin=976.6)], False),   # hasta la tía campeando la puerta (Albert)
    "rapidos": (["ME ESCAPO DEL BANCO", "COMO EN RÁPIDOS Y FURIOSOS"], [
        M("v8_rg1", 1017.6, 1021.0, antes=0.3, fin=1022.4),          # el gato justo antes de la huida (Albert)
        M("v8_rg2", 1060.0, 1063.4, antes=0.4, fin=1064.2),
        M("v8_rf1", 1284.7, 1306.3, antes=0.6, despues=1.5),
        M("v8_rf2", 1315.0, 1333.0, antes=0.4, despues=1.2),
        M("v8_rf3", 1353.8, 1364.6, [(1361, "que", "mujer")], antes=0.3, fin=1365.6)], False),
    "barco": (["HUYO DE LA POLICÍA EN BARCO", "Y LOS ARROLLO A TODOS"], [
        M("v8_ba1", 3107.8, 3121.8, antes=0.6, despues=0.8),
        M("v8_ba2", 3177.5, 3214.0, [(3198, "buah", "culero")], antes=0.6, despues=1.2)], False),
    "titanic": (["LES HUNDO TODOS LOS BARCOS", "A LA POLICÍA EN GTA 6"], [
        M("v8_ti1", 3587.7, 3602.6, antes=0.6, despues=1.0),
        M("v8_ti2", 3610.7, 3621.4, antes=0.3, despues=1.5),
        M("v8_ti3", 3651.2, 3669.9, [(3667, "oh", "pobrecitos")], antes=0.8, fin=3671.4)], False),
    "avioneta_tiros": (["ME ESCAPO EN UNA AVIONETA", "MIENTRAS NOS DISPARAN"], [
        M("v8_at1", 4778.6, 4783.7, antes=0.5, despues=0.8),
        M("v8_at2", 4873.0, 4905.9, [(4902, "dispara", "culo")], antes=0.8, despues=1.0),
        M("v8_at3", 4957.8, 4968.4, antes=0.5, fin=4969.4)], False),
    "helicoptero": (["HUYO EN HELICÓPTERO DE TODA", "LA POLICÍA DE LEONIDA"], [
        M("v8_he1", 9825.4, 9834.2, antes=0.6, despues=0.8),
        M("v8_he2", 9861.0, 9893.4, antes=0.3, despues=1.0),
        M("v8_he3", 9950.1, 9956.7, antes=0.6, fin=9957.4),
        M("v8_he4", 9979.2, 9986.7, [(9979, "bueno", "robado")], fin=9988.4)], False),
    "avioneta": (["ATERRIZAJE FORZOSO EN GTA 6…", "Y ME SALVA UN CAMIÓN"], [   # el que eligió Albert (6 dic)
        M("v8_av1", 5020.1, 5053.4, [(5052, "aquí", "tontería")], antes=0.6, fin=5054.6),
        M("v8_av2", 5094.3, 5096.7, antes=0.3, fin=5097.6)], False),
    "porro": (["LE PASO EL PORRO A LUCÍA", "EN GTA 6"], [   # lo pidió Albert (6 dic)
        M("v8_po1", 10357.4, 10375.1, antes=0.6, despues=0.8),
        M("v8_po2", 10387.6, 10390.0, [(10388, "quítate", "asco")], antes=0.3, despues=0.6),
        M("v8_po3", 10412.1, 10425.5, antes=0.5, fin=10427.0)], True),
    "caja_fuerte": (["ARRANCO UNA CAJA FUERTE", "CON EL COCHE EN GTA 6"], [
        M("v8_cf1", 6490.6, 6501.5, [(6499, "eso", "bici")], antes=0.3),
        M("v8_cf2", 6587.5, 6591.9, zooms=[6591.5], fin=6593.2)], False),
    "abrazados": (["ENTRO AL BANCO CON UN LANZAGRANADAS…", "Y ESTOS DOS MUEREN ABRAZADOS"], [
        M("v8_ab0", 7641.9, 7657.1, antes=0.4, fin=7658.2),
        M("v8_ab2", 7877.4, 7880.9, antes=0.3, despues=0.6),
        M("v8_ab3", 7886.8, 7893.1, [(7889, "estos", "secreto")], zooms=[7893.0], antes=0.3, fin=7895.5)], False),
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
EFECTO = {"puro": "vortice", "rapidos": "aplastar", "barco": "bulto", "titanic": "ondas", "avioneta_tiros": "chupar",
          "helicoptero": "vortice_lado", "avioneta": "vortice", "porro": "vortice", "caja_fuerte": "bulto", "abrazados": "ondas",
          "gallina": "aplastar", "jason": "vortice_lado", "m_400h": "bulto", "m_limpio": "ondas", "m_nunca": "aplastar"}
NOCHE = {"caja_fuerte": 1.7, "puro": 1.7, "rapidos": 1.4}   # escenas de noche (gamma solo a la partida)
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
