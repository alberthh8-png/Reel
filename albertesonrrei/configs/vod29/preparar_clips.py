"""Escribe clips/cfg_*.json de los clips del directo del 29 dic elegidos por Albert (30 dic). Uso: python preparar_clips.py palabras.json
Luego, uno a uno: python montar.py clips/cfg_XX.json --src VIDEO.mkv --palabras palabras.json --trabajo DIR"""
import json, os, sys
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "clips") + "/"
def G(n,**k):
    json.dump(k,open(D+f"cfg_{n}.json","w",encoding="utf8"),ensure_ascii=False,indent=1)
G("07",nombre="07_amigo_ve_el_futuro",trozos=[[5831.73,5857.05]],graves=[[5851.10,5854.04,"vortice"]],
  silencio=[[5839.92,5840.42]],cambios={"5839.96":""},musica_db=-14,
  camino=[[5836.9,964,540,1],[5837.4,900,560,1.15],[5838.2,964,540,1],[5839.5,964,540,1],[5840.3,912,480,1.15],[5841.0,912,480,1.15],[5841.35,964,540,1],[5849.3,964,540,1],[5850.2,980,540,1.12],[5851.0,964,540,1]],
  reac=[[5845.4,2.4],[5854.3,2.7]],
  memes=[dict(s=5841.35,dur=1.05,img="05_gato_huh.mp4",ss=0.35,w=760,y=1205,snd="11_vine_boom.mp3",snd_dur=1.2,db=1)],
  vista=[5832.5,5837.5,5840.7,5841.8,5846.5,5852.5,5856.3])
G("08",tiempos={"10504.96":[10507.25,10507.68]},nombre="08_tenia_que_ser_su_coche",trozos=[[10499.3,10526.3]],graves=[[10517.93,10520.02,"aplastar"]],musica_db=-14,
  camino=[[10505.9,964,540,1],[10506.35,950,560,1.18],[10507.0,950,560,1.18],[10507.4,964,540,1],[10508.6,964,540,1],[10509.1,980,480,1.45],[10510.9,980,480,1.45],[10511.5,964,540,1]],
  lupas=[dict(s=10502.4,hasta=10508.3,box=[1500,680,1830,960],x=40,y=322,w=360)],sacudida=[10506.42],
  reac=[[10512.2,3.6],[10523.0,3.3]],
  memes=[dict(s=10509.8,dur=1.1,img="02_willem_dafoe.mp4",ss=0.9,w=840,y=1195,snd="11_vine_boom.mp3",snd_dur=1.2,db=1)],
  vista=[10501,10504.6,10506.5,10508.2,10509.6,10510.4,10513.5,10519])
G("29",nombre="29_la_senora_no_ha_volado",trozos=[[12773.4,12782.0],[12783.5,12800.0],[12836.8,12843.0]],graves=[[12779.38,12780.75,"bulto"]],musica_db=-14,
  brillo=1.85,
  camino=[[12774.9,964,540,1],[12775.4,860,700,1.35],[12777.6,880,720,1.35],[12778.2,1000,720,1.35],[12778.8,1090,720,1.35],[12779.4,1000,600,1.1],
          [12783.5,1000,430,1.5],[12788.6,1000,430,1.5],[12789.6,964,432,1.25],[12792.5,964,432,1.25],[12793.2,960,440,1.4],[12794.6,900,440,1.4],[12800,900,440,1.4],
          [12836.8,930,430,1.3],[12838.5,960,430,1.3],[12843,980,430,1.3]],
  reac=[[12786.7,2.6]],
  memes=[dict(s=12780.8,dur=1.15,img="04_kurt_angle.mp4",ss=1.2,w=800,y=1090,snd="11_vine_boom.mp3",snd_dur=1.2,db=1),dict(s=12785.05,dur=1.2,snd="12_fahhh.mp3",snd_dur=1.2,db=-3)],
  vista=[12774.2,12775.6,12776.8,12777.9,12778.5,12779.9,12781.3,12785,12787,12794,12797,12837.3,12840])

