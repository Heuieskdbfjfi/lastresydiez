"""Escenarios del 1-1-2027: No te acuestes (gas en casa) y La audioguía. Se cargan solos al final de dibujo.py."""
import math
import dibujo as D
from dibujo import *
from dibujo4 import poly,BORDE,ORO
C=D.C
NV.update(leo=dict(base="chico",pelo=(.20,.13,.10),ropa=(.34,.52,.60)),tomas=dict(base="chico",pelo=(.48,.47,.50),ropa=(.42,.46,.34),bigote=1),nadia=dict(base="mujer",pelo=(.45,.22,.12),ropa=(.90,.70,.34)),
 nora=dict(base="mujer",pelo=(.11,.12,.20),ropa=(.40,.62,.58)),cuadro9=dict(base="chico",pelo=(.36,.24,.14),ropa=(.36,.30,.42)),cuadro10=dict(base="mujer",pelo=(.50,.30,.16),ropa=(.34,.40,.28)),visita=dict(base="chico",pelo=(.16,.12,.10),ropa=(.62,.50,.34)))
ROPA.update({k:v["ropa"] for k,v in NV.items()})
OCRE=(.92,.84,.52)
def humo(l,x,y,w,h,n,g,seed=0,r=150):
    """gas que sube despacio. g 0-1"""
    if g<=0:return
    for i in range(n):
        u=((i*.618+seed+l.t*.05*(1+.4*(i%3)))%1);xx=x+w*((i*.377+seed*.3)%1)+26*math.sin(l.t*.8+i);l.luz(xx,y+h*(1-u),r*(.7+.5*((i*.23)%1)),OCRE,.30*g*math.sin(math.pi*u)**.6)
# ---------- No te acuestes
def estufita(l,x,y,s,g=1):
    """estufa de gas encendida con llama naranja. x,y = suelo, centro"""
    l.red(x-110*s,y-330*s,220*s,320*s,26*s,(.24,.25,.30),11*s);l.red(x-82*s,y-296*s,164*s,170*s,14*s,(.08,.04,.04),8*s)
    for i in range(5):h=(70+34*math.sin(l.t*9+i*1.9))*s;xx=x+(-58+i*29)*s;poly(l,[(xx-15*s,y-134*s),(xx-10*s,y-134*s-h*.5),(xx,y-134*s-h),(xx+10*s,y-134*s-h*.5),(xx+15*s,y-134*s)],(1,.55,.16),0,curva=True,a=1)
    l.pts([(x-80*s,y-220*s),(x+80*s,y-220*s)],5*s,(.42,.44,.50));l.pts([(x-80*s,y-180*s),(x+80*s,y-180*s)],5*s,(.42,.44,.50));l.circ(x-50*s,y-70*s,15*s,(.60,.62,.66),5*s);l.circ(x+50*s,y-70*s,15*s,(.60,.62,.66),5*s)
    l.luz(x,y-200*s,430*s,(1,.55,.2),.6*g)
