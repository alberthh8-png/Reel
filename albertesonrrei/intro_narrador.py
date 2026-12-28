"""Comienzo y final de los vídeos largos con el NARRADOR (regla de Albert, 6 dic).

Comienzo: el narrador (voz "Leónidas", con mala leche) cuenta "los planes" del Alberte = los capítulos, sobre cortes
rápidos del vídeo; sin su saludo ni su voz: solo el sonido del juego (su voz quitada con IA) + música épica baja.
Termina con la portada (título del vídeo).
Final: tarjeta "SUSCRÍBETE · DALE LIKE · PÁSASELO A TUS AMIGOS" con su logo, música y el narrador.

Uso: python3 intro_narrador.py CONFIG.json VOD.mp4 MARCO.png SALIDA_DIR
CONFIG: {"titulo": "...", "subtitulo": "...",
         "lineas": [{"texto": "...", "clips": [[t0, t1], ...]}, ...],
         "final": "texto del narrador al final"}
Deja SALIDA_DIR/intro.mp4 y SALIDA_DIR/final.mp4 (1920x1080, 60 fps, mismo formato que los tramos de largo_directo).
Si SALIDA_DIR/juego_sin_voz.wav no existe, la intro lleva solo narrador + música (así queda si la separación no vale).
"""
import base64, json, os, subprocess, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from PIL import Image, ImageDraw, ImageFilter  # noqa: E402
from albertesonrrei.clave_eleven import cabecera  # noqa: E402
from reel import fuente, pegar_centrado, texto_con_estilo  # noqa: E402

W, H, FPS = 1920, 1080, 60
VOZ = "YKrm0N1EAM9Bw27j8kuD"      # "Leónidas"
ENC = ["-c:v", "libx264", "-preset", "fast", "-crf", "15", "-pix_fmt", "yuv420p", "-r", str(FPS),
       "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2"]
AMARILLO, ROSA, BLANCO = (255, 210, 63), (255, 61, 139), (255, 255, 255)
RAIZ = os.path.dirname(os.path.abspath(__file__))
MARCO_XY = os.environ.get("MARCO_XY", "37:300")   # posición del marco de la cámara (cada escena de OBS la tiene en un sitio)


def tts(texto, mp3):
    if os.path.exists(mp3):
        return
    body = json.dumps({"text": texto, "model_id": "eleven_multilingual_v2",
                       "voice_settings": {"stability": 0.35, "similarity_boost": 0.8, "style": 0.55,
                                          "use_speaker_boost": True, "speed": 1.12}})
    r = subprocess.run(["curl", "-s", "-X", "POST", f"https://api.elevenlabs.io/v1/text-to-speech/{VOZ}?output_format=mp3_44100_128",
                        "-H", "@-", "-H", "Content-Type: application/json", "-d", body],
                       input=cabecera().encode(), capture_output=True)
    if r.returncode or not r.stdout or r.stdout[:1] == b"{":   # error de ElevenLabs, no un audio
        sys.exit(f"ElevenLabs no ha hecho la voz: {r.stdout[:300].decode(errors='replace')}")
    open(mp3, "wb").write(r.stdout)


def musica(prompt, seg, mp3):
    if os.path.exists(mp3):
        return
    body = json.dumps({"prompt": prompt, "music_length_ms": int(seg * 1000)})
    subprocess.run(["curl", "-sS", "-f", "-X", "POST", "https://api.elevenlabs.io/v1/music?output_format=mp3_44100_128",
                    "-H", "@-", "-H", "Content-Type: application/json", "-d", body, "-o", mp3],
                   input=cabecera().encode(), check=True)


def dur(f):
    return float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f],
                                capture_output=True, text=True).stdout)


