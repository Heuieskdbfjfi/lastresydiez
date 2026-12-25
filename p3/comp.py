import cv2,numpy as np,sys,json,subprocess,base64,glob,os,re
from tl import T,END,X,SR
from PIL import Image,ImageDraw,ImageFont
W,H=1080,1920;N=int(END*30);rng=np.random.default_rng(2)
I=lambda f:cv2.imread(f)
foto,sent,door,arm0=I("foto.png"),I("sentado.png"),I("puerta.png"),I("arm0.png")
seq=[cv2.resize(I(f),(W,H),interpolation=cv2.INTER_CUBIC) for f in sorted(glob.glob("arm/*.png"))]
cv2.imwrite("foto_g.jpg",cv2.resize(foto,(720,1280),interpolation=cv2.INTER_AREA)[90:1130])
es=lambda u:(lambda u:u*u*(3-2*u))(min(1,max(0,u)));p01=lambda t,a,b:min(1,max(0,(t-a)/(b-a)));L=lambda a,b,u:a+(b-a)*u
amp=np.concatenate([np.zeros(1)]);A=np.zeros(int(END*SR)+SR)
for k,x in X.items():i=int(T[k][0]*SR);A[i:i+len(x)]=x
AE=np.array([np.sqrt(np.mean(A[i:i+800]**2)) for i in range(0,len(A)-800,800)]);AE/=AE.max()  # 60 Hz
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
PW=sync_playwright().start();BR=PW.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--allow-file-access-from-files"]);PG=BR.new_page(viewport={"width":W,"height":H});PG.goto("file:///home/claude/canal/p3/ui.html");PG.wait_for_timeout(400);_c={}
def ui(o):
    k=json.dumps(o,ensure_ascii=False)
    if k not in _c:
        if len(_c)>40:_c.clear()
        PG.evaluate("o=>set(o)",o);_c[k]=cv2.imdecode(np.frombuffer(PG.screenshot(type="jpeg",quality=94),np.uint8),1)
    return _c[k]
IMG='<div class="m ot im" style="top:350px"><div></div><small>3:10</small></div>'
Q='<div class="m me" style="top:1140px">¿Quién eres?<small>3:11</small></div>'
def ty(t):return '<div class="m ot ty" style="top:1352px">'+"".join(f'<u style="left:{38+i*38}px;opacity:{.35+.65*max(0,np.sin(t*7-i*.9)):.2f}"></u>' for i in range(3))+'</div>'
R='<div class="m ot" style="top:1352px">No enciendas la luz.<small>3:12</small></div>'
def phone(im,t,z0=1.0,z1=1.05,u=0,s=.7):return view(im,t,W/2,H/2,1.035+L(z0,z1,es(u))-1,s)
def shot(t,i):
    a,b,c,d,e,f,g,h,ii,j,k,l,m,n,o,p=[T[q] for q in("a","b","c","d","e","f","g","h","i","j","k","l2","m","n","o","p")]
    t1=1.35;t2=b[0]-.12
    if t<t1:return grade(view(foto,t,540,L(900,860,t/t1),L(1.12,1.2,t/t1),1.6),i,13,.95)
    if t<t2:
        kk=es(p01(t,2.55,2.8));im=ui({"v":"lock","k":round(kk,2)});sh=9*np.sin(t*150)*(1 if 2.55<t<3.0 or 3.15<t<3.5 else 0);return grade(np.roll(phone(im,t,1,1.03,p01(t,t1,t2)),int(sh),1),i,5,1)
    if t<c[0]-.1:return grade(view(foto,t,L(540,520,p01(t,t2,c[0])),L(900,800,p01(t,t2,c[0])),L(1.05,1.62,es(p01(t,t2,c[0]-.1))),1.6),i,13)
    if t<f[0]-.12:
        o_={"v":"chat","st":"en línea","m":IMG,"ck":"3:11"};tq=c[0]+1.55
        if t<tq+1.25:o_["inp"]="¿Quién eres?"[:int(12*p01(t,tq,tq+.95))]
        else:
            o_["m"]+=Q;r=d[1]+.75
            if t<r and t>d[0]-.15:o_["st"]="escribiendo…";o_["m"]+=ty(round(t*15)/15)
            elif t>=r:o_["m"]+=R;o_["ck"]="3:12"
        u=p01(t,d[0],e[1]);im=ui(o_);return grade(view(im,t,540,L(960,1000,es(u)),1.035+.035*es(u),.7),i,5)
    if t<g[0]-.12:u=p01(t,f[0]-.12,g[0]);return grade(view(door,t,L(520,640,u),L(900,800,u),L(1.05,1.5,es(u)),1.5),i,10,.95)
    if t<h[0]-.1:u=p01(t,g[0]-.12,h[0]-.1);return grade(view(foto,t,L(520,420,es(u)),L(860,560,es(u)),L(1.1,3.1,es(u)),1.3),i,14)
    if t<ii[0]-.15:u=p01(t,h[0]-.1,ii[0]);return grade(view(arm0,t,L(560,610,u),L(880,840,u),L(1.05,1.42,u),2),i,12,.95)
    def call(who):
        s=max(0,t-j[0]);v=[];q=int(t*60)
        for z in range(40):v.append(round(float(min(1,AE[max(0,q-(39-z)*2)]*1.0)),2))
        if t<ii[1]+.15:v=[0]*40
        return grade(phone(ui({"v":"call","c":"Llamando…" if t<j[0]-.15 else f"00:{int(s):02d}","a":v,"who":who}),t,1,1.12,p01(t,ii[0],n[1])),i,5)
    if t<k[0]-.05:return call(1 if t>j[0]-.1 else 0)
    if t<l[0]-.05:u=p01(t,k[0],l[0]);return grade(view(arm0,t,L(610,640,u),L(820,790,u),L(1.5,1.85,u),2.2),i,13,.92)
    if t<m[0]-.05:return call(1)
    if t<n[0]-.55:u=p01(t,m[0],n[0]-.55);return grade(view(door if t<m[0]+.95 else arm0,t,600,L(820,800,u),L(1.5,1.75,u) if t<m[0]+.95 else L(1.9,2.25,u),1.8),i,12,.85)
    if t<o[0]-.1:return call(1)
    if t<p[0]-.12:u=p01(t,o[0]+.55,p[0]-.25);q=u*(len(seq)-1);q0=min(len(seq)-2,int(q));return grade(view(cv2.addWeighted(seq[q0],1-(q-q0),seq[q0+1],q-q0,0),t,L(600,575,u),L(840,800,u),L(1.35,1.95,es(u)),2.2),i,12,1.0)
    te=p[1]+.55
    if t<te:u=p01(t,p[0]-.12,te);return grade(view(sent,t,L(540,515,u),L(620,560,u),L(1.55,1.95,es(u)),1.7),i,19,.72)
    t3=te+.45
    if t<t3:return np.zeros((H,W,3),np.uint8)
    if t<END-.75:
        k2=es(p01(t,t3,t3+.18));im=ui({"v":"lock","k":round(k2,2),"p":"¿Quién eres TÚ?","h":"3:15"});return grade(phone(im,t,1.0,1.035,p01(t,t3,END)),i,5)
    return np.zeros((H,W,3),np.uint8)