def fjaqueca(l,p):
    """tres en la mesa con dolor de cabeza y cuatro tazas: la cuarta es la de quien mira. gas 0-1"""
    suelo(l,1330,(.17,.15,.20),(.10,.08,.10))
    for i in range(7):l.pts([(40+i*170,-60),(40+i*170,1326)],6,(.20,.178,.235))
    l.caja(95,350,290,330,(.05,.08,.17),16,(.28,.25,.33));l.circ(300,440,36,(.93,.91,.80),0);l.luz(300,440,220,FRIO,.35);l.pts([(240,355),(240,675)],10,(.28,.25,.33))
    l.circ(560,430,92,(.90,.88,.82),13);l.pts([(560,430),(560+56*math.sin(1.66),430-56*math.cos(1.66))],11,INK);l.pts([(560,430),(560+72*math.sin(1.05),430-72*math.cos(1.05))],7,INK);l.circ(560,430,8,INK,0)   # 3:10
    estufita(l,900,1345,1.45);l.luz(540,760,900,CAL,.26)
    a=6*math.sin(l.t*1.5)
    for x,q,e in((215,"madre","susto"),(540,"tomas","fija"),(840,"nadia","susto")):
        if x==840:x=800
        muneco(l,x,1260+a*.4*(1 if q!="tomas" else -1),1.16,q,"sent",p.get("expr","fija") if q=="tomas" else e,(p.v("mx",0),p.v("my",.2)),bi=(80,125),bd=(-80,-125),inclina=a)
    poly(l,[(-40,1290),(1120,1290),(1300,1560),(-220,1560)],(.36,.24,.17),14);l.pts([(-220,1596),(1300,1596)],50,(.22,.145,.11))
    for x,y in((250,1345),(540,1335),(820,1345),(540,1480)):
        s=1.55 if y>1400 else 1;co=ROJO if y>1400 else (.86,.85,.80);l.red(x-40*s,y-46*s,80*s,70*s,14*s,co,9);l.pts([(x+42*s,y-30*s),(x+66*s,y-12*s),(x+42*s,y+6*s)],9*s,INK);[l.pts([(x+k*14*s,y-60*s),(x+k*14*s+9*math.sin(l.t*3+k),y-84*s),(x+k*14*s,y-108*s)],5,(.9,.92,1),al=.35) for k in(-1,1)]
    humo(l,-100,300,1280,1100,16,p.v("gas",.5),.2,260)
def festufa(l,p):
    """la estufa de cerca, soltando gas. gas 0-1"""
    suelo(l,1560,(.15,.14,.19),(.09,.075,.09));l.luz(540,1000,1000,(1,.5,.2),.36);estufita(l,540,1600,3.1)
    g=p.v("gas",1);humo(l,60,120,960,1000,22,g,.5,230)
    for k in(-1,0,1):
        q=[(540+k*190+(46+18*i)*math.sin(l.t*1.3+i*.8+k*2),560-i*78) for i in range(8)];n=max(2,int(8*g));l.pts(q[:n],26,OCRE,al=.30*g);l.pts(q[:n],8,OCRE,al=.55*g)
def camita(l,x,y,s,q,col,ex="dormido"):
    """cama pequeña vista de lado, cabeza a la izquierda. y = suelo"""
    l.red(x-20*s,y-150*s,26*s,150*s,8*s,(.25,.16,.12),8);l.red(x,y-80*s,300*s,50*s,12*s,(.86,.86,.90),8);l.red(x+12*s,y-112*s,84*s,44*s,18*s,(.94,.94,.96),7)
    if q:
        c=l.c;c.save();c.translate(x+62*s,y-132*s);c.rotate(-.18);cara(l,0,0,36*s,q,ex,(0,0));c.restore()
    b=(5*math.sin(l.t*1.6)+34)*s if q else 0;l.pts([(x+92*s,y-76*s),(x+110*s,y-98*s-b),(x+200*s,y-96*s-b),(x+300*s,y-88*s-b*.5),(x+306*s,y-36*s),(x+96*s,y-36*s)],9,INK,True,col);l.pts([(x+6*s,y-30*s),(x+6*s,y)],12,INK);l.pts([(x+296*s,y-30*s),(x+296*s,y)],12,INK)
