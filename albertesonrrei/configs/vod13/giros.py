# Uso: giros.py VIDEO SALIDA.npy : desplazamiento horizontal de la imagen (fondo) entre fotogramas a 10 fps (160x90)
import sys, subprocess, numpy as np, cv2
v,out=sys.argv[1:3]
p=subprocess.Popen(['ffmpeg','-v','error','-i',v,'-vf','fps=10,scale=160:90','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE)
prev=None; dx=[]; win=cv2.createHanningWindow((160,50),cv2.CV_32F)
while True:
    b=p.stdout.read(160*90)
    if len(b)<160*90: break
    f=np.frombuffer(b,np.uint8).reshape(90,160)[5:55].astype(np.float32)
    if prev is not None:
        (x,y),r=cv2.phaseCorrelate(prev,f,win); dx.append((x,r,np.abs(f-prev).mean()))
    else: dx.append((0,0,0))
    prev=f
np.save(out,np.array(dx,np.float32)); print(out,len(dx))