P=[w for w in json.load(open(sys.argv[1], encoding="utf8")) if w['tipo']=='word']
def g(a,b,ef):
    k=[i for i,w in enumerate(P) if a-.03<=w['t']<=b]
    i,j=k[0],k[-1]; sig=P[j+1]['t'] if j+1<len(P) else 1e9
    print(ef,' '.join(P[n]['p'] for n in k),P[i]['t'],P[j]['f'])
    return [round(max(P[i]['t']-.05,P[i-1]['f']),2),round(min(P[j]['f']+.15,sig-.02),2),ef]
import re
def pals(a,b,de,a_):
    return {str(w['t']):re.sub(de,a_,w['p'],flags=re.I) for w in P if a<w['t']<b and re.search(de,w['p'],re.I)}
BOOM=dict(snd="11_vine_boom.mp3",snd_dur=1.2,db=1)
BURRO=dict(img="03_burro_shrek.mp4",ss=1.0,crop="540:500:208:130",w=520,y=1140)
KURT=dict(img="04_kurt_angle.mp4",ss=1.2,w=700,y=1130)
HUH=dict(img="05_gato_huh.mp4",ss=.35,w=760,y=1205)
INCR=dict(img="01_mr_increible.mp4",ss=34.0,crop="730:720",w=560,y=1100)
LLORA=dict(img="08_gato_llorando.mp4",ss=1.5,croma=True,w=900,y=1150)
VEL=lambda a,b:dict(s=a,hasta=b,box=[1500,680,1830,960],x=40,y=322,w=360)
PUESTO=lambda a,b:dict(s=a,hasta=b,box=[70,85,205,190],x=40,y=322,w=320)
C=[964,540,1]
G("01",nombre="01_fake_de_salvada",trozos=[[3270.6,3289.2]],graves=[g(3286.1,3287.3,"bulto")],musica_db=-14,
  camino=[[3276.0,*C],[3276.6,964,520,1.15],[3277.6,964,520,1.15],[3278.2,*C]],reac=[[3282.2,2.5]],
  memes=[dict(s=3281.0,dur=1.1,**BURRO,**BOOM)],vista=[3274.2,3277.2,3280.6,3281.4,3283.5,3286.8,3288.6])
G("06",cambios=pals(6439,6464,"feints","fakes"),nombre="06_cuatro_fakes",trozos=[[6439.0,6463.6]],graves=[g(6452.3,6453.4,"aplastar")],musica_db=-14,
  reac=[[6443.6,1.6],[6458.9,4.3]],memes=[dict(s=6450.0,dur=1.2,**BURRO,snd="03_burro_shrek.mp4",snd_ss=.4,snd_dur=1.4,db=-1)],
  vista=[6442.6,6444.2,6449.0,6450.6,6452.9,6457.8,6460])
G("11",nombre="11_manqueada_de_siempre",trozos=[[12219.35,12228.1],[12268.5,12272.35],[12275.7,12284.65]],graves=[g(12280.6,12282.4,"vortice")],musica_db=-14,
  camino=[[12223.4,*C],[12224.0,930,500,1.3],[12226.6,930,500,1.3],[12227.2,*C]],
  memes=[dict(s=12227.45,dur=.6,snd="05_gato_huh.mp4",snd_ss=.2,snd_dur=.7,db=0),dict(s=12282.85,dur=.95,**LLORA,**BOOM)],
  vista=[12221.5,12224.6,12226.5,12270.5,12276.5,12281.5,12283.2,12284.3])
