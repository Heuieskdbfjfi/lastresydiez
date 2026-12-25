import soundfile as sf,numpy as np,json,scipy.signal as S
SR=48000;V="vo_12/"
def load(k):
    x,r=sf.read(V+k+".wav");x=S.resample_poly(x,SR//np.gcd(SR,r),r//np.gcd(SR,r))
    h=480;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x),h)]);q=e<.02*e.max();o=[];run=0;mx=38
    for i,s in enumerate(q):   # silencios internos: máximo 0,38 s
        run=run+1 if s else 0
        if run<=mx:o.append(x[i*h:(i+1)*h])
    return np.concatenate(o)
SEQ=[("a",.12,.35),("b",.0,.55),("c",.0,.5),("d",.0,1.0),("e",.0,.75),("f",.0,.4),("g",.0,.25),("h",.0,.75),("i",.0,1.7),("j",.0,.2),("k",.0,.25),("l2",.0,.25),("m",.0,1.15),("n",.0,.45),("o",.0,.6),("p",.0,1.0)]
t=0;T={};X={}
for k,p,g in SEQ:
    x=load(k);t+=p;T[k]=[round(t,3),round(t+len(x)/SR,3)];X[k]=x;t+=len(x)/SR+g
END=t+3.2
if __name__=="__main__":print(T,END)
