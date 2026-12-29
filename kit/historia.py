"""Convierte historias/<id>/guion.json en vídeo + miniatura.
  python3 kit/historia.py <id> hoja 1,5,9   -> hoja.png con esos segundos
  python3 kit/historia.py <id> todo         -> voces, sonido, vídeo y miniatura en historias/<id>/
Formato del guion: ver kit/GUION.md"""
import sys,os,json,subprocess
B="/home/claude/canal/";sys.path.insert(0,B+"kit");ID=sys.argv[1];D=f"{B}historias/{ID}/";os.chdir(D)
GU=json.load(open("guion.json"));LN=GU["lineas"];sys.argv=[sys.argv[0]]+sys.argv[2:];M_=sys.argv[1]
if M_=="todo":
    import time;t0=time.time();env=dict(os.environ)
    def r(*a):subprocess.run([sys.executable,B+"kit/historia.py",ID,*a],check=True,env=env)
    r("voces");r("sonido");subprocess.run('ffmpeg -y -loglevel error -i mix.wav -af acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160,loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -c:a aac -b:a 192k a.m4a'.split(),check=True)
    P=[subprocess.Popen([sys.executable,B+"kit/historia.py",ID,"parte",a,b,o]) for a,b,o in(("0",".5","h1"),(".5","1","h2"))];assert all(p.wait()==0 for p in P)
    open("l.txt","w").write("file h1.mp4\nfile h2.mp4\n");subprocess.run("ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i a.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart video.mp4".split(),check=True)
    r("portada");[os.remove(f) for f in("h1.mp4","h2.mp4","a.m4a","mix.wav","l.txt")];print("LISTO",round(time.time()-t0),"s");sys.exit()
if M_=="voces":
    from voces import graba
    graba([(l["id"],l["texto"],GU["voces"][l["voz"]]) for l in LN]+([("z",GU["fin"]["voz"],GU["voces"]["N"])] if GU["fin"].get("voz") else []),"vo");sys.exit()
from motor import *
import dibujo as dib
ZF=GU["fin"].get("voz");CO=GU["fin"].get("corto",0)   # corto=1 (29-12-2026): la misma tarjeta en unos 2 segundos, animada más deprisa
if CO:LN=LN[:-1]+[dict(LN[-1],despues=0)]
if ZF:LN=LN+[dict(id="z",voz="N",texto=ZF,antes=GU["fin"].get("tras",.6)+(.1 if CO else .35),despues=0,nosub=1)]
T,X,END=tiempos("vo/",[(l["id"],l.get("antes",.05 if i==0 else 0),l.get("despues",.45)) for i,l in enumerate(LN)],GU["fin"].get("seg",.7 if CO else 2.2))
s=lambda k:T[k][0];e=lambda k:T[k][1];TEL=[l["id"] for l in LN if l.get("tel")];UL=LN[-2 if ZF else -1]["id"];FIN=e(UL)+GU["fin"].get("tras",.6)
PL=[]
for i,l in enumerate(LN):
    for q in l.get("planos",[[0,l["plano"]]] if "plano" in l else []):PL.append([0 if not PL else s(l["id"])+q[0]-.1,q[1],l["id"]])
