"""Sonido del canal. from sonido import *; empieza(END); ...eventos...; termina(X,T,OP)"""
import numpy as np,soundfile as sf,scipy.signal as S
sr=48000;rng=np.random.default_rng(8);N=0;F=V=None
def empieza(END):
    global N,F,V;N=int(END*sr);F=np.zeros(N);V=np.zeros(N)
def add(b,x,t,g=1):
    b={"F":F,"V":V}.get(b,b) if isinstance(b,str) else b
    i=int(t*sr)
    if i<0 or i>=N:return
    x=x[:N-i];b[i:i+len(x)]+=g*x
tt=lambda d:np.arange(int(d*sr))/sr
bp=lambda x,a,b,o=2:S.sosfilt(S.butter(o,[a,b],'band',fs=sr,output='sos'),x);lp=lambda x,f,o=4:S.sosfilt(S.butter(o,f,fs=sr,output='sos'),x);hp=lambda x,f:S.sosfilt(S.butter(2,f,'high',fs=sr,output='sos'),x)
def rev(d,s=1):x=tt(d);return rng.standard_normal(len(x))*np.exp(-x*6.9/d)*s
IR=lp(rev(2.2),3200)[:];IR/=np.sqrt(np.sum(IR**2));wet=lambda x,g:np.r_[x,np.zeros(len(IR)-1)]+g*S.fftconvolve(x,IR)
def buzz(t,d=.42,g=.33):x=tt(d);y=(np.sign(np.sin(2*np.pi*158*x))*.5+np.sin(2*np.pi*79*x)+.4*rng.standard_normal(len(x)));add("F",lp(y,900)*np.minimum(1,x*50)*np.minimum(1,(d-x)*30),t,g)
def msg(t,g=.16):
    for i,f in enumerate((740,988)):x=tt(.5);add("F",wet(np.sin(2*np.pi*f*x)*np.exp(-x*13),.25)[:sr],t+i*.085,g)
def tick(t,g=.10):x=tt(.03);add("F",bp(rng.standard_normal(len(x)),1500,5000)*np.exp(-x*190),t,g)
def sub(t,g=.75,f0=62,d=2.2):x=tt(d);add("F",np.sin(2*np.pi*np.cumsum(f0*np.exp(-x*.7))/sr)*np.exp(-x*2.1)*np.minimum(1,x*90),t,g)
def riser(t1,d=1.6,g=.2):x=tt(d);y=bp(rng.standard_normal(len(x)),180,1600);add("F",y*(x/d)**3,t1-d,g);y=sum(np.sin(2*np.pi*f*(1+.03*x/d)*x) for f in(311,329.6,466,494));add("F",y*(x/d)**3,t1-d,g*.13)
def creak(t,d,g=.16):
    x=tt(d);f=np.cumsum(np.interp(x,[0,d*.3,d*.7,d],[38,74,52,30])*(1+.25*lp(rng.standard_normal(len(x)),6)*8)/sr);p=(np.diff(np.floor(f),prepend=0)>0).astype(float);y=sum(bp(p,a,a*1.12)*w for a,w in((520,1),(890,.8),(1430,.6),(2300,.35)));y/=np.abs(y).max()+1e-9;add("F",wet(y*np.sin(np.pi*x/d)**.6,.35)[:len(x)+sr],t,g)
def linea(a,b):add("F",bp(rng.standard_normal(int((b-a)*sr)),400,3000)*.007,a)
def click(t,g=.35):x=tt(.05);add("F",hp(rng.standard_normal(len(x))*np.exp(-x*160),900)+np.sin(2*np.pi*210*x)*np.exp(-x*90)*.8,t,g)
def llaves(t,g=.12):
    for i in range(16):
        f=rng.uniform(2300,6800);x=tt(.4);add("F",(np.sin(2*np.pi*f*x)+.5*np.sin(2*np.pi*f*1.51*x))*np.exp(-x*rng.uniform(14,34)),t+rng.uniform(0,.75),g*rng.uniform(.3,1))
