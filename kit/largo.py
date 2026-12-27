"""Vídeos largos horizontales (1920x1080). Uso: python3 kit/largo.py <id> tiempos|hoja 1,5,9|voces|sonido|video|unir
El guion va en largos/<id>/guion.py; los escenarios, en kit/dibujo_largo.py. «video» se puede repetir si se corta: sigue donde iba."""
import sys,os,json,subprocess
B="/home/claude/canal/";ID=sys.argv[1];M=sys.argv[2];D=f"{B}largos/{ID}/";sys.path[:0]=[B+"kit",D];os.chdir(D)
import numpy as np,cv2,soundfile as sf,scipy.signal as S
import guion as g
if M=="voces":
    from voces import graba
    graba([(l[0],l[2],g.VOCES[l[1]]) for l in g.G if l[2]]+[("z",g.FIN["voz"],g.VOCES["N"])],"vo");sys.exit()
SR=48000;T={};X={};t=.15;PL=[];op={}
def voz(k):
    x,r=sf.read(f"vo/{k}.wav");q=np.gcd(SR,r);x=S.resample_poly(x,SR//q,r//q);h=480;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x),h)]);o=[];run=0
    for i,s in enumerate(e<.02*e.max()):
        run=run+1 if s else 0
        if run<=42:o.append(x[i*h:(i+1)*h])
    return np.concatenate(o)
for l in g.G:
    k,v,tx,des,pl,fx=l[:6];des*=1.25 if tx else 1;op[k]=l[6] if len(l)>6 else {};a=t
    if tx:X[k]=voz(k);t+=len(X[k])/SR
    else:t+=des;des=0
    T[k]=[a,t];PL+=[[0 if not PL else a+q[0]-.08,q] for q in pl];t+=des
FIN=t+g.FIN["tras"];X["z"]=voz("z");T["z"]=[FIN+.45,FIN+.45+len(X["z"])/SR];END=FIN+g.FIN["seg"]
for i,p in enumerate(PL):p.append(PL[i+1][0] if i+1<len(PL) else FIN)
if M=="tiempos":print("FIN",round(FIN,1),"TOTAL",round(END,1),{k:round(v[0],1) for k,v in T.items()});sys.exit()
if M=="sonido":
    import sonido as z,musica as mu
    r=z.rng;tt=z.tt;z.empieza(END);n=lambda d:r.standard_normal(int(d*SR))
    def hueco(t,g_=.8):x=tt(.4);y=np.sin(2*np.pi*np.cumsum(118*np.exp(-x*4))/SR)*np.exp(-x*17)+.5*np.sin(2*np.pi*236*x)*np.exp(-x*30)+.3*z.lp(n(.4),700)*np.exp(-x*45);z.add("F",z.wet(y,.3)[:SR],t,g_)
    def camara(t):
        for o in(0,.09):x=tt(.05);z.add("F",z.bp(n(.05),1200,7000)*np.exp(-x*120),t+o,.35)
    def cinta(t):x=tt(1.5);y=z.bp(n(1.5),1800,7500)*(.4+.6*(np.sin(2*np.pi*26*x)>0))*np.minimum(1,(1.5-x)*6)*np.minimum(1,x*8);z.add("F",y,t,.12);z.click(t+1.5,.3)
    def papel(t):x=tt(.45);z.add("F",z.bp(n(.45),900,6500)*np.sin(np.pi*x/.45)**2*(.5+.5*np.sin(2*np.pi*13*x)),t,.28)
    def frota(t):x=tt(.45);z.add("F",z.bp(n(.45),500,2600)*np.sin(np.pi*x/.45),t,.22);z.add("F",np.sin(2*np.pi*np.cumsum(900+260*np.sin(np.pi*x/.45))/SR)*np.sin(np.pi*x/.45)**3,t,.035)
    def respira(t):
        for k,o in enumerate((0,1.0)):x=tt(.9);z.add("F",z.wet(z.bp(n(.9),350 if k else 700,1400 if k else 2300)*np.sin(np.pi*x/.9)**2,.2)[:SR],t+o,.42)
    def viento(t):x=tt(6);z.add("F",z.bp(n(6),180,700)*(np.sin(np.pi*x/6)**1)*(.6+.4*np.sin(2*np.pi*.4*x)),t,.20)
    def pasos(t):
        for k in range(4):x=tt(.2);z.add("F",z.lp(n(.2),420)*np.exp(-x*38),t+k*.46,.75)
    def gota(t):x=tt(.5);z.add("F",z.wet(np.sin(2*np.pi*np.cumsum(620+900*np.exp(-x*0)*x*3)/SR)*np.exp(-x*26),.5)[:SR],t,.35)
    def ladrillo(t):x=tt(.25);z.add("F",z.lp(n(.25),1500)*np.exp(-x*42)+.6*np.sin(2*np.pi*140*x)*np.exp(-x*36),t,.5)
    def campana(t):
        x=tt(3.2);y=sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*k) for f,a,k in((392,1,1.5),(784,.6,2.2),(932,.45,2.8),(1174,.35,3.4),(196,.5,1.1),(1568,.2,5)));z.add("F",z.wet(y*np.minimum(1,x*300),.35)[:int(3.6*SR)],t,.10)
    def tren(t):
        x=tt(2.6);e=np.sin(np.pi*x/2.6)**1.4;z.add("F",z.lp(n(2.6),420)*e,t,.55)
        for i in range(9):
            for o in(0,.09):q=t+.15+i*.27+o;w=tt(.12);z.add("F",(z.bp(n(.12),200,1500)*np.exp(-w*45)),q,.30*np.sin(np.pi*(i+1)/10))
    def frena(t):x=tt(.9);f=np.cumsum(np.interp(x,[0,.9],[1750,900]))/SR;z.add("F",(np.sin(2*np.pi*f)*.25+z.bp(n(.9),900,3000)*.6)*np.minimum(1,x*20)*np.minimum(1,(.9-x)*6),t,.20)
    def portazo(t):x=tt(.7);z.add("F",z.wet(z.lp(n(.7),900)*np.exp(-x*20)+1.2*np.sin(2*np.pi*np.cumsum(80*np.exp(-x*6))/SR)*np.exp(-x*9),.4)[:SR],t,.9)
    def motor(t):x=tt(5);z.add("F",z.lp(S.sawtooth(2*np.pi*np.cumsum(46+7*np.sin(x*1.3))/SR)+.5*n(5),260)*np.minimum(1,x*2)*np.minimum(1,(5-x)*1.2),t,.30)
    def rasca(t):x=tt(.28);z.add("F",z.bp(n(.28),1500,6000)*np.sin(np.pi*x/.28),t,.22)
    F={"campana":campana,"tren":tren,"frena":frena,"portazo":portazo,"motor":motor,"rasca":rasca,"golpe":lambda t:(z.riser(t,1.0,.13),z.sub(t,.75,64)),"susto":lambda t:(z.riser(t,1.9,.26),z.sub(t,1.05,70)),"golpes":z.golpes,"crujido":lambda t:z.creak(t,1.1,.28),"mensaje":z.msg,"click":z.click,"llaves":z.llaves,"tecla":lambda t:z.tick(t,.2),"tono":lambda t:z.add("F",z.bp(np.sin(2*np.pi*425*tt(.6)),300,3000),t,.09),
       "hueco":hueco,"hueco2":lambda t:hueco(t,1.25),"camara":camara,"cinta":cinta,"papel":papel,"frota":frota,"respira":respira,"viento":viento,"pasos":pasos,"gota":gota,"ladrillo":ladrillo}
    for l in g.G:
        for k,o in l[5]:F[k](max(.02,T[l[0]][0]+o))
        if op[l[0]].get("tel"):z.linea(*T[l[0]])
    for a,b in getattr(g,"LATIDOS",[("g2","g4"),("k4","k8"),("l2","m1"),("p2","p4")]):z.latido(T[a][0],T[b][1]+.5)
    for l in g.G:
        if "elige" in op[l[0]]:
            f=T[l[0]][1]+l[3]*1.25
            for q in(3,2,1):z.tick(f-q,.30)
            z.click(f,.5)
        if "sol" in op[l[0]]:z.msg(T[l[0]][0]+.05,.10)
    MU=np.zeros(int(END*SR)+SR);Q=g.MUSICA
    for i,(k,e,sem,v) in enumerate(Q):
        a=0 if i==0 else T[k][0]-.3;b=T[Q[i+1][0]][0]-.3 if i+1<len(Q) else END;u=i+1==len(Q);d=b-a+(0 if u else 1.2);m=(mu.musica(d,e,sem,FIN-a) if u else mu.musica(d+8,e,sem))[:int(d*SR)]
        f=int(.5*SR);m[:f]*=np.linspace(0,1,f);f=int(1.2*SR)
        if not u:m[-f:]*=np.linspace(1,0,f)
        j=int(a*SR);MU[j:j+len(m)]+=m*v
    z.termina(X,T,[k for k in op if op[k].get("tel")],corte=FIN,mus=MU,gm=.27);subprocess.run('ffmpeg -y -loglevel error -i mix.wav -af acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160,loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 256k a.m4a'.split(),check=True);sys.exit()