def fcorte(l,p):
    """la casa cortada por la mitad: arriba dos dormitorios, abajo la sala con la estufa. gas 0-1; camas = quién duerme [tu,madre,nadia]; fuera = gente que sale [[quien,x],...]"""
    c=l.c;suelo(l,1420,(.05,.07,.14),(.075,.085,.10));l.circ(930,210,52,(.93,.91,.80),0);l.luz(930,210,300,FRIO,.4);[l.circ((i*173)%1080,(i*97)%420,3,(.8,.85,1),0,al=.6) for i in range(20)]
    poly(l,[(20,640),(540,330),(1060,640)],(.30,.15,.13),15);l.caja(70,640,940,780,(.23,.19,.18),16)
    for x,y,w,h,co in((100,670,425,350,(.17,.21,.31)),(555,670,425,350,(.24,.20,.28)),(100,1050,880,342,(.25,.21,.20))):l.caja(x,y,w,h,co,10)
    l.caja(140,700,110,120,(.05,.08,.17),8);l.caja(830,700,110,120,(.05,.08,.17),8);q=p.get("camas",["leo","madre","nadia"]);col=((.80,.20,.17),(.45,.38,.60),(.36,.46,.58))
    camita(l,170,1016,1.05,q[0],col[0],p.get("ex","dormido"));camita(l,610,1016,1.05,q[1],col[1])
    l.red(440,1230,330,90,26,(.20,.28,.26),10);l.red(420,1290,370,70,20,(.26,.36,.33),10)
    if q[2]:c.save();c.translate(484,1256);c.rotate(-.2);cara(l,0,0,38,q[2],"dormido");c.restore();l.pts([(520,1240),(620,1222+5*math.sin(l.t*1.5)),(740,1262),(744,1318),(520,1318)],9,INK,True,col[2])
    estufita(l,230,1388,.72);ab=p.v("puerta",0);l.caja(872,1120,92,270,(.03,.035,.06) if ab>.2 else (.34,.20,.15),10)
    if ab<=.2:l.circ(890,1260,7,ORO,4)
    g=p.v("gas",1)
    if g>0:
        c.save();c.rectangle(106,1056,868,330);c.clip();humo(l,106,1040,868,340,18,min(1,g*2.2),.1,170);c.restore()
        c.save();c.rectangle(106,676,413,338);c.rectangle(561,676,413,338);c.clip();humo(l,106,660,868,360,20,max(0,min(1,(g-.3)*1.5)),.4,170);c.restore()
    for w,x in p.get("fuera",[]):
        z=P(_t=p["_t"],x=x).v("x") if isinstance(x,list) else x;mv=isinstance(x,list) and x[0][0]<p["_t"]<x[-1][0];muneco(l,z,1500,.62,w,"anda" if mv else "pie","susto",(.3,0),bi=(18,10),bd=(-18,-10))
def bombero(l,x,y,s,mira=(0,0)):
    muneco(l,x,y,s,"hugo","pie","fija",mira,ropa=(.62,.48,.16),bi=(22,10),bd=(-120,-20));hx,hy=x,y-289*s;l.pts([(hx-50*s,y-60*s),(hx+50*s,y-60*s)],15*s,(.90,.92,.70))
    l.pts([(hx-112*s,hy-26*s),(hx-82*s,hy-92*s),(hx,hy-126*s),(hx+82*s,hy-92*s),(hx+112*s,hy-26*s)],10*s,INK,True,(.86,.84,.78));l.red(hx-24*s,hy-96*s,48*s,50*s,10*s,ORO,6*s)
def ffuera(l,p):
    """en la calle, los tres que han salido. n = cuántos se señalan; giran = miran la ventana; bomb = bombero"""
    c=l.c;suelo(l,1420,(.05,.07,.14),(.085,.09,.12));l.caja(120,-40,840,1460,(.21,.18,.20),15)
    for i,(x,y) in enumerate(((220,620),(660,620))):
        lit=i==0;l.caja(x-16,y-16,232,292,(.13,.11,.13),9);l.caja(x,y,200,260,(.55,.40,.20) if lit else (.06,.08,.15),9)
        if lit:l.luz(x+100,y+130,420,CAL,.34+.3*p.v("vent",0));c.save();c.rectangle(x+4,y+4,192,252);c.clip();humo(l,x,y,200,260,7,1,.3,120);c.restore()
        l.pts([(x+100,y),(x+100,y+260)],8,INK)
    l.caja(455,1010,200,410,(.03,.035,.055),14);r=.5+.5*math.sin(l.t*7)
    if p.get("sirena",1):l.luz(-60,900,900,ROJO,.50*r);l.luz(1140,900,900,(.35,.5,1),.45*(1-r))
    g=p.get("giran",0) and p["_t"]>=p.get("tg",0);n=p.v("n",0)
    for i,(w,x) in enumerate((("madre",120 if p.get("bomb") else 215),("tomas",375 if p.get("bomb") else 500),("nadia",625 if p.get("bomb") else 785))):
        muneco(l,x,1400,1.32,w,"pie",p.get("expr","susto"),(p.v("mx",0),-.2),espalda=bool(g),bi=(20,-70) if not g else (14,8),bd=(-20,70) if not g else (-14,-8))
        q=min(1,max(0,n-i))
        if q>0 and not g:l.txt(x,830-20*q,str(i+1),170*(1+.25*math.sin(q*math.pi)),ROJO,centro=True,al=q)
    if p.get("bomb"):bombero(l,930,1500,1.5,(-.8,0))
