# Vídeo para el fondo del perfil de TikTok (15 dic): ráfaga SIN texto de la base militar de GTA (grabación g3 del 11 dic).
# TikTok deja escoger una franja horizontal (~2,3:1): todo pasa en la banda central 1080x608 (y=656).
# Uso: python3 fondo_tiktok_animado.py CARPETA_GRABACIONES/ salida.mp4
import subprocess, glob, sys
V=sys.argv[1]
src={g:glob.glob(V+g+'_*.mkv')[0] for g in ['g0','g1','g3']}
# (grabación, inicio, duración, gamma, recorte): GTA con zoom central; Rocket recortado por abajo para dejar
# fuera el cartel "¡ANOTÓ…!" del juego (va a ~21-31 % del alto)
GTA='crop=iw/1.2:ih/1.2'; RL='crop=1316:740:302:340'
seg=[('g3',4110.4,2.0,1.2,GTA),('g1',3386.4,2.0,1.0,RL),('g3',3933.6,1.4,0.95,GTA),('g0',554.6,1.9,1.0,RL),
     ('g3',3966.4,1.8,1.2,GTA),('g1',867.6,1.9,1.0,RL),('g3',4425.0,1.8,1.15,GTA),('g0',488.2,1.6,1.0,RL),
     ('g3',4086.4,1.5,1.2,GTA)]
args=['ffmpeg','-v','error','-y']; f=[]; lab=''
for i,(g,t0,d,gam,rec) in enumerate(seg):
    args+=['-ss',str(t0),'-t',str(d),'-i',src[g]]
    f.append(f"[{i}:v]fps=60,eq=gamma={gam}:saturation=1.3:contrast=1.08,{rec},setsar=1,split[a{i}][b{i}];"
             f"[a{i}]scale=-2:1920,crop=1080:1920,boxblur=30:2,eq=brightness=-0.18[bg{i}];"
             f"[b{i}]scale=1080:608:flags=lanczos,zoompan=z='1+0.06*on/({int(d*60)})':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x608:fps=60[fg{i}];"
             f"[bg{i}][fg{i}]overlay=0:656,fade=t=in:st=0:d=0.12:color=white,setsar=1,format=yuv420p[v{i}]")
    lab+=f'[v{i}]'
f.append(lab+f"concat=n={len(seg)}:v=1:a=0,vignette=PI/5[v]")
args+=['-filter_complex',';'.join(f),'-map','[v]','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-r','60','-movflags','+faststart',
       sys.argv[2]]
subprocess.run(args,check=True); print('ok', sum(s[2] for s in seg))
