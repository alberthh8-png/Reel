# Agrupa los dígitos del marcador en plantillas y saca la secuencia del marcador por segundo
import sys, glob, json, numpy as np
from PIL import Image
d=sys.argv[1]
fs=sorted(glob.glob(d+'/s_*.png'))
def reg(a,x0,x1):
    r=a[15:135,x0:x1].astype(float)
    return (r>np.percentile(r,85))
plant=[]; cuenta=[]
def clase(m):
    best,bi=1,None
    for i,p in enumerate(plant):
        dd=(m!=p).mean()
        if dd<best: best,bi=dd,i
    if best<0.09: cuenta[bi]+=1; return bi
    plant.append(m); cuenta.append(1); return len(plant)-1
seq=[]
for f in fs:
    a=np.asarray(Image.open(f).convert('L'))
    seq.append((clase(reg(a,25,145)),clase(reg(a,535,655))))
json.dump({'seq':seq,'cuenta':cuenta},open(d+'/../marcador.json','w'))
orden=sorted(range(len(cuenta)),key=lambda i:-cuenta[i])
print('plantillas',len(plant),'top',[(i,cuenta[i]) for i in orden[:25]])
# guarda un ejemplo de cada plantilla frecuente
ej={}
for t,(o,b) in enumerate(seq):
    for c,x in ((o,0),(b,1)):
        if c not in ej: ej[c]=(t,x)
from PIL import ImageDraw
top=[i for i in orden if cuenta[i]>=20][:30]
W=Image.new('L',(130*len(top),150),0); dr=ImageDraw.Draw(W)
for k,i in enumerate(top):
    t,x=ej[i]; a=Image.open(fs[t]).convert('L')
    W.paste(a.crop((25,15,145,135) if x==0 else (535,15,655,135)),(130*k,0)); dr.text((130*k+5,135),str(i),fill=255)
W.save(d+'/../plantillas.png')
