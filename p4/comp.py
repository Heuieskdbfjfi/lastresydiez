from tl import T,X,END,OP
from motor import *
D="/home/claude/canal/p3/";arm0,sent=I(D+"arm0.png"),I(D+"sentado.png");arm=[I(f"{D}arm/{i:03d}.png") for i in range(0,9)]
cu,fo,ce,el=[I(D+"lit/"+f+".png") for f in("cuarto","fotos","cerrado","ella")];ab=[I(f"{D}lit/ab{i:02d}.png") for i in range(12)]
r1=I(D+"lit/ret1.png") if 0 else None
AE=onda(T,X,END);s=lambda k:T[k][0];e=lambda k:T[k][1]
noche=lambda im:np.clip(im.astype(np.float32)*np.array([.34,.23,.17],np.float32),0,255).astype(np.uint8)
cuN,foN=noche(cu),noche(fo)
def seq(S_,u):q=u*(len(S_)-1);i=min(len(S_)-2,int(q));return cv2.addWeighted(S_[i],1-(q-i),S_[i+1],q-i,0)
def call(t,t0):
    u=p01(t,t0,t0+6);return phone(ui({"v":"call","c":f"00:{int(31+t):02d}" if t<29 else f"01:{int(t-29):02d}","ck":"3:15" if t<20 else "3:16","a":barras(AE,t),"who":1}),t,1,1.1,u)
LUZ=e("f")-.12
def shot(t,i):
    if t<s("b")-.1:u=p01(t,0,s("b"));return grade(view(seq(arm,u),t,L(640,600,u),L(800,820,u),L(1.95,1.45,es(u)),2.2),i,13,1.15)
    if t<s("c")-.1:return grade(call(t,s("b")),i,5)
    if t<s("d")-.1:u=p01(t,s("c"),s("d"));return grade(view(sent,t,540,L(700,640,u),L(1.2,1.5,es(u)),1.7),i,17,.85)
    if t<s("e")-.1:u=p01(t,s("d")-.1,s("e"));return grade(view(cuN,t,L(540,560,u),L(760,620,u),L(1.1,1.75,es(u)),1.8),i,14,1.1)
    if t<s("f")-.35:return grade(call(t,s("e")),i,5)
    if t<LUZ:return grade(view(cuN,t,545,640,1.7,2),i,14,.8)
    if t<s("g")-.1:
        u=p01(t,LUZ,s("g"));g=1.0 if t>LUZ+.16 or (t>LUZ+.05 and t<LUZ+.09) else .35;return grade(view(cu,t,540,L(860,760,u),L(1.06,1.25,es(u)),1.4),i,6,1.05*g)
    if t<s("h")-.45:u=es(p01(t,s("g")-.1,s("h")-.45));return grade(view(fo,t,L(150,930,u),L(990,980,u),2.35,1.1),i,6)
    if t<s("i")-.15:u=es(p01(t,s("h")-.45,s("i")));return grade(view(fo,t,540,L(930,860,u),L(2.0,3.6,u),1.0),i,7)
    if t<s("j")-.15:return grade(call(t,s("i")),i,5)
    if t<s("k")-.2:u=p01(t,s("j")-.15,s("k"));return grade(view(cu,t,540,L(900,700,u),L(1.5,1.12,es(u)),2.4),i,8,L(1,.7,u))
    if t<s("k")+.55:return grade(view(ce,t,600,900,1.12+.1*p01(t,s("k")-.2,s("k")+.55),1.6),i,7,.9)
    if t<s("l")-.1:u=es(p01(t,s("k")+.55,s("l")-.35));return grade(view(seq(ab,u),t,L(600,570,u),L(900,930,u),L(1.15,1.4,u),1.8),i,8,.9)
    if t<s("m")-.25:
        u=p01(t,s("l")-.1,s("m"));return grade(view(ab[-1],t,L(570,560,u),L(900,860,u),L(1.4,2.3,es(u)),1.6),i,8,.9)
    fin=e("n")+.45
    if t<fin:u=p01(t,s("m")-.25,fin);return grade(view(el,t,540,L(860,790,es(u)),L(1.12,1.75,es(u)),1.5),i,8,L(1,.8,u))
    return np.zeros((H,W,3),np.uint8)
TX={"a":"Hay una mujer en mi armario. Y dice que esta casa es suya.","b":"Señor, no cuelgue. ¿Está seguro de que esa es su casa?","c":"Claro que sí. Es mi cama. Es mi armario.","d":"En la pared tengo tres fotos mías.","e":"Pues encienda la luz, y mírelas.","f":"Y encendí la luz.","g":"En las tres fotos salía la misma mujer.","h":"Y en ninguna estaba yo.","i":"Señor, ¿cuánto tiempo lleva viviendo ahí?","j":"Abrí la boca para contestar. Y no lo sabía.","k":"Entonces, se abrió el armario.","l":"Era ella. La mujer de las fotos.","m":"Por favor, no me haga daño.","n":"Coja lo que quiera. Como la otra vez."}
CH=trozos(TX,T,OP+("m","n"))
def frame(i):
    t=i/30;fr=shot(t,i).copy()
    for a,b,q,op in CH:
        if a<=t<b+.06:over(fr,sub(q,op),1240);break
    if t>e("n")+.85:over(fr,sub("PARTE 3",False),830)
    return fr
if __name__=="__main__":exporta(frame,END)
