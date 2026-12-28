"""Transcribe un directo entero con Scribe (ElevenLabs) en trozos de 30 min, de uno en uno.

Uso: python3 transcribir.py VIDEO DIR_SALIDA
Deja DIR_SALIDA/t_NN.json (respuesta de Scribe, tiempos relativos al trozo) y
DIR_SALIDA/palabras.json con todas las palabras en tiempo absoluto del vídeo.
Si un trozo ya está, lo salta (se puede relanzar).
"""
import json
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from clave_eleven import cabecera  # noqa: E402

TROZO = 1800


def main(video, out):
    os.makedirs(out, exist_ok=True)
    cab = None
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video],
                               capture_output=True, text=True).stdout)
    n = int(dur // TROZO) + 1
    todas = []
    for i in range(n):
        js = os.path.join(out, f"t_{i:02d}.json")
        if not os.path.exists(js):
            cab = cab or cabecera()              # si falta la clave, avisa antes de empezar
            mp3 = os.path.join(out, f"a_{i:02d}.mp3")
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(i * TROZO), "-t", str(TROZO), "-i", video,
                            "-vn", "-ac", "1", "-ar", "16000", "-b:a", "64k", mp3], check=True)
            for intento in range(5):
                r = subprocess.run(["curl", "-s", "-X", "POST", "https://api.elevenlabs.io/v1/speech-to-text",
                                    "-H", "@-", "-F", "model_id=scribe_v1",
                                    "-F", f"file=@{mp3}", "-F", "language_code=spa", "-F", "tag_audio_events=true",
                                    "-F", "diarize=false"], input=cab, capture_output=True, text=True)
                try:
                    d = json.loads(r.stdout)
                    if "words" in d:
                        break
                except json.JSONDecodeError:
                    d = {"error": r.stdout[:300]}
                print("reintento", i, str(d)[:200], flush=True)
                time.sleep(20 * (intento + 1))
            if "words" not in d:                 # no guardar un error como si fuera la transcripción
                sys.exit(f"ElevenLabs no ha transcrito el trozo {i}: {str(d)[:300]}")
            json.dump(d, open(js, "w"), ensure_ascii=False)
            os.remove(mp3)
            print("trozo", i, "ok", flush=True)
        d = json.load(open(js))
        for w in d.get("words", []):
            if w.get("type") == "spacing":
                continue
            todas.append({"t": round(w["start"] + i * TROZO, 2), "f": round(w["end"] + i * TROZO, 2),
                          "p": w["text"], "tipo": w.get("type")})
    json.dump(todas, open(os.path.join(out, "palabras.json"), "w"), ensure_ascii=False)
    print("palabras", len(todas))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
