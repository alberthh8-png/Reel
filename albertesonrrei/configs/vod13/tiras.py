# Uso: tiras.py VIDEO goles.txt SALIDA_DIR : una fila de 8 fotogramas (t-9..t-2, 1 fps) por cambio de marcador, 4 filas por imagen
import sys, subprocess, os
from PIL import Image, ImageDraw
v,g,out=sys.argv[1:4]; os.makedirs(out,exist_ok=True)
ts=[]; prev=None
for l in open(g):
    p=l.split(); t=int(p[0]); s=(int(p[3]),int(p[6]))
    if prev and (s[0]>prev[0] or s[1]>prev[1]): ts.append((t,'%s %d-%d'%('NAR' if s[0]>prev[0] else 'AZU',s[0],s[1])))
    prev=s
filas=[]
for t,et in ts:
    tmp=f'{out}/tmp_%02d.jpg'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(max(0,t-10)),'-i',v,'-t','9','-vf','fps=1,scale=300:-2','-frames:v','9',tmp],check=True)
    ims=[Image.open(tmp%i) for i in range(1,10) if os.path.exists(tmp%i)]
    f=Image.new('RGB',(300*9,169+24)); d=ImageDraw.Draw(f)
    for k,im in enumerate(ims): f.paste(im,(300*k,24)); d.text((300*k+4,4),'%d:%02d'%((t-10+k)//60,(t-10+k)%60),fill=(255,255,0))
    d.text((2700-200,4),et,fill=(0,255,255)); filas.append(f)
    for i in range(1,10):
        if os.path.exists(tmp%i): os.remove(tmp%i)
for k in range(0,len(filas),4):
    g4=filas[k:k+4]; W=Image.new('RGB',(2700,193*len(g4)))
    for j,f in enumerate(g4): W.paste(f,(0,193*j))
    W.save(f'{out}/tira_{k//4:02d}.jpg',quality=85)
print(len(ts),'goles')
