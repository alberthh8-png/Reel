"""Muestra horizontal del largo del 29 dic: intro de Leónidas + capítulos con el formato de directo.

python muestra.py muestra.json --src ORIGINAL.mkv --palabras palabras.json --nombres nombres.json --voz DIR --trabajo DIR
  [--preview u u u (segundos de salida) | --audio | --parte 0 --partes 2 | --unir SALIDA.mp4]
Reaprovecha clips/montar.py (mezcla, subtítulos, memes). El chat se borra de la imagen ANTES de cualquier recorte y encima va el panel.
"""
import argparse, json, math, os, subprocess, sys, wave
import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import montar as M  # noqa: E402
from montar import CAM, FPS, SR, corre, efecto_cara, filtro, lufs, suave, voz_grave  # noqa: E402
from albertesonrrei.marco_cam import AZUL, MARGEN, MORADO, degradado, marco  # noqa: E402

W, H, OW, OH = 1920, 1080, 1280, 720
M.W, M.H, M.ANCHO_SUB, M.TAM, M.X_SUB, M.Y_SUB = W, H, 860, 74, 1230, 985
M.TACOS["gilipollas"] = "g•lipollas"
PAN = (14, 298, 536, 1072)                     # panel: tapa la cámara original y todo el chat
CX, CY, CW, CH = 24, 308, 502, 276             # su cámara dentro del panel
BORRA = (0, 330, 534, 1066)                    # zona de la imagen original que se borra (cámara y chat)
MARCADOR = np.array([[790, 0], [1132, 0], [1118, 80], [804, 80]])
CIAN = (90, 225, 255, 255)
FC = (0.46, 0.45)


def curva(ks, s, base):
    if not ks or s <= ks[0][0]:
        return base if not ks else ks[0][1]
    for p, q in zip(ks, ks[1:]):
        if p[0] <= s < q[0]:
            return p[1] + (q[1] - p[1]) * suave((s - p[0]) / (q[0] - p[0]))
    return ks[-1][1]


def bgra(im):
    a = np.asarray(im.convert("RGBA")).astype(np.float32)
    return a[:, :, 2::-1].copy(), a[:, :, 3:] / 255


