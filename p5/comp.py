from tl import T,X,END,OP
from motor import *
D="/home/claude/canal/p3/";L_=D+"lit/";cu,el,ll,fu,pu=[I(f) for f in(L_+"cuarto.png",L_+"ella.png",L_+"llaves.png",L_+"fuera.png",D+"puerta.png")];ab=I(L_+"ab11.png")
AE=onda(T,X,END);s=lambda k:T[k][0];e=lambda k:T[k][1]
CAM=[L_+f"cama{i}.png" for i in range(8)]
def gal(y):return ui({"v":"gal","y":round(y)})
def ver(f,h="3:10",d="Ayer"):return ui({"v":"ver","f":f,"h":h,"d":d})
DI=["Ayer","18 de diciembre","2 de diciembre","21 de noviembre","6 de octubre","14 de septiembre","30 de julio","3 de mayo"]
def shot(t,i):
    if t<s("b")-.1:u=p01(t,0,s("b"));return grade(view(el,t,540,L(760,820,u),L(1.9,1.3,es(u)),1.7),i,8,.9)
    if t<s("c")-.1:u=p01(t,s("b"),s("c"));return grade(view(ab,t,L(600,585,u),L(960,900,u),L(1.05,1.35,u),1.5),i,8,.9)
    if t<s("e")-.15:
        u=es(p01(t,s("d")-.2,s("e")));z=es(p01(t,s("c")-.1,s("c")+.4));return grade(phone(gal(L(0,2350,u)),t,1.08-.08*z,1.05,u),i,5)
    if t<s("f")-.15:
        q=(t-s("e")+.15)/((s("f")-s("e"))/6);k=min(5,int(q));k2=[3,1,7,0,5,2][k];return grade(phone(ver(CAM[k2],"3:10",DI[k]),t,1,1.06,p01(t,s("e"),s("f"))),i,6)
    if t<s("g")-.1:return grade(phone(ver(CAM[2],"3:10",DI[5]),t,1.02,1.2,p01(t,s("f"),s("g"))),i,6)
    if t<s("h")-.3:
        d=(e("g")-s("g"))/3;k=min(2,int((t-s("g")+.1)/d));u=p01(t,s("g")+k*d,s("g")+(k+1)*d);im=ver(CAM[[4,6,1][k]],"3:10",DI[[6,2,7][k]]);z=1.5+.45*k;return grade(view(im,t,540,L(210,235,u),z,1.2),i,6)
    if t<s("i")-.15:u=p01(t,s("h")-.3,s("i"));return grade(view(pu,t,L(560,650,u),L(960,800,u),L(1.1,1.6,es(u)),2.2),i,11,.95)
    if t<s("j")-.12:u=p01(t,s("i")-.15,s("j"));return grade(view(pu,t,L(700,660,u),L(1130,1180,u),L(2.0,2.5,u),2.6),i,12,L(.95,.6,u))
    if t<s("k")-.15:u=es(p01(t,s("j")-.12,s("k")-.6));return grade(view(ll,t,540,880,L(1.75,1.06,u),1.2),i,8,1.05)
    if t<s("l")-.15:u=p01(t,s("k"),s("l"));return grade(view(cu,t,540,L(760,900,u),L(1.5,1.06,es(u)),1.7),i,9,L(.95,.35,u))
    if t<e("m")+.5:
        u=p01(t,s("l")-.15,e("m")+.5);return grade(phone(ui({"v":"car","on":t>e("m")+.2}),t,.985,1.0,u),i,5)
    fin=e("n")+.7
    if t<fin:u=p01(t,e("m")+.5,fin);return grade(phone(ver(L_+"fuera.png","3:10","Mañana"),t,1.0,1.75,u**1.5,1.2),i,7)
    return np.zeros((H,W,3),np.uint8)
TX={"a":"La mujer de mi armario me tenía miedo a mí.","b":"Le dije que podía enseñarle fotos de mi casa.","c":"Abrí la galería del móvil.","d":"Había cuarenta fotos. Todas eran de camas.","e":"Y en todas había alguien durmiendo.","f":"Me fijé en la hora de cada foto.","g":"Las 3:10. Las 3:10. Las 3:10.","h":"Señor, la policía está en la puerta. ¿Puede abrir?","i":"Metí la mano en el bolsillo, para buscar mis llaves.","j":"Saqué cuarenta.","k":"Ninguna era de mi casa. Porque yo no tengo casa.","l":"En el móvil quedaba una carpeta sin abrir.","m":"Se llamaba: mañana.","n":"Dentro había una sola foto. Era tu puerta."}
CH=trozos(TX,T,OP)
def frame(i):
    t=i/30;fr=shot(t,i).copy()
    for a,b,q,op in CH:
        if a<=t<b+.06:over(fr,sub(q,op),1240 if not s("l")-.1<t<e("m")+.4 else 1300);break
    if t>e("n")+1.15:over(fr,sub("¿Has cerrado con llave?",False),830)
    return fr
if __name__=="__main__":exporta(frame,END)