# --- subtítulos
F=lambda n,z:ImageFont.truetype(n,z)
FB=[f for f in subprocess.run("fc-list | grep -iE 'Montserrat' | cut -d: -f1",shell=True,capture_output=True,text=True).stdout.split("\n") if f and 'Italic' not in f]
def font(z):
    f=F(FB[0],z)
    try:f.set_variation_by_axes([800])
    except Exception:pass
    return f
TX={"a":"Vivo solo. Y a las tres y diez de la madrugada, me llegó una foto.","b":"Era yo, durmiendo.","c":"Número desconocido. Escribí: ¿Quién eres?","d":"Tardó un rato en contestar.","f":"Vivo en un sexto. Y la puerta estaba cerrada por dentro, con cadena.","g":"Entonces amplié la foto. Esas rayas negras no eran un filtro.","h":"Eran las puertas de mi armario.","i":"Y llamé a emergencias, muy bajito.","j":"Emergencias, dígame.","k":"Hay alguien en mi casa. Está en el armario.","l2":"Deme su dirección, por favor.","m":"Se la di. Y hubo un silencio muy largo.","n":"Señor, ya nos han llamado desde esa dirección hace veinte minutos.","o":"Una mujer, escondida en su armario.","p":"Dice que un desconocido ha entrado en su casa. Y se ha dormido en su cama."}
CH=[]
for k,s in TX.items():
    w=s.split();c=[];g=[]
    for q in w:
        c.append(q)
        if len(" ".join(c))>=15 or q[-1] in ".,:?":g.append(" ".join(c));c=[]
    if c:g.append(" ".join(c))
    wt=[len(q)+(6 if q[-1] in ".:?" else 3 if q[-1]=="," else 0) for q in g];wt[-1]=max(3,len(g[-1]));a,b=T[k];u=a
    for q,v in zip(g,wt):d=(b-a)*v/sum(wt);CH.append((u,u+d,q,k in("j","l2","n","o","p")));u+=d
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
def frame(i):
    t=i/30;fr=shot(t,i).copy()
    for a,b,q,op in CH:
        if a<=t<b+.06:over(fr,sub(q,op),1240 if not(T["c"][0]-.1<t<T["f"][0]-.12) else 1530);break
    if t>END-.75:over(fr,sub("PARTE 2",False),830)
    return fr
if __name__=="__main__":
    if sys.argv[1]=="hoja":
        ts=[float(q) for q in sys.argv[2].split(",")];r=[cv2.resize(frame(int(t*30)),(270,480),interpolation=cv2.INTER_AREA) for t in ts]
        while len(r)%8:r.append(np.zeros_like(r[0]))
        cv2.imwrite("hoja.png",np.vstack([np.hstack(r[q:q+8]) for q in range(0,len(r),8)]))
    else:
        a,b=[int(float(q)*N) for q in sys.argv[2:4]];o=sys.argv[4]
        ff=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r 30 -i - -c:v libx264 -b:v 7500k -maxrate 11000k -bufsize 15000k -preset veryfast -pix_fmt yuv420p -threads 2 {o}.tmp.mp4".split(),stdin=subprocess.PIPE)
        for i in range(a,b):ff.stdin.write(cv2.cvtColor(frame(i),cv2.COLOR_BGR2RGB).tobytes())
        ff.stdin.close();assert ff.wait()==0;os.replace(o+".tmp.mp4",o+".mp4");print("OK",a,b)
    BR.close();PW.stop()
