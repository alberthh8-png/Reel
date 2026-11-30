"""Utilidades para preparar los vídeos largos del 6.º directo (29 nov, RL + Fortnite).
Trabaja en el directorio del VOD (video.mp4 entero + palabras.json de Scribe con tiempos del directo)."""
import json, os, re

W = json.load(open("palabras.json"))          # [inicio, fin, texto, tipo]
P = [w for w in W if not w[2].startswith("[")]
L = lambda x: re.sub(r"[^\wáéíóúñü]", "", x.lower())


def corte(t0, t1):
    """Ajusta [t0, t1] a palabras: empieza justo antes de la primera palabra y acaba tras la última."""
    a = min((w for w in P if w[0] >= t0 - 0.25), key=lambda w: w[0])
    dentro = [w for w in P if w[1] <= t1 + 0.6 and w[0] >= a[0]]
    b = max(dentro, key=lambda w: w[1])
    return round(a[0] - 0.2, 2), round(b[1] + 0.35, 2)


def frase(t, p1, p2):
    """Tiempos de la frase que empieza por la palabra p1 (cerca de t) y acaba en p2."""
    i = next(k for k, w in enumerate(P) if w[0] >= t - 3 and L(w[2]) == p1)
    j = next(k for k in range(i, len(P)) if L(P[k][2]) == p2)
    return [round(P[i][0] - 0.05, 2), round(P[j][1] + 0.15, 2)]


def preparar(segs, avance, graves, chat, titulo, sub, marco_png, salida, marco_tramos=None):
    """segs: [(titulo_capitulo, t0, t1)], avance: [(t0, t1)], graves: [(t, p1, p2)], chat: [(t, dur)]."""
    os.makedirs(os.path.join(salida, "ts"), exist_ok=True)
    S, nombres = [], []
    for i, (tit, t0, t1) in enumerate(segs):
        a, b = corte(t0, t1)
        n = f"s{i:02d}"
        S.append([n, tit, a, b])
        nombres.append((n, a, b))
    av = []
    for i, (t0, t1) in enumerate(avance):
        a, b = corte(t0, t1)
        n = f"a{i:02d}"
        av.append([n, a, b])
        nombres.append((n, a, b))
    for n, a, b in nombres:
        dst = os.path.join(salida, f"{n}.mp4")
        if not os.path.exists(dst):
            os.symlink(os.path.abspath("video.mp4"), dst)
        json.dump({"inicio": 0}, open(os.path.join(salida, "ts", f"{n}.json"), "w"))
    def de(t):
        return next(n for n, a, b in nombres if a <= t < b and n.startswith("s"))
    G = []
    for t, p1, p2 in graves:
        g0, g1 = frase(t, p1, p2)
        G.append([de(g0), g0, g1])
    C = [[de(t), t, d] for t, d in chat]
    ex = {"titulo": titulo, "subtitulo": sub, "avance": av, "graves": G, "chat": C,
          "marco": {"png": os.path.abspath(marco_png), "x": 37, "y": 300},
          "marco_tramos": {n: os.path.abspath(p) for n, p in (marco_tramos or {}).items()}}
    json.dump(S, open(os.path.join(salida, "segmentos.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(ex, open(os.path.join(salida, "extras.json"), "w"), ensure_ascii=False, indent=1)
    dur = sum(b - a for _, _, a, b in S) + sum(b - a for _, a, b in av)
    lentos = sum((g1 - g0) * (1 / 0.78 - 1) for _, g0, g1 in G)
    print(f"tramos {len(S)}, avance {sum(b - a for _, a, b in av):.0f} s, total ≈ {(dur + lentos) / 60:.1f} min")
    for n, tit, a, b in S:
        print(n, f"{a:.1f}-{b:.1f}", f"{b - a:.0f}s", tit)
    for g in G:
        txt = " ".join(w[2] for w in P if g[1] <= w[0] < g[2])
        print("grave", g[0], g[1], txt)