def facostado(l,p):
    """tú, en tu cama, visto desde arriba. ojos 0-1 se abren; gas; gira = luz de la sirena"""
    c=l.c;suelo(l,3000,(.10,.12,.19),(0,0,0));l.red(40,120,1000,1900,60,(.70,.72,.80),16);l.red(170,250,740,560,130,(.93,.93,.96),15);l.pts([(250,330),(330,420),(300,520)],8,(.74,.75,.82));l.pts([(820,350),(760,450),(800,560)],8,(.74,.75,.82))
    o=p.v("ojos",0);y=620;l.pts([(540,y+230),(540,y+380)],110,INK);l.pts([(540,y+230),(540,y+380)],84,PIEL);cara(l,540+p.v("tira",0)*10*math.sin(l.t*50),y,255,"leo","susto" if o>.5 else "dormido",(0,0))
    b=10*math.sin(l.t*1.5);l.pts([(-60,1020),(200,960-b),(540,1000-b),(880,960-b),(1140,1020),(1160,2100),(-80,2100)],17,INK,True,(.80,.20,.17));l.pts([(-60,1100),(260,1046-b),(540,1084-b),(840,1046-b),(1140,1100)],9,(.55,.11,.10));l.pts([(330,1240),(380,1500),(350,1800)],9,(.55,.11,.10));l.pts([(760,1220),(700,1480),(740,1800)],9,(.55,.11,.10))
    r=.5+.5*math.sin(l.t*7);s=p.v("sirena",1);l.luz(40,300,900,ROJO,.34*r*s);l.luz(1040,300,900,(.35,.5,1),.34*(1-r)*s);humo(l,-60,100,1200,1500,22,p.v("gas",1),.7,290)
# ---------- La audioguía
def cascos(l,x,y,r,col=ROJO):
    """auriculares rojos puestos en una cabeza de radio r"""
    w=r*.20;q=[(x-r*1.20,y+r*.12),(x-r*1.16,y-r*.85),(x-r*.5,y-r*1.52),(x+r*.5,y-r*1.52),(x+r*1.16,y-r*.85),(x+r*1.20,y+r*.12)];l.pts(q,w+r*.10,INK);l.pts(q,w,col)
    for k in(-1,1):l.red(x+k*r*1.16-r*.21,y-r*.28,r*.42,r*.80,r*.17,col,max(4,r*.07))
