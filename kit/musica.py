"""Música de suspense propia, hecha por código (sin derechos de nadie).
musica(dur, estilo, semilla, fin) -> audio 48 kHz. estilos: caja (caja de música), pulso (tic grave de tensión), piano (notas sueltas y cuerdas)
fin = segundo en que acaba la historia: ahí la música se corta y entra un cierre suave bajo la pregunta."""
import numpy as np,scipy.signal as S
sr=48000
lp=lambda x,f,o=3:S.sosfilt(S.butter(o,f,fs=sr,output="sos"),x);hp=lambda x,f:S.sosfilt(S.butter(2,f,"high",fs=sr,output="sos"),x)
hz=lambda m:440*2**((m-69)/12)
def _pon(b,x,t,g=1):
    i=int(t*sr)
    if 0<=i<len(b):x=x[:len(b)-i];b[i:i+len(x)]+=g*x
def campana(m,d=2.6):
    t=np.arange(int(d*sr))/sr;f=hz(m);return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t*q) for k,a,q in((1,1,2.0),(2.76,.32,4.5),(5.4,.12,9)))*np.minimum(1,t*600)
def piano(m,d=3.2):
    t=np.arange(int(d*sr))/sr;f=hz(m);return sum((.75**k)*np.sin(2*np.pi*f*(k+1)*(1+.0004*k*k)*t+k)*np.exp(-t*(1.1+.55*k)) for k in range(7))*np.minimum(1,t*250)*.5
def cuerda(m,d,rng):
    t=np.arange(int(d*sr))/sr;f=hz(m);x=sum(S.sawtooth(2*np.pi*f*(1+q)*t+rng.uniform(0,6)+.6*np.sin(2*np.pi*4.7*t+rng.uniform(0,6))*.25) for q in(-.0035,0,.004));e=np.minimum(1,t/(d*.35))*np.minimum(1,(d-t)/(d*.35));return lp(x,900)*e*.25
def bajo(m,d=.5):t=np.arange(int(d*sr))/sr;f=hz(m);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t*7)*np.minimum(1,t*200)
def eco(x,g=.32,d=2.4,seed=5):
    r=np.random.default_rng(seed);n=np.arange(int(d*sr))/sr;ir=lp(r.standard_normal(len(n))*np.exp(-n*6.9/d),3000);ir/=np.sqrt((ir**2).sum());return x+g*S.fftconvolve(x,ir)[:len(x)]
def musica(dur,estilo="caja",semilla=1,fin=None):
    r=np.random.default_rng(semilla);N=int(dur*sr);b=np.zeros(N);fin=fin or dur;R=57+int(r.integers(-3,4));AC=[(0,3,7),(-4,0,3),(-2,1,5),(-5,-1,2)]   # menor, con acordes tensos
    esc=[0,2,3,7,8,12,14,15];c=7.0 if estilo!="pulso" else 6.0;t=0;k=0
    mot=[esc[int(i)] for i in r.integers(0,len(esc),6)]
    while t<fin:
        a=AC[k%4];u=t/fin
        for q in a:_pon(b,cuerda(R-12+q,c+2.0,r),t,.20+.16*u)
        if u>.55:_pon(b,cuerda(R+12+a[0]+1,c+1.5,r),t,.05+.09*u)      # segunda menor: inquietud
        if estilo=="caja":
            for i,m in enumerate(mot):
                if r.random()<.86:_pon(b,campana(R+12+a[0]*(i%3==0)+m),t+i*c/7+r.uniform(-.02,.03),.15)
        elif estilo=="piano":
            for i,m in enumerate(mot[:3]):_pon(b,piano(R+m+(0 if i else a[0])),t+i*c/3.4+r.uniform(0,.05),.30)
            _pon(b,piano(R-24+a[0]),t,.40)
        else:
            p=.5-.12*u
            for i in range(int(c/p)):_pon(b,bajo(R-24+a[0]+(1 if (i%8)==7 else 0)),t+i*p,.42+.18*u)
            for i,m in enumerate(mot[:2]):_pon(b,campana(R+24+m,1.6),t+1.4+i*2.6,.05)
        t+=c;k+=1
    i=int(fin*sr);v=int(.18*sr);b[i:]=0;b[max(0,i-v):i]*=np.linspace(1,0,min(v,i))
    for j,m in enumerate((0,7,12,15)):_pon(b,campana(R+12+m,3),fin+.35+j*.42,.17)
    for q in(0,3,7):_pon(b,cuerda(R-12+q,max(2,dur-fin+.5),r),fin+.15,.22)
    b=eco(hp(b,45));n=int(.05*sr);b[:n]*=np.linspace(0,1,n);n=int(.5*sr);b[-n:]*=np.linspace(1,0,n);return b/np.abs(b).max()
