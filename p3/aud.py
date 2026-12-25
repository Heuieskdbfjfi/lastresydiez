import numpy as np,soundfile as sf,scipy.signal as S
from tl import T,END,X,SR as sr
N=int(END*sr);rng=np.random.default_rng(8);B=np.zeros(N);F=np.zeros(N);V=np.zeros(N)
def add(b,x,t,g=1):
    i=int(t*sr)
    if i<0 or i>=N:return
    x=x[:N-i];b[i:i+len(x)]+=g*x
tt=lambda d:np.arange(int(d*sr))/sr
bp=lambda x,a,b,o=2:S.sosfilt(S.butter(o,[a,b],'band',fs=sr,output='sos'),x);lp=lambda x,f,o=4:S.sosfilt(S.butter(o,f,fs=sr,output='sos'),x);hp=lambda x,f:S.sosfilt(S.butter(2,f,'high',fs=sr,output='sos'),x)
def rev(d,s=1):x=tt(d);return rng.standard_normal(len(x))*np.exp(-x*6.9/d)*s
IR=lp(rev(2.2),3200)[:];IR/=np.sqrt(np.sum(IR**2));wet=lambda x,g:np.r_[x,np.zeros(len(IR)-1)]+g*S.fftconvolve(x,IR)
OP=("j","l2","n","o","p")
for k,x in X.items():
    a=T[k][0]
    if k in OP:
        y=bp(x,330,3300,4);y=np.tanh(y/np.abs(y).max()*2.2)*.42;add(V,y,a)
    else:
        y=hp(x,70);y=y+.35*lp(y,220);y/=np.abs(y).max();y=np.tanh(y*1.5)*.5;add(V,wet(y,.045)[:len(y)+sr],a)
# llamada: ruido de línea
c0,c1=T["i"][1],T["p"][1]
z=bp(rng.standard_normal(int((c1-c0)*sr)),400,3000)*.007;add(F,z,c0)
x=tt(1.15);add(F,bp(np.sin(2*np.pi*425*x),300,3000)*np.minimum(1,(1.15-x)*60)*np.minimum(1,x*60),T["i"][1]+.2,.11)
x=tt(.12);add(F,np.sin(2*np.pi*425*x)*np.exp(-x*20),c1+.35,.12);add(F,np.sin(2*np.pi*425*x)*np.exp(-x*20),c1+.6,.10)
def buzz(t,d=.42,g=.33):x=tt(d);y=(np.sign(np.sin(2*np.pi*158*x))*.5+np.sin(2*np.pi*79*x)+.4*rng.standard_normal(len(x)));add(F,lp(y,900)*np.minimum(1,x*50)*np.minimum(1,(d-x)*30),t,g)
def msg(t,g=.16):
    for i,f in enumerate((740,988)):x=tt(.5);add(F,wet(np.sin(2*np.pi*f*x)*np.exp(-x*13),.25)[:sr],t+i*.085,g)
def tick(t,g=.10):x=tt(.03);add(F,bp(rng.standard_normal(len(x)),1500,5000)*np.exp(-x*190),t,g)
def sub(t,g=.75,f0=62,d=2.2):x=tt(d);add(F,np.sin(2*np.pi*np.cumsum(f0*np.exp(-x*.7))/sr)*np.exp(-x*2.1)*np.minimum(1,x*90),t,g)
def riser(t1,d=1.6,g=.2):x=tt(d);y=bp(rng.standard_normal(len(x)),180,1600);add(F,y*(x/d)**3,t1-d,g);y=sum(np.sin(2*np.pi*f*(1+.03*x/d)*x) for f in(311,329.6,466,494));add(F,y*(x/d)**3,t1-d,g*.13)
buzz(2.55);buzz(3.15,.35);msg(2.5)
sub(.02,.6,55);sub(T["b"][0]-.12,.8);riser(T["b"][0]-.12,1.1,.14)
tq=T["c"][0]+1.55
for i in range(11):tick(tq+i*.086+rng.uniform(-.015,.015))
msg(tq+1.25,.08);r=T["d"][1]+.75;riser(r,1.3,.12);msg(r);buzz(r+.02,.3,.2);sub(r+.02,.7)
sub(T["g"][0]-.1,.3);riser(T["h"][0]-.1,2.4,.26);sub(T["h"][0]-.1,1.0,70)
# respiración / crujidos de madera
def creak(t,d,g=.16):
    x=tt(d);f=np.cumsum(np.interp(x,[0,d*.3,d*.7,d],[38,74,52,30])*(1+.25*lp(rng.standard_normal(len(x)),6)*8)/sr);p=(np.diff(np.floor(f),prepend=0)>0).astype(float);y=sum(bp(p,a,a*1.12)*w for a,w in((520,1),(890,.8),(1430,.6),(2300,.35)));y/=np.abs(y).max()+1e-9;add(F,wet(y*np.sin(np.pi*x/d)**.6,.35)[:len(x)+sr],t,g)
creak(T["h"][1]+.05,.55,.12);creak(T["k"][0]+1.3,.6,.10);creak(T["m"][1]-.1,.8,.14);creak(T["o"][0]+.75,max(1.6,T["p"][0]-T["o"][0]-1.1),.30)
for a in np.arange(T["h"][0],T["p"][0],1):
    pass
t=T["h"][0]+.6;bpm=62
while t<T["p"][1]:
    g=.20+.22*(t-T["h"][0])/(T["p"][1]-T["h"][0])
    for o,q in((0,1),(.24,.65)):x=tt(.22);add(F,np.sin(2*np.pi*np.cumsum(58*np.exp(-x*5))/sr)*np.exp(-x*17),t+o,g*q)
    bpm=min(104,bpm*1.028);t+=60/bpm
riser(T["o"][0],1.0,.16);sub(T["o"][0]-.05,.7);riser(T["p"][0]-.12,1.8,.24);sub(T["p"][0]-.12,.9,66);riser(T["p"][1]+.55,2.6,.36)
t3=T["p"][1]+1.0;buzz(t3,.5,.42);msg(t3);sub(t3+.05,.9);sub(END-.75,1.2,48,1)
# atmósfera
x=np.arange(N)/sr;dr=sum(S.sawtooth(2*np.pi*f*x+p)*(.6+.4*np.sin(2*np.pi*r*x+p)) for f,p,r in((41.2,0,.07),(41.5,1,.05),(61.9,2,.09),(82.7,3,.04),(87.3,1.5,.06)));dr=lp(dr,190);dr/=np.abs(dr).max()
ai=lp(hp(rng.standard_normal(N),90),700);ai/=np.abs(ai).max()
cut=np.ones(N);a=int((T["p"][1]+.55)*sr);cut[a:]=.05
iv=np.interp(x,[0,T["h"][0],T["o"][0],T["p"][1]],[.6,.8,1.0,1.35]);B=(dr*.13*iv+ai*.05)*cut
f=int(.08*sr);B[:f]*=np.linspace(0,1,f)
Y=V+F*.62+B;Y[-2400:]*=np.linspace(1,0,2400);sf.write("mix.wav",np.tanh(Y*1.05),sr);print(END,np.sqrt(np.mean(V**2)),np.sqrt(np.mean((F*.62)**2)),np.sqrt(np.mean(B**2)))