G("12",nombre="12_llegar_a_250",trozos=[[10387.5,10404.0],[10608.0,10621.0]],graves=[g(10400.0,10402.1,"aplastar")],musica_db=-14,
  lupas=[VEL(10387.5,10399.8),VEL(10608.0,10618.2)],reac=[[10402.6,1.4],[10619.3,1.7]],sacudida=[10399.0,10617.3],
  memes=[dict(s=10617.4,dur=1.5,snd="12_fahhh.mp3",snd_dur=1.6,db=0)],vista=[10389.5,10398.2,10399.5,10401.5,10609.5,10613.5,10617.6,10620])
G("13",nombre="13_media_hora_de_diferencia",trozos=[[3032.88,3053.8],[4775.25,4791.8]],graves=[g(4790.2,4791.6,"bulto")],musica_db=-19,
  reac=[[3043.0,2.2],[3050.4,3.3],[4777.0,2.5],[4782.4,2.5]],memes=[dict(s=4776.6,dur=1.1,**INCR,**BOOM)],
  vista=[3036.5,3040.4,3043.5,3052.2,4775.8,4777.1,4783,4791])
G("16",nombre="16_estaba_planeado",trozos=[[6345.0,6357.9],[6362.5,6377.0]],graves=[g(6371.8,6372.2,"vortice")],musica_db=-14,
  silencio=[[6351.10,6351.76],[6352.04,6352.74],[6353.88,6354.62]],reac=[[6369.0,2.5],[6374.6,2.2]],
  camino=[[6363.6,*C],[6364.6,964,500,1.2],[6366.6,964,500,1.2],[6367.2,*C]],memes=[dict(s=6373.0,dur=1.1,**BURRO,**BOOM)],
  vista=[6347.5,6352,6356.5,6365.2,6367,6372.1,6373.5,6376])
G("17",cambios=pals(1696,1721,"Teque","Fake"),nombre="17_el_segundo_fake",trozos=[[1696.55,1720.1]],graves=[g(1714.5,1715.7,"bulto")],musica_db=-14,
  camino=[[1707.0,*C],[1707.6,964,560,1.18],[1709.2,964,560,1.18],[1709.8,*C]],reac=[[1709.8,1.6],[1716.0,2.2]],
  memes=[dict(s=1712.5,dur=.95,**BURRO,**BOOM)],vista=[1699.9,1704.9,1706.5,1708.6,1711,1712.9,1715,1719.5])
G("18",nombre="18_soy_la_peste",trozos=[[8114.8,8145.2]],graves=[g(8125.8,8127.2,"aplastar")],musica_db=-14,silencio=[[8115.83,8116.40]],
  reac=[[8122.4,2.0],[8130.4,3.0],[8140.8,2.0]],memes=[dict(s=8144.3,dur=.88,**INCR,**BOOM)],vista=[8116,8120.6,8121.3,8126.6,8131.8,8138,8143.5,8144.8])
G("19_20",nombre="19_20_de_ultimo_a_adelantar",trozos=[[11678.5,11692.95],[11315.5,11321.4],[11328.5,11334.95],[11342.3,11346.3],[11353.3,11355.3]],
  graves=[g(11688.4,11689.8,"vortice")],musica_db=-14,musica_por_trozos=True,silencio=[[11346.0,11356]],sin_sub=[[11346.0,11356]],
  lupas=[PUESTO(11678.5,11691),PUESTO(11315.5,11321.4),PUESTO(11328.5,11334.95),PUESTO(11342.3,11345.9),dict(s=11353.3,hasta=11355.4,box=[880,140,1900,430],x=40,y=700,w=1000)],sacudida=[11684.0],reac=[[11689.9,2.6]],
  camino=[[11315.0,*C],[11346.3,*C],[11346.4,900,780,1.8],[11356,900,780,1.8],[11600,*C]],
  memes=[dict(s=11684.0,dur=1.2,**BOOM)],vista=[11680,11683.5,11685,11689.2,11317,11320,11333.9,11344.5,11354])
