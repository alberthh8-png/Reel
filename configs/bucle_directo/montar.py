"""Pantalla de espera "YA CASI EMPEZAMOS" (bucle de 60 s, 1920x1080, 60 fps, sin audio) para OBS.

  python montar.py --preview hoja.jpg   fotogramas de cada trozo, sin renderizar
  python montar.py                      render completo

12 trozos de 5 s, cada uno con 0,5 s de fundido con el siguiente; el último se funde con el
primero, así que el fotograma final enlaza con el inicial.
"""
import subprocess, sys, glob
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ORIGEN = 'C:/Albert/Grabaciones/ps_app/*.mp4'          # nº de vídeo = orden por nombre
SALIDA = 'C:/Albert/Grabaciones/bucles_directo/ya_casi_empezamos.mp4'
TEXTO = 'YA CASI EMPEZAMOS'
W, H, FPS = 1920, 1080, 60
PASO, FUNDE = 300, 30                                  # 5 s por trozo, 0,5 s de fundido
LARGO = PASO + FUNDE
CORTE = 12                                             # fundido interno para saltar un menú
LATIDO = 4.0                                           # s; 60/4 = 15 latidos exactos
FICH = sorted(glob.glob(ORIGEN))

# seg = (inicio, fotogramas de salida, velocidad). x = recorte GTA (quita subtítulos y minimapa).
# gam/luz = gamma y brillo del trozo. tapa = zonas difuminadas (x0,y0,x1,y1).
T = [
 dict(v=20, seg=[(161.90, 153, 1), (165.45, 189, 1)], x=0, gam=1, luz=.62),
 dict(v=3,  seg=[(15.5, 330, 1)], gam=1, luz=.72, tapa=[(0, 15, 480, 200)]),
 dict(v=14, seg=[(159.75, 195, 1), (163.83, 147, 1)], x=173, gam=.80, luz=.85),
 dict(v=2,  seg=[(0.0, 330, 1)], gam=1, luz=.60),
 dict(v=5,  seg=[(11.0, 330, 1)], x=173, gam=.62, luz=1.0),
 dict(v=31, seg=[(42.2, 330, 1)], gam=1, luz=.65),
 dict(v=17, seg=[(47.7, 330, 1)], x=173, gam=1, luz=.72),
 dict(v=1,  seg=[(4.2, 330, 1)], gam=.9, luz=.75),
 dict(v=12, seg=[(166.4, 222, 1), (174.02, 120, .3)], x=173, gam=.9, luz=.68),
 dict(v=4,  seg=[(3.0, 330, 1)], gam=.9, luz=.75),
 dict(v=10, seg=[(121.5, 330, 1)], x=173, gam=.75, luz=.85),
 dict(v=31, seg=[(60.0, 330, 1)], gam=1, luz=.65),
]

def leer(v, ini, n, vel, x):
    """n fotogramas a 60 fps. Los de 59,94 se leen uno a uno; los de 30 se repiten."""
    rep = 2 if v in (1, 2, 3, 4, 31) else 1
    m = int(np.ceil(n * vel / rep)) + 2
    vf = f'crop=1573:885:{x}:0,' if x is not None else ''
    vf += f'scale={W}:{H}:flags=lanczos:in_color_matrix=bt709:in_range=tv'
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', str(ini), '-i', FICH[v-1], '-an', '-vf', vf,
        '-frames:v', str(m), '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-'], stdout=subprocess.PIPE)
    def uno():
        b = p.stdout.read(W*H*3)
        if len(b) < W*H*3: raise SystemExit(f'v{v}: faltan fotogramas desde {ini}')
        return np.frombuffer(b, np.uint8).reshape(H, W, 3)
    a, b, i = uno(), uno(), 0
    for k in range(n):
        q = k * vel / rep
        while int(q) > i: a, b, i = b, uno(), i + 1
        f = q - i if vel != 1 else 0
        yield a if f < .01 else cv2.addWeighted(a, 1-f, b, f, 0)
    p.stdout.read(); p.stdout.close(); p.wait()

yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
r = np.hypot((xx-W/2)/(W/2), (yy-H/2)/(H/2))
VIN = (1 - .55*np.clip((r-.45)/.95, 0, 1)**1.6)[..., None].repeat(3, 2).astype(np.float32)

def trozo(t):
    """Los 330 fotogramas de un trozo, ya tapados, con luz corregida y destellos frenados."""
    lut = (255*(np.arange(256)/255.)**t['gam']*t['luz']).astype(np.float32)
    def crudo():
        segs = [leer(t['v'], a, n, vel, t.get('x')) for a, n, vel in t['seg']]
        if len(segs) == 1: yield from segs[0]; return
        n0 = t['seg'][0][1]
        for k, f in enumerate(segs[0]):
            if k >= n0-CORTE:
                w = (k-n0+CORTE+1)/(CORTE+1); f = cv2.addWeighted(f, 1-w, next(segs[1]), w, 0)
            yield f
        yield from segs[1]
    ref = None
    for k, f in enumerate(crudo()):
        if t.get('tapa'):
            f = f.copy()
            for x0, y0, x1, y1 in t['tapa']:
                z = f[y0:y1, x0:x1]
                m = np.zeros(z.shape[:2], np.float32); m[:-25, :-40] = 1
                m = cv2.GaussianBlur(m, (0, 0), 12)[..., None]
                f[y0:y1, x0:x1] = z*(1-m) + cv2.GaussianBlur(z, (0, 0), 22)*m
        g = cv2.LUT(f, lut)
        med = float(g[::8, ::8].mean())                 # freno: el brillo medio no sube de golpe
        ref = med if ref is None else ref + (med-ref)*.03
        tope = ref*1.25
        yield g*(tope/med) if med > tope else g

