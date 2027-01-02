#!/usr/bin/env python3
"""Prepara la escena del directo: marco de camara, chat neon y una coleccion de OBS para importar, con dos escenas nuevas (Rocket, y GTA y coches).
Lee la configuracion de OBS, no la cambia. OJO: la coleccion lleva las claves de StreamElements: se queda en C:/Albert/Grabaciones/escena_obs y NUNCA va a git.
Uso: python .../montar_escena.py CARPETA_TEMPORAL"""
import base64, copy, glob, json, os, sys, uuid
from pathlib import Path
from PIL import Image
AQ = Path(__file__).resolve().parent; sys.path.insert(0, str(AQ.parent))
from boceto_emblemas import captura, RAIZ, SAL
OUT = Path("C:/Albert/Grabaciones/escena_obs"); OUT.mkdir(exist_ok=True); L = SAL/"LISTO_PARA_SUBIR"
# ---- medidas, en el lienzo de 1280x720 de Albert
CX, CW, CH = 32.8, 254.7, 143.3           # camara, tal y como la tiene
MG = 16; ANCHO, ALTO = round(CW)+2*MG, round(CH)+2*MG+8
CHW, CHH = 272, 258                       # fuente del chat
ESC = {"DIRECTO Rocket": (230.7, 385), "DIRECTO GTA y coches": (44, 198)}   # arriba de la camara, arriba del chat
# ---- marco (al doble)
w, h = round(CW), round(CH); x, y = MG, MG
g = '<linearGradient id="n" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#00e1ff"/><stop offset=".45" stop-color="#5a7bff"/><stop offset=".75" stop-color="#a855ff"/><stop offset="1" stop-color="#ff2f9e"/></linearGradient>'
tubo = f'M{x+w/2-62} {y+h+1}H{x+11}Q{x-1} {y+h+1} {x-1} {y+h-11}V{y+11}Q{x-1} {y-1} {x+11} {y-1}H{x+w-11}Q{x+w+1} {y-1} {x+w+1} {y+11}V{y+h-11}Q{x+w+1} {y+h+1} {x+w-11} {y+h+1}H{x+w/2+62}'
marco = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{ANCHO*2}" height="{ALTO*2}" viewBox="0 0 {ANCHO} {ALTO}" style="display:block"><defs>{g}<filter id="b" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="3.4"/></filter><mask id="m"><rect width="{ANCHO}" height="{ALTO}" fill="#fff"/><rect x="{x+1.5}" y="{y+1.5}" width="{w-3}" height="{h-3}" rx="9" fill="#000"/></mask></defs>
<g mask="url(#m)"><path d="{tubo}" fill="none" stroke="url(#n)" stroke-width="7" filter="url(#b)"/><rect x="{x-1}" y="{y-1}" width="{w+2}" height="{h+2}" rx="11" fill="none" stroke="#0b0916" stroke-width="7.5"/></g><path d="{tubo}" fill="none" stroke="url(#n)" stroke-width="4.4" stroke-linecap="round"/><path d="{tubo}" fill="none" stroke="#fff" stroke-width="1.5" stroke-linecap="round" opacity=".95"/>
<rect x="{x+w/2-58}" y="{y+h-9}" width="116" height="19" rx="9.5" fill="#0b0916"/><text x="{x+w/2}" y="{y+h+5}" text-anchor="middle" font-family="B" font-size="11.4" letter-spacing=".5" fill="#ff5cae" filter="url(#b)">albertesonrrei</text><text x="{x+w/2}" y="{y+h+5}" text-anchor="middle" font-family="B" font-size="11.4" letter-spacing=".5" fill="#fff">albertesonrrei</text></svg>'''
captura(f"<style>@font-face{{font-family:B;src:url('{(RAIZ/'fonts/Inter-ExtraBold.otf').as_uri()}')}}</style>"+marco, "marco", ANCHO*2, ALTO*2).save(OUT/"marco_camara.png", optimize=True)
# ---- chat, con los emblemas dentro
b64 = lambda p: "data:image/png;base64,"+base64.b64encode(p.read_bytes()).decode()
subs = {1: "01_mes_bestia", 3: "03_meses_deportivo", 6: "06_meses_supercoche", 12: "12_meses_leyenda"}
emb = {"subs": {k: b64(L/f"4_emblemas_suscriptores/subs_{v}_36.png") for k, v in subs.items()}, "bits": {k: b64(L/f"5_emblemas_bits/bits_{k}_36.png") for k in (1, 100, 1000, 5000, 10000, 25000)}}
(OUT/"chat_neon.html").write_text((AQ/"chat.html").read_text(encoding="utf8").replace("/*EMBLEMAS*/{}", json.dumps(emb)), encoding="utf8")
# ---- coleccion de OBS para importar
org = Path(os.environ["APPDATA"])/"obs-studio/basic/scenes/Sin_Título.json"; d = json.loads(org.read_text(encoding="utf8"))
fu = {s["name"]: s for s in d["sources"]}; base = fu["Principal"]; mold = fu["Triggerfire"]
def fuente(nombre, tipo, ajustes):
    s = copy.deepcopy(mold); s.update(name=nombre, uuid=str(uuid.uuid4()), id=tipo, versioned_id=tipo, settings=ajustes, mixers=0, volume=1.0, monitoring_type=0, monitoring_enabled=False, hotkeys={}); s.pop("filters", None); d["sources"].append(s); return s
fm = fuente("Marco camara neon", "image_source", {"file": str(OUT/"marco_camara.png").replace("\\", "/"), "unload": False})
fc = fuente("Chat neon", "browser_source", {"is_local_file": True, "local_file": str(OUT/"chat_neon.html").replace("\\", "/"), "width": CHW, "height": CHH, "fps_custom": True, "fps": 30, "css": "", "shutdown": True, "restart_when_active": False, "reroute_audio": False})
rel = lambda px, py: {"x": (2*px-1280)/720, "y": (2*py-720)/720}
def pon(it, px, py, sc=None):
    it["pos"] = {"x": px, "y": py}; it["pos_rel"] = rel(px, py)
    if sc: it["scale"] = {"x": sc, "y": sc}; it["scale_rel"] = {"x": sc, "y": sc}
    return it
for n, (cy, hy) in ESC.items():
    e = copy.deepcopy(base); e.update(name=n, uuid=str(uuid.uuid4()), hotkeys={"OBSBasic.SelectScene": []}); its = e["settings"]["items"]
    for it in its:
        if it["name"] == "Dispositivo de captura de video": pon(it, it["pos"]["x"], cy+CH)
        if it["name"] == "Overlay y alertas": it["crop_left"] = 500; pon(it, 500*2/3, 0)     # quita la columna del chat antiguo; las alertas se quedan
    for f, px, py, sc in ((fm, CX-MG, cy-MG, .5), (fc, CX-9, hy, 1.0)):
        it = copy.deepcopy(its[-1]); it.update(name=f["name"], source_uuid=f["uuid"], id=max(i["id"] for i in its)+1, rot=0.0, visible=True, locked=True); its.append(pon(it, px, py, sc))
    e["settings"]["id_counter"] = max(i["id"] for i in its); d["sources"].append(e); d["scene_order"].insert(0, {"name": n})
d["name"] = "Albertesonrrei Neon"; d["current_scene"] = d["current_program_scene"] = "DIRECTO Rocket"
(OUT/"Albertesonrrei_Neon_para_importar.json").write_text(json.dumps(d, ensure_ascii=False, indent=1), encoding="utf8")
print("marco", Image.open(OUT/"marco_camara.png").size, "| escenas:", [x["name"] for x in d["scene_order"]])