for i,p in enumerate(PL):p.append(PL[i+1][0] if i+1<len(PL) else FIN)
if M_=="sonido":
    import sonido as z
    z.empieza(END);z.sub(.02,.8,55)
    F={"campanada":z.campanada,"ding":z.ding,"gota":z.gota,"ola":z.ola,"motor":z.motor,"fuegos":z.fuegos,"grune":z.grunido,"ring":z.ring,"dospasos":z.dospasos,"plic":z.plic,"timbre":z.timbre,"golpe":lambda t:(z.riser(t,1.4,.2),z.sub(t,.85,66)),"golpes":z.golpes,"crujido":lambda t:z.creak(t,1.1,.28),"mensaje":z.msg,"vibra":z.buzz,"corre":z.pasos,"pisa":lambda t:z.pasos(t,3,.42,.3),"click":z.click,"llaves":z.llaves,"tecla":lambda t:z.tick(t,.16),"susto":lambda t:(z.riser(t,2.2,.3),z.sub(t,1.1,70)),"tono":lambda t:z.add("F",z.bp(z.np.sin(2*z.np.pi*425*z.tt(1.1)),300,3000),t,.11)}
    for l in LN:
        for n,o in l.get("efectos",[]):F[n](s(l["id"])+o)
        if l.get("tel"):z.linea(s(l["id"]),e(l["id"]))
    for l in LN:   # efectos en la voz: "tiembla":1 (llora), "robot":1 (acaba sonando a máquina)
        for q,g in(("tiembla",z.temblor),("robot",z.maquina)):
            if l.get(q):X[l["id"]]=g(X[l["id"]])
    a,b=[l["id"] for l in LN][len(LN)//2],UL;z.latido(s(a),e(b)+.3);z.riser(FIN,1.4,.2);z.sub(FIN,1.2,48);[z.tick(FIN+.5+k*.5,0.05 if k%2 else .08) for k in range(int((END-FIN-.6)/.5))];import musica as mu;ms=GU.get("musica",{});z.termina(X,T,TEL,corte=FIN,mus=mu.musica(END,ms.get("estilo","caja"),ms.get("semilla",1),FIN),gm=ms.get("volumen",.26));salir();sys.exit()
if M_=="portada":
    from portada import portada
    p=GU["miniatura"]
    if "dibujo" in p:cv2.imwrite(D+"mini_base.png",dib.escena(p["dibujo"],p.get("p",{}),1.3,(540,960,1),1,p.get("cam")));p=dict(p,img=f"historias/{ID}/mini_base.png")
    portada(B+p["img"],p["lineas"],p["etiqueta"],"miniatura.jpg",tuple(p.get("foco",(540,900,1.1))),1240,p.get("brillo",1.3));salir();sys.exit()
_i={}
def img(p):
    k=(p["img"],p.get("noche",0))
    if k not in _i:
        x=I(B+p["img"]);_i[k]=np.clip(x.astype(np.float32)*np.array([.34,.23,.17],np.float32)*1.15,0,255).astype(np.uint8) if k[1] else x
    return _i[k]
AE=onda(T,X,END)
def pinta(p,t,a,b,i,lid):
    u=p01(t,a,b);w=es(u) if p.get("suave",1) else u
    if "img" in p:
        c0,c1=p.get("de",[540,960,1.05]),p.get("a",[540,960,1.2]);fr=view(img(p),t,L(c0[0],c1[0],w),L(c0[1],c1[1],w),L(c0[2],c1[2],w),p.get("mano",1.5))
        for q in p.get("tiembla",[]):
            d=t-(s(lid)+q)
            if 0<=d<.35:fr=np.roll(fr,int(16*np.sin(d*90)*(1-d/.35)),1)
        lu=p.get("luz",[1,1]);lu=lu if isinstance(lu,list) else [lu,lu];return grade(fr,i,p.get("grano",9),L(lu[0],lu[1],u))
    if "dibujo" in p:
        c0,c1=p.get("de",[540,960,1.0]),p.get("a",p.get("de",[540,960,1.06]));lu=p.get("luz",[1,1]);lu=lu if isinstance(lu,list) else [lu,lu]
        return grade(dib.escena(p["dibujo"],p.get("p",{}),t,tuple(L(c0[k],c1[k],w) for k in range(3)),L(lu[0],lu[1],u),p.get("cam"),t-a),i,p.get("grano",5),1,False)
    if "negro" in p:return np.zeros((H,W,3),np.uint8)
    o=dict(p["movil"])
    if o["v"]=="call":o.update(c=(lambda q:f"{q//60:02d}:{q%60:02d}")(int(o.pop('desde',0)+t-a)) if "c" not in o else o["c"],a=barras(AE,t),who=1 if o.get("who",1) else 0)
    if o["v"]=="lock":o["k"]=round(es(p01(t,a+o.pop("entra",.3),a+.6+0)),2)
    if o["v"]=="cam":z=o.pop("reloj",[3,10,0]);q=z[0]*3600+z[1]*60+z[2]+int(t);o["h"]=f"{q//3600:02d}:{q//60%60:02d}:{q%60:02d}"
    if o["v"]=="gal":o["y"]=round(L(0,o.get("hasta",2300),es(u)))
    if o["v"]=="ch2":
        ms=[]
        for m in o["ms"]:
            m=dict(m);en=m.pop("en",None);ha=m.pop("hasta",None)
            if en is not None and t<a+en or ha is not None and t>a+ha:continue
            if "suena" in m:q=m.pop("suena");v=p01(t,a+q[0],b);m["on"]=1 if a+q[0]<t<b else 0;m["p"]=round(L(q[1],q[2],v),2)
            ms.append(m)
        o["ms"]=ms
    z=p.get("zoom",[1,1.05]);return grade(phone(ui(o),t,z[0],z[1],u),i,5)
CH=trozos({l["id"]:l.get("sub",l["texto"]) for l in LN if not l.get("nosub")},T,TEL+[l["id"] for l in LN if l.get("color")]);YS=GU.get("sub_y",1240)
def frame(i):
    t=i/30
    if t>=FIN:
        f_=GU["fin"]
        if "pregunta" in f_:
            global _FO
            try:_FO
            except NameError:
                q=PL[-1];_FO=pinta(q[1],FIN-.04,q[0],q[3],int(FIN*30)-1,q[2]).copy()
            fr=grade(dib.final((t-FIN)*(2.1 if CO else 1),f_["pregunta"],f_["A"],f_["B"],f_.get("pie",""),f_.get("quien","chico"),_FO),i,5,1,False)
        else:fr=np.zeros((H,W,3),np.uint8)
    else:
        q=[p for p in PL if p[0]<=t][-1];fr=pinta(q[1],t,q[0],q[3],i,q[2]).copy()
        for a,b,tx,op in CH:
            if a<=t<b+.06:over(fr,sub(tx,op),q[1].get("sub_y",YS));break
    if t<3 and GU.get("votada"):fr=dib.votada(fr,t,GU["votada"]["letra"],GU["votada"]["texto"])
    if t>FIN+.4 and "texto" in GU["fin"]:over(fr,sub(GU["fin"]["texto"],False),830)
    return fr
if __name__=="__main__":
    if M_=="tiempos":print(json.dumps({"T":T,"END":END,"planos":[[round(p[0],2),round(p[3],2)] for p in PL]}));salir()
    else:exporta(frame,END)
