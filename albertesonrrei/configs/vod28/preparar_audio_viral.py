"""R1 y R4 con audio viral de TikTok en vez del sonido del directo (Albert, 29 dic). Versión para TikTok e Instagram.
R1: "¡Bro! Calma, coño… calma, calma" (el mismo audio en @urielsancheztt 2,9 M, @78.don 1,7 M, @unknown06011977 1,5 M y @youfoundgabri 0,9 M).
R4: "Como no la pares, te apuñalo… Voy ganando… Pero solo es un gol. Cállate ya" (@luuciidrl, 621 K). SIN sus frases sexuales y sin la
repetición del gol, donde sale el nombre de Hugo (16 años).
Ejecutar en la carpeta del directo: python RUTA/preparar_audio_viral.py CARPETA_AUDIOS (bro.wav, bro.json, patricio.wav, patricio.json de Scribe)
"""
import json, os, sys, wave
import numpy as np
from preparar_clips import BASE, CFG, M

AUD, SR = sys.argv[1], 48000


def leer(n):
    with wave.open(os.path.join(AUD, n + ".wav")) as w:
        return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32).reshape(-1, w.getnchannels()).mean(1) / 32768


def montar(nombre, trozos, total):
    """trozos: (audio, desde, hasta, en qué segundo del clip, volumen, con palabras). Devuelve wav y palabras en tiempo del clip."""
    out, pal = np.zeros(int(total * SR), np.float32), []
    for a, t0, t1, en, vol, voz in trozos:
        x = leer(a)[int(t0 * SR):int(t1 * SR)].copy() * vol
        f = int(0.04 * SR)
        x[:f] *= np.linspace(0, 1, f); x[-f:] *= np.linspace(1, 0, f)
        i = int(en * SR); k = min(len(x), len(out) - i)
        out[i:i + k] += x[:k]
        if voz:
            for w in json.load(open(os.path.join(AUD, a + ".json"), encoding="utf-8"))["words"]:
                if w["type"] == "word" and t0 - 0.02 <= w["start"] < t1 - 0.1 and (not pal or en + w["start"] - t0 - pal[-1]["start"] > 0.1):
                    pal.append(dict(w, start=en + w["start"] - t0, end=min(en + w["end"] - t0, total)))
    with wave.open(f"w_{nombre}.wav", "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(out, -1, 1) * 32767).astype(np.int16).tobytes())
    json.dump({"words": pal}, open(f"pal_{nombre}.json", "w", encoding="utf-8"), ensure_ascii=False)
    print(nombre, " ".join(f"{p['start']:.1f}|{p['text']}" for p in pal))


def clip(nombre, tramos, trozos, **mas):
    total, u, moms = sum(b - a for a, b, _ in tramos), 0.0, []
    montar(nombre, trozos, total)
    for i, (a, b, x) in enumerate(tramos):
        m = M(f"{nombre}{i}", a, b, **x)
        m.update(wav=f"w_{nombre}.wav", wav_inicio=a - u, palabras=f"pal_{nombre}.json", stt=a - u, suave=True)
        moms.append(m); u += b - a
    json.dump(dict(BASE, efecto="vortice", momentos=moms, **mas), open(os.path.join(CFG, f"cfg_{nombre}.json"), "w", encoding="utf-8"),
              ensure_ascii=False, indent=1)
    print(nombre, round(total, 1), "s")


# falla (5586,5) = "¡Bro!"; se levanta de la silla = "Calma, coño"; y con el segundo "calma, calma", marca el compañero
clip("r1_calma", [(5584.1, 5593.9, {"reacciones": [[5589.05, 1.9, 0]]}), (5601.0, 5604.8, {})],
     [("bro", 0.34, 1.66, 0.0, 1, False), ("bro", 0.34, 1.62, 1.24, 1, False), ("bro", 0.0, 11.3, 2.42, 1, True)])
# "te apuñalo" = gol (7790,0); "Voy ganando" mientras abre el menú; "Pero solo es un gol. Cállate ya" = quita el gol y se ríe
clip("r4_calladito", [(7787.4, 7795.45, {"zoom_punto": [[7790.35, 3.7, 650, 345, 1.75]], "reacciones": [[7794.2, 1.25, 0]]})],
     [("patricio", 0.0, 4.08, 0.12, 1, True), ("patricio", 5.84, 7.45, 4.2, 1, True), ("patricio", 10.03, 11.96, 5.83, 1, True)])