def capa_texto():
    """Texto al doble de tamaño, premultiplicado, para que el latido sea suave."""
    S = 2; tam = 100
    while ImageFont.truetype('C:/Windows/Fonts/impact.ttf', tam).getlength(TEXTO) < 1600*S: tam += 2
    F = ImageFont.truetype('C:/Windows/Fonts/impact.ttf', tam)
    w, h = 1840*S, 420*S; c = (w//2, h//2); b = 11*S
    som = Image.new('L', (w, h), 0)
    ImageDraw.Draw(som).text((c[0]+7*S, c[1]+10*S), TEXTO, 255, F, 'mm', stroke_width=b)
    som = np.asarray(som.filter(ImageFilter.GaussianBlur(9*S)), np.float32)/255*.8
    im = Image.new('L', (w, h), 0); ImageDraw.Draw(im).text(c, TEXTO, 255, F, 'mm', stroke_width=b)
    borde = np.asarray(im, np.float32)/255
    im = Image.new('L', (w, h), 0); ImageDraw.Draw(im).text(c, TEXTO, 255, F, 'mm')
    blanco = np.asarray(im, np.float32)
    return np.dstack([blanco, 1-(1-som)*(1-borde)])
CAPA = capa_texto()
RW, RH = 1900, 440; RX, RY = (W-RW)//2, (H-RH)//2

def poner_texto(f, n):
    e = 1.015 - .015*np.cos(2*np.pi*n/(FPS*LATIDO))     # 1,00-1,03
    s = e/2; ch, cw = CAPA.shape[:2]
    M = np.float32([[s, 0, RW/2-s*cw/2], [0, s, RH/2-s*ch/2]])
    c = cv2.warpAffine(CAPA, M, (RW, RH), flags=cv2.INTER_LINEAR)
    z = f[RY:RY+RH, RX:RX+RW]
    z *= (1-c[..., 1:2]); z += c[..., 0:1]

def fotogramas():
    """Salida 0 = trozo 1 ya limpio (tras su fundido); los últimos 30 funden el 12 con el 1."""
    n = 0; it = trozo(T[0]); cab = [next(it) for _ in range(FUNDE)]
    cab = [np.float32(c) for c in cab]
    for i in range(len(T)):
        sig = trozo(T[i+1]) if i+1 < len(T) else iter(cab)
        for k in range(FUNDE, LARGO):
            f = np.float32(next(it))
            if k >= PASO:
                w = (k-PASO+1)/(FUNDE+1); w = w*w*(3-2*w)
                f = f*(1-w) + np.float32(next(sig))*w
            f = f*VIN; poner_texto(f, n)
            yield n, np.clip(f+.5, 0, 255).astype(np.uint8)
            n += 1
        it = sig

def hoja(ims, sal, cols, ancho=1200):
    w = ancho//cols; h = w*9//16
    S = Image.new('RGB', (w*cols, h*-(-len(ims)//cols)))
    for i, (rot, f) in enumerate(ims):
        im = Image.fromarray(f[..., ::-1]).resize((w, h), Image.LANCZOS); d = ImageDraw.Draw(im)
        F = ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf', 14)
        d.rectangle([0, 0, d.textlength(rot, F)+6, 18], fill='black'); d.text((3, 1), rot, 'yellow', F)
        S.paste(im, (i % cols*w, i//cols*h))
    S.save(sal, quality=88)

if __name__ == '__main__':
    if '--preview' in sys.argv:
        ims = []
        for t in T:
            for k, f in enumerate(trozo(t)):
                if k in (40, 130, 220, 299):
                    f = np.float32(f)*VIN; poner_texto(f, k)
                    ims.append((f"v{t['v']} f{k} luz{f.mean():.0f}", np.clip(f, 0, 255).astype(np.uint8)))
        hoja(ims, sys.argv[-1], 4, 1920)
    else:
        p = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}',
            '-r', str(FPS), '-i', '-', '-an', '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p',
            '-c:v', 'libx264', '-preset', 'medium', '-crf', '17', '-maxrate', '30M', '-bufsize', '60M', '-g', '60',
            '-x264-params', 'colorprim=bt709:transfer=bt709:colormatrix=bt709',
            '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv',
            '-movflags', '+faststart', SALIDA], stdin=subprocess.PIPE)
        for n, f in fotogramas():
            p.stdin.write(f.tobytes())
            if n % 300 == 0: print(n, flush=True)
        p.stdin.close(); print('ffmpeg', p.wait(), 'fotogramas', n+1)
