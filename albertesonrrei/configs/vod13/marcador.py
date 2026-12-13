# Uso: marcador.py DIR_OC  -> momentos en que cambia un dígito del marcador (gol) de forma estable
import sys, glob, numpy as np
from PIL import Image
d=sys.argv[1]
fs=sorted(glob.glob(d+'/s_*.png'))
def reg(a,x0,x1):
    r=a[15:135,x0:x1].astype(float)
    return (r>np.percentile(r,85)).astype(np.uint8)
O=[];B=[];C=[]
for f in fs:
    a=np.asarray(Image.open(f).convert('L'))
    O.append(reg(a,25,145)); B.append(reg(a,535,655)); C.append(a[20:130,250:420].mean())
n=len(fs)
def dif(X,i,j): return (X[i]!=X[j]).mean()
for nombre,X in (('NARANJA',O),('AZUL',B)):
    ult=-100
    for t in range(6,n-6):
        # antes estable, después estable, y distinto entre sí
        antes=np.mean([dif(X,t-k,t-1) for k in range(2,6)])
        despues=np.mean([dif(X,t+k,t) for k in range(1,5)])
        salto=dif(X,t-1,t+4)
        if antes<0.05 and despues<0.05 and salto>0.12 and t-ult>20:
            print(nombre, t, '%d:%02d'%(t//60,t%60), round(salto,2)); ult=t
