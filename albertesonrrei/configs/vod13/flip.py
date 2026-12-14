import numpy as np, subprocess, glob, sys, cv2, json
g=sys.argv[1]; v=glob.glob(f'/tmp/claude-0/s/305599892752/scratchpad/vod13/{g}_*.mkv')[0]
D=f'/tmp/claude-0/s/305599892752/scratchpad/vod13/{g}'
cand=np.load(f'{D}/cand.npy')/10.0
goles=[int(l.split()[0]) for l in open(f'{D}/goles.txt')]
cand=[t for t in cand if not any(0<=t-gl<=12 for gl in goles)]
res=[]
for t in cand:
    out=subprocess.run(['ffmpeg','-v','error','-ss',f'{t-1.5:.2f}','-i',v,'-t','1.8','-vf','fps=10,crop=640:480:640:480,scale=160:120','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    fr=np.frombuffer(out,np.uint8)
    n=len(fr)//(160*120*3); fr=fr[:n*160*120*3].reshape(n,120,160,3)
    asp=[]; area=[]
    for f in fr:
        hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
        m=(((hsv[...,0]<8)|(hsv[...,0]>170))&(hsv[...,1]>120)&(hsv[...,2]>60)).astype(np.uint8)
        ys,xs=np.nonzero(m)
        if len(xs)<30: asp.append(np.nan); area.append(0); continue
        asp.append((ys.max()-ys.min()+1)/(xs.max()-xs.min()+1)); area.append(len(xs))
    asp=np.array(asp)
    # flip: el coche visto de lado/girado (ratio alto/ancho cambia mucho) o desaparece de la zona (salta)
    sc=np.nanmax(asp)-np.nanmin(asp) if np.isfinite(asp).any() else 0
    res.append((float(t),float(sc),int(min(area)),int(max(area))))
json.dump(res,open(f'{D}/flip.json','w'))
print(g,len(res))
