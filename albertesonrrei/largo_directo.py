#!/usr/bin/env python3
"""Vídeo largo de YouTube (1920x1080, 60 fps) con lo mejor de un directo de Twitch de Albertesonrrei.

Entrada (en DIR): segmentos.json  -> [[nombre, titulo_capitulo, inicio, fin], ...] (segundos del directo)
                  ts/NOMBRE.json  -> {"inicio": segundo del directo donde empieza NOMBRE.mp4}
                  NOMBRE.mp4      -> trozo del directo (1280x720, 60 fps)
                  extras.json     -> {"chat": [[nombre, t_directo, duracion], ...],   zoom al chat
                                      "graves": [[nombre, t0, t1], ...],              voz grave E (vídeo y audio lentos)
                                      "avance": [[nombre, t0, t1], ...],              avance del principio
                                      "titulo": "...", "subtitulo": "..."}
Uso: python3 albertesonrrei/largo_directo.py DIR SALIDA_DIR [--solo NOMBRE ...] [--unir]
"""
import argparse, json, os, subprocess, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import reel  # noqa: E402
from reel import ajustar_fuente, texto_con_estilo  # noqa: E402
from albertesonrrei.efectos import GRAVE_AF, VEL_GRAVE  # noqa: E402

W, H, FPS = 1920, 1080, 60
ROSA, AMARILLO, BLANCO, OSCURO = (255, 61, 139), (255, 210, 63), (255, 255, 255), (12, 8, 24)
# zona del chat en el directo (1280x720) y zoom al que se acerca la cámara
CHAT_CX, CHAT_CY, ZOOM_CHAT = 175, 545, 2.3
# tramos casi sin pérdida (se recomprimen al unir); el vídeo final sale a 1440p para que YouTube use VP9 y más bitrate
SALIDA_W, SALIDA_H = 2560, 1440
ENC = ["-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p", "-r", str(FPS),
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
ENC_FINAL = ["-c:v", "libx264", "-preset", "fast", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
             "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2"]


def tarjeta(texto, ruta):
    """Rótulo de capítulo: franja oscura con el título (PNG transparente 1920x1080)."""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    banda = Image.new("RGBA", (W, 230), OSCURO + (215,))
    d = ImageDraw.Draw(banda)
    d.rectangle((0, 0, W, 6), fill=ROSA)
    d.rectangle((0, 224, W, 230), fill=ROSA)
    im.alpha_composite(banda, (0, H - 330))
    f = ajustar_fuente(texto, 1500, 110, tam_min=60, borde=10)
    t = texto_con_estilo(texto, f, AMARILLO + (255,), borde=10, color_borde=(0, 0, 0), brillo=ROSA)
    im.alpha_composite(t, ((W - t.width) // 2, H - 330 + 115 - t.height // 2))
    im.save(ruta)


def portada(titulo, subtitulo, ruta):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    banda = Image.new("RGBA", (W, 360), OSCURO + (225,))
    ImageDraw.Draw(banda).rectangle((0, 0, W, 8), fill=ROSA)
    ImageDraw.Draw(banda).rectangle((0, 352, W, 360), fill=ROSA)
    im.alpha_composite(banda, (0, (H - 360) // 2))
    t1 = texto_con_estilo(titulo, ajustar_fuente(titulo, 1700, 120, tam_min=60, borde=10), AMARILLO + (255,),
                          borde=10, color_borde=(0, 0, 0), brillo=ROSA)
    t2 = texto_con_estilo(subtitulo, ajustar_fuente(subtitulo, 1600, 70, tam_min=40, borde=8), BLANCO + (255,),
                          borde=8, color_borde=(0, 0, 0))
    im.alpha_composite(t1, ((W - t1.width) // 2, H // 2 - 60 - t1.height // 2))
    im.alpha_composite(t2, ((W - t2.width) // 2, H // 2 + 85 - t2.height // 2))
    im.save(ruta)


def partes(nombre, a, b, graves):
    """Divide [a, b] en tramos normales y lentos (voz grave)."""
    cortes = sorted([(g0, g1) for n, g0, g1 in graves if n == nombre and a <= g0 < b])
    out, s = [], a
    for g0, g1 in cortes:
        g1 = min(g1, b)
        if g0 > s:
            out.append((s, g0, False))
        out.append((g0, g1, True))
        s = g1
    if s < b:
        out.append((s, b, False))
    return out


def zoom_k(u0, u1):
    """Curva 0-1 de una zona de zoom: sube en 0,45 s, se mantiene y baja en 0,45 s (suave)."""
    k = f"if(between(it,{u0:.3f},{u1:.3f}),min(1,min((it-{u0:.3f})/0.45,({u1:.3f}-it)/0.45)),0)"
    return f"(0.5-0.5*cos(PI*min(1,{k})))"


def zoom_exprs(zonas):
    """Expresiones de zoompan (z, centro x, centro y en 1280x720) para varias zonas (chat o gameplay)."""
    if not zonas:
        return None
    ks = [(zoom_k(u0, u1), cx, cy, zz) for u0, u1, cx, cy, zz in zonas]
    z = "1+" + "+".join(f"({zz}-1)*{k}" for k, cx, cy, zz in ks)
    sk = "(" + "+".join(k for k, *_ in ks) + ")"
    cx = "(" + "+".join(f"{cx}*{k}" for k, cx, cy, zz in ks) + f"+640*(1-{sk}))"
    cy = "(" + "+".join(f"{cy}*{k}" for k, cx, cy, zz in ks) + f"+360*(1-{sk}))"
    return z, cx, cy


def frames_vortice(src, ini, t, d, carpeta, extras):
    """Fotogramas (PNG con transparencia) de su cara en grande + vórtice suave, como en los clips."""
    if os.path.isdir(carpeta) and len(os.listdir(carpeta)) >= int(d * FPS) - 2:
        return
    from albertesonrrei import compilacion as C
    import math, tempfile
    C.CAM = tuple(extras.get("cam", (45, 221, 261, 384)))
    cara = tuple(extras.get("cara", (0.48, 0.38)))
    os.makedirs(carpeta, exist_ok=True)
    tmp = tempfile.mkdtemp(dir=carpeta)
    subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{t - ini:.3f}", "-i", src, "-t", f"{d:.3f}", "-vf", "scale=1280:720",
                    "-q:v", "2", os.path.join(tmp, "f_%05d.jpg")], check=True)
    fs = sorted(os.listdir(tmp))
    lado = 820
    # cada reacción con un efecto distinto, en rueda (Albert, 6 dic: que no sea siempre el vórtice)
    ts = sorted(r[1] for r in extras.get("reacciones", []))
    efecto = C.EFECTOS[(ts.index(t) if t in ts else int(t)) % len(C.EFECTOS)]
    for i, f in enumerate(fs):
        p = i / max(1, len(fs) - 1)
        im = Image.open(os.path.join(tmp, f)).convert("RGB")
        kt = C.ease_out_cubic(min(1, p / 0.7)) if p < 0.85 else (1 - p) / 0.15
        cg = C.efecto_cara(C.cara_grande(im, p, cara, lado), kt, efecto, (0.5, 0.45), 0.5).convert("RGBA")
        esc = C.ease_out_back(min(1, p / 0.12), 1.6) if p < 0.9 else max(0.01, (1 - p) / 0.1)
        n = max(2, int(lado * esc))
        capa = Image.new("RGBA", (lado + 16, lado + 16), (0, 0, 0, 0))
        marco = Image.new("RGBA", (n + 16, n + 16), ROSA + (255,))
        marco.alpha_composite(cg.resize((n, n), Image.LANCZOS), (8, 8))
        capa.alpha_composite(marco, ((lado - n) // 2, (lado - n) // 2))
        capa.save(os.path.join(carpeta, f"r_{i + 1:05d}.png"))
        os.remove(os.path.join(tmp, f))
    os.rmdir(tmp)


def render_tramo(args):
    dir_, salida, seg, extras, es_avance = args
    nombre, titulo, a, b = seg
    ini = json.load(open(os.path.join(dir_, "ts", f"{nombre}.json")))["inicio"]
    src = os.path.join(dir_, f"{nombre}.mp4")
    out = os.path.join(salida, "tramos", f"{'av_' if es_avance else ''}{nombre}_{a:.0f}.mp4")
    if os.path.exists(out):
        # un tramo cortado a medias (render parado) existe pero está roto: se comprueba que se pueda leer
        r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", out],
                           capture_output=True, text=True).stdout.strip()
        if r and float(r) > 0.5:
            return out
        os.remove(out)
    G = extras.get("graves", [])
    if es_avance:   # en el avance solo las frases graves que caben enteras (p. ej. "tengo un cadáver…")
        G = [[nombre, g0, g1] for _, g0, g1 in G if a <= g0 and g1 <= b]
    trozos = partes(nombre, a, b, G)
    # tiempo de salida de cada instante del directo (para colocar los zooms al chat)
    def u_de(t):
        u = 0.0
        for s0, s1, lento in trozos:
            if t <= s1:
                return u + (t - s0) / (VEL_GRAVE if lento else 1)
            u += (s1 - s0) / (VEL_GRAVE if lento else 1)
        return u
    zonas = [(u_de(t), u_de(t) + d, CHAT_CX, CHAT_CY, ZOOM_CHAT)
             for n, t, d in extras.get("chat", []) if n == nombre and a <= t < b and not es_avance]
    # zoom al gameplay (lanzamientos, tiros lejanos, algo que señala): [nombre, t, dur, cx, cy, zoom] en 1280x720
    zonas += [(u_de(t), u_de(t) + d, cx, cy, z) for n, t, d, cx, cy, z in extras.get("zoom_juego", [])
              if n == nombre and a <= t < b]
    zonas.sort()
    fc, vs = [], []
    # salto rápido al tramo (con un VOD entero de horas no se decodifica desde el principio)
    off = max(0.0, a - ini - 2.0)
    for i, (s0, s1, lento) in enumerate(trozos):
        vt = f"[0:v]trim={s0 - ini - off:.3f}:{s1 - ini - off:.3f},setpts=PTS-STARTPTS"
        at = f"[0:a]atrim={s0 - ini - off:.3f}:{s1 - ini - off:.3f},asetpts=PTS-STARTPTS"
        if lento:
            vt += f",setpts=PTS/{VEL_GRAVE}"
            at += "," + GRAVE_AF
        fc.append(vt + f",fps={FPS}[v{i}]")
        fc.append(at + f",aresample=48000[a{i}]")
        vs.append(f"[v{i}][a{i}]")
    fc.append("".join(vs) + f"concat=n={len(trozos)}:v=1:a=1[vc][ac]")
    entradas = ["-ss", f"{off:.3f}", "-i", src]
    marco = extras.get("marco")   # {"png": ruta, "x": .., "y": ..} en 1920x1080: marco de la cámara
    if marco and nombre in extras.get("marco_tramos", {}):   # otro marco para algún tramo (p. ej. sin logo)
        marco = dict(marco, png=extras["marco_tramos"][nombre])
    if marco:
        entradas += ["-loop", "1", "-i", marco["png"]]
        fc.append(f"[vc]scale={W}:{H}:flags=lanczos[vc0];[vc0][1:v]"
                  f"overlay={marco['x']}:{marco['y']}:shortest=1[vcm]")
        vbase = "[vcm]"
    else:
        vbase = "[vc]"
    ze = zoom_exprs(zonas)
    if ze:
        zz, cx, cy = ze
        # zoompan (tamaño de salida fijo): se escala a 4K para que el movimiento sea suave
        fc.append(f"{vbase}scale=3840:2160:flags=bicubic,"
                  f"zoompan=z='{zz}':d=1:fps={FPS}:s={W}x{H}:"
                  f"x='max(0,min(iw-iw/zoom,{cx}*iw/1280-iw/zoom/2))':y='max(0,min(ih-ih/zoom,{cy}*ih/720-ih/zoom/2))'[vz]")
        vlast = "[vz]"
    elif marco:
        fc.append(f"{vbase}null[vz]")
        vlast = "[vz]"
    else:
        fc.append(f"[vc]scale={W}:{H}:flags=lanczos[vz]")
        vlast = "[vz]"
    # reacción: [nombre, t, dur(, velocidad)]; con velocidad < 1 va sobre una frase con voz grave (ralentizada)
    for j, r in enumerate(r for r in extras.get("reacciones", []) if r[0] == nombre and a <= r[1] < b):
        n, t, d = r[:3]
        vel = r[3] if len(r) > 3 else 1.0
        carpeta = os.path.join(salida, "tramos", f"reac_{nombre}_{j}")
        frames_vortice(src, ini, t, d, carpeta, extras)
        n_in = len([e for e in entradas if e == "-i"])
        entradas += ["-framerate", f"{FPS * vel:.4f}", "-i", os.path.join(carpeta, "r_%05d.png")]
        u0 = u_de(t)
        fc.append(f"[{n_in}:v]setpts=PTS-STARTPTS+{u0:.3f}/TB[rv{j}];{vlast}[rv{j}]overlay="
                  f"(W-w)/2+120:(H-h)/2:eof_action=pass[vr{j}]")
        vlast = f"[vr{j}]"
    # carteles tipo videojuego: [nombre, t, dur, texto] (p. ej. "CAJA FUERTE: 3.000 KG")
    for j, (n, t, d, txt) in enumerate(c for c in extras.get("carteles", []) if c[0] == nombre and a <= c[1] < b):
        png = os.path.join(salida, "tramos", f"cartel_{nombre}_{j}.png")
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        capa = texto_con_estilo(txt, ajustar_fuente(txt, 1300, 78, tam_min=40, borde=9), AMARILLO + (255,),
                                borde=9, color_borde=(0, 0, 0), brillo=ROSA)
        im.alpha_composite(capa, ((W - capa.width) // 2 + 150, 40))
        im.save(png)
        n_in = len([e for e in entradas if e == "-i"])
        entradas += ["-loop", "1", "-i", png]
        u0, u1 = u_de(t), u_de(t) + d
        fc.append(f"[{n_in}:v]format=rgba[cp{j}];{vlast}[cp{j}]overlay=0:0:shortest=1:"
                  f"enable='between(t,{u0:.2f},{u1:.2f})'[vcp{j}]")
        vlast = f"[vcp{j}]"
    if nombre in extras.get("tapar_chat", []):
        # chat difuminado (p. ej. si se queda fijo un mensaje ofensivo de un espectador)
        fc.append(f"{vlast}split[tc0][tc1];[tc1]crop=500:500:15:572,boxblur=18:3[tcb];[tc0][tcb]overlay=15:572[vtc]")
        vlast = "[vtc]"
    dur = sum((s1 - s0) / (VEL_GRAVE if l else 1) for s0, s1, l in trozos)
    if titulo and not es_avance:
        png = os.path.join(salida, "tramos", f"tit_{nombre}.png")
        tarjeta(titulo, png)
        n_in = len([e for e in entradas if e == "-i"])
        entradas += ["-loop", "1", "-t", f"{dur:.3f}", "-i", png]
        fc.append(f"[{n_in}:v]format=rgba,fade=t=in:st=0.2:d=0.35:alpha=1,fade=t=out:st=2.9:d=0.4:alpha=1[tc];"
                  f"{vlast}[tc]overlay=0:0:shortest=1[vt]")
        vlast = "[vt]"
    fd = 0.12
    fc.append(f"{vlast}unsharp=5:5:0.5,fade=t=in:d={fd},fade=t=out:st={max(0, dur - fd):.3f}:d={fd},format=yuv420p[vf]")
    fc.append(f"[ac]afade=t=in:d={fd},afade=t=out:st={max(0, dur - fd):.3f}:d={fd}[af]")
    cmd = ["ffmpeg", "-y", "-v", "error"] + entradas + ["-filter_complex", ";".join(fc), "-map", "[vf]", "-map", "[af]",
                                                         "-t", f"{dur:.3f}"] + ENC + [out]
    subprocess.run(cmd, check=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("salida")
    ap.add_argument("--solo", nargs="*")
    ap.add_argument("--unir", action="store_true")
    ap.add_argument("--procesos", type=int, default=3)
    a = ap.parse_args()
    S = json.load(open(os.path.join(a.dir, "segmentos.json")))
    extras = json.load(open(os.path.join(a.dir, "extras.json")))
    os.makedirs(os.path.join(a.salida, "tramos"), exist_ok=True)
    trabajos = []
    for n, t0, t1 in extras.get("avance", []):
        trabajos.append((a.dir, a.salida, [n, "", t0, t1], extras, True))
    for seg in S:
        if not a.solo or seg[0] in a.solo:
            trabajos.append((a.dir, a.salida, seg, extras, False))
    if not a.unir:
        with Pool(a.procesos) as p:
            for r in p.imap_unordered(render_tramo, trabajos):
                print("ok", os.path.basename(r), flush=True)
    if a.unir or not a.solo:
        # portada del avance -> se pega sobre el primer tramo del avance
        orden = [render_tramo(t) for t in trabajos]
        av = [o for o, t in zip(orden, trabajos) if t[4]]
        resto = [o for o, t in zip(orden, trabajos) if not t[4]]
        # comienzo con el narrador y final de suscripción (intro_narrador.py), en vez de avance + saludo
        if extras.get("intro"):
            av = [extras["intro"]]
        # frases del narrador entre capítulos: {nombre_tramo: mp4} va justo antes de ese tramo
        ins = extras.get("insertos", {})
        if ins:
            nombres_r = [t[2][0] for t in trabajos if not t[4]]
            resto = [x for o, n in zip(resto, nombres_r) for x in ([ins[n]] if n in ins else []) + [o]]
        if extras.get("final"):
            resto = resto + [extras["final"]]
        portada_png = os.path.join(a.salida, "tramos", "portada.png")
        portada(extras.get("titulo", ""), extras.get("subtitulo", ""), portada_png)
        lista = os.path.join(a.salida, "tramos", "lista.txt")
        with open(lista, "w") as f:
            for o in av + resto:
                f.write(f"file '{os.path.abspath(o)}'\n")
        crudo = os.path.join(a.salida, "tramos", "_unido.mp4")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", crudo],
                       check=True)
        dur_av = sum(t1 - t0 for _, t0, t1 in extras.get("avance", []))
        if extras.get("intro") or dur_av < 3.5:   # la intro ya trae su portada
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", crudo, "-vf",
                            f"scale={SALIDA_W}:{SALIDA_H}:flags=lanczos,format=yuv420p", "-af",
                            "loudnorm=I=-14:TP=-1.5:LRA=11"] + ENC_FINAL +
                           ["-movflags", "+faststart", os.path.join(a.salida, "video.mp4")], check=True)
            os.remove(crudo)
            print("listo", os.path.join(a.salida, "video.mp4"))
            return
        # portada al final del avance (2,8 s) + sonido normalizado a -14 LUFS
        fc = (f"[1:v]format=rgba,fade=t=in:st={dur_av - 3.2:.2f}:d=0.3:alpha=1,fade=t=out:st={dur_av - 0.3:.2f}:d=0.3:alpha=1[p];"
              f"[0:v][p]overlay=0:0:enable='between(t,{dur_av - 3.2:.2f},{dur_av:.2f})',"
              f"scale={SALIDA_W}:{SALIDA_H}:flags=lanczos,format=yuv420p[v];"
              f"[0:a]loudnorm=I=-14:TP=-1.5:LRA=11[a]")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", crudo, "-loop", "1", "-t", f"{dur_av + 0.1:.2f}", "-i",
                        portada_png, "-filter_complex", fc, "-map", "[v]", "-map", "[a]"] + ENC_FINAL +
                       ["-movflags", "+faststart", os.path.join(a.salida, "video.mp4")], check=True)
        os.remove(crudo)
        print("listo", os.path.join(a.salida, "video.mp4"))


if __name__ == "__main__":
    main()
