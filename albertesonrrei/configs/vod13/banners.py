# Uso: banners.py VIDEO goles.txt SALIDA.jpg : por cada gol, recorte del cartel "¡ANOTÓ X!" en t-12..t-3 (cada 1,5 s)
import sys, subprocess, os
from PIL import Image, ImageDraw
v,g,out=sys.argv[1:4]
ts=[]; prev=None
for l in open(g):
    p=l.split(); t=int(p[0]); s=(int(p[3]),int(p[6]))
    if prev and (s[0]>prev[0] or s[1]>prev[1]): ts.append((t,'%d-%d'%s))
    prev=s
rows=[]
for t,et in ts:
    f=Image.new('RGB',(6*360+140,60)); d=ImageDraw.Draw(f); d.text((4,20),'%d %s'%(t,et),fill=(255,255,0))
    for k,dt in enumerate([-13,-11,-9,-7,-5,-3]):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(t+dt),'-i',v,'-frames:v','1','-vf','crop=1000:160:460:200,scale=360:-2','/tmp/claude-0/s/305599892752/scratchpad/b.png'],check=True)
        f.paste(Image.open('/tmp/claude-0/s/305599892752/scratchpad/b.png').resize((360,58)),(140+360*k,1))
    rows.append(f)
W=Image.new('RGB',(rows[0].width,60*len(rows)))
for i,r in enumerate(rows): W.paste(r,(0,60*i))
W.save(out)
