# Por fotograma a 4 fps (320x180): fracción de píxeles de bola de fuego (amarillo-blanco muy brillante)
# y de letras "BOOM" (amarillo-naranja saturado), más brillo de la franja de abajo (aviso REAPARICIÓN)
import numpy as np, subprocess, glob, sys, cv2
g=sys.argv[1]; D='/tmp/claude-0/s/305599892752/scratchpad/vod13'; v=glob.glob(f'{D}/{g}_*.mkv')[0]
W,H=320,180
p=subprocess.Popen(['ffmpeg','-v','error','-i',v,'-vf',f'fps=4,scale={W}:{H}','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
out=[]
while True:
    b=p.stdout.read(W*H*3)
    if len(b)<W*H*3: break
    f=np.frombuffer(b,np.uint8).reshape(H,W,3); hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
    h,s,vv=hsv[...,0],hsv[...,1],hsv[...,2]
    zona=np.ones((H,W),bool); zona[:14]=0; zona[:,270:]=False  # sin marcador ni feed
    fuego=((h>=10)&(h<=35)&(s>40)&(s<200)&(vv>235)&zona)
    letras=((h>=15)&(h<=32)&(s>170)&(vv>200)&zona)
    n,l,st,ce=cv2.connectedComponentsWithStats(fuego.astype(np.uint8))
    mayor=int(st[1:,4].max()) if n>1 else 0
    out.append((float(fuego.mean()),float(letras.mean()),mayor))
np.save(f'{D}/{g}/boom.npy',np.array(out,np.float32)); print(g,len(out))
