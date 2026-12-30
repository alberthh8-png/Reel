"""Montador de los clips del directo del 29 dic (formato "juego", 1080x1920) desde el .mkv 1080p de OBS.

python montar.py clips/cfg_07.json --src ORIGINAL.mkv --palabras palabras.json --trabajo DIR [--preview s s s | --hoja | --audio]
Los tiempos del cfg son segundos del directo; --preview también. Mezcla propia: micro (pista 2), juego (3) y música (4).
cfg: trozos, graves [[a, b, efecto]], silencio [[a, b]] (micro a cero), lenta [[a, b, vel]] (imagen y juego despacio; solo donde no hable), camino [[s, cx, cy, zoom]] (1920x1080),
lupas [{s, hasta, box, x, y, w}], reac [[s, dur]] (su cámara crece), memes [{s, dur, img|video, ss, crop, y, w, snd, snd_ss,
snd_dur, db}], brillo, musica_db / juego_db (respecto a su voz), cambios {"segundo": "texto"} y tiempos {"segundo": [ini, fin]} para los subtítulos.
El CHAT de la pantalla no puede salir: caja_ok() lo comprueba en todos los recortes.
"""
import argparse, json, math, os, re, subprocess, sys, wave
import cv2
import numpy as np
from PIL import Image, ImageDraw
RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", ".."))
sys.path.insert(0, RAIZ)
from albertesonrrei.compilacion import efecto_cara, fuente, CENSURA  # noqa: E402
from albertesonrrei.efectos import VEL_GRAVE, voz_grave  # noqa: E402

W, H, FPS, SR = 1080, 1920, 60, 48000
YJ, HJ = 290, 1350                       # ventana de la partida (4:5)
CAM = (49, 350, 428, 558)                # su cámara en 1080p
CHAT = (0, 560, 531, 1060)               # panel del chat: prohibido
CARA = (0.46, 0.45)
ROSA_BGR = (139, 61, 255)
AMARILLO, BLANCO = (255, 210, 63, 255), (255, 255, 255, 255)
Y_SUB, X_SUB, ANCHO_SUB, TAM = 1476, 500, 800, 84
MEMES = "C:/Albert/Grabaciones/memes/bajado/"
TACOS = dict(CENSURA, putas="p•tas", putos="p•tos", imbécil="imbécil", culero="c•lero", idiota="idiota", cagar="c•gar",
             culito="c•lito", verga="v•rga", follar="f•llar", gonorrea="g•norrea")


def caja_ok(x0, y0, x1, y1):
    cx0, cy0, cx1, cy1 = CHAT
    if x0 < cx1 and x1 > cx0 and y0 < cy1 and y1 > cy0:
        raise SystemExit(f"PROHIBIDO: el recorte {(x0, y0, x1, y1)} enseña el chat")
    return x0, y0, x1, y1


def suave(k):
    k = min(1.0, max(0.0, k))
    return (1 - math.cos(math.pi * k)) / 2


def corre(args, **k):
    return subprocess.run(args, check=True, capture_output=True, **k).stdout


def lufs(x):
    e = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",
                        "ebur128=peak=true", "-f", "null", "-"], input=x.astype(np.float32).tobytes(), capture_output=True).stderr.decode(errors="replace")
    e = e.split("Summary:")[1]
    return float(re.search(r"I:\s+(-?[\d.]+)", e)[1]), float(re.search(r"Peak:\s+(-?[\d.]+|-inf)", e)[1])


def filtro(x, af, ch=1):
    p = corre(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", str(ch), "-i", "-", "-af", af, "-f", "f32le",
               "-ar", str(SR), "-ac", str(ch), "-"], input=x.astype(np.float32).tobytes())
    return np.frombuffer(p, np.float32).copy()


