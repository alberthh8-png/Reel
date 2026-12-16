# Uso: eventos2.py g0|g1 -> demoliciones (bomba >=0.9 en el feed) y disparos ("DISPARO" binarizado)
import sys, glob, json, cv2, numpy as np
from concurrent.futures import ThreadPoolExecutor
g=sys.argv[1]; D='/tmp/claude-0/s/305599892752/scratchpad/vod13'
bomba=cv2.cvtColor(cv2.imread(f'{D}/fk/bomba.png'),cv2.COLOR_BGR2GRAY)
c0=cv2.imread(sorted(glob.glob(f'{D}/ev/g0/c_*.png'))[3800],0)
pal=(c0[72:108,372:528]>190).astype(np.float32)
fs=sorted(glob.glob(f'{D}/ev/{g}/f_*.png')); cs=sorted(glob.glob(f'{D}/ev/{g}/c_*.png'))
def fb(p):
    im=cv2.imread(p); gr=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    r=cv2.matchTemplate(gr,bomba,cv2.TM_CCOEFF_NORMED); out=[]
    while True:
        _,mx,_,(x,y)=cv2.minMaxLoc(r)
        if mx<0.9: break
        izq=im[max(0,y+5):y+40,max(0,x-110):max(1,x-5)]
        hsv=cv2.cvtColor(izq,cv2.COLOR_BGR2HSV)
        nar=float(((hsv[...,0]>5)&(hsv[...,0]<25)&(hsv[...,1]>120)&(hsv[...,2]>120)).mean())
        der=im[max(0,y+5):y+40,x+45:x+160]; hsv2=cv2.cvtColor(der,cv2.COLOR_BGR2HSV)
        nar2=float(((hsv2[...,0]>5)&(hsv2[...,0]<25)&(hsv2[...,1]>120)&(hsv2[...,2]>120)).mean())
        out.append((int(x),int(y),round(float(mx),2),round(nar,2),round(nar2,2)))
        r[max(0,y-20):y+20,max(0,x-20):x+20]=-1
    return out
def fd(p):
    im=(cv2.imread(p,0)>190).astype(np.float32)
    return float(cv2.matchTemplate(im,pal,cv2.TM_CCOEFF_NORMED).max())
with ThreadPoolExecutor(4) as ex: B=list(ex.map(fb,fs)); S=list(ex.map(fd,cs))
demos=[]; prevy=set()
for i,b in enumerate(B):
    ys={e[1]//25 for e in b}
    for e in b:
        # entrada nueva: no había bomba en esa fila ni en las vecinas el medio segundo anterior
        if not any(abs(e[1]//25-py)<=1 for py in prevy):
            demos.append({'t':i/2,'tu':e[3]>0.12 or e[4]>0.12,'ataca_tu':e[3]>0.12,'victima_tu':e[4]>0.12,'x':e[0],'y':e[1],'conf':e[2]})
    prevy=ys
disp=[]; last=-10
for i,s in enumerate(S):
    if s>0.6:
        if i/2-last>3: disp.append(i/2)
        last=i/2
json.dump({'demos':demos,'disparos':disp},open(f'{D}/ev/{g}/eventos.json','w'),indent=1)
print(g,'demoliciones',len(demos),'sin mí',sum(not d['tu'] for d in demos),'disparos',len(disp))
print(' disparos',disp)
print(' demos',[(d['t'],'TU' if d['tu'] else '-') for d in demos])