def main(cfg_ruta, vod, marco, sal):
    cfg = json.load(open(cfg_ruta))
    os.makedirs(sal, exist_ok=True)
    # 1) voces y huecos
    plan, t = [], 0.4
    for i, l in enumerate(cfg["lineas"]):
        mp3 = os.path.join(sal, f"n{i}.mp3")
        tts(l["texto"], mp3)
        d = dur(mp3)
        plan.append((t, d, mp3, l["clips"]))
        t += d + 0.35
    total = t + 2.6                              # y la portada al final
    # 2) cortes de vídeo: cada línea se rellena con sus clips (repartidos a partes iguales)
    trozos = []
    for i, (t0, d, _, clips) in enumerate(plan):
        hasta = plan[i + 1][0] if i + 1 < len(plan) else total
        largo = hasta - (0 if i == 0 else t0)
        cada = largo / len(clips)
        for a, b in clips:
            trozos.append((a, min(b - a, cada), cada))
    lista = os.path.join(sal, "cortes.txt")
    with open(lista, "w") as f:
        for k, (a, d, cada) in enumerate(trozos):
            out = os.path.join(sal, f"c{k:02d}.mp4")
            # si el clip es más corto que su hueco, se alarga el último fotograma
            pad = max(0, cada - d)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.3f}", "-i", vod, "-i", marco, "-t", f"{d:.3f}",
                            "-filter_complex",
                            f"[0:v]scale={W}:{H}:flags=lanczos,fps={FPS}[v0];[v0][1:v]overlay={MARCO_XY}[v1];"
                            f"[v1]tpad=stop_mode=clone:stop_duration={pad:.3f},unsharp=5:5:0.5,format=yuv420p[v];"
                            f"[0:a]aresample=48000,apad=pad_dur={pad:.3f}[a]",
                            "-map", "[v]", "-map", "[a]", "-t", f"{cada:.3f}"] + ENC + [out], check=True)
            f.write(f"file '{os.path.abspath(out)}'\n")
    crudo = os.path.join(sal, "cortes.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lista, "-c", "copy", crudo], check=True)
    # 3) audio: juego sin su voz (si existe) + música épica baja + narrador
    musica("Epic orchestral cinematic trailer music, instrumental, no vocals, tense and heroic, building up, "
           "big drums, dramatic", total + 1, os.path.join(sal, "musica_intro.mp3"))
    juego = os.path.join(sal, "juego_sin_voz.wav")
    if not os.path.exists(juego):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", crudo, "-vn", "-ac", "2", "-ar", "48000",
                        os.path.join(sal, "juego_con_voz.wav")], check=True)
    entradas = ["-i", crudo, "-i", os.path.join(sal, "musica_intro.mp3")]
    fc = [f"[1:a]volume=0.22,afade=t=out:st={total - 1.2:.2f}:d=1.2[m]"]
    mezcla = ["[m]"]
    if os.path.exists(juego):
        entradas += ["-i", juego]
        fc.append("[2:a]volume=0.35[j]")
        mezcla.append("[j]")
    base = len([e for e in entradas if e == "-i"])
    for k, (t0, d, mp3, _) in enumerate(plan):
        entradas += ["-i", mp3]
        fc.append(f"[{base + k}:a]volume=1.6,adelay={int(t0 * 1000)}|{int(t0 * 1000)}[n{k}]")
        mezcla.append(f"[n{k}]")
    fc.append(f"{''.join(mezcla)}amix=inputs={len(mezcla)}:normalize=0,atrim=0:{total:.3f}[a]")
    # portada al final de la intro (la misma que hace largo_directo)
    from albertesonrrei.largo_directo import portada
    png = os.path.join(sal, "portada.png")
    portada(cfg["titulo"], cfg.get("subtitulo", ""), png)
    n_png = len([e for e in entradas if e == "-i"])
    entradas += ["-loop", "1", "-t", f"{total:.2f}", "-i", png]
    fc.append(f"[{n_png}:v]format=rgba,fade=t=in:st={total - 2.6:.2f}:d=0.3:alpha=1[p];"
              f"[0:v][p]overlay=0:0:enable='gte(t,{total - 2.6:.2f})',fade=t=out:st={total - 0.15:.2f}:d=0.15[v]")
    subprocess.run(["ffmpeg", "-v", "error", "-y"] + entradas + ["-filter_complex", ";".join(fc), "-map", "[v]",
                    "-map", "[a]", "-t", f"{total:.3f}"] + ENC + [os.path.join(sal, "intro.mp4")], check=True)
    # 4) final: tarjeta de suscripción + música + narrador
    if cfg.get("final"):
        mp3 = os.path.join(sal, "final.mp3")
        tts(cfg["final"], mp3)
        dfin = dur(mp3) + 2.5
        musica("Fun upbeat hip hop outro beat, instrumental, catchy, energetic, no vocals", dfin + 1,
               os.path.join(sal, "musica_final.mp3"))
        # fondo: un fotograma del último clip, desenfocado y oscurecido
        a = cfg["lineas"][-1]["clips"][-1][0]
        fondo = os.path.join(sal, "fondo_final.png")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.2f}", "-i", vod, "-frames:v", "1", "-vf",
                        f"scale={W}:{H}", fondo], check=True)
        im = Image.open(fondo).convert("RGB").filter(ImageFilter.GaussianBlur(14))
        im = Image.blend(im, Image.new("RGB", (W, H), (12, 8, 30)), 0.55).convert("RGBA")
        logo = Image.open(os.path.join(RAIZ, "marca", "logo_C_pegatina.png")).convert("RGBA")
        logo.thumbnail((430, 430))
        im.alpha_composite(logo, ((W - logo.width) // 2, 120))
        y = 640
        for txt, col, tam in (("SUSCRÍBETE", AMARILLO, 130), ("DALE LIKE · PÁSASELO A TUS AMIGOS", BLANCO, 70),
                              ("Directos vie, sáb y dom · twitch.tv/albertesonrrei", BLANCO, 46)):
            capa = texto_con_estilo(txt, fuente(tam), col + (255,), borde=10, color_borde=(0, 0, 0), brillo=ROSA)
            pegar_centrado(im, capa, W / 2, y)
            y += tam + 45
        tarjeta = os.path.join(sal, "tarjeta_final.png")
        im.convert("RGB").save(tarjeta)
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-framerate", str(FPS), "-loop", "1", "-t", f"{dfin:.2f}", "-i", tarjeta,
                        "-i", os.path.join(sal, "musica_final.mp3"), "-i", mp3, "-filter_complex",
                        f"[0:v]zoompan=z='1+0.00007*on':d=1:x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':s={W}x{H}:fps={FPS},fade=t=in:d=0.4,"
                        f"fade=t=out:st={dfin - 0.6:.2f}:d=0.6,format=yuv420p[v];"
                        f"[1:a]volume=0.45,afade=t=in:d=0.5,afade=t=out:st={dfin - 1.2:.2f}:d=1.2[m];"
                        f"[2:a]volume=1.6,adelay=500|500[n];[m][n]amix=inputs=2:normalize=0,atrim=0:{dfin:.2f}[a]",
                        "-map", "[v]", "-map", "[a]", "-t", f"{dfin:.2f}"] + ENC + [os.path.join(sal, "final.mp4")],
                       check=True)
    print("ok", os.path.join(sal, "intro.mp4"), round(total, 1), "s")


if __name__ == "__main__":
    main(*sys.argv[1:5])