def placa(l,x,y,a,b,s=1):l.red(x-190*s,y,380*s,126*s,12*s,ORO,9*s);l.txt(x,y+54*s,a,44*s,(.20,.13,.06),centro=True);l.txt(x,y+103*s,b,38*s,(.20,.13,.06),centro=True)
def lienzo(l,x,y,w,h,n,mira=(0,0),s=1,otro=0,vivo=0):
    """un cuadro del museo: 9 se los quita, 10 mira atrás, 11 vacío, 12 Nora, 13 y 14 otros dos que escuchan"""
    c=l.c;l.red(x-34*s,y-34*s,w+68*s,h+68*s,20*s,(.60,.45,.20),12*s);l.red(x-14*s,y-14*s,w+28*s,h+28*s,10*s,(.38,.27,.11),7*s);c.save();c.rectangle(x,y,w,h);c.clip()
    fo={9:(.30,.20,.18),10:(.17,.23,.20),11:(.045,.05,.07),12:(.18,.26,.28),13:(.26,.24,.17),14:(.20,.18,.27)}[n];c.set_source_rgb(*fo);c.rectangle(x,y,w,h);c.fill()
    for i in range(14):yy=y+h*((i*.377)%1);xx=x+w*((i*.618)%1);l.pts([(xx-w*.16,yy+h*.03),(xx,yy),(xx+w*.18,yy+h*.02)],w*.045,[q*1.22 for q in fo],al=.5)
    r=w*.225;cx,cy=x+w*.5,y+h*.42
    if n!=11:
        q={9:"cuadro9",10:"cuadro10",12:"nora",13:"madre",14:"tomas"}[n];rp=ROPA[q]
        if n==10:c.push_group();cara(l,cx+w*.27,cy-h*.10,r*.95,"otro",boca=.8);poly(l,[(cx+w*.02,y+h),(cx+w*.10,cy+r*.7),(cx+w*.46,cy+r*.7),(cx+w*.6,y+h)],(0,0,.01),0,curva=True);c.pop_group_to_source();c.paint_with_alpha(max(otro,.35))
        if n==10:cx-=w*.10
        poly(l,[(x-w*.02,y+h*1.05),(x+w*.10,y+h*.78),(cx-r*.5,cy+r*1.35),(cx+r*.5,cy+r*1.35),(x+w*.90,y+h*.78),(x+w*1.02,y+h*1.05)],rp,max(5,r*.07),curva=True);l.pts([(cx,cy+r*.7),(cx,cy+r*1.55)],r*.44,INK);l.pts([(cx,cy+r*.7),(cx,cy+r*1.55)],r*.32,PIEL)
        m=(1.25,-.1) if n==10 else mira;cara(l,cx,cy,r,q,"susto" if n in(9,10) else "fija",m,parp=False)
        if n in(9,10):l.circ(cx+m[0]*r*.22,cy+r*.62,r*.20,INK,0,ry=r*.29)
        if n==9:   # se los acaba de quitar: los tiene en las manos
            for k in(-1,1):l.pts([(cx+k*w*.44,y+h*1.02),(cx+k*w*.45,cy+r*1.9),(cx+k*r*1.0,cy+r*1.75)],r*.44,INK);l.pts([(cx+k*w*.44,y+h*1.02),(cx+k*w*.45,cy+r*1.9),(cx+k*r*1.0,cy+r*1.75)],r*.31,PIEL)
            cascos(l,cx,cy+r*2.25,r*.74)
        else:cascos(l,cx,cy,r)
    else:l.luz(x+w*.5,y+h*.45,w*.7,FRIO,.18)
    for i in range(9):xx=x+w*((i*.29+.1)%1);yy=y+h*((i*.43+.05)%1);l.pts([(xx,yy),(xx+w*.05,yy+h*.045),(xx+w*.03,yy+h*.09)],2.5*s,(0,0,0),al=.35)
    c.restore()
GX=((13,-560),(9,-80),(10,400),(11,880),(14,1360))
def fgaleria(l,p):
    """sala del museo con cinco cuadros, x de -700 a 1700: mover la cámara. nora = x; dia 0-1; once = qué hay en el marco 11; visita = x"""
    d=p.v("dia",0);c=l.c;k=.55+.75*d;c.set_source_rgb(.20*k,.235*k,.30*k);c.rectangle(-1900,-900,4900,2300);c.fill();c.set_source_rgb(.15*k,.11*k,.10*k);c.rectangle(-1900,1390,4900,1500);c.fill()
    l.pts([(-1900,1390),(500,1392),(2900,1390)],10,INK);l.pts([(-1900,1330),(500,1331),(2900,1330)],7,INK);l.pts([(-1900,300),(500,301),(2900,300)],8,[q*k for q in(.28,.31,.38)])
    for i in range(12):l.pts([(540+(i-6)*260,1392),(540+(i-6)*620,2300)],5,[q*k for q in(.10,.07,.065)])
    nx=p.v("nora",540);vx=p.v("visita",540)
    for n,x in GX:
        q=p.get("once",11) if n==11 else n;cx=x+170;l.luz(cx,420,700,CAL if d<.5 else (1,.96,.86),.34+.30*d+(.2 if n==11 and p.get("foco") else 0));l.pts([(cx-46,340),(cx+46,340)],20,INK);l.pts([(cx-40,338),(cx+40,338)],9,ORO)
        ob=vx if p.get("visita") is not None else nx;lienzo(l,x,430,340,460,q,(max(-1.2,min(1.2,(ob-cx)/260)),.5),.8);num={13:"8",9:"9",10:"10",11:"11",14:"12"}[n];placa(l,cx,950,num,"Nora" if n==11 else {13:"Mercedes",9:"Julián",10:"Elena",14:"Andrés"}[n],.62)
    o=p.v("otro",0)
    if o>0:c.push_group();muneco(l,p.v("ox",nx-250),1420,1.5,"otro","pie",mira=(.8,0),boca=p.v("sonrisa",0) or None);c.pop_group_to_source();c.paint_with_alpha(o)
    if p.get("nora",540) is not None:y=1440;muneco(l,nx,y,1.34,"nora","anda" if p.get("anda") else "pie",p.get("expr","susto"),(p.v("mx",0),p.v("my",0)),espalda=p.get("espalda",False),bi=(14,8),bd=(-14,-8));cascos(l,nx,y-289*1.34+math.sin(l.t*2.1)*3*1.34,80*1.34)
    if p.get("visita") is not None:y=1470;muneco(l,vx,y,1.5,"visita","pie",espalda=True,bi=(14,8),bd=(-14,-8));cascos(l,vx,y-289*1.5+math.sin(l.t*2.1)*3*1.5,80*1.5)
    if d<.5:l.luz(540,1750,1000,FRIO,.16)
