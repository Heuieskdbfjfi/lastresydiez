"""Motor de vídeo del canal: cámara, grano, móvil, subtítulos y exportación en dos mitades."""
import cv2,numpy as np,sys,json,subprocess,os
import soundfile as sf,scipy.signal as S
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H,SR=1080,1920,48000;rng=np.random.default_rng(2)
def I(f):
    x=cv2.imread(f);assert x is not None,f
    return x if x.shape[:2]==(H,W) else cv2.resize(x,(W,H),interpolation=cv2.INTER_CUBIC)
def tiempos(V,SEQ,cola,t=0):
    T={};X={}
    for k,p,g in SEQ:
        x,r=sf.read(V+k+".wav");q=np.gcd(SR,r);x=S.resample_poly(x,SR//q,r//q);h=480;e=np.array([np.sqrt(np.mean(x[i:i+h]**2)) for i in range(0,len(x),h)]);o=[];run=0
        for i,s in enumerate(e<.02*e.max()):
            run=run+1 if s else 0
            if run<=38:o.append(x[i*h:(i+1)*h])
        x=np.concatenate(o);t+=p;T[k]=[round(t,3),round(t+len(x)/SR,3)];X[k]=x;t+=len(x)/SR+g
    return T,X,t+cola
es=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)));p01=lambda t,a,b:min(1,max(0,(t-a)/(b-a)));L=lambda a,b,u:a+(b-a)*u
def onda(T,X,END,quien=None):
    A=np.zeros(int(END*SR)+SR)
    for k,x in X.items():i=int(T[k][0]*SR);A[i:i+len(x)]=x
    E=np.array([np.sqrt(np.mean(A[i:i+800]**2)) for i in range(0,len(A)-800,800)]);return E/E.max()
def barras(AE,t):q=int(t*60);return [round(float(min(1,AE[max(0,q-(39-z)*2)])),2) for z in range(40)]
def hand(t,s=1):return (s*(3.2*np.sin(t*1.1)+1.7*np.sin(t*2.3+1)+.7*np.sin(t*5.1)),s*(2.8*np.sin(t*.9+2)+1.5*np.sin(t*2.7)+.6*np.sin(t*6.3)),.0012*s*np.sin(t*.8))
def view(im,t,cx,cy,z,s=1):
    a,b,r=hand(t,s);z=max(z,1.03);c,sn=np.cos(r)*z,np.sin(r)*z
    hw,hh=W/2/z,H/2/z;cx=min(max(cx,hw+8),W-hw-8);cy=min(max(cy,hh+8),H-hh-8)
    M=np.array([[c,-sn,W/2-c*(cx+a/z)+sn*(cy+b/z)],[sn,c,H/2-sn*(cx+a/z)-c*(cy+b/z)]]);return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC if z>1.3 else cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