class Clip:
    def __init__(self, cfg, src, palabras, nombres):
        self.nombres = json.load(open(nombres, encoding="utf8"))
        self.c, self.src = cfg, src
        self.tr, u = [], 0.0             # (u0, s0, s1, vel, trozo)
        for k, (a, b) in enumerate(cfg["trozos"]):
            s = a
            esp = [(g[0], g[1], VEL_GRAVE, g[2]) for g in cfg.get("graves", [])] + [(q[0], q[1], q[2], None) for q in cfg.get("lenta", [])]
            for g in sorted((g for g in esp if a <= g[0] < b), key=lambda g: g[0]):
                ga, gb = g[0], min(g[1], b)
                if ga > s:
                    self.tr.append((u, s, ga, 1.0, k, None)); u += ga - s
                self.tr.append((u, ga, gb, g[2], k, g[3])); u += (gb - ga) / g[2]
                s = gb
            if b > s:
                self.tr.append((u, s, b, 1.0, k, None)); u += b - s
        self.total = u
        self.cortes = [t[0] for i, t in enumerate(self.tr) if i and t[4] != self.tr[i - 1][4]]
        self.bloques = self._bloques(json.load(open(palabras, encoding="utf8")))
        self.sprites, self.vids = {}, {}

    def en(self, u):
        for t in reversed(self.tr):
            if u >= t[0] - 1e-9:
                return t, min(t[2] - 1e-3, t[1] + (u - t[0]) * t[3])
        return self.tr[0], self.tr[0][1]

    def u_de(self, s):
        for u0, a, b, v, _, _ in self.tr:
            if a <= s <= b:
                return u0 + (s - a) / v

    # ---------- subtítulos ----------
    def _bloques(self, P):
        camb = {float(k): v for k, v in self.c.get("cambios", {}).items()}
        quitar = self.c.get("sin_sub", [])
        tiempos = {float(k): v for k, v in self.c.get("tiempos", {}).items()}
        ws = []
        for a, b in self.c["trozos"]:
            for w in P:
                orig = w["t"]                             # "tiempos" y "cambios" se apuntan con el segundo de Scribe
                w = dict(w)
                for k, (t0, t1) in tiempos.items():       # Scribe alarga los gritos: hora real medida en el micro
                    if abs(k - w["t"]) < 0.03:
                        w["t"], w["f"] = t0, t1
                if w["tipo"] != "word" or w["t"] < a - 0.12 or w["t"] > b - 0.12 or any(q0 <= w["t"] < q1 for q0, q1 in quitar):
                    continue
                t = w["p"].strip()
                if t.endswith("--") and len(t) <= 7:      # tartamudeos ("pre-- es una pregunta"): no se escriben
                    continue
                for k, v in camb.items():
                    if abs(k - orig) < 0.03:
                        t = v
                for k, v in self.nombres.items():         # nombres que no se escriben nunca (lista fuera del repo)
                    t = re.sub(k, v, t, flags=re.I)
                t = t.replace("--", "").replace("-", "").strip()
                base = re.sub(r"[^\wáéíóúñü]", "", t.lower())
                if not base:
                    continue
                if base in TACOS:
                    t = t.lower().replace(base, TACOS[base])
                ws.append([t, self.u_de(max(w["t"], a)), self.u_de(min(max(w["f"], w["t"] + 0.05), b))])
        bl, act = [], []
        f = fuente(TAM)
        for i, w in enumerate(ws):
            ancho = f.getlength(" ".join(x[0] for x in act + [w]).upper())
            if act and (ancho > ANCHO_SUB or w[1] - act[-1][2] > 0.6 or len(act) >= 4
                        or (act[-1][0][-1] in ".?!" and w[1] - act[0][1] > 0.55)):
                bl.append(act); act = []
            act.append(w)
        if act:
            bl.append(act)
        out = []
        for i, b in enumerate(bl):
            sig = bl[i + 1][0][1] if i + 1 < len(bl) else self.total
            out.append(dict(p=b, a=b[0][1] - 0.03, b=min(b[-1][2] + 0.45, sig - 0.03) if sig - b[-1][2] < 5 else b[-1][2] + 0.45))
        # reparto fino: un bloque que pasa de 23 letras/s le quita tiempo al vecino más tranquilo (0,3 s como mucho)
        ta = lambda o: len(" ".join(p[0] for p in o["p"])) / max(o["b"] - o["a"], 0.01)
        ini, fin = [o["a"] for o in out], [o["b"] for o in out]
        for _ in range(400):
            for i, o in enumerate(out):
                if ta(o) <= 23:
                    continue
                if i and ta(out[i - 1]) < ta(o) - 0.5 and ini[i] - o["a"] < 0.3:
                    o["a"] -= 0.01; out[i - 1]["b"] = min(out[i - 1]["b"], o["a"] - 0.01)
                if i + 1 < len(out) and ta(out[i + 1]) < ta(o) - 0.5 and o["b"] - fin[i] < 0.3:
                    o["b"] += 0.01; out[i + 1]["a"] = max(out[i + 1]["a"], o["b"] + 0.01)
        return out

    def lps(self):
        r = [(sum(len(p[0]) for p in b["p"]) + len(b["p"]) - 1, b["b"] - b["a"], " ".join(p[0] for p in b["p"]), b["a"]) for b in self.bloques]
        return sorted([(round(n / max(d, 0.01), 1), t, round(u, 2)) for n, d, t, u in r], reverse=True)

    def _sprite(self, i, act):
        k = (i, act)
        if k not in self.sprites:
            f = fuente(TAM)
            ps = [p[0].upper() for p in self.bloques[i]["p"]]
            anchos = [f.getlength(p) for p in ps]
            esp = 24
            tot = sum(anchos) + esp * (len(ps) - 1)
            C = Image.new("RGBA", (int(tot) + 120, 220), (0, 0, 0, 0))
            d, x = ImageDraw.Draw(C), 60
            for j, (p, w) in enumerate(zip(ps, anchos)):      # todas sobre la misma línea base
                d.text((x, 140), p, font=f, fill=AMARILLO if j == act else BLANCO, stroke_width=9, stroke_fill=(0, 0, 0, 255), anchor="ls")
                x += w + esp
            if tot > 830:
                C = C.resize((int(C.width * 830 / tot), int(C.height * 830 / tot)), Image.LANCZOS)
            a = np.asarray(C).astype(np.float32)
            sombra = cv2.GaussianBlur(a[:, :, 3], (0, 0), 14) * 0.75
            al = np.maximum(a[:, :, 3], sombra) / 255
            rgb = a[:, :, :3] * (a[:, :, 3:] / 255) / np.maximum(al[:, :, None], 1e-3)
            self.sprites[k] = (rgb[:, :, ::-1].copy(), al[:, :, None])
        return self.sprites[k]

    def _pega(self, fr, rgb, al, cx, cy):
        h, w = rgb.shape[:2]
        x, y = int(cx - w / 2), int(cy - h / 2)
        x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
        A = al[y0 - y:y1 - y, x0 - x:x1 - x]
        fr[y0:y1, x0:x1] = (fr[y0:y1, x0:x1] * (1 - A) + rgb[y0 - y:y1 - y, x0 - x:x1 - x] * A).astype(np.uint8)

    # ---------- imagen ----------
    def caja(self, s):
        cam = self.c.get("camino") or [[0, 964, 540, 1]]
        ks = cam
        if s <= ks[0][0]:
            v = ks[0][1:]
        elif s >= ks[-1][0]:
            v = ks[-1][1:]
        else:
            for p, q in zip(ks, ks[1:]):
                if p[0] <= s < q[0]:
                    k = suave((s - p[0]) / (q[0] - p[0]))
                    v = [a + (b - a) * k for a, b in zip(p[1:], q[1:])]
                    break
        cx, cy, z = v
        hh = 1080 / z; ww = hh * W / HJ
        x0 = min(max(cx - ww / 2, 532), 1920 - ww); y0 = min(max(cy - hh / 2, 0), 1080 - hh)
        return caja_ok(x0, y0, x0 + ww, y0 + hh)

    def recorte(self, src, box, w, h):
        x0, y0, x1, y1 = box
        M = np.float32([[w / (x1 - x0), 0, -x0 * w / (x1 - x0)], [0, h / (y1 - y0), -y0 * h / (y1 - y0)]])
        return cv2.warpAffine(src, M, (w, h), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

    def aclara(self, im, g):
        """Noche: sube solo la luminosidad (el color no se multiplica, así no sale rojizo) con los negros protegidos del grano."""
        y = cv2.cvtColor(im, cv2.COLOR_BGR2YCrCb)
        v = np.arange(256) / 255.0
        lut = v ** (1 / g)
        pie = np.clip(v / 0.05, 0, 1)
        lut = (v * (1 - pie) + lut * pie) * 255
        y[:, :, 0] = cv2.LUT(y[:, :, 0], lut.astype(np.uint8))
        cr = y[:, :, 1].astype(np.float32) - 128
        y[:, :, 1] = np.clip(128 + np.where(cr > 0, cr * 0.92, cr), 0, 255).astype(np.uint8)
        y[:, :, 2] = np.clip(128 + (y[:, :, 2].astype(np.float32) - 128) * 1.1, 0, 255).astype(np.uint8)
        return cv2.cvtColor(y, cv2.COLOR_YCrCb2BGR)

    def _meme(self, m, du):
        k = json.dumps(m)
        if k not in self.vids:
            f = MEMES + m["img"]
            vf = ["fps=30"] + ([f"crop={m['crop']}"] if m.get("crop") else []) + [f"scale={m.get('w', 900)}:-2"]
            if m.get("croma"):
                vf.insert(0, "chromakey=0x00FF00:0.28:0.08,despill=green")
            p = corre(["ffmpeg", "-v", "error", "-ss", str(m.get("ss", 0)), "-t", str(m["dur"] + 0.1), "-i", f, "-vf", ",".join(vf),
                       "-pix_fmt", "bgra" if m.get("croma") else "bgr24", "-c:v", "png" if m.get("croma") else "bmp", "-f", "image2pipe", "-"])
            fs, i = [], 0
            if m.get("croma"):
                partes = [b"\x89PNG" + q for q in p.split(b"\x89PNG")[1:]]
                fs = [cv2.imdecode(np.frombuffer(q, np.uint8), -1) for q in partes]
            else:
                while i < len(p):
                    n = int.from_bytes(p[i + 2:i + 6], "little")
                    fs.append(cv2.imdecode(np.frombuffer(p[i:i + n], np.uint8), 1)); i += n
            self.vids[k] = fs
        fs = self.vids[k]
        return fs[min(len(fs) - 1, int(du * 30))]

    def cuadro(self, src, u):
        t, s = self.en(u)
        c = self.c
        box = self.caja(s)
        j = self.recorte(src, box, W, HJ)
        for q in c.get("sacudida", []):          # golpe de cámara en el choque
            if q <= s < q + 0.35:
                am = 22 * (1 - (s - q) / 0.35)
                M = np.float32([[1.04, 0, -22 + am * math.cos(u * 80)], [0, 1.04, -27 + am * math.sin(u * 95)]])
                j = cv2.warpAffine(j, M, (W, HJ), borderMode=cv2.BORDER_REFLECT)
        br = c.get("brillo")
        if br:
            g = br if isinstance(br, (int, float)) else next((q[2] for q in br if q[0] <= s < q[1]), 1)
            if g > 1:
                j = self.aclara(j, g)
        fondo = cv2.resize(j, (108, 192), interpolation=cv2.INTER_AREA)
        fr = (cv2.resize(cv2.GaussianBlur(fondo, (0, 0), 5), (W, H), interpolation=cv2.INTER_CUBIC) * 0.45).astype(np.uint8)
        fr[YJ:YJ + HJ] = cv2.addWeighted(j, 1.35, cv2.GaussianBlur(j, (0, 0), 1.6), -0.35, 0)
        fr[YJ - 6:YJ] = ROSA_BGR; fr[YJ + HJ:YJ + HJ + 6] = ROSA_BGR
        for l in c.get("lupas", []):
            if l["s"] <= s < l["hasta"] and not t[5]:
                b = caja_ok(*l["box"]); lw = l["w"]; lh = int(lw * (b[3] - b[1]) / (b[2] - b[0]))
                L = self.recorte(src, b, lw, lh); x, y = l["x"], l["y"]
                cv2.rectangle(fr, (x - 6, y - 6), (x + lw + 5, y + lh + 5), ROSA_BGR, -1)
                fr[y:y + lh, x:x + lw] = L
        # su cámara
        esc = 1.0
        for r0, d in c.get("reac", []):
            if r0 <= s < r0 + d:
                esc = 1 + 0.5 * min(suave((s - r0) / 0.2), suave((r0 + d - s) / 0.2))
        pw = int(330 * esc); ph = int(pw * (CAM[3] - CAM[1]) / (CAM[2] - CAM[0]))
        pip = self.recorte(src, CAM, pw, ph)
        px, py = W - pw - 34, YJ + 26
        if not t[5]:
            cv2.rectangle(fr, (px - 6, py - 6), (px + pw + 5, py + ph + 5), ROSA_BGR, -1)
            fr[py:py + ph, px:px + pw] = pip
        if t[5]:                                 # frase grave: su cara en grande con el efecto
            d = (t[2] - t[1]) / t[3]; p = (u - t[0]) / d
            kv = suave(p / 0.35) if p < 0.88 else suave((1 - p) / 0.12)
            fx, fy = c.get("cara", CARA)
            l = (CAM[3] - CAM[1]) * (0.98 - 0.18 * suave(p / 0.5))
            cx = min(max(CAM[0] + (CAM[2] - CAM[0]) * fx, CAM[0] + l / 2), CAM[2] - l / 2)
            cy = min(max(CAM[1] + (CAM[3] - CAM[1]) * fy, CAM[1] + l / 2), CAM[3] - l / 2)
            cg = self.recorte(src, (cx - l / 2, cy - l / 2, cx + l / 2, cy + l / 2), W, W)
            cg = cv2.GaussianBlur(cg, (0, 0), 1.5)
            cen = ((CAM[0] + (CAM[2] - CAM[0]) * fx - cx) / l + 0.5, (CAM[1] + (CAM[3] - CAM[1]) * fy - cy) / l + 0.5)
            cg = np.asarray(efecto_cara(Image.fromarray(cg), kv, efecto=t[5], centro=cen, radio=0.5))
            pop = min(1.0, 0.55 + 0.45 * suave((u - t[0]) / 0.15))
            if pop < 1:
                cg = cv2.resize(cg, None, fx=pop, fy=pop)
            x, y = (W - cg.shape[1]) // 2, YJ + (HJ - cg.shape[0]) // 2
            fr[y - 6:y, x:x + cg.shape[1]] = ROSA_BGR; fr[y + cg.shape[0]:y + cg.shape[0] + 6, x:x + cg.shape[1]] = ROSA_BGR
            fr[y:y + cg.shape[0], x:x + cg.shape[1]] = cg
        for m in c.get("memes", []):
            um = self.u_de(m["s"])
            if m.get("img") and um <= u < um + m["dur"]:
                im = self._meme(m, u - um); z = 0.7 + 0.3 * suave((u - um) / 0.1) + 0.05 * (u - um)
                im = cv2.resize(im, None, fx=z, fy=z)
                cx, cy = m.get("x", 540), m.get("y", 1080)
                if im.shape[2] == 4:
                    self._pega(fr, im[:, :, :3].astype(np.float32), im[:, :, 3:].astype(np.float32) / 255, cx, cy)
                else:
                    im = cv2.copyMakeBorder(im, 8, 8, 8, 8, cv2.BORDER_CONSTANT, value=(255, 255, 255))
                    self._pega(fr, im.astype(np.float32), np.ones(im.shape[:2] + (1,), np.float32), cx, cy)
        for i, b in enumerate(self.bloques):
            if b["a"] <= u < b["b"]:
                act = max([j for j, p in enumerate(b["p"]) if p[1] <= u + 0.03] or [0])
                self._pega(fr, *self._sprite(i, act), X_SUB, Y_SUB)
        for q in self.cortes:
            if 0 <= u - q < 0.2:
                k = 1 - (u - q) / 0.2; o = int(26 * k)
                fr[:, :, 2] = np.roll(fr[:, :, 2], o, 1); fr[:, :, 0] = np.roll(fr[:, :, 0], -o, 1)
                fr = cv2.convertScaleAbs(fr, alpha=1, beta=55 * k)
        return fr

    def _vf(self):
        return ["-vf", "hqdn3d=3:2:7:6"] if self.c.get("brillo") else []

    def suelto(self, s):
        p = corre(["ffmpeg", "-v", "error", "-threads", "2", "-ss", f"{s:.3f}", "-i", self.src, "-map", "0:v", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"])
        return np.frombuffer(p, np.uint8).reshape(1080, 1920, 3)

    # ---------- sonido ----------
    def audio(self, salida):
        c = self.c
        N = int(self.total * SR)
        lee = lambda tr, a, d: np.frombuffer(corre(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", self.src, "-map",
                                                    f"0:a:{tr}", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32).copy()
        voz, juego = np.zeros(N, np.float32), np.zeros(N, np.float32)
        crudo = []
        for u0, a, b, v, _, ef in self.tr:
            n = int((b - a) * SR)
            x, g = [np.pad(q, (0, max(0, n - len(q))))[:n] for q in (lee(1, a, b - a), lee(2, a, b - a))]
            tt = a + np.arange(n) / SR
            for q0, q1 in c.get("silencio", []):
                x *= np.clip(np.maximum((q0 - tt) / 0.03, (tt - q1) / 0.03), 0, 1).astype(np.float32)
            crudo.append(x)
            if v != 1:
                x = voz_grave(x, SR) if ef else np.zeros(int(n / v), np.float32)
                g = np.interp(np.arange(int(n / v)) * v, np.arange(n), g).astype(np.float32)
            for q, dst in ((x, voz), (g, juego)):
                r = int(0.006 * SR); q[:r] *= np.linspace(0, 1, r); q[-r:] *= np.linspace(1, 0, r)
                i = int(u0 * SR); k = min(len(q), N - i); dst[i:i + k] += q[:k]
        # la música va seguida desde el principio (no se corta en los saltos)
        if c.get("musica_por_trozos"):
            mus = np.concatenate([lee(3, a, (b - a) / v) for _, a, b, v, _, _ in self.tr])
        else:
            mus = lee(3, c.get("musica_desde", c["trozos"][0][0]), self.total)
        mus = np.pad(mus, (0, max(0, N - len(mus))))[:N]
        voz = filtro(voz, "highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=2.5,acompressor=threshold=-24dB:ratio=3:attack=5:release=150")
        voz = np.pad(voz, (0, max(0, N - len(voz))))[:N]
        orig = [lufs(q)[0] for q in (voz, juego, mus)]
        V0 = -18.0
        sube = lambda q, i, obj: q * 10 ** ((obj - i) / 20) if i > -60 else q * 0
        voz = sube(voz, orig[0], V0)
        juego = sube(juego, orig[1], V0 + c.get("juego_db", -8))
        mus = sube(mus, orig[2], V0 + c.get("musica_db", -14))
        r = int(0.4 * SR); mus[-r:] *= np.linspace(1, 0, r)
        niv = dict(voz=round(lufs(voz)[0], 1), juego=round(lufs(juego)[0], 1), musica=round(lufs(mus)[0], 1), original=orig)
        mez = voz + juego + mus
        for m in c.get("memes", []):
            if not m.get("snd"):
                continue
            p = corre(["ffmpeg", "-v", "error", "-ss", str(m.get("snd_ss", 0)), "-t", str(m.get("snd_dur", 1.5)), "-i", MEMES + m["snd"], "-vn", "-ac", "1",
                       "-ar", str(SR), "-f", "f32le", "-"])
            x = np.frombuffer(p, np.float32).copy()
            w = int(0.2 * SR)
            rms = max(np.sqrt(np.mean(x[i:i + w] ** 2)) for i in range(0, max(1, len(x) - w), w // 2))
            x *= 10 ** ((V0 + m.get("db", 0)) / 20) / rms
            r = int(0.08 * SR); x[-r:] *= np.linspace(1, 0, r)
            i = int((self.u_de(m["s"]) + m.get("snd_retardo", 0)) * SR); k = min(len(x), N - i); mez[i:i + k] += x[:k]
        for q in self.cortes:
            n = int(0.3 * SR); r = np.convolve(np.random.default_rng(4).standard_normal(n), np.ones(30) / 30, "same") * np.sin(np.pi * np.arange(n) / n) ** 2 * 0.25
            i = int((q - 0.15) * SR); mez[i:i + n] += r[:N - i]
        r = int(0.12 * SR); mez[-r:] *= np.linspace(1, 0, r)
        g = -14 - lufs(mez)[0]
        for _ in range(5):
            y = filtro(np.repeat(mez * 10 ** (g / 20), 2), "alimiter=limit=0.78:level=false:attack=3:release=60", 2)
            L = lufs(y[::2])[0]      # mono: la medida estéreo de dos canales iguales sale 3 dB más alta
            if abs(L + 3.01 + 14) < 0.15:
                break
            g += -14 - (L + 3.01)
        with wave.open(salida, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
            w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
        return niv

    def video(self, wav, out):
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                               "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "16M", "-bufsize", "32M", "-pix_fmt", "yuv420p",
                               "-movflags", "+faststart", "-c:a", "aac", "-b:a", "256k", "-shortest", out], stdin=subprocess.PIPE)
        trozo, dec, idx, src = None, None, -1, None
        for n in range(int(self.total * FPS)):
            u = n / FPS
            t, s = self.en(u)
            if t[4] != trozo:
                if dec:
                    dec.stdout.close(); dec.kill()
                trozo = t[4]; a, b = self.c["trozos"][trozo]; idx = -1
                dec = subprocess.Popen(["ffmpeg", "-v", "quiet", "-ss", f"{a:.3f}", "-t", f"{b - a + 0.3:.3f}", "-i", self.src, "-map", "0:v"] + self._vf() +
                                       ["-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE, bufsize=1920 * 1080 * 3)
            k = int((s - self.c["trozos"][trozo][0]) * FPS + 1e-6)
            while idx < k:
                q = dec.stdout.read(1920 * 1080 * 3)
                if len(q) < 1920 * 1080 * 3:
                    break
                src = np.frombuffer(q, np.uint8).reshape(1080, 1920, 3); idx += 1
            ff.stdin.write(self.cuadro(src, u).tobytes())
        ff.stdin.close(); ff.wait()
        dec.stdout.close(); dec.kill()
        if ff.returncode:
            raise SystemExit("ffmpeg falló")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cfg"); ap.add_argument("--src", required=True); ap.add_argument("--palabras", required=True); ap.add_argument("--trabajo", required=True)
    ap.add_argument("--nombres", help="json {nombre prohibido: sustituto}; por defecto, nombres.json en --trabajo")
    ap.add_argument("--preview", type=float, nargs="*"); ap.add_argument("--audio", action="store_true"); ap.add_argument("--ancho", type=int, default=300)
    a = ap.parse_args()
    cfg = json.load(open(a.cfg, encoding="utf8"))
    nom = cfg["nombre"]
    cl = Clip(cfg, a.src, a.palabras, a.nombres or os.path.join(a.trabajo, "nombres.json"))
    print(nom, f"{cl.total:.2f} s", "| letras/s:", cl.lps()[:4])
    for b in cl.bloques:
        for p in b["p"]:
            if any(k in p[0].lower() for k in cl.nombres):
                raise SystemExit("nombre prohibido")
    os.makedirs(a.trabajo, exist_ok=True)
    if a.preview is not None:
        ps = a.preview or cfg["vista"]
        ims = []
        for s in ps:
            im = cl.cuadro(cl.suelto(s), cl.u_de(s) + 1e-4)
            im = cv2.resize(im, (a.ancho, a.ancho * 16 // 9), interpolation=cv2.INTER_AREA)
            cv2.putText(im, f"{s:.1f}", (6, 24), 0, 0.6, (0, 255, 255), 2); ims.append(im)
        o = os.path.join(a.trabajo, f"prev_{nom}.jpg"); cv2.imwrite(o, np.hstack(ims), [1, 85]); print(o)
        raise SystemExit
    wav = os.path.join(a.trabajo, nom + ".wav")
    print("niveles LUFS:", cl.audio(wav))
    if not a.audio:
        cl.video(wav, os.path.join(a.trabajo, nom + ".mp4")); print("listo", nom)