class Largo(M.Clip):
    def __init__(self, cfg, src, palabras, nombres, voz):
        self.c0 = cfg
        P = json.load(open(palabras, encoding="utf8"))
        for w in P:
            w["p"] = w["p"].replace('"', "").replace("«", "").replace("»", "")
        self._P = P
        super().__init__(cfg, src, palabras, nombres)
        self.D = cfg["intro_total"]
        self.fin = self.D + self.total
        # Leónidas: entrada en segundos de salida y sus subtítulos con los tiempos de Scribe
        self.leo = []
        for v in cfg["leonidas"]:
            f = os.path.join(voz, f"{v['id']}_t{v['toma']}")
            u = v["entra"] if v["id"][0] == "i" else self.D + self.u_de(v["entra"])
            ws = [x for x in json.load(open(f + ".json", encoding="utf8"))["words"] if x["type"] == "word"]
            tx = v["sub"].split()
            assert len(ws) == len(tx), (v["id"], len(ws), len(tx))
            pal = []
            for t, x in zip(tx, ws):
                b = "".join(ch for ch in t.lower() if ch.isalpha())
                pal.append([t.lower().replace(b, M.TACOS[b]) if b in M.TACOS else t, u + x["start"], u + x["end"]])
            self.leo.append(dict(id=v["id"], u=u, mp3=f + ".mp3", pal=pal))
        for b in self.bloques:
            b["a"] += self.D; b["b"] += self.D
            for p in b["p"]:
                p[1] += self.D; p[2] += self.D
            b["leo"] = False
        for l in self.leo:
            act, gr = [], []
            for p in l["pal"]:
                anc = M.fuente(M.TAM).getlength(" ".join(q[0] for q in act + [p]).upper())
                if act and (anc > M.ANCHO_SUB or len(act) >= 4 or act[-1][0][-1] in ".?!…:"):
                    gr.append(act); act = []
                act.append(p)
            gr.append(act)
            for i, g in enumerate(gr):
                b = min(g[-1][2] + 0.4, gr[i + 1][0][1] - 0.03 if i + 1 < len(gr) else 1e9)
                self.bloques.append(dict(p=g, a=g[0][1] - 0.03, b=b, leo=True))
        self._capas()

    def _bloques(self, _):
        out = []
        for o in super()._bloques(self._P):        # ningún subtítulo pasa de un trozo al siguiente
            for a, b in zip([0.0] + self.cortes, self.cortes + [self.total]):
                ps = [p for p in o["p"] if a - 0.02 <= p[1] < b - 0.02]
                if ps:
                    out.append(dict(p=ps, a=max(a, o["a"] if ps[0] is o["p"][0] else ps[0][1] - 0.03),
                                    b=min(b, o["b"] if ps[-1] is o["p"][-1] else ps[-1][2] + 0.4)))
        return out

    def _capas(self):
        x0, y0, x1, y1 = PAN; w, h = x1 - x0, y1 - y0
        # fondo del panel: noche azul-morada con líneas finas, opaco
        yy, xx = np.mgrid[0:h, 0:w]
        t = (yy / h)[..., None]
        base = np.array([20, 16, 48]) * (1 - t) + np.array([44, 14, 74]) * t
        base = base + (((xx + yy) % 46) < 2)[..., None] * np.array([16, 14, 34])
        ref = np.exp(-(((xx - w / 2) / 260) ** 2 + ((yy - 440) / 150) ** 2))[..., None]
        base = np.clip(base + ref * np.array([20, 60, 110]), 0, 255)
        im = Image.fromarray(np.dstack([base, np.full((h, w), 255)]).astype(np.uint8), "RGBA")
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), 20, fill=255); im.putalpha(m)
        G = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        an = Image.new("L", (W, H), 0); d = ImageDraw.Draw(an)
        d.rounded_rectangle((x0 - 4, y0 - 4, x1 + 3, y1 + 3), 22, fill=255); d.rounded_rectangle((x0 + 1, y0 + 1, x1 - 2, y1 - 2), 18, fill=0)
        col = degradado(W, H).crop((0, 0, W, H))
        for r in (16, 6):
            c = degradado(w * 2, h).resize((W, H)); c.putalpha(an.filter(ImageFilter.GaussianBlur(r)).point(lambda v: min(255, int(v * 2)))); G.alpha_composite(c)
        G.alpha_composite(im, (x0, y0))
        c = degradado(w * 2, h).resize((W, H)); c.putalpha(an); G.alpha_composite(c)
        self.panel = bgra(G.crop((0, y0 - 40, x1 + 50, H))); self.panel_y = y0 - 40
        lg = Image.open(os.path.join(M.RAIZ, "albertesonrrei", "logos", "rocket_league.png")).convert("RGBA")
        lg = lg.resize((410, int(410 * lg.height / lg.width)), Image.LANCZOS)
        self.logo = bgra(lg)
        mk = marco(CW, CH, 2)
        self.marco = mk
        self.marcos = {}
        mm = np.zeros((90, W), np.uint8); cv2.fillPoly(mm, [MARCADOR], 255)
        self.mk_marc = (cv2.GaussianBlur(mm, (0, 0), 2).astype(np.float32) / 255)[:, :, None]
        self.env = None

    # ---------- imagen ----------
    def limpia(self, src):
        """Borra cámara y chat del original: estira la columna de al lado y la desenfoca. Nada de lo que se recorta después los tiene."""
        x0, y0, x1, y1 = BORRA
        s = src.copy()
        col = cv2.GaussianBlur(src[y0:y1, x1:x1 + 60], (0, 0), 14)
        s[y0:y1, x0:x1] = cv2.resize(col[:, ::-1], (x1 - x0, y1 - y0))
        return s

    def cam(self, src, fr, esc, ac, oro):
        w, h = int(CW * esc), int(CH * esc)
        x0, y0, x1, y1 = CAM
        cw, ch = (x1 - x0) / ac, (y1 - y0) / ac
        cx = min(max(x0 + (x1 - x0) * FC[0], x0 + cw / 2), x1 - cw / 2); cy = min(max(y0 + (y1 - y0) * FC[1], y0 + ch / 2), y1 - ch / 2)
        im = self.recorte(src, (cx - cw / 2, cy - ch / 2, cx + cw / 2, cy + ch / 2), w, h)
        if oro:
            im = self.dora(im, oro)
        fr[CY:CY + h, CX:CX + w] = im
        k = round(esc, 2)
        if k not in self.marcos:
            q = self.marco.resize((int(self.marco.width * k / 2), int(self.marco.height * k / 2)), Image.LANCZOS)
            self.marcos[k] = bgra(q)
        rgb, al = self.marcos[k]
        self._pega(fr, rgb, al, CX - MARGEN * k + rgb.shape[1] / 2, CY - MARGEN * k + rgb.shape[0] / 2)

    @staticmethod
    def dora(im, k):
        g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)[:, :, None] / 255
        o = np.clip(g ** 0.8 * np.array([95, 200, 285], np.float32) + 8, 0, 255)
        return (im * (1 - 0.6 * k) + o * 0.6 * k).astype(np.uint8)

    def donde(self, u):
        """(segundo del directo, segundo de la imagen del juego, tramo o None, clave del trozo)"""
        if u < self.D:
            i = [k for k, q in enumerate(self.c["intro"]) if u >= q[0] - 1e-6][-1]
            q = self.c["intro"][i]
            return q[1] + u - q[0], q[1] + u - q[0], None, ("i", i)
        t, s = self.en(u - self.D)
        L = self.c["lenta"]
        off = 0.0
        if L[0][0] < s < L[-1][0]:                 # el juego se adelanta y luego va a cámara lenta; el sonido, seguido
            off = float(np.interp(s, [q[0] for q in L], [q[1] for q in L]))
        return s, s + off, t, ("t", t[4])

    def compon(self, cam_src, src, u):
        s, sj, t, clave = self.donde(u)
        c = self.c
        intro = clave[0] == "i"
        if intro:
            q = c["intro"][clave[1]]; fin = c["intro"][clave[1] + 1][0] if clave[1] + 1 < len(c["intro"]) else self.D
            z, cx, cy = q[2] + (q[3] - q[2]) * (u - q[0]) / (fin - q[0]), 960, 560
        else:
            ks = [k for k in c["camino"] if c["trozos"][t[4]][0] <= k[0] <= c["trozos"][t[4]][1]]
            cx, cy, z = [curva([[k[0], k[i]] for k in ks], s, b) for i, b in ((1, 960), (2, 540), (3, 1))]
        ww, hh = W / z, H / z
        x0, y0 = min(max(cx - ww / 2, 0), W - ww), min(max(cy - hh / 2, 0), H - hh)
        lim = self.limpia(src)
        fr = lim if z < 1.002 else self.recorte(lim, (x0, y0, x0 + ww, y0 + hh), W, H)
        rl = not intro or c["intro"][clave[1]][1] < 9000
        if z >= 1.002 and rl:                      # el marcador, siempre en su sitio
            fr[:90] = (fr[:90] * (1 - self.mk_marc) + src[:90] * self.mk_marc).astype(np.uint8)
        if not intro and c["frio"][0] <= s <= c["frio"][1]:
            k = suave((s - c["frio"][0]) / 1.5)
            fr = np.clip(fr * np.array([1 + .18 * k, 1 - .06 * k, 1 - .28 * k], np.float32), 0, 255).astype(np.uint8)
        esc = 1.0 if intro else curva(c["camara"], s, 1); ac = 1.0 if intro else curva(c["acerca"], s, 1)
        oro = 0 if intro else suave((s - c["oro"][0]) / 0.5) * (c["oro"][0] <= s <= c["oro"][1])
        if oro:                                    # la cima: halo dorado
            y, x = np.mgrid[0:H:4, 0:W:4].astype(np.float32)
            r = cv2.resize(np.clip(np.hypot((x - W / 2) / W, (y - H / 2) / H) * 1.7 - 0.55, 0, 1), (W, H))[:, :, None] * 0.6 * oro
            fr[:] = (fr * (1 - r) + np.array([40, 170, 255], np.float32) * r).astype(np.uint8)
        # panel
        rgb, al = self.panel
        self._pega(fr, rgb, al, rgb.shape[1] / 2, self.panel_y + rgb.shape[0] / 2)
        kl = 1 - min(1, max(0, (esc - 1) / 0.12))      # el logo se va cuando crece la cámara: nunca a medias
        if rl and kl > 0:
            self._pega(fr, self.logo[0], self.logo[1] * kl, 275, 735)
        self.barras(fr, u, 790 if not rl else 960, 120 if not rl else 75)
        self.cam(cam_src, fr, esc, ac, oro)
        if t and t[5]:
            self.grave(cam_src, fr, u, t, oro)
        for m in c["memes"]:
            um = self.D + self.u_de(m["s"])
            if um <= u < um + m["dur"]:
                im = self._meme(m, u - um); z = 0.7 + 0.3 * suave((u - um) / 0.1) + 0.03 * (u - um)
                im = cv2.copyMakeBorder(cv2.resize(im, None, fx=z, fy=z), 7, 7, 7, 7, cv2.BORDER_CONSTANT, value=(255, 255, 255))
                ih, iw = im.shape[:2]
                self._pega(fr, im.astype(np.float32), np.ones(im.shape[:2] + (1,), np.float32), 12 + iw / 2, H - 10 - ih / 2)
        for i, b in enumerate(self.bloques):
            if b["a"] <= u < b["b"]:
                act = max([j for j, p in enumerate(b["p"]) if p[1] <= u + 0.03] or [0])
                M.AMARILLO = CIAN if b["leo"] else (255, 210, 63, 255)
                self._pega(fr, *self._sprite(i, act), M.X_SUB, M.Y_SUB)
        for q in self.saltos():
            if 0 <= u - q < 0.18:
                k = 1 - (u - q) / 0.18; o = int(24 * k)
                fr[:, :, 2] = np.roll(fr[:, :, 2], o, 1); fr[:, :, 0] = np.roll(fr[:, :, 0], -o, 1)
                fr = cv2.convertScaleAbs(fr, alpha=1, beta=40 * k)
        return cv2.resize(fr, (OW, OH), interpolation=cv2.INTER_AREA)

    def saltos(self):
        return [q[0] for q in self.c["intro"][1:]] + [self.D] + [self.D + q for q in self.cortes]

    def grave(self, src, fr, u, t, oro):
        d = (t[2] - t[1]) / t[3]; p = (u - self.D - t[0]) / d
        kv = suave(p / 0.35) if p < 0.88 else suave((1 - p) / 0.12)
        l = (CAM[3] - CAM[1]) * (0.98 - 0.18 * suave(p / 0.5)); n = 800
        cx = min(max(CAM[0] + (CAM[2] - CAM[0]) * FC[0], CAM[0] + l / 2), CAM[2] - l / 2)
        cy = min(max(CAM[1] + (CAM[3] - CAM[1]) * FC[1], CAM[1] + l / 2), CAM[3] - l / 2)
        g = cv2.GaussianBlur(self.recorte(src, (cx - l / 2, cy - l / 2, cx + l / 2, cy + l / 2), n, n), (0, 0), 1.2)
        cen = ((CAM[0] + (CAM[2] - CAM[0]) * FC[0] - cx) / l + 0.5, (CAM[1] + (CAM[3] - CAM[1]) * FC[1] - cy) / l + 0.5)
        g = np.asarray(efecto_cara(Image.fromarray(g), kv, efecto=t[5], centro=cen, radio=0.5))
        if oro:
            g = self.dora(g, oro)
        pop = min(1.0, 0.6 + 0.4 * suave(p * d / 0.15)); g = cv2.resize(g, None, fx=pop, fy=pop); n = g.shape[0]
        x, y = 1230 - n // 2, 505 - n // 2
        for i in range(7, 0, -1):
            k = i / 7
            cv2.rectangle(fr, (x - i, y - i), (x + n + i - 1, y + n + i - 1), tuple(int(a * (1 - k) + b * k) for a, b in zip(AZUL[::-1], MORADO[::-1])), 1)
        fr[y:y + n, x:x + n] = g

    def barras(self, fr, u, cy, alto):
        """Ecualizador del panel: se mueve con la voz de Albert (azul-morado) o la de Leónidas (cian)."""
        if self.env is None:
            self.env = np.load(self.f_env)
        leo, alb = self.env
        i = min(int(u * FPS), len(leo) - 1); es_leo = leo[i] >= alb[i]; v = max(leo[i], alb[i])
        for k in range(15):
            a = math.exp(-((k - 7) / 4.2) ** 2) * (0.55 + 0.45 * math.sin(u * (9 + k * 1.7) + k * 2.1))
            h = int(6 + alto * max(0, a) * v)
            q = k / 14
            col = (255, 225, 90) if es_leo and v > 0.05 else tuple(int(a * (1 - q) + b * q) for a, b in zip(AZUL[::-1], MORADO[::-1]))
            x = 275 + (k - 7) * 27
            cv2.rectangle(fr, (x - 7, cy - h), (x + 7, cy + h), col, -1, cv2.LINE_AA)

    # ---------- sonido ----------
    def audio(self, salida):
        c, db = self.c, self.c["db"]
        N = int(self.fin * SR); V0 = -18.0
        lee = lambda tr, a, d: np.frombuffer(corre(["ffmpeg", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{d:.3f}", "-i", self.src, "-map", f"0:a:{tr}",
                                                    "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32).copy()
        voz, juego, mus, leo = (np.zeros(N, np.float32) for _ in range(4))

        def pon(dst, x, u, r=0.006):
            r = int(r * SR); x[:r] *= np.linspace(0, 1, r); x[-r:] *= np.linspace(1, 0, r)
            i = int(u * SR); k = min(len(x), N - i); dst[i:i + k] += x[:k]
        for u0, a, b, v, _, _ in self.tr:
            n = int((b - a) * SR)
            x, g = [np.pad(q, (0, max(0, n - len(q))))[:n] for q in (lee(1, a, b - a), lee(2, a, b - a))]
            tt = a + np.arange(n) / SR
            for q0, q1 in c["silencio"]:
                x *= np.clip(np.maximum((q0 - tt) / 0.015, (tt - q1) / 0.015), 0, 1).astype(np.float32)
            if v != 1:
                x = voz_grave(x, SR); g = np.interp(np.arange(int(n / v)) * v, np.arange(n), g).astype(np.float32)
            pon(voz, x, self.D + u0); pon(juego, g, self.D + u0)
        sube = lambda q, obj: q * 10 ** ((obj - lufs(q)[0]) / 20)
        voz = np.pad(filtro(voz, "highpass=f=80,equalizer=f=3000:t=q:w=1.2:g=2.5,acompressor=threshold=-24dB:ratio=3:attack=5:release=150"), (0, 9))[:N]
        voz, juego = sube(voz, V0), sube(juego, V0 + db["juego"])
        for l in self.leo:
            x = np.frombuffer(corre(["ffmpeg", "-v", "error", "-i", l["mp3"], "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"]), np.float32).copy()
            pon(leo, sube(x, V0 + db["leonidas"]), l["u"])
        ini = [0.0, self.D] + [self.D + self.u_de(float(k)) for k in c["musica"] if k != "intro"][1:] + [self.fin]
        des = list(c["musica"].values())
        niv = {}
        for j, s0 in enumerate(des):               # la música va seguida dentro de cada bloque, con fundido entre bloques
            d = ini[j + 1] - ini[j]
            x = sube(lee(3, s0, d + 0.25), V0 + (db["musica_intro"] if j == 0 else db["musica"]))
            pon(mus, x, ini[j], 0.25)
            niv[f"musica_{j}"] = round(lufs(x)[0], 1)
        niv.update(voz=round(lufs(voz)[0], 1), juego=round(lufs(juego)[0], 1), leonidas=round(lufs(leo)[0], 1))
        # el resto baja mientras habla Leónidas (la intro ya va mezclada a su nivel)
        tt = np.arange(N) / SR; baja = np.zeros(N, np.float32)
        for l in self.leo:
            if l["id"][0] != "i":
                a, b = l["u"] - 0.1, l["pal"][-1][2] + 0.1
                baja = np.maximum(baja, np.clip(np.minimum((tt - a) / 0.25 + 1, (b - tt) / 0.35 + 1), 0, 1))
        fondo = (juego + mus) * 10 ** (db["baja_con_leonidas"] * baja / 20)
        # envolventes para el ecualizador del panel
        def env(x):
            n = int(self.fin * FPS); k = SR // FPS
            e = np.sqrt(np.mean(np.pad(x, (0, n * k))[:n * k].reshape(n, k) ** 2, 1)); e = np.convolve(e, np.ones(5) / 5, "same")
            return np.clip(e / (np.percentile(e[e > 1e-3], 90) + 1e-9), 0, 1.1)
        np.save(self.f_env, np.stack([env(leo), env(voz)]))
        mez = voz + leo + fondo
        for q in self.saltos():
            n = int(0.3 * SR); r = np.convolve(np.random.default_rng(4).standard_normal(n), np.ones(30) / 30, "same") * np.sin(np.pi * np.arange(n) / n) ** 2
            i = int((q - 0.15) * SR); mez[i:i + n] += (r * (0.12 if q < self.D else 0.22))[:N - i]
        r = int(0.15 * SR); mez[-r:] *= np.linspace(1, 0, r)
        g = -14 - lufs(mez)[0]
        for _ in range(6):
            y = filtro(np.repeat(mez * 10 ** (g / 20), 2), "alimiter=limit=0.76:level=false:attack=3:release=60", 2)
            L = lufs(y[::2])[0] + 3.01             # mono: la medida estéreo de dos canales iguales sale 3 dB más alta
            if abs(L + 14) < 0.1:
                break
            g += -14 - L
        with wave.open(salida, "wb") as w:
            w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(y, -1, 1) * 32767).astype(np.int16).tobytes())
        return niv

    # ---------- vídeo ----------
    def video(self, out, n0, n1):
        ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{OW}x{OH}", "-r", str(FPS), "-i", "-",
                               "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
                               "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-maxrate", "12M", "-bufsize", "24M", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
        clave, dec = None, None
        for n in range(n0, n1):
            u = n / FPS
            s, sj, t, k = self.donde(u)
            if k != clave:
                if dec:
                    dec.stdout.close(); dec.kill()
                clave, idx, base, buf = k, -1, s, {}
                dec = subprocess.Popen(["ffmpeg", "-v", "quiet", "-ss", f"{base:.3f}", "-i", self.src, "-map", "0:v", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"],
                                       stdout=subprocess.PIPE, bufsize=W * H * 3)
            kj, kc = int((sj - base) * FPS + 1e-6), int((s - base) * FPS + 1e-6)
            while idx < kj:
                q = dec.stdout.read(W * H * 3)
                if len(q) < W * H * 3:
                    raise SystemExit(f"se acabó la fuente en {s}")
                idx += 1; buf[idx] = np.frombuffer(q, np.uint8).reshape(H, W, 3)
            for z in [z for z in buf if z < min(kc, kj)]:
                del buf[z]
            ff.stdin.write(self.compon(buf[kc], buf[kj], u).tobytes())
        ff.stdin.close(); ff.wait(); dec.stdout.close(); dec.kill()
        if ff.returncode:
            raise SystemExit("ffmpeg falló")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("cfg")
    for k in ("src", "palabras", "nombres", "voz", "trabajo"):
        ap.add_argument("--" + k, required=True)
    ap.add_argument("--preview", type=float, nargs="*"); ap.add_argument("--audio", action="store_true")
    ap.add_argument("--parte", type=int); ap.add_argument("--partes", type=int, default=2); ap.add_argument("--unir")
    a = ap.parse_args()
    cl = Largo(json.load(open(a.cfg, encoding="utf8")), a.src, a.palabras, a.nombres, a.voz)
    cl.f_env = os.path.join(a.trabajo, "env.npy"); wav = os.path.join(a.trabajo, "muestra.wav")
    for b in cl.bloques:
        if any(k in p[0].lower() for p in b["p"] for k in cl.nombres):
            raise SystemExit("nombre prohibido")
    if a.audio:
        print(f"{cl.fin:.2f} s", "intro", cl.D, "trozos:", [(cl.c['trozos'][t[4]][0], round(cl.D + t[0], 2)) for t in cl.tr])
        for l in cl.leo:
            print(l["id"], round(l["u"], 2), "->", round(l["pal"][-1][2], 2))
        for b in sorted(cl.bloques, key=lambda b: b["a"]):
            tx = " ".join(p[0] for p in b["p"]); print(f"{b['a']:.2f}-{b['b']:.2f} {'L' if b['leo'] else 'A'} {len(tx) / (b['b'] - b['a']):.0f} {tx}")
        print(cl.audio(wav))
    elif a.preview is not None:
        ims = []
        for u in a.preview:
            s, sj, _, _ = cl.donde(u); A = cl.suelto(s); B = A if s == sj else cl.suelto(sj)
            im = cl.compon(A, B, u); cv2.putText(im, f"{u:.1f}", (8, 30), 0, 0.9, (0, 255, 255), 2); ims.append(cv2.resize(im, (640, 360), interpolation=cv2.INTER_AREA))
        while len(ims) % 3:
            ims.append(ims[0] * 0)
        cv2.imwrite(os.path.join(a.trabajo, "prev.jpg"), np.vstack([np.hstack(ims[i:i + 3]) for i in range(0, len(ims), 3)]), [1, 88])
    elif a.parte is not None:
        T = int(cl.fin * FPS); c = [T * i // a.partes for i in range(a.partes + 1)]
        cl.video(os.path.join(a.trabajo, f"p{a.parte}.mp4"), c[a.parte], c[a.parte + 1])
    elif a.unir:
        l = os.path.join(a.trabajo, "lista.txt"); open(l, "w").write("".join(f"file 'p{i}.mp4'\n" for i in range(a.partes)))
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-i", l, "-i", wav, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "256k",
                        "-movflags", "+faststart", "-shortest", a.unir], check=True)
