# Uso: goles.py DIR_OC [ids_0 ids_1 ids_2 ...]: marcador por segundo con plantillas canónicas -> goles
import sys, glob, json, numpy as np
from PIL import Image
d=sys.argv[1]
fs=sorted(glob.glob(d+'/s_*.png'))
def reg(a,x0,x1):
    r=a[15:135,x0:x1].astype(float); return (r>np.percentile(r,85))
A=[np.asarray(Image.open(f).convert('L')) for f in fs]
# plantillas canónicas: segundo y lado de ejemplos (se pasan como t:lado=valor)
import os
TD=os.environ.get('PLANT',d)
TF=sorted(glob.glob(TD+'/s_*.png'))
can=[]
for arg in sys.argv[2:]:
    tl,v=arg.split('='); t,l=tl.split(':'); t=int(t); l=int(l)
    at=np.asarray(Image.open(TF[t]).convert('L'))
    can.append((reg(at,25,145) if l==0 else reg(at,535,655), int(v)))
def lee(m):
    ds=[((m!=p).mean(),v) for p,v in can]; dd,v=min(ds)
    return v if dd<0.12 else None
seq=[(lee(reg(a,25,145)),lee(reg(a,535,655))) for a in A]
# estado estable: mismo valor 3 s seguidos
est=[]; prev=None
for t in range(len(seq)-2):
    if seq[t]==seq[t+1]==seq[t+2] and None not in seq[t]:
        if seq[t]!=prev:
            est.append((t,seq[t])); prev=seq[t]
for t,s in est: print('%5d %3d:%02d  naranja %d - azul %d'%(t,t//60,t%60,s[0],s[1]))