import dibujo_largo as DL
if any('elige' in l[-1] for l in g.G if len(l)>6) or getattr(g,'DIBUJOS',0):import dibujo_largo2 as DX
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1920,1080;FB=[f for f in subprocess.run("fc-list | grep Montserrat | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.split("\n") if f and "Italic" not in f][0]
def font(z):f=ImageFont.truetype(FB,z);f.set_variation_by_axes([750]);return f
CH=[]
for l in g.G:
    if not l[2] or op[l[0]].get("nosub"):continue
    c=[];o=[]
    for q in l[2].split():
        c.append(q);s=" ".join(c)
        if q[-1] in ".?:" and len(s)>=9 or len(s)>=30 or(q[-1]=="," and len(s)>=14):o.append(s);c=[]
    if c:
        if o and len(" ".join(c))<8:o[-1]+=" "+" ".join(c)
        else:o.append(" ".join(c))
    w=[len(q)+(6 if q[-1] in ".:?" else 3 if q[-1]=="," else 0) for q in o];w[-1]=max(3,len(o[-1]));a,b=T[l[0]];u=a
    for q,v in zip(o,w):d=(b-a)*v/sum(w);CH.append((u,u+d,q,l[1]!="N"));u+=d
_s={}
def sub(q,otra):
    if (q,otra) not in _s:
        f=font(62);im=Image.new("RGBA",(W,130),(0,0,0,0));sh=im.copy();ImageDraw.Draw(sh).text((W/2,65),q,font=f,fill=(0,0,0,255),anchor="mm",stroke_width=8,stroke_fill=(0,0,0,255));sh=sh.filter(ImageFilter.GaussianBlur(6));im=Image.alpha_composite(Image.alpha_composite(im,sh),sh);ImageDraw.Draw(im).text((W/2,65),q,font=f,fill=(150,232,200,255) if otra else (255,255,255,255),anchor="mm",stroke_width=3,stroke_fill=(0,0,0,255));a=np.array(im);_s[(q,otra)]=(a[...,3:4].astype(np.float32)/255,a[...,2::-1].astype(np.float32))
    return _s[(q,otra)]
E_=lambda a,b,u:a+(b-a)*u;_F=None
def pinta(p,t):
    a,(_,n,pa,c0,c1),b=p;u=min(1,max(0,(t-a)/(b-a)));u=u*u*(3-2*u);return DL.escena(n,pa,t,tuple(E_(x,y,u) for x,y in zip(c0,c1)),t-a)
EL={}
for i,l in enumerate(g.G):
    if "elige" in op[l[0]]:s_=next((m for m in g.G[i+1:i+2] if "sol" in op[m[0]]),None);EL[l[0]]=(*op[l[0]]["elige"],T[l[0]][0],T[l[0]][1]+l[3]*1.25,(T[s_[0]][0],op[s_[0]]["sol"]) if s_ else None)
CO=[T[k][0]-.25 for k in g.CORTES]
def frame(i):
    global _F
    t=i/30
    if t>=FIN:
        if _F is None:_F=pinta(PL[-1],FIN-.04)
        fr=DL.final(t-FIN,g.FIN["A"],g.FIN["B"],_F,quien=g.FIN.get("quien","adri"))
        if END-t<.5:fr=cv2.convertScaleAbs(fr,alpha=max(0,(END-t)/.5))
        return DL.grano(fr,i)
    fr=DL.grano(pinta([p for p in PL if p[0]<=t][-1],t),i).copy()
    for c in CO:
        d=abs(t-c)
        if d<.28:fr=cv2.convertScaleAbs(fr,alpha=d/.28)
    for k,(n_,A_,B_,a,f,d) in EL.items():
        if a+.2<=t<f:return DX.tarjetas(fr,t-a-.2,n_,A_,B_,f-a-.2)
        if d and d[0]<=t<d[0]+2.6:fr=DX.tarjetas(fr,t-d[0],n_,A_,B_,0,d[1])
    for a,b,q,o in CH:
        if a<=t<b+.06:al,co=sub(q,o);y=900;r=fr[y:y+130].astype(np.float32);fr[y:y+130]=(r*(1-al)+co*al).astype(np.uint8);break
    return fr
N=int(END*30)
if M=="hoja":
    r=[cv2.resize(frame(int(float(q)*30)),(480,270),interpolation=cv2.INTER_AREA) for q in sys.argv[3].split(",")]
    while len(r)%4:r.append(r[0]*0)
    cv2.imwrite("hoja.png",np.vstack([np.hstack(r[i:i+4]) for i in range(0,len(r),4)]))
if M=="trozo":
    k=int(sys.argv[3]);o=f"tr/{k:03d}.mp4";os.makedirs("tr",exist_ok=True)
    ff=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 30 -i - -c:v libx264 -crf 18 -preset veryfast -pix_fmt yuv420p -threads 1 {o}.tmp.mp4".split(),stdin=subprocess.PIPE)
    for i in range(k*600,min(N,(k+1)*600)):ff.stdin.write(frame(i).tobytes())
    ff.stdin.close();assert ff.wait()==0;os.replace(o+".tmp.mp4",o)
if M=="video":
    import time;lim=float(sys.argv[3]) if len(sys.argv)>3 else 540;t0=time.time();PE=[k for k in range((N+599)//600) if not os.path.exists(f"tr/{k:03d}.mp4")];act=[]
    while PE or act:
        act=[q for q in act if q.poll() is None]
        if len(act)<2 and PE and time.time()-t0<lim-90:act.append(subprocess.Popen([sys.executable,B+"kit/largo.py",ID,"trozo",str(PE.pop(0))]))
        elif not act:break
        time.sleep(.3)
    print("quedan",len([k for k in range((N+599)//600) if not os.path.exists(f"tr/{k:03d}.mp4")]),round(time.time()-t0),"s")
if M=="unir":
    open("l.txt","w").write("".join(f"file tr/{k:03d}.mp4\n" for k in range((N+599)//600)));subprocess.run("ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i a.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart video.mp4".split(),check=True);print("LISTO",round(END,1),"s")
