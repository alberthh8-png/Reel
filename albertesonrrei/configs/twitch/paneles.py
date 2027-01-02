#!/usr/bin/env python3
"""Boceto de los paneles de Twitch (320 px de ancho), en dos estilos. Sin IA. Necesita haber pasado antes emotes_rangos.py.
Uso: python albertesonrrei/configs/twitch/paneles.py CARPETA_TEMPORAL"""
import subprocess, sys
from pathlib import Path
RAIZ = Path(__file__).resolve().parents[3]; M = RAIZ/"albertesonrrei/marca"; TMP = Path(sys.argv[1]); SAL = M/"twitch"
EDGE = "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"; N = "#12101f"
from PIL import Image
E = (SAL/"emotes").as_uri(); u = lambda n: f"{E}/{n}.png"
duo = Image.open(M/"albert_apolo_dibujo.jpg")
import numpy as np
a = np.array(duo.convert("RGB")).astype(int); mx = np.maximum(a[..., 0], a[..., 2]); al = np.clip(255-np.clip(a[..., 1]-mx, 0, 255)*1.25, 0, 255)
d = Image.fromarray(np.dstack([a[..., 0], np.minimum(a[..., 1], mx), a[..., 2], al]).astype("uint8"), "RGBA"); d = d.crop(d.getbbox()); d.thumbnail((900, 900)); d.save(TMP/"duo.png")
s = f'stroke="{N}" stroke-width="5" stroke-linejoin="round"'
I = {
"reloj": f'<circle cx="50" cy="50" r="42" fill="#fff" {s}/><path d="M50 24V52L68 62" stroke="{N}" stroke-width="8" fill="none" stroke-linecap="round"/><circle cx="50" cy="50" r="42" fill="none" stroke="#00beff" stroke-width="5"/>',
"copa": f'<path d="M26 20C4 18 6 48 32 50M74 20C96 18 94 48 68 50" fill="none" stroke="{N}" stroke-width="14"/><path d="M26 20C4 18 6 48 32 50M74 20C96 18 94 48 68 50" fill="none" stroke="#ffb300" stroke-width="6"/><path d="M24 8H76V34C76 54 62 62 50 62S24 54 24 34Z" fill="#ffc928" {s}/><path d="M44 60H56V76H44Z" fill="#d98e00" {s}/><rect x="28" y="76" width="44" height="16" rx="4" fill="#6a2bff" {s}/><path d="M34 16V34C34 42 38 47 42 50" stroke="#fff" stroke-width="5" fill="none" opacity=".7"/>',
"silbato": f'<path d="M8 34H92V52H66A26 26 0 1 1 20 50H8Z" fill="#ff3355" {s}/><circle cx="42" cy="62" r="11" fill="{N}"/><path d="M60 24L66 8M76 24L88 12M46 24L44 8" stroke="#ffc928" stroke-width="6" stroke-linecap="round"/>',
"chat": f'<path d="M6 12H76V56H36L20 72V56H6Z" fill="#00beff" {s}/><path d="M34 40H94V80H84V94L68 80H34Z" fill="#963cff" {s}/><circle cx="50" cy="60" r="5" fill="#fff"/><circle cx="64" cy="60" r="5" fill="#fff"/><circle cx="78" cy="60" r="5" fill="#fff"/>',
"gema": f'<path d="M28 14H72L94 42L50 92L6 42Z" fill="#1f9dff" {s}/><path d="M28 14L36 42H64L72 14M6 42H94M36 42L50 92L64 42" stroke="#d2f3ff" stroke-width="4" fill="none"/>',
"valvula": f'<circle cx="50" cy="42" r="34" fill="none" stroke="{N}" stroke-width="20"/><circle cx="50" cy="42" r="34" fill="none" stroke="#ff3355" stroke-width="11"/><path d="M50 10V74M18 42H82" stroke="{N}" stroke-width="13"/><path d="M50 10V74M18 42H82" stroke="#ff3355" stroke-width="7"/><circle cx="50" cy="42" r="10" fill="#ffc928" {s}/><circle cx="26" cy="88" r="9" fill="#ffc928" {s}/><circle cx="50" cy="93" r="9" fill="#ffc928" {s}/><circle cx="74" cy="88" r="9" fill="#ffc928" {s}/>',
"clip": f'<rect x="6" y="38" width="88" height="54" rx="7" fill="#ff3355" {s}/><path d="M6 32L86 8L92 26L12 50Z" fill="#fff" {s}/><path d="M22 27L32 43M42 21L52 37M62 15L72 31" stroke="{N}" stroke-width="8"/><path d="M42 54V82L66 68Z" fill="#fff"/>'}
ic = lambda k, st="": f'<svg viewBox="0 0 100 100" style="{st}">{I[k]}</svg>'
im = lambda src, st: f'<img src="{src}" style="{st}">'
P = [("¿QUIÉN SOY?", im(u("1_guino"), "height:84%"), im("duo.png", "height:112%;margin-top:14px")), ("HORARIO", ic("reloj"), ic("reloj", "height:104px")+'<b class=h>23:00</b>'),
     ("TORNEOS", ic("copa"), im(u("4_fake"), "height:88px")+ic("copa", "height:116px")+im(u("6_var"), "height:88px")), ("NORMAS", ic("silbato"), im(u("3_apolo"), "height:118px")+ic("silbato", "height:84px")),
     ("DISCORD", ic("chat"), ic("chat", "height:112px")), ("CLIPS Y VÍDEOS", ic("clip"), ic("clip", "height:112px")+im(u("1_guino"), "height:96px")),
     ("TIENDA DE PUNTOS", ic("gema"), ic("gema", "height:76px;opacity:.9")+ic("gema", "height:112px")+ic("gema", "height:76px;opacity:.9")), ("DONACIONES", ic("valvula"), ic("valvula", "height:118px"))]
