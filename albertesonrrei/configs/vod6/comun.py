"""Utilidades para preparar los vídeos largos del 6.º directo (29 nov, RL + Fortnite).
Trabaja en el directorio del VOD (video.mp4 entero + palabras.json de Scribe con tiempos del directo)."""
import json, os, re

W = json.load(open("palabras.json"))          # [inicio, fin, texto, tipo]
P = [w for w in W if not w[2].startswith("[")]
L = lambda x: re.sub(r"[^\wáéíóúñü]", "", x.lower())


ANTES, DESPUES = 1.0, 2.0   # margen de contexto antes y de desenlace después (Albert, 4 dic: los cortes iban muy rápidos)


def corte(t0, t1, antes=None, despues=None):
    """Ajusta [t0, t1] a palabras y deja aire: ~1 s de contexto antes de la primera palabra y ~2 s después de la
    última para que se vea el desenlace (el gol, la muerte, la risa). Nunca corta una palabra a medias."""
    antes = ANTES if antes is None else antes
    despues = DESPUES if despues is None else despues
    hablado = [w for w in P if w[3] != "spacing"] if len(P[0]) > 3 else P
    a = min((w for w in hablado if w[0] >= t0 - 0.25), key=lambda w: w[0])
    dentro = [w for w in hablado if w[1] <= t1 + 0.6 and w[0] >= a[0]]
    b = max(dentro, key=lambda w: w[1])
    prev = [w for w in hablado if w[1] <= a[0] - 0.01]
    ini = a[0] - antes
    if prev and prev[-1][1] > ini:            # no empezar con media palabra de antes
        ini = max(prev[-1][1] + 0.05, a[0] - 0.2)
    lim = b[1] + despues + 0.8
    tras = [w for w in hablado if b[1] < w[0] <= lim]
    if not tras:
        fin = b[1] + despues
    else:
        # si sigue hablando: solo se añaden frases COMPLETAS (que acaban en . ? ! o una risa) dentro del margen
        cierre = [w for w in tras if w[1] <= lim and (w[2].rstrip().endswith((".", "?", "!", "]")) or w[3] == "audio_event")]
        if cierre:
            fin = cierre[-1][1] + 0.3
        else:
            fin = max(min(b[1] + despues, tras[0][0] - 0.05), b[1] + 0.35)
    # nunca acabar con el principio de la frase siguiente ("…me haga caso. Ahí, vale. Nos"): se vuelve al último
    # cierre de frase y se corta justo antes de la palabra que viene (vod8, 7 dic)
    fin_frase = lambda w: w[2].rstrip().endswith((".", "?", "!", "]")) or w[3] == "audio_event"
    cola = [w for w in hablado if a[0] <= w[0] < fin]
    if cola and not (fin_frase(cola[-1]) and cola[-1][1] <= fin):
        cierres = [w for w in cola if w[1] <= fin and fin_frase(w)]
        if cierres and cola[-1][1] - cierres[-1][1] <= 3.0:     # solo si lo que sobra es un trocito (≤ 3 s)
            ult = cierres[-1][1]
            sig = [w for w in hablado if w[0] > ult]
            fin = min(ult + 0.3, sig[0][0] - 0.05) if sig else ult + 0.3
            fin = max(fin, ult + 0.03)
    return round(ini, 2), round(fin, 2)


def frase(t, p1, p2):
    """Tiempos de la frase que empieza por la palabra p1 (cerca de t) y acaba en p2."""
    i = next(k for k, w in enumerate(P) if w[0] >= t - 3 and L(w[2]) == p1)
    j = next(k for k in range(i, len(P)) if L(P[k][2]) == p2)
    return [round(P[i][0] - 0.05, 2), round(P[j][1] + 0.15, 2)]


def preparar(segs, avance, graves, chat, titulo, sub, marco_png, salida, marco_tramos=None, zoom_juego=(),
             reacciones=(), cam=(45, 221, 261, 384), cara=(0.48, 0.38),
             vortice_en_grave=True):
    """segs: [(titulo_capitulo, t0, t1)], avance: [(t0, t1)], graves: [(t, p1, p2)], chat: [(t, dur)],
    zoom_juego: [(t, dur, cx, cy, zoom)] en 1280x720, reacciones (vórtice): [(t, dur)]."""
    os.makedirs(os.path.join(salida, "ts"), exist_ok=True)
    S, nombres = [], []
    for i, sg in enumerate(segs):
        tit, t0, t1 = sg[:3]
        a, b = corte(t0, t1, despues=sg[3] if len(sg) > 3 else None)   # 4.º valor opcional: margen final
        n = f"s{i:02d}"
        S.append([n, tit, a, b])
        nombres.append((n, a, b))
    av = []
    for i, av_i in enumerate(avance):
        t0, t1 = av_i[0], av_i[1]
        # el avance va rápido a propósito (recortes de 3-5 s); con un 3.er valor False va tal cual (solo gameplay)
        a, b = (t0, t1) if len(av_i) > 2 and not av_i[2] else corte(t0, t1, 0.15, 0.4)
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
    # regla de Albert (4 dic): el vórtice va A LA VEZ que cada frase con voz grave (ralentizada a 0.78)
    reac_g = [[n, g0, round(g1 - g0, 2), 0.78] for n, g0, g1 in G] if vortice_en_grave else []
    ex = {"titulo": titulo, "subtitulo": sub, "avance": av, "graves": G, "chat": C,
          "marco": {"png": os.path.abspath(marco_png), "x": 37, "y": 300},
          "marco_tramos": {n: os.path.abspath(p) for n, p in (marco_tramos or {}).items()},
          "zoom_juego": [[de(t), t, d, cx, cy, z] for t, d, cx, cy, z in zoom_juego],
          "reacciones": [[de(t), t, d] for t, d in reacciones] + reac_g, "cam": list(cam), "cara": list(cara)}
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