def golpes(t,g=.55):
    for i in range(3):x=tt(.3);add("F",wet(np.sin(2*np.pi*np.cumsum(95*np.exp(-x*9))/sr)*np.exp(-x*22)+.25*lp(rng.standard_normal(len(x)),900)*np.exp(-x*60),.3)[:sr],t+i*.27,g)
def pasos(t,n=9,d=.17,g=.42):
    """alguien que corre por la casa: golpes sordos que se acercan"""
    for i in range(n):x=tt(.22);add("F",wet((np.sin(2*np.pi*np.cumsum((88+9*(i%2))*np.exp(-x*8))/sr)*np.exp(-x*26)+.3*lp(rng.standard_normal(len(x)),700)*np.exp(-x*70)),.3)[:sr],t+i*d+rng.uniform(-.012,.012),g*(.35+.65*(i+1)/n))
def campanada(t,g=.42,f0=196):
    """campana de reloj antiguo"""
    x=tt(3.2);add("F",wet(sum(a*np.sin(2*np.pi*f0*k*x)*np.exp(-x*q) for k,a,q in((.5,.5,1.1),(1,1,1.5),(1.19,.55,2.0),(2.0,.45,2.8),(2.74,.3,4),(4.1,.16,7)))*np.minimum(1,x*900),.2)[:int(3.6*sr)],t,g*.5)
def ding(t,g=.2):
    """aviso del ascensor"""
    for i,f in enumerate((880,659)):x=tt(1.0);add("F",wet((np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x))*np.exp(-x*5),.2)[:sr],t+i*.28,g)
def gota(t,g=.3):x=tt(.16);add("F",wet(np.sin(2*np.pi*np.cumsum(700+900*(x/.16)**2)/sr)*np.exp(-x*30),.4)[:sr],t,g)
def ola(t,g=.30):x=tt(3.0);add("F",lp(rng.standard_normal(len(x)),1100)*np.sin(np.pi*x/3.0)**2,t,g)
def motor(t,d=2.6,g=.22):x=tt(d);add("F",(np.sin(2*np.pi*73*x+.6*np.sin(2*np.pi*5*x))+.5*np.sin(2*np.pi*146*x)+.5*lp(rng.standard_normal(len(x)),350))*np.sin(np.pi*x/d)**.5,t,g)
def fuegos(t,g=.32):
    for i in range(4):x=tt(.7);add("F",lp(rng.standard_normal(len(x)),420+130*i)*np.exp(-x*9),t+i*.33+rng.uniform(0,.1),g)
