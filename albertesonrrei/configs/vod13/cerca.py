import numpy as np, subprocess, glob, sys, cv2, json
g=sys.argv[1]; D=f'/tmp/claude-0/s/305599892752/scratchpad/vod13/{g}'; v=glob.glob(D+'_*.mkv')[0]
cand=np.load(f'{D}/cand.npy')/10.0
goles=[int(l.split()[0]) for l in open(f'{D}/goles.txt')]
cand=[t for t in cand if not any(-1<=t-gl<=12 for gl in goles)]
def bola(im):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    m=((hsv[...,1]<70)&(hsv[...,2]>80)).astype(np.uint8)*255
    m[:25]=0; m[235:]=0; m[:, :15]=0; m[:,465:]=0
    m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
    cs,_=cv2.findContours(m,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_SIMPLE); best=None
    for c in cs:
        a=cv2.contourArea(c)
        if a<60: continue
        (x,y),r=cv2.minEnclosingCircle(c)
        if a/(np.pi*r*r)>0.6 and (best is None or r>best[2]): best=(x,y,r)
    return best
def coche(im):
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    m=(((hsv[...,0]<8)|(hsv[...,0]>170))&(hsv[...,1]>140)&(hsv[...,2]>70)).astype(np.uint8)
    m[:60]=0; m[240:]=0; m[:, :100]=0; m[:,380:]=0
    n,l,st,ce=cv2.connectedComponentsWithStats(m)
    if n<2: return None
    i=1+np.argmax(st[1:,4]); 
    if st[i,4]<150: return None
    return (ce[i][0],ce[i][1],np.sqrt(st[i,4]))
res=[]
for t in cand:
    out=subprocess.run(['ffmpeg','-v','error','-ss',f'{t-1.6:.2f}','-i',v,'-t','1.4','-vf','fps=10,scale=480:270','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
    fr=np.frombuffer(out,np.uint8); n=len(fr)//(480*270*3); fr=fr[:n*480*270*3].reshape(n,270,480,3)
    best=99; br=0
    for f in fr:
        b=bola(f); c=coche(f)
        if b and c and b[2]>=7:
            d=np.hypot(b[0]-c[0],b[1]-c[1])/(b[2]+c[2]*0.6)
            if d<best: best=d; br=b[2]
    res.append((float(t),float(best),float(br)))
json.dump(res,open(f'{D}/cerca.json','w')); print(g,len(res),sorted(res,key=lambda x:x[1])[:30])
