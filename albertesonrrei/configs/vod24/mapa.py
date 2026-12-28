"""python mapa.py n3 [ini fin] -> n3/sub.tsv (seg, texto), n3/hoja_*.jpg (1 imagen/4 s con la hora), n3/vol.csv (dB cada 0,5 s)"""
import sys,os,subprocess as sp,glob
from concurrent.futures import ThreadPoolExecutor as TP
from PIL import Image,ImageDraw,ImageFont
import numpy as np
n=sys.argv[1]; src=f"../vod24/{n}.mkv"  # ejecutar en una carpeta "mapas" junto a "vod24", con ocr.ps1 al lado
D=float(sp.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",src],capture_output=True,text=True).stdout)
os.makedirs(n,exist_ok=True); P=600; N=5
starts=list(range(0,int(D),P))
def tr(s):
    d=f"{n}/c{s:05d}"
    if os.path.exists(d+"/ok"): return
    os.makedirs(d,exist_ok=True)
    fc="[0:v]format=yuv420p,split[a][b];[a]crop=1160:150:380:855,format=gray,lutyuv=y='if(gt(val,215),0,255)'[s];[b]scale=384:216,format=yuv420p[t]"
    r=sp.run(["ffmpeg","-v","error","-y","-threads","2","-skip_frame","nokey","-ss",str(s),"-t",str(P),"-i",src,"-filter_complex",fc,
      "-map","[s]","-fps_mode","passthrough",d+"/s_%05d.png","-map","[t]","-fps_mode","passthrough","-q:v","5",d+"/t_%05d.jpg"],capture_output=True,text=True)
    if r.returncode==0: open(d+"/ok","w").close()
    else: print(s,r.stderr[:300])
def vol():
    r=sp.run(["ffmpeg","-v","error","-i",src,"-map","0:a:0","-ac","1","-ar","8000","-f","s16le","-"],capture_output=True).stdout
    a=np.frombuffer(r,np.int16).astype(float); k=4000; a=a[:len(a)//k*k].reshape(-1,k); db=20*np.log10(np.sqrt((a**2).mean(1))/32768+1e-6)
    open(f"{n}/vol.csv","w").write("\n".join(f"{i/2},{v:.1f}" for i,v in enumerate(db)))
with TP(N) as ex:
    f=ex.submit(vol); list(ex.map(tr,starts)); f.result()
def ocr(s):
    d=os.path.abspath(f"{n}/c{s:05d}")
    sp.run(["powershell","-NoProfile","-ExecutionPolicy","Bypass","-File",os.path.abspath("ocr.ps1"),"-dir",d,"-sal",d+"\\ocr.txt"],check=True)
with TP(N) as ex: list(ex.map(ocr,starts))
out=[];im=[]
for s in starts:
    for l in open(f"{n}/c{s:05d}/ocr.txt",encoding="utf-8"):
        k,t=l.rstrip("\n").split("\t",1); out.append((s+2*(int(k[2:])-1),t))
    im+=[(s+2*(int(os.path.basename(p)[2:7])-1),p) for p in sorted(glob.glob(f"{n}/c{s:05d}/t_*.jpg"))]
open(f"{n}/sub.tsv","w",encoding="utf-8").write("\n".join(f"{a}\t{b}" for a,b in out))
im=im[::2]; F=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",22); C=6*6
for h in range(0,len(im),C):
    H=Image.new("RGB",(6*320,6*180))
    for j,(t,p) in enumerate(im[h:h+C]):
        x=Image.open(p).resize((320,180)); g=ImageDraw.Draw(x); g.rectangle((0,0,70,26),fill=0); g.text((4,1),str(t),font=F,fill="yellow"); H.paste(x,(j%6*320,j//6*180))
    H.save(f"{n}/hoja_{h//C:03d}.jpg",quality=80)
print(n,"dur",D,"imagenes",len(im),"subs",len(out),"hojas",-(-len(im)//C))
