from nv import *
import subprocess,os
from asr2 import asr as fino
nz=lambda s:re.sub(r"[^a-záéíóúñü ]","",s.lower()).split()
V=[("A","El narrador",({9:1.35,7:-.35},{9:1}),dict(vel=.93,sem=-.8)),
("B","El roto",({6:1.35,5:-.35},{6:1}),dict(vel=.90,sem=-.6,roto=.55,aire=.10)),
("C","El cercano",({5:.5,9:.5},{5:.5,9:.5}),dict(vel=1.0,sem=-.3)),
("D","El veterano",({6:1.35,5:-.35},{6:1}),dict(vel=.88,sem=-1.6)),
("E","El que duda",({5:.5,6:.5},{5:.5,6:.5}),dict(vel=.97,sem=-1.0)),
("F","El susurro",({9:1.35,1:-.35},{9:1}),dict(vel=.86,sem=-.3,aire=.30,roto=.18))]
guarda([v[2] for v in V],"seis.bin");tts=motor("seis.bin")
E=[("Llamaron a la puerta a las tres y diez.",1,.45),("Era mi padre.",.94,.75),("Lo raro es que mi padre llevaba dos horas sentado a mi lado.",1.0,.55),("Nos miramos. Ninguno de los dos dijo nada.",.95,.6),("¿Y si el de fuera decía la verdad?",.97,.9),("Entonces el de dentro sonrió. Y me dijo: ni se te ocurra abrir.",.95,.3)]
def trata(x,sr,o):
    r=2**(o["sem"]/12);x=librosa.resample(x,orig_sr=sr*r,target_sr=sr);t=np.arange(len(x))/sr
    if o.get("roto"):
        q,vv,_=librosa.pyin(librosa.resample(x,orig_sr=sr,target_sr=16000),fmin=50,fmax=300,sr=16000,frame_length=1024,hop_length=128);tm=np.arange(len(q))*128/16000;ok=~np.isnan(q);F=np.interp(t,tm[ok],q[ok]);G=np.interp(t,tm,S.medfilt(ok.astype(float),7))
        R=np.random.default_rng(2);L=S.sosfiltfilt(S.butter(2,3,fs=sr,output="sos"),R.standard_normal(len(x)));L=np.clip(.55+.45*L/L.std(),0,1);fin=.45+.55*np.linspace(0,1,len(x))**2
        ph=2*np.pi*np.cumsum(F*(1+.012*S.sosfiltfilt(S.butter(2,40,fs=sr,output="sos"),R.standard_normal(len(x)))*4))/sr;x=x*(1-o["roto"]*G*L*fin*(.5+.5*np.sin(ph/2)))
    if o.get("aire"):
        e=np.sqrt(S.sosfiltfilt(S.butter(2,18,fs=sr,output="sos"),x**2).clip(0));n=S.sosfilt(S.butter(2,(1400,7500),"band",fs=sr,output="sos"),np.random.default_rng(5).standard_normal(len(x)));x=x+o["aire"]*e*n*1.1
    return x
for i,(k,n,_,o) in enumerate(V):
    P=[];ok=[]
    for tx,u,p in E:
        b=None
        for _k in range(3):
            y,sr=di(tts,tx,i,o["vel"]*u/2**(o["sem"]/12)*1.0,28);y=trata(y,sr,o);z=np.r_[np.zeros(sr//2),y,np.zeros(sr//2)].astype(np.float32);a=fino(z,sr);r=difflib.SequenceMatcher(None,nz(tx),nz(a)).ratio()
            if b is None or r>b[0]:b=(r,y,a)
            if r>.97:break
        ok.append(round(b[0],2));P+=[b[1]/np.abs(b[1]).max()*.8,np.zeros(int(p*sr))]
    x=np.concatenate(P);m,e=f0(x,sr);sf.write("t.wav",x,sr);fn=f"/home/claude/envio/Voz {k} - {n}.mp3"
    subprocess.run(["ffmpeg","-y","-loglevel","error","-i","t.wav","-af","highpass=f=55,equalizer=f=130:t=q:w=1:g=2.5,equalizer=f=350:t=q:w=1.2:g=-1.5,equalizer=f=3200:t=q:w=1:g=1.5,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=140:makeup=2,loudnorm=I=-15:TP=-1.5","-ar","44100","-b:a","192k",fn],check=True)
    print(k,n,"tono",round(m),"expresion",round(e,1),"seg",round(len(x)/sr,1),"entiende",ok,flush=True)