def grunido(t,d=2.5,g=.34):
    """perro que gruñe bajo"""
    x=tt(d);f=58+9*np.sin(2*np.pi*.6*x+1)+5*lp(rng.standard_normal(len(x)),5)*6;y=S.sawtooth(2*np.pi*np.cumsum(f)/sr)+.55*lp(rng.standard_normal(len(x)),1400);am=.35+.65*np.maximum(0,np.sin(2*np.pi*np.cumsum(24+3*np.sin(2*np.pi*1.3*x))/sr))**.7
    y=y*am;y=bp(y,90,420)+.75*bp(y,520,980)+.30*bp(y,1500,2400);y/=np.abs(y).max();add("F",wet(y*np.minimum(1,x*4)*np.minimum(1,(d-x)*2.5),.12)[:len(x)+sr//2],t,g)
def ring(t,g=.13,n=2):
    """móvil que suena"""
    for k in range(n):
        for i,f in enumerate((784,988,1175,988,784,988)):x=tt(.30);add("F",wet((np.sin(2*np.pi*f*x)+.35*np.sin(4*np.pi*f*x)+.12*np.sin(6*np.pi*f*x))*np.exp(-x*9)*np.minimum(1,x*400),.10)[:int(.6*sr)],t+k*1.05+i*.13,g)
def dospasos(t,d=2.6,g0=.22,g1=.42,v=.46):
    """pasos propios (tacón) y, a destiempo, los de otro, cada vez más cerca"""
    k=0
    while k*v<d:
        u=k*v/d;x=tt(.10);add("F",wet((bp(rng.standard_normal(len(x)),900,2600)*np.exp(-x*85)+.6*np.sin(2*np.pi*170*x)*np.exp(-x*60)),.16)[:sr//2],t+k*v,.17)
        x=tt(.20);add("F",wet((np.sin(2*np.pi*np.cumsum(92*np.exp(-x*8))/sr)*np.exp(-x*24)+.35*lp(rng.standard_normal(len(x)),800)*np.exp(-x*60)),.34)[:sr],t+k*v+.21,g0+(g1-g0)*u);k+=1
def plic(t,g=.20):
    """una pieza de plástico que cae"""
    for q,a in((0,1),(.11,.55),(.18,.3)):x=tt(.05);add("F",wet(bp(rng.standard_normal(len(x)),2600,7000)*np.exp(-x*150)+.4*np.sin(2*np.pi*3100*x)*np.exp(-x*140),.2)[:sr//3],t+q,g*a)
def timbre(t,g=.16):
    """campanilla de una tienda"""
    for i,f in enumerate((1568,1245)):x=tt(.9);add("F",wet((np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2.76*x))*np.exp(-x*6),.2)[:sr],t+i*.16,g)
def temblor(x,f=5.6,p=.022):
    """la voz tiembla, como si llorara"""
    n=np.arange(len(x));return np.interp(n+p*sr/(2*np.pi*f)*(1+np.sin(2*np.pi*f*n/sr)),n,x)*(1-.22*(.5+.5*np.sin(2*np.pi*f*n/sr+1)))
def maquina(x,f=62):
    """la voz se va volviendo de máquina hacia el final"""
    n=np.arange(len(x));u=np.clip((n/len(n)-.35)/.45,0,1)**1.3;q=int(sr*.012);h=x[(n//q)*q];return x*(1-u)+u*(.75*x*np.sign(np.sin(2*np.pi*f*n/sr))+.35*h)
def latido(a,b,g0=.2,g1=.42,bpm=62):
    t=a
    while t<b:
        g=g0+(g1-g0)*(t-a)/(b-a)
        for o,q in((0,1),(.24,.65)):x=tt(.22);add("F",np.sin(2*np.pi*np.cumsum(58*np.exp(-x*5))/sr)*np.exp(-x*17),t+o,g*q)
        bpm=min(104,bpm*1.028);t+=60/bpm
def termina(X,T,OP,corte=None,pts=((0,.7),(1,1.3)),out="mix.wav",mus=None,gm=.17):
    for k,x in X.items():
        a=T[k][0]
        if k in OP:
            y=bp(x,330,3300,4);y=np.tanh(y/np.abs(y).max()*2.2)*.42;add("V",y,a)
        else:
            y=hp(x,70);y=y+.35*lp(y,220);y/=np.abs(y).max();y=np.tanh(y*1.5)*.5;add("V",wet(y,.045)[:len(y)+sr],a)
    x=np.arange(N)/sr;dr=sum(S.sawtooth(2*np.pi*f*x+p)*(.6+.4*np.sin(2*np.pi*r*x+p)) for f,p,r in((41.2,0,.07),(41.5,1,.05),(61.9,2,.09),(82.7,3,.04),(87.3,1.5,.06)));dr=lp(dr,190);dr/=np.abs(dr).max();ai=lp(hp(rng.standard_normal(N),90),700);ai/=np.abs(ai).max();cut=np.ones(N)
    if corte:cut[int(corte*sr):]=.05
    iv=np.interp(x/x[-1],[p[0] for p in pts],[p[1] for p in pts]);B=(dr*.13*iv+ai*.05)*cut;f=int(.08*sr);B[:f]*=np.linspace(0,1,f);
    if mus is not None:
        m=np.zeros(N);m[:min(N,len(mus))]=mus[:N];e=lp(np.abs(V),4,2);e=np.clip(e/(e.max()+1e-9)*2.2,0,1);Mu=m*gm*(1-.45*e)
    else:Mu=0
    Y=V+F*.62+B+Mu;Y[-2400:]*=np.linspace(1,0,2400);sf.write(out,np.tanh(Y*1.05),sr)