def fobra(l,p):
    """un cuadro de cerca. n; quien = nombre de la placa; mx,my mirada; otro"""
    suelo(l,2600,(.13,.155,.20),(0,0,0));l.luz(540,330,1150,CAL,.42);n=p.get("n",9);lienzo(l,190,390,700,930,n,(p.v("mx",0),p.v("my",0)),1.5,p.v("otro",0))
    b=p.v("nombre",1);placa(l,540,1450,p.get("num",str(n)),p.get("quien","") if b>.5 else "",1.25)
    if p.get("gotea"):
        for i in range(5):u=((l.t*.22+i*.27)%1);x=260+i*138;l.pts([(x,1322),(x,1330+120*u)],15,(.16,.17,.26) if i==2 else (.40,.62,.58));l.circ(x,1332+120*u,11,(.16,.17,.26) if i==2 else (.40,.62,.58),0)
def fescucha(l,p):
    """Nora de cerca con los auriculares rojos. otro 0-1 = quién hay detrás; ondas"""
    c=l.c;suelo(l,2600,(.12,.145,.20),(0,0,0));l.luz(220,380,1000,CAL,.30);o=p.v("otro",0)
    l.red(690,210,330,470,16,(.60,.45,.20),12);l.red(716,236,278,418,8,(.045,.05,.07),6)
    if o>0:
        c.push_group();poly(l,[(420,1950),(520,1180),(690,900),(950,900),(1130,1180),(1190,1950)],(0,0,.008),0,curva=True);cara(l,820+14*math.sin(l.t*.8),590-10*o,235,"otro","normal",(-.5,.5),boca=p.v("sonrisa",0) or None);c.pop_group_to_source();c.paint_with_alpha(o)
    x=420;rp=ROPA["nora"];poly(l,[(-60,1980),(20,1500),(280,1330),(560,1330),(810,1500),(890,1980)],rp,18,curva=True);l.pts([(x,1130),(x,1350)],108,INK);l.pts([(x,1130),(x,1350)],82,PIEL);y=920+math.sin(l.t*1.7)*5;cara(l,x,y,275,"nora",p.get("expr","fija"),(p.v("mx",0),p.v("my",0)));cascos(l,x,y,275)
    if p.get("ondas",1):
        for k in(-1,1):
            for i in range(3):r=((l.t*.8+i/3)%1);l.pts([(x+k*(350+130*r)+k*math.cos(a)*40,y+20+math.sin(a)*(60+120*r)) for a in(-.9,-.45,0,.45,.9)],8,(1,.75,.7),al=.7*(1-r))
ES.update(jaqueca=fjaqueca,estufa=festufa,corte=fcorte,fuera=ffuera,acostado=facostado,galeria=fgaleria,obra=fobra,escucha=fescucha)
