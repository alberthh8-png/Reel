"""Clips de las grabaciones de solo gameplay del 19 dic (Drive "Grabaciones para Claude"), aprobados por Albert el 20 dic.
En crudo vertical, SIN textos, memes ni música, con zoom ×1,75 a los subtítulos cuando hablan (como preparar_npc.py).
Fuentes (en CRUDO_RAIZ): a = 2026-12-19 12-44-27.mkv, d = 2026-12-19 13-30-03.mkv, e = 2026-12-19 15-36-09.mkv,
h1 = 2026-12-17 01-51-09.mkv y trozos de h0 (2026-12-16 21-29-20.mkv) recortados: h0_5150 (5150-5340),
h0_8530 (8530-8560), h0_5800 (5800-5825) → sus tiempos van restando ese inicio.
Uso: CRUDO_RAIZ=carpeta python3 preparar_gp19.py SALIDA_DIR [nombre…]
"""
import json, os, subprocess, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
Z = 1.75
ZY = round(1005 - 540 / Z, 1)
OSC = "eq=gamma=1.4"


def T(src, t0, t1, zoom=True, filtro=None):
    d = {"src": src + ".mkv", "t0": t0, "t1": t1}
    if zoom:
        d["zoom"] = [Z, 960, ZY]
    if filtro:
        d["filtro"] = filtro
    return d


CLIPS = {
    # 1 · el alien del búnker secreto: grabación del laboratorio (leche cruda), lo encuentra, lo saca, levita y el OVNI
    "gta6_alien_bunker": [
        T("d", 889.6, 901.9, filtro=OSC), T("d", 1097.6, 1100.0, filtro=OSC), T("d", 1105.6, 1118.6, filtro=OSC),
        T("d", 1121.6, 1128.4, filtro=OSC), T("d", 1129.0, 1132.6, filtro=OSC),
        T("d", 1209.0, 1230.0, zoom=False), T("d", 1241.6, 1246.0), T("d", 1246.0, 1268.0, zoom=False)],
    # 2 · el actor porno y la persecución de la caravana
    "gta6_actor_porno": [
        T("a", 1531.5, 1536.0), T("a", 1548.8, 1553.5), T("a", 1562.6, 1571.0), T("a", 1611.8, 1619.0),
        T("a", 1667.6, 1672.5), T("a", 1699.6, 1708.0), T("a", 1736.8, 1742.5)],
    # 3 · el jefe de equipajes del aeropuerto
    "gta6_jefe_aeropuerto": [
        T("a", 375.6, 386.8), T("a", 559.6, 571.2), T("a", 629.6, 637.6), T("a", 645.6, 657.8), T("a", 796.6, 800.8)],
    # 4 · el actor colocado en la discoteca y la huida
    "gta6_actor_colocado": [
        T("e", 3198.6, 3205.6), T("e", 3220.6, 3224.8), T("e", 3391.6, 3395.8), T("e", 3715.6, 3720.8),
        T("e", 3989.6, 3996.8), T("e", 4006.6, 4011.6), T("e", 4113.6, 4115.8), T("e", 4224.6, 4231.6),
        T("e", 4244.6, 4248.8)],
    # 5 · "¿Te digo un sinónimo de «comunista»? «Hater»"
    "gta6_comunista_hater": [T("e", 2296.6, 2321.8)],
    # 6 · la recepcionista: "Priorizaré mi paz mental"
    "gta6_recepcionista": [
        T("e", 1573.6, 1580.8), T("e", 1626.6, 1631.8), T("e", 1651.6, 1667.8), T("e", 1702.6, 1705.8)],
    # 7 · los NPC más random, parte 3
    "gta6_npc_random_parte3": [
        T("e", 198.6, 203.8), T("e", 220.6, 233.8), T("e", 255.6, 260.8), T("e", 723.6, 726.8),
        T("h0_8530", 8.6, 19.8), T("h0_5150", 181.6, 185.2), T("h0_5150", 13.6, 26.6), T("h0_5800", 12.6, 16.8),
        T("h1", 586.6, 589.8), T("d", 2626.6, 2631.6, filtro="eq=gamma=1.3")],
}

if __name__ == "__main__":
    sal = os.path.abspath(sys.argv[1])
    os.makedirs(sal, exist_ok=True)
    cuales = sys.argv[2:] or list(CLIPS)
    cfg = {k: {"trozos": CLIPS[k]} for k in cuales}
    for k, v in cfg.items():
        print(k, round(sum(t["t1"] - t["t0"] for t in v["trozos"]), 1), "s")
    ruta = os.path.join(sal, "gp19.json")
    json.dump(cfg, open(ruta, "w"), indent=1)
    subprocess.run([sys.executable, os.path.join(AQUI, "..", "vod13", "crudo.py"), ruta], check=True)
