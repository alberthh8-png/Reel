"""El del VAR (r4_calladito) con título y subtítulos grandes (Albert, 29 dic: "que hubieran subtítulos y el título fuera tu amigo soltando
cualquier excusa para no decir que es malo"). Misma jugada, zoom y cara; el sonido se copia tal cual del mp4 aprobado.
El juego baja 155 px para dejar sitio al título y los subtítulos van encima de la hierba, por debajo de su cara.
Ejecutar en la carpeta del directo: python RUTA/preparar_var_titulo.py MP4_APROBADO SALIDA.mp4 [--preview 0.5 2 …]
"""
import os, subprocess, sys
from multiprocessing import Pool
from PIL import Image, ImageDraw

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(AQUI, "..", "..", ".."))
import albertesonrrei.compilacion as C  # noqa: E402

CONF = os.path.join(AQUI, "clips", "cfg_r4_calladito.json")     # sin tapar los nicks (Albert, 29 dic)
TITULO = ["Tu amigo soltando", "cualquier excusa para", "no decir que es malo"]
TAM_T, ALTO_T, Y_T = 80, 92, 136          # por debajo de los botones de arriba de TikTok
BAJA, TAM_S, Y_S = 155, 112, 1708         # lo que baja el juego; tamaño y altura de los subtítulos
# escritos a mano. En 0,15-0,7 hay un grito sin palabra clara y en 5,3-5,8 una risa: ahí no va texto
PAL = [("Como", .84, 1.06), ("no", 1.1, 1.2), ("la", 1.24, 1.32), ("pares,", 1.4, 1.72), ("te", 1.8, 1.88), ("apuñalo.", 1.92, 2.46),
       ("Venga,", 2.54, 3.08), ("payasos,", 3.28, 4.12), ("voy", 4.28, 4.46), ("ganando.", 4.52, 5.28), ("Pero", 5.84, 5.94), ("solo", 6.02, 6.3),
       ("es", 6.34, 6.46), ("un", 6.54, 6.66), ("gol.", 6.74, 6.94), ("Cállate", 6.98, 7.46), ("ya.", 7.52, 7.74)]


class Editor(C.Editor):
    def __init__(self, dir_):
        super().__init__(dir_)
        t = self.titulo_fijo = Image.new("RGBA", (C.W, ALTO_T * len(TITULO) + 30), (0, 0, 0, 0))
        d, f = ImageDraw.Draw(t), C.fuente(TAM_T)
        for i, l in enumerate(TITULO):
            d.text(((C.W - d.textlength(l, font=f)) / 2, 8 + i * ALTO_T), l, font=f, fill=(255, 210, 63), stroke_width=7, stroke_fill=(0, 0, 0))
        y0, y1 = 1655, C.Y_J2 + C.H_J2         # sombra suave detrás de los subtítulos
        s = self.sombra = Image.new("RGBA", (C.W, y1 - y0), (0, 0, 0, 0))
        for y in range(s.height):
            s.paste((0, 0, 0, int(150 * min(1, y / 45))), (0, y, C.W, y + 1))
        self.y_sombra = y0

    def _bloques(self):
        bl, act = [], []
        for p, a, b in PAL:
            act.append((p, a, b))
            if len(act) == 3 or p[-1] in ".,":
                bl.append(act); act = []
        return bl

    def _subs(self, frame, u):
        frame.alpha_composite(self.sombra, (0, self.y_sombra))
        frame.alpha_composite(self.titulo_fijo, (0, Y_T))
        b = next((b for k, b in enumerate(self.bloques) if b[0][1] - 0.03 <= u < min(
            b[-1][2] + 0.4, (self.bloques[k + 1][0][1] if k + 1 < len(self.bloques) else 99) - 0.03)), None)
        if not b:
            return
        f, d, esp = C.fuente(TAM_S), ImageDraw.Draw(frame), 30
        an = [d.textlength(p.upper(), font=f) for p, _, _ in b]
        x = (C.W - sum(an) - esp * (len(b) - 1)) / 2
        assert x > 40, b
        for (p, a, z), w in zip(b, an):
            d.text((x, Y_S), p.upper(), font=f, anchor="lm", fill=C.AMARILLO if a <= u < z + 0.05 else C.BLANCO, stroke_width=12, stroke_fill=(0, 0, 0))
            x += w + esp


_E = None


def iniciar():
    global _E
    C.cargar_config(CONF)
    C.Y_J2 = 290 + BAJA
    _E = Editor(".")


def render(n):
    return _E.render(n)


if __name__ == "__main__":
    base, sal = sys.argv[1:3]
    iniciar()
    if "--preview" in sys.argv:
        for t in map(float, sys.argv[sys.argv.index("--preview") + 1:]):
            Image.frombytes("RGB", (C.W, C.H), render(int(t * C.FPS))).save(f"{sal[:-4]}_prev_{t:05.2f}.jpg", quality=92)
        sys.exit()
    n = int(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=nb_frames", "-of", "csv=p=0", base],
                           capture_output=True, text=True).stdout.strip().strip(","))
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{C.W}x{C.H}", "-r", str(C.FPS), "-i", "-",
                           "-i", base, "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
                           "-profile:v", "high", "-movflags", "+faststart", "-c:a", "copy", sal], stdin=subprocess.PIPE)
    with Pool(os.cpu_count(), initializer=iniciar) as pool:
        for x in pool.imap(render, range(n), chunksize=8):
            ff.stdin.write(x)
    ff.stdin.close()
    sys.exit(ff.wait())