G=[cv2.resize(rng.normal(0,1,(H//2,W//2)).astype(np.float32),(W,H)) for _ in range(6)]
yy,xx=np.mgrid[0:H,0:W];VG=(1-.62*np.clip(np.hypot((xx-W/2)/W*1.15,(yy-H/2)/H*1.15)-.18,0,1)**1.3)[...,None].astype(np.float32)
def grade(im,i,g=8,gain=1.0,vg=True):
    f=im.astype(np.float32)*gain;
    if vg:f*=VG
    k=np.roll(G[i%6],(i*37%97,i*53%89),(0,1))[...,None];lum=f.mean(2,keepdims=True)/255;f+=k*g*(.55+.6*np.sqrt(np.clip(lum,0,1)));return np.clip(f,0,255).astype(np.uint8)
# --- móvil
from playwright.sync_api import sync_playwright
PW=sync_playwright().start();BR=PW.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"]);PG=BR.new_page(viewport={"width":W,"height":H});PG.goto("file:///home/claude/canal/kit/ui.html");PG.wait_for_timeout(400);_c={}
def ui(o):
    k=json.dumps(o,ensure_ascii=False)
    if k not in _c:
        if len(_c)>40:_c.clear()
        PG.evaluate("o=>set(o)",o);_c[k]=cv2.imdecode(np.frombuffer(PG.screenshot(type="jpeg",quality=94),np.uint8),1)
    return _c[k]
def phone(im,t,z0=1.0,z1=1.05,u=0,s=.7):return view(im,t,W/2,H/2,1.035+L(z0,z1,es(u))-1,s)
F=lambda n,z:ImageFont.truetype(n,z)
FB=[f for f in subprocess.run("fc-list | grep -iE 'Montserrat' | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.split("\n") if f and 'Italic' not in f]
def font(z):
    f=F(FB[0],z)
    try:f.set_variation_by_axes([800])
    except Exception:pass
    return f
def trozos(TX,T,OP):
    CH=[]
    for k,s in TX.items():
        w=s.split();c=[];g=[]
        for q in w:
            c.append(q)
            if len(" ".join(c))>=15 or q[-1] in ".,:?":g.append(" ".join(c));c=[]
        if c:g.append(" ".join(c))
        wt=[len(q)+(6 if q[-1] in ".:?" else 3 if q[-1]=="," else 0) for q in g];wt[-1]=max(3,len(g[-1]));a,b=T[k];u=a
        for q,v in zip(g,wt):d=(b-a)*v/sum(wt);CH.append((u,u+d,q,k in OP));u+=d
    return CH
_s={}
def sub(q,op):
    if (q,op) not in _s:
        im=Image.new("RGBA",(W,260),(0,0,0,0));z=74;f=font(z);d=ImageDraw.Draw(im)
        while d.textlength(q,font=f)>940:z-=3;f=font(z)
        from PIL import ImageFilter
        sh=Image.new("RGBA",(W,260),(0,0,0,0));ImageDraw.Draw(sh).text((W/2,130),q,font=f,fill=(0,0,0,255),anchor="mm",stroke_width=8,stroke_fill=(0,0,0,255));sh=sh.filter(ImageFilter.GaussianBlur(7));im=Image.alpha_composite(im,sh);im=Image.alpha_composite(im,Image.alpha_composite(Image.new("RGBA",(W,260),(0,0,0,0)),sh));ImageDraw.Draw(im).text((W/2,130),q,font=f,fill=(150,232,200,255) if op else (255,255,255,255),anchor="mm",stroke_width=3,stroke_fill=(0,0,0,255));_s[(q,op)]=np.array(im)
    return _s[(q,op)]
def over(fr,im,y):
    a=im[...,3:4].astype(np.float32)/255;r=fr[y:y+260].astype(np.float32);fr[y:y+260]=(r*(1-a)+im[...,2::-1].astype(np.float32)*a).astype(np.uint8)
def salir():BR.close();PW.stop()
def exporta(frame,END):
    N=int(END*30)
    if sys.argv[1]=="hoja":
        r=[cv2.resize(frame(int(float(t)*30)),(270,480),interpolation=cv2.INTER_AREA) for t in sys.argv[2].split(",")]
        while len(r)%8:r.append(np.zeros_like(r[0]))
        cv2.imwrite("hoja.png",np.vstack([np.hstack(r[q:q+8]) for q in range(0,len(r),8)]))
    else:
        a,b=[int(float(q)*N) for q in sys.argv[2:4]];o=sys.argv[4]
        ff=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -b:v 7500k -maxrate 11000k -bufsize 15000k -preset veryfast -pix_fmt yuv420p -threads 2 {o}.tmp.mp4".split(),stdin=subprocess.PIPE)
        for i in range(a,b):ff.stdin.write(cv2.cvtColor(frame(i),cv2.COLOR_BGR2RGB).tobytes())
        ff.stdin.close();assert ff.wait()==0;os.replace(o+".tmp.mp4",o+".mp4");print("OK",a,b)
    salir()
