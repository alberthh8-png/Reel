"""Mapa del directo de Rocket: hojas 1 img/4 s con la hora, OCR (marcador+reloj arriba, cartel central, chat), volumen."""
import subprocess as sp,os,glob
from concurrent.futures import ThreadPoolExecutor as TP
from PIL import Image,ImageDraw,ImageFont
import numpy as np
V="video.mp4"; D=float(sp.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",V],capture_output=True,text=True).stdout)
P=600; ini=list(range(0,int(D),P)); os.makedirs("m",exist_ok=True); OCR=os.path.abspath("../mapas/ocr.ps1")
def tr(s):
    d=f"m/c{s:05d}"
    if os.path.exists(d+"/ok"): return
    for k in "mcht": os.makedirs(f"{d}/{k}",exist_ok=True)
    fc=("[0:v]fps=1,split=4[a][b][c][e];[a]crop=420:90:430:0,scale=1260:-1[m];[b]crop=760:330:300:60[z];"
        "[c]select='not(mod(n,2))',crop=330:320:0:395,scale=990:-1[h];[e]select='not(mod(n,4))',scale=384:216[t]")
    a=["ffmpeg","-v","error","-y","-threads","2","-ss",str(s),"-t",str(P),"-i",V,"-filter_complex",fc]
    for l,p in (("m","m/s_%05d.png"),("z","c/s_%05d.png"),("h","h/s_%05d.png"),("t","t/t_%05d.jpg")): a+=["-map",f"[{l}]","-fps_mode","passthrough",f"{d}/{p}"]
    r=sp.run(a,capture_output=True,text=True)
    if r.returncode==0: open(d+"/ok","w").close()
    else: print(s,r.stderr[:300])
with TP(5) as ex: list(ex.map(tr,ini))
def ocr(x):
    s,k=x; d=os.path.abspath(f"m/c{s:05d}")
    if not os.path.exists(f"{d}/{k}.txt"): sp.run(["powershell","-NoProfile","-ExecutionPolicy","Bypass","-File",OCR,"-dir",f"{d}\\{k}","-sal",f"{d}\\{k}.txt"],check=True)
with TP(5) as ex: list(ex.map(ocr,[(s,k) for s in ini for k in "mch"]))
for k,paso,n in (("m",1,"marcador"),("c",1,"cartel"),("h",2,"chat")):
    o=[]
    for s in ini:
        for l in open(f"m/c{s:05d}/{k}.txt",encoding="utf-8"):
            a,t=l.rstrip("\n").split("\t",1); o.append(f"{s+paso*(int(a[2:])-1)}\t{t}")
    open(n+".tsv","w",encoding="utf-8").write("\n".join(o))
r=sp.run(["ffmpeg","-v","error","-i",V,"-vn","-ac","1","-ar","8000","-f","s16le","-"],capture_output=True).stdout
a=np.frombuffer(r,np.int16).astype(float); a=a[:len(a)//4000*4000].reshape(-1,4000); db=20*np.log10(np.sqrt((a**2).mean(1))/32768+1e-6)
open("vol.csv","w").write("\n".join(f"{i/2},{v:.1f}" for i,v in enumerate(db)))
im=[(s+4*(int(p[-9:-4])-1),p) for s in ini for p in sorted(glob.glob(f"m/c{s:05d}/t/*.jpg"))]; F=ImageFont.truetype("C:/Windows/Fonts/arialbd.ttf",22)
for h in range(0,len(im),36):
    H=Image.new("RGB",(1920,1080))
    for j,(t,p) in enumerate(im[h:h+36]):
        x=Image.open(p).resize((320,180)); g=ImageDraw.Draw(x); g.rectangle((0,0,70,26),fill=0); g.text((4,1),str(t),font=F,fill="yellow"); H.paste(x,(j%6*320,j//6*180))
    H.save(f"hoja_{h//36:03d}.jpg",quality=80)
print("listo",D,len(im))
