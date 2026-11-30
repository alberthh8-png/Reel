# Recorta la cabeza (pelo + cara + cascos) de un fotograma de la cámara. Uso: cabeza.py img out x0,y0,x1,y1
import sys, numpy as np
from PIL import Image, ImageFilter, ImageEnhance
from ai_edge_litert.interpreter import Interpreter
src, out, box = sys.argv[1], sys.argv[2], tuple(map(int, sys.argv[3].split(',')))
im = Image.open(src).convert('RGB').crop(box)
it = Interpreter(model_path='modelos/selfie_multiclass.tflite'); it.allocate_tensors()
x = np.asarray(im.resize((256, 256), Image.BILINEAR), np.float32)[None] / 255.0
it.set_tensor(it.get_input_details()[0]['index'], x); it.invoke()
p = it.get_tensor(it.get_output_details()[0]['index'])[0]
e = np.exp(p - p.max(-1, keepdims=True)); p = e / e.sum(-1, keepdims=True)
S = 512
cab = p[..., 1] + p[..., 3] + p[..., 5]
a = np.asarray(Image.fromarray((cab*255).astype(np.uint8)).resize((S, S), Image.BICUBIC)) / 255.0
cf = np.asarray(Image.fromarray((p[..., 3]*255).astype(np.uint8)).resize((S, S), Image.BICUBIC)) > 127
ybot = int(np.where(cf)[0].max()) + 4
a = np.clip((a - 0.4) / 0.25, 0, 1); a[ybot:] = 0
alpha = Image.fromarray((a*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(2))
big = ImageEnhance.Sharpness(im.resize((S, S), Image.LANCZOS)).enhance(2.0)
big = ImageEnhance.Contrast(big).enhance(1.08)
big.putalpha(alpha)
yy, xx = np.where(a > 0.1)
big.crop((xx.min()-2, yy.min()-2, xx.max()+2, ybot)).save(out)
