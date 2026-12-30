"""Voces de Leónidas de la muestra: python voces.py guion_muestra.json DIR_VOZ [--toma 2 id id…]
Genera <id>_t<N>.mp3 (no repite las que ya existen), las mide sin silencios y las pasa por Scribe (palabras con su segundo)."""
import argparse, json, os, re, subprocess, sys
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", ".."))
sys.path.insert(0, RAIZ)
from albertesonrrei.clave_eleven import cabecera  # noqa: E402
VOZ = "YKrm0N1EAM9Bw27j8kuD"
API = "https://api.elevenlabs.io/v1/"


def curl(*a):
    return subprocess.run(["curl", "-sS", "-H", "@-", *a], input=cabecera().encode(), capture_output=True).stdout


def creditos():
    try:
        return json.loads(curl(API + "user/subscription"))["character_count"]
    except Exception:
        return None                       # la clave puede no tener permiso para leer el saldo


def bordes(f):
    """(inicio, fin) de la voz dentro del mp3, sin el silencio de los lados."""
    e = subprocess.run(["ffmpeg", "-hide_banner", "-i", f, "-af", "silencedetect=n=-42dB:d=0.08", "-f", "null", "-"], capture_output=True, text=True).stderr
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f], capture_output=True, text=True).stdout)
    ini = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", e)]; fin = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", e)]
    a = fin[0] if ini and ini[0] <= 0.02 and fin else 0.0
    b = ini[-1] if ini and (len(fin) < len(ini) or fin[-1] >= d - 0.05) and ini[-1] > a else d
    return round(a, 3), round(b, 3), round(d, 3)


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("guion"); ap.add_argument("dir"); ap.add_argument("--toma", type=int, default=1); ap.add_argument("ids", nargs="*")
    a = ap.parse_args()
    assert a.toma in (1, 2), "máximo dos tomas por frase"
    print("créditos usados antes:", creditos())
    for v in json.load(open(a.guion, encoding="utf8"))["leonidas"]:
        if a.ids and v["id"] not in a.ids:
            continue
        f = os.path.join(a.dir, f"{v['id']}_t{a.toma}.mp3")
        if not os.path.exists(f):
            txt = v.get("voz2", v["voz"]) if a.toma == 2 else v["voz"]
            cuerpo = json.dumps({"text": txt, "model_id": "eleven_multilingual_v2", "language_code": None,
                                 "voice_settings": {"stability": 0.35, "similarity_boost": 0.8, "style": 0.55, "use_speaker_boost": True, "speed": v.get("vel", 1.12)}})
            r = curl("-X", "POST", API + f"text-to-speech/{VOZ}?output_format=mp3_44100_128", "-H", "Content-Type: application/json", "-d", cuerpo)
            if not r or r[:1] == b"{":
                sys.exit(f"sin voz: {r[:300]!r}")
            open(f, "wb").write(r)
        j = f[:-4] + ".json"
        if not os.path.exists(j):
            r = curl("-X", "POST", API + "speech-to-text", "-F", "model_id=scribe_v1", "-F", "language_code=spa", "-F", "timestamps_granularity=word", "-F", f"file=@{f}")
            d = json.loads(r); assert "words" in d, d
            json.dump(d, open(j, "w", encoding="utf8"), ensure_ascii=False)
        x0, x1, d = bordes(f)
        t = json.load(open(j, encoding="utf8"))["text"]
        print(f"{v['id']} voz {x1 - x0:.2f} s (mp3 {d}) hueco {v['hueco']} | {t}")
    print("créditos usados después:", creditos())
