"""Clips NUEVOS del 7.º directo con las reglas del 3-4 dic: microclips de Rocket de 8-15 s, drama con Lucía / radio /
NPC en GTA, pantalla partida para TikTok e IG, vórtice en las reacciones en silencio y un "Top 3" semanal.
Ejecutar dentro del directorio del VOD:
   python3 RUTA/preparar_clips2.py  -> escribe cfg en RUTA/clips/ y saca fotogramas y audio de cada momento
   python3 albertesonrrei/compilacion.py --dir VOD --salida salida_clips/NOMBRE --config RUTA/clips/cfg_NOMBRE.json"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from preparar_clips import CFG, M  # noqa: E402  (mismo extractor de fotogramas y audio)

CARA = [0.48, 0.38]   # centro de su cara dentro de la cámara en este directo


def R(m, *reac):
    """Añade reacciones en silencio (segundo del directo, duración) con zoom a la cara + vórtice."""
    m["reacciones"] = [list(r) for r in reac]
    return m


def T(m, n, s=None):
    """Número grande de la cuenta atrás del Top 3 al empezar el momento."""
    a = m["s0"] if s is None else s
    m["stickers"] = [dict(tipo="numero", s=a, hasta=a + 1.8, texto=f"#{n}")]
    return m


clips = {
    # --- GTA 6: Lucía, radio y NPC ---
    "katy": (["MI NOVIA vs LUCÍA", "DE GTA 6"], [
        M("v7_ka1", 4263.9, 4277.6, [(4273, "lucía", "cuernos")], zooms=[4274.8])], ["juego", "partida"]),
    "mandy": (["CUANDO LUCÍA NO CORRE", "EN EL ATRACO"], [
        M("v7_ma1", 2660.7, 2666.3),
        M("v7_ma2", 2670.2, 2675.3, [(2673, "mando", "mandy")], zooms=[2674.7])], ["juego"]),
    "bachata": (["LA RADIO DE GTA 6", "NO TIENE FILTRO"], [
        dict(M("v7_ba1", 1064.0, 1076.2, [(1069, "dicho", "días")], zooms=[1072.4], antes=2.9), brillo=1.7)], ["juego"]),
    "npc": (["ROCKSTAR NO ME DEJA EL COCHE…", "Y LO PAGAN LOS NPC"], [
        M("v7_np1", 5843.3, 5850.5),
        M("v7_np2", 5869.3, 5879.9, [(5878, "servir", "mapa")], zooms=[5879.0])], ["juego", "partida"]),
    # --- Rocket League: microclips de 8-15 s ---
    "hijo": (["CUANDO DEMUELEN", "A TU COMPAÑERO"], [
        R(M("v7_hi1", 7184.7, 7196.5, [(7191, "han", "puta")], zooms=[7191.5], fin=7204.4), (7194.1, 2.2))], ["juego"]),
    "ping": (["CUANDO JUEGAS", "CON 200 DE PING"], [
        R(M("v7_pi1", 7915.9, 7930.0, [(7929, "400", "pinga")], zooms=[7929.3], fin=7936.6), (7923.8, 2.0))], ["juego"]),
    "electro": (["MI TÉCNICA FINAL", "EN ROCKET LEAGUE"], [
        M("v7_el1", 10424.3, 10425.4),
        R(M("v7_el2", 10429.2, 10440.4, [(10438, "no", "nada")], zooms=[10438.6]), (10434.7, 2.6))], ["juego"]),
    "pinga": (["EL GOL MÁS PENETRANTE", "DE MI VIDA"], [
        M("v7_pg1", 7068.9, 7081.8, [(7079, "y", "pinga")], zooms=[7080.2], fin=7086.9)], ["juego"]),
    # --- Top 3 semanal (prueba) ---
    "top3": (["TOP 3 LOCURAS", "DE MI DIRECTO DE GTA 6"], [
        dict(T(M("v7_t3", 955.0, 967.6), 3), brillo=1.7),
        T(M("v7_t2", 5174.3, 5186.3), 2),
        T(M("v7_t1a", 3012.1, 3021.6, [(3022, "al", "puta")], zooms=[3021.7]), 1),
        M("v7_t1b", 3037.4, 3043.6)], ["juego"]),
}
for n, (tit, moms, formatos) in clips.items():
    for f in formatos:
        cfg = {"titulos": tit, "formato": f, "cam": [45, 221, 261, 384], "cam_entera": True, "cara": CARA,
               "momentos": moms}
        nombre = n if f == "juego" else f"{n}_partida"
        json.dump(cfg, open(os.path.join(CFG, f"cfg_{nombre}.json"), "w"), ensure_ascii=False, indent=1)
    tot = sum(m["s1"] - m["s0"] + sum(b - a for a, b in m["graves"]) * (1 / 0.78 - 1) for m in moms)
    print(f"{n:9s} {tot:5.1f} s", formatos, [m["graves"] for m in moms])
