import numpy as np, cv2
from PIL import Image, ImageEnhance, ImageFilter, ImageDraw
raw = cv2.imread('mini_nueva/raw_164.0.png')
# quitar el aviso "Mapa actualizado" del HUD
m = np.zeros(raw.shape[:2], np.uint8); cv2.rectangle(m, (1570, 255), (1900, 320), 255, -1)
raw = cv2.inpaint(raw, m, 7, cv2.INPAINT_TELEA)
X0, Y0, X1, Y1 = 500, 200, 1620, 830
fr = Image.fromarray(cv2.cvtColor(raw, cv2.COLOR_BGR2RGB)).crop((X0, Y0, X1, Y1))
k = 1280 / fr.width
fr = fr.resize((1280, 720), Image.LANCZOS)

# --- cara integrada ---
cab = Image.open('mini_nueva/cabeza.png').convert('RGBA')
hx, hy = (857 - X0) * k, (660 - Y0) * k        # centro de la cabeza del personaje
H = 150
cab = cab.resize((int(cab.width * H / cab.height), H), Image.LANCZOS).rotate(6, expand=True, resample=Image.BICUBIC)
rgb = np.asarray(cab.convert('RGB'), np.float32); a = np.asarray(cab.split()[3], np.float32) / 255
# igualar color con la zona del personaje (luz cálida del atardecer, interior del coche)
zona = np.asarray(fr.crop((int(hx-120), int(hy-90), int(hx+120), int(hy+90))), np.float32)
msk = a > 0.5
for c in range(3):
    v = rgb[..., c]; mu, sd = v[msk].mean(), v[msk].std()
    tm, ts = zona[..., c].mean(), zona[..., c].std()
    tgt_mu = 0.55*mu + 0.45*tm*1.1          # mezcla: sigue pareciendo piel, con la luz de la escena
    rgb[..., c] = (v - mu) * (0.9) + tgt_mu
rgb[..., 0] *= 1.10; rgb[..., 1] *= 0.98; rgb[..., 2] *= 0.84     # tono cálido
rgb = np.clip(rgb, 0, 255)
# borde suave (sin contorno): erosionar y difuminar el alfa
rampa = np.clip((np.arange(a.shape[0])[:, None] - a.shape[0]*0.80) / (a.shape[0]*0.2), 0, 1)
a = a * (1 - rampa*0.85)
al = Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(3))
face = Image.fromarray(rgb.astype(np.uint8)).filter(ImageFilter.GaussianBlur(0.6))
x, y = int(hx - face.width/2), int(hy - face.height*0.55)
# sombra de contacto suave
sh = al.filter(ImageFilter.GaussianBlur(10)).point(lambda q: int(q*0.35))
fr.paste((20, 10, 0), (x+5, y+8), sh)
fr.paste(face, (x, y), al)

# --- revelado: nitidez, luz y color ---
fr = fr.filter(ImageFilter.UnsharpMask(radius=2.2, percent=140, threshold=2))
arr = np.asarray(fr, np.float32) / 255
arr = np.clip(arr * 1.18 + 0.03, 0, 1)                  # más luz
arr = arr ** 0.88                                         # levantar sombras
lum = arr.mean(-1, keepdims=True)
arr = np.clip(lum + (arr - lum) * 1.45, 0, 1)            # saturación
arr[..., 0] = np.clip(arr[..., 0] * 1.05, 0, 1); arr[..., 2] *= 0.95   # atardecer cálido
img = Image.fromarray((arr * 255).astype(np.uint8))
img = ImageEnhance.Contrast(img).enhance(1.18)
# bloom en zonas brillantes (cielo / sol)
br = img.point(lambda v: max(0, v - 185) * 3).filter(ImageFilter.GaussianBlur(25))
img = Image.fromarray(np.clip(np.asarray(img, np.int16) + np.asarray(br, np.int16)//2, 0, 255).astype(np.uint8))
# viñeta suave
v = Image.new('L', (1280, 720), 0); ImageDraw.Draw(v).ellipse((-260, -200, 1540, 920), fill=255)
v = v.filter(ImageFilter.GaussianBlur(140))
img = Image.composite(img, ImageEnhance.Brightness(img).enhance(0.6), v)
img = img.filter(ImageFilter.UnsharpMask(radius=1, percent=60, threshold=1))
img.save('mini_nueva/miniatura_porsche2.jpg', quality=94)
