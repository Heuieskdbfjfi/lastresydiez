"""Las 5 voces fijas del canal. Uso: from voces import graba
graba([(id,texto,voz),...],carpeta) -> graba, comprueba y guarda en caché."""
import sys,os,re,json,hashlib,difflib;sys.path.insert(0,"/home/claude/canal")
import numpy as np,soundfile as sf
VOCES={9:dict(sid=5,g="h",uso="hombre, tono medio: protagonista joven, historias rápidas"),
11:dict(sid=7,g="h",uso="hombre grave y ágil: historias con ritmo, testigos"),
12:dict(sid=9,g="h",uso="hombre grave y pausado: narrador principal de terror"),
22:dict(sid=1,g="m",uso="mujer, tono claro: protagonista, operadoras, voz al teléfono"),
24:dict(sid=4,g="m",uso="mujer, tono bajo: narradora principal de terror")}
CACHE="/home/claude/canal/kit/cache/";os.makedirs(CACHE,exist_ok=True)
FX={"3":"tres","10":"diez","20":"veinte","6":"sexto","6º":"sexto","2":"dos","15":"quince","40":"cuarenta"}
nz=lambda s:[FX.get(q,q) for q in re.sub(r"[^a-záéíóúñü0-9º ]"," ",s.lower()).split()]
def toma(t,v,vel=.97,tomas=3):
    h=CACHE+hashlib.md5(f"{t}|{v}|{vel}".encode()).hexdigest()
    if os.path.exists(h+".wav"):return *sf.read(h+".wav"),json.load(open(h+".json"))
    from st import say,asr
    b=None
    for k in range(tomas):
        x,sr=say(t,VOCES[v]["sid"],vel,24);i=np.where(np.abs(x)>.012*np.abs(x).max())[0];x=x[max(0,i[0]-900):i[-1]+3000]
        P=np.r_[np.zeros(sr//2),x,np.zeros(sr//2)].astype(np.float32);a=asr(P,sr)
        if difflib.SequenceMatcher(None,nz(t),nz(a)).ratio()<.97:
            from asr2 import asr as fino;a=fino(P,sr)
        r=difflib.SequenceMatcher(None,nz(t),nz(a)).ratio()
        if b is None or r>b[0]:b=(r,x,a)
        if r>.97:break
    x=b[1]/np.abs(b[1]).max()*.85;sf.write(h+".wav",x,sr);m=dict(ok=round(b[0],2),oido=b[2]);json.dump(m,open(h+".json","w"),ensure_ascii=False);return x,sr,m
def graba(L,out,vel=.97):
    os.makedirs(out,exist_ok=True);D={}
    for k,t,v in L:
        x,sr,m=toma(t,v,vel);sf.write(f"{out}/{k}.wav",x,sr);D[k]=round(len(x)/sr,2);print(k,v,D[k],m["ok"],m["oido"] if m["ok"]<.97 else "",flush=True)
    json.dump(D,open(out+"/dur.json","w"));return D