G("21",nombre="21_ni_de_casco",trozos=[[12474.0,12485.2],[12486.5,12493.8]],graves=[g(12490.9,12492.4,"vortice")],musica_db=-14,brillo=1.45,
  camino=[[12474,*C],[12479.5,*C],[12483,900,500,1.3],[12488,900,500,1.3],[12489,964,540,1.1],[12493.8,964,540,1.1]],reac=[[12484.0,1.2]],
  memes=[dict(s=12492.85,dur=.92,**KURT,**BOOM)],vista=[12475.5,12478,12481.5,12484.3,12489.2,12490.3,12491.8,12493.3])
G("22",nombre="22_pique_con_clio",trozos=[[12141.0,12159.05]],graves=[g(12158.1,12158.9,"bulto")],musica_db=-14,
  lupas=[PUESTO(12141.0,12158.1)],sacudida=[12144.0,12155.4],
  memes=[dict(s=12144.0,dur=1.2,**BOOM)],vista=[12142.5,12144.2,12146.5,12149.5,12152.6,12155.5,12157.5,12158.8])
G("23",nombre="23_regalo_de_navidad",trozos=[[1013.6,1030.9]],graves=[g(1029.4,1030.7,"vortice")],musica_db=-14,
  camino=[[1018.4,*C],[1019.0,964,560,1.2],[1021.4,964,560,1.2],[1022.0,*C]],reac=[[1025.0,2.8]],
  memes=[dict(s=1023.2,dur=1.1,**KURT,**BOOM)],vista=[1015.1,1019.1,1021.1,1023.7,1026.5,1028.5,1030.1])
G("24",nombre="24_nivel_basura_tres",trozos=[[4751.6,4791.8]],graves=[g(4790.2,4791.6,"aplastar")],musica_db=-19,silencio=[[4766.99,4767.75]],
  camino=[[4758.0,*C],[4758.8,964,520,1.15],[4759.8,964,520,1.15],[4760.4,*C]],reac=[[4775.2,3.0],[4781.6,2.2]],
  memes=[dict(s=4784.0,dur=.95,**KURT,**BOOM)],vista=[4752.5,4759.1,4764,4767.4,4771.1,4777,4784.4,4791])
G("26",nombre="26_drift_de_espaldas",trozos=[[11551.0,11584.0]],graves=[g(11581.2,11582.05,"bulto")],musica_db=-14,
  camino=[[11554.8,*C],[11555.6,1000,500,1.35],[11558.6,1000,500,1.35],[11559.4,*C],[11571.0,*C],[11571.8,1050,520,1.25],[11574.2,1050,520,1.25],[11575,*C]],
  reac=[[11560.9,3.0],[11575.0,4.0]],memes=[dict(s=11554.0,dur=1.0,**HUH,**BOOM)],vista=[11551.5,11554.5,11557,11562.5,11567.5,11572.5,11577,11581.9])
G("27",nombre="27_en_la_primera_curva",trozos=[[10951.3,10969.8]],graves=[g(10968.3,10969.6,"bulto")],musica_db=-14,
  lupas=[PUESTO(10951.3,10967.9)],sacudida=[10960.6],reac=[[10957.8,2.2],[10964.9,2.4]],
  memes=[dict(s=10960.9,dur=1.5,snd="12_fahhh.mp3",snd_dur=1.6,db=-2)],vista=[10952.8,10956,10959.6,10960.8,10962.5,10966.5,10969])
G("salvada",nombre="salvada_epica",trozos=[[8354.85,8374.85]],graves=[g(8366.4,8368.0,"vortice")],musica_db=-14,
  silencio=[[8361.3,8364.95]],sin_sub=[[8361.3,8364.95]],
  camino=[[8362.6,*C],[8363.2,965,500,1.45],[8364.7,965,500,1.45],[8365.2,*C]],reac=[[8372.8,2.0]],
  memes=[dict(s=8365.0,dur=.95,**HUH,**BOOM)],vista=[8356.4,8358.8,8359.6,8361.2,8363.6,8364.4,8365.5,8367.5,8371])