fondo = (M/"banner_youtube.jpg").as_uri()
css = f"""@font-face{{font-family:I;src:url('{(RAIZ/'fonts/Inter-ExtraBold.otf').as_uri()}')}}@font-face{{font-family:K;src:url('{(RAIZ/'fonts/InterDisplay-BlackItalic.otf').as_uri()}')}}
*{{box-sizing:border-box}}body{{margin:0;background:#18181b;color:#fff;font-family:I;padding:24px 36px;width:1400px}}h2{{margin:0;font-size:29px}}p{{margin:4px 0 16px;color:#a5a5b4;font-size:16px}}
.g{{display:grid;grid-template-columns:repeat(4,320px);gap:16px;margin-bottom:28px}}
.a{{height:84px;border-radius:14px;padding:3px;background:linear-gradient(120deg,#00beff,#963cff)}}.a>div{{height:100%;border-radius:11px;background:linear-gradient(110deg,#0d1a3d,#2a0f55);display:flex;align-items:center;gap:12px;padding:0 14px}}
.a .i{{width:58px;height:58px;display:flex;justify-content:center;align-items:center}}.a .i svg,.a .i img{{height:100%!important}}.t{{font-family:K;letter-spacing:.3px;font-size:25px;white-space:nowrap}}
.b{{height:190px;border-radius:16px;padding:3px;background:linear-gradient(120deg,#00beff,#963cff)}}.b>div{{height:100%;border-radius:13px;overflow:hidden;position:relative;background:linear-gradient(#1f7bf0,#a61fb8 60%,#ff3fa0)}}
.b .v{{position:absolute;inset:0;background:linear-gradient(#0b0a2455,#0b0a24cc)}}.b .c{{position:absolute;inset:0 0 44px;display:flex;justify-content:center;align-items:center;gap:10px;filter:drop-shadow(0 4px 8px #0009)}}
.b .t{{position:absolute;left:0;right:0;bottom:0;height:46px;display:flex;align-items:center;justify-content:center;font-size:27px;background:#0b0a24e6;border-top:3px solid #00beff}}.h{{font-family:K;font-size:60px;text-shadow:0 0 14px #00beff,0 0 4px #00beff}}"""
# el fondo de la tarjeta: cielo del banner, sin sus textos
html = f"<meta charset=utf8><style>{css}</style><h2>BOCETO · PANELES, ESTILO 1: TARJETAS</h2><p>Dibujo y título. El texto va debajo, escrito en Twitch, para que lo cambies cuando quieras.</p><div class=g>"+"".join(f"<div class=b><div><div class=v></div><div class=c>{c}</div><div class=t>{t}</div></div></div>" for t, _, c in P)
html += "</div><h2>BOCETO · PANELES, ESTILO 2: BARRAS</h2><p>Más finas: ocupan poco y se ve antes el texto.</p><div class=g>"+"".join(f"<div class=a><div><div class=i>{i}</div><div class=t style='font-size:{22 if len(t) > 14 else 25}px'>{t}</div></div></div>" for t, i, _ in P)+"</div>"
(TMP/"paneles.html").write_text(html, encoding="utf8")
subprocess.run([EDGE, "--headless", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={TMP/'perfil'}", "--window-size=1400,850", f"--screenshot={TMP/'paneles.png'}", (TMP/"paneles.html").as_uri()], check=True, capture_output=True, timeout=90)
Image.open(TMP/"paneles.png").convert("RGB").resize((1200, 729), Image.LANCZOS).save(SAL/"boceto_paneles.jpg", quality=92)
