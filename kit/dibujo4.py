"""Escenarios del 29-12-2026 (plan viral): El perro, El plástico, Los mismos pasos y La voz de tu madre. Se cargan solos al final de dibujo.py."""
import math
import dibujo as D
from dibujo import *
C=D.C
NV.update(vera=dict(base="mujer",pelo=(.42,.22,.12),ropa=(.33,.42,.62)),hugo=dict(base="chico",pelo=(.12,.10,.10),ropa=(.50,.60,.42)),irene=dict(base="mujer",pelo=(.16,.10,.14),ropa=(.93,.72,.26)),
 dani=dict(base="chico",pelo=(.34,.22,.12),ropa=(.28,.48,.58)),tendero=dict(base="chico",pelo=(.50,.50,.54),ropa=(.24,.44,.34),bigote=1))
ROPA.update({k:v["ropa"] for k,v in NV.items()})
NEGRO=(.045,.05,.075);BORDE=(.36,.43,.60);ORO=(.80,.64,.34)
def poly(l,q,f,w=9,col=INK,al=1,a=2,curva=False):l.pts(q,w,col,True,f,a,curva,al)
# ---------- El perro
def perro(l,x,y,s=1,dir=1,boca=0,alza=0,grune=0):
    """perro grande y negro, de lado. x,y = suelo bajo el pecho; dir 1 mira a la derecha; boca 0-1; alza = cabeza arriba"""
    g=math.sin(l.t*58)*2.2*grune;P_=lambda q:[(x+dir*a*s+g,y+b*s) for a,b in q];w=8*s
    l.pts(P_([(-175,-235),(-240,-270),(-285,-345-10*math.sin(l.t*3))]),34*s,BORDE);l.pts(P_([(-175,-235),(-240,-270),(-285,-345-10*math.sin(l.t*3))]),22*s,NEGRO)
    for q in(((-118,-150),(-132,-80),(-112,0)),((62,-150),(58,-80),(62,0)),((-150,-165),(-176,-85),(-152,0)),((108,-160),(112,-80),(112,0))):l.pts(P_(q),44*s,BORDE);l.pts(P_(q),31*s,NEGRO);u=q[-1];l.pts(P_([u,(u[0]+30,u[1])]),30*s,BORDE);l.pts(P_([u,(u[0]+28,u[1])]),19*s,NEGRO)
    if grune:
        for i in range(9):a=-130+i*25;l.pts(P_([(a,-272),(a-14,-306-8*math.sin(l.t*40+i))]),9*s,BORDE)
    poly(l,P_([(-190,-215),(-160,-280),(-30,-272),(90,-302),(168,-262),(160,-160),(66,-122),(-70,-142),(-172,-130)]),NEGRO,w,BORDE,curva=True)
    r=math.radians(-24*alza);ca=lambda q:[(150+(a-150)*math.cos(r)-(b+290)*math.sin(r),-290+(a-150)*math.sin(r)+(b+290)*math.cos(r)) for a,b in q]
    l.pts(P_(ca([(128,-268),(170,-320),(206,-372)])),104*s,BORDE);l.pts(P_(ca([(128,-268),(170,-320),(206,-372)])),90*s,NEGRO)
    poly(l,P_(ca([(176,-430),(168,-520),(226,-452)])),NEGRO,w,BORDE);poly(l,P_(ca([(214,-446),(226,-530),(262,-446)])),NEGRO,w,BORDE)
    if boca>0:poly(l,P_(ca([(262,-352),(336,-338+34*boca),(346,-318+38*boca),(262,-314),(226,-330)])),NEGRO,w,BORDE);poly(l,P_(ca([(256,-356),(350,-356),(338,-338+30*boca),(262,-344)])),(.30,.05,.06),0)
    poly(l,P_(ca([(162,-400),(196,-454),(250,-452),(286,-418),(366,-396),(376,-368),(350,-352),(262,-346),(196,-330),(164,-360)])),NEGRO,w,BORDE,curva=True)
    if boca>0:
        for i in range(5):poly(l,P_(ca([(272+i*19,-354),(290+i*19,-354),(281+i*19,-330)])),(1,1,.95),0,a=.8)
    l.circ(*P_(ca([(368,-386)]))[0],13*s,(.01,.01,.02),4*s,BORDE);e=P_(ca([(262,-412)]))[0];l.luz(*e,60*s,CAL,.6);l.circ(*e,9*s,(1,.80,.45),0)
    c=P_(ca([(118,-300),(150,-262),(196,-250)]));l.pts(c,36*s,INK);l.pts(c,24*s,ROJO);t=P_(ca([(176,-222)]))[0];l.circ(*t,17*s,ORO,5*s)
def fentrada(l,p):
    """recibidor de noche: la puerta lleva un espejo largo colgado. ojos / fig = lo que hay detrás, visto en el espejo"""
    suelo(l,1370,(.150,.170,.235),(.095,.09,.12));l.luz(240,480,900,FRIO,.24)
    x,y,w,h=430,230,520,1140;l.caja(x-34,y-34,w+68,h+34,(.24,.18,.15),16);l.caja(x,y,w,h,(.33,.19,.145),11)
    l.circ(x+w-44,y+640,27,(.72,.56,.30),8);l.caja(x+w-78,y+470,96,26,(.62,.48,.26),7);[l.circ(x+w-66+i*17,y+505+14*math.sin(i*.55),9,None,6,(.75,.77,.82),ry=7) for i in range(7)]
    ex,ey,ew,eh=520,360,300,690;l.red(ex-22,ey-22,ew+44,eh+44,40,(.52,.40,.22),12);l.red(ex,ey,ew,eh,26,(.075,.095,.15),8);c=l.c;c.save();c.rectangle(ex+5,ey+5,ew-10,eh-10);c.clip()
    c.set_source_rgb(.05,.06,.09);c.rectangle(ex,ey+eh*.80,ew,eh*.2);c.fill();poly(l,[(ex+70,ey+80),(ex+230,ey+80),(ex+230,ey+eh*.80),(ex+70,ey+eh*.80)],(.018,.02,.032),7,(.13,.15,.20))
    f=p.v("fig",0);o=p.v("ojos",0)
    if f>0:c.push_group();muneco(l,ex+168,ey+440,.78,"otro","pie",mira=(0,.4),boca=p.v("sonrisa",0) or None);c.pop_group_to_source();c.paint_with_alpha(f)
    elif o>0:
        for k in(-1,1):l.luz(ex+168+k*17,ey+214,26,(1,1,1),.4*o);l.circ(ex+168+k*17,ey+214,5.5,(1,1,1),0,al=o,a=.6)
    if p.get("vera",1):muneco(l,ex+96,ey+640,.82,"vera","pie",p.get("expr","normal"),(p.v("mx",.3),0),bi=(14,8),bd=(-14,-8))
    l.pts([(ex+30,ey+170),(ex+130,ey+20)],15,(.6,.7,.85),al=.16);l.pts([(ex+30,ey+300),(ex+210,ey+20)],8,(.6,.7,.85),al=.14);c.restore()
    l.red(330,1420,760,150,30,(.20,.21,.30),11);l.pts([(370,1448),(1050,1448)],6,(.32,.33,.44));l.pts([(370,1542),(1050,1542)],6,(.32,.33,.44))
    if p.get("perro",1):perro(l,p.v("x",290),1640,p.get("s",1.06),1,p.v("boca",0),p.v("alza",.35),p.v("grune",1))
def fperrop(l,p):
    """cara del perro, de frente. dientes 0-1; mx,my mirada; perro bueno pero que da miedo"""
    suelo(l,2600,(.095,.115,.18),(0,0,0));l.luz(860,420,1150,FRIO,.34);d=p.v("dientes",0);g=math.sin(l.t*52)*3*d;x=540+g;f=NEGRO;f2=(.095,.105,.15)
    poly(l,[(150,1960),(210,1500),(350,1240),(730,1240),(870,1500),(930,1960)],f,17,BORDE,curva=True)
    poly(l,[(372,980),(708,980),(752,1200),(790,1380),(290,1380),(328,1200)],f,17,BORDE,curva=False);l.pts([(310,1322),(540,1418),(770,1322)],112,INK);l.pts([(310,1322),(540,1418),(770,1322)],88,ROJO);l.circ(540,1552,100,ORO,13);l.circ(540,1552,84,None,5,(.60,.45,.20));l.txt(540,1567,"BRUNO",44,(.20,.13,.06),centro=True)
    for k in(-1,1):poly(l,[(x+k*120,560),(x+k*268,318),(x+k*288,690)],f,16,BORDE);poly(l,[(x+k*170,560),(x+k*250,410),(x+k*262,640)],(.16,.10,.12),0)
    poly(l,[(x-272,820),(x-250,620),(x-120,520),(x,505),(x+120,520),(x+250,620),(x+272,820),(x+216,1010),(x+130,1180),(x,1235),(x-130,1180),(x-216,1010)],f,17,BORDE,curva=True)
    poly(l,[(x-128,960),(x-70,880),(x,866),(x+70,880),(x+128,960),(x+138,1090),(x+66,1168),(x,1180),(x-66,1168),(x-138,1090)],f2,9,(.22,.26,.37),curva=True)
    if d>0:
        h=26+62*d;poly(l,[(x-118,1062),(x,1040),(x+118,1062),(x+92,1066+h),(x,1080+h),(x-92,1066+h)],(.26,.04,.05),9,INK,curva=True)
        for i in range(8):a=x-98+i*28;z=30 if i in(1,6) else 17;poly(l,[(a-11,1052),(a+11,1052),(a,1052+z+12*d)],(1,1,.95),0,a=.9)
        for i in range(7):a=x-82+i*27;poly(l,[(a-10,1066+h),(a+10,1066+h),(a,1066+h-15-9*d)],(1,1,.95),0,a=.9)
        for k in(-1,1):[l.pts([(x+k*(50+q*20),930+q*16),(x+k*(94+q*16),904+q*22)],7,(.22,.26,.37)) for q in range(3)]
    else:l.pts([(x,1010),(x,1062)],9,INK);l.pts([(x-82,1090),(x-34,1078),(x,1062),(x+34,1078),(x+82,1090)],10,INK)
    poly(l,[(x-56,916),(x,898),(x+56,916),(x+34,972),(x,990),(x-34,972)],(.012,.012,.02),8,BORDE,curva=True);l.circ(x-20,926,9,(.75,.8,.9),0,ry=5,al=.7)
    mx,my=p.v("mx",0)*15,p.v("my",0)*13
    for k in(-1,1):
        e=(x+k*122,768);l.luz(*e,190,CAL,.46);l.circ(*e,41,(1,.78,.40),9,INK,ry=38);l.circ(e[0]+mx,e[1]+my,17,INK,0,ry=21);l.circ(e[0]+mx-7,e[1]+my-9,5,(1,1,1),0,a=.5)
        l.pts([(e[0]+k*62,e[1]-(66-14*d)),(e[0]-k*50,e[1]-(58-30*d))],19,BORDE);l.pts([(e[0]+k*62,e[1]-(66-14*d)),(e[0]-k*50,e[1]-(58-30*d))],11,f)
def fchapa(l,p):
    """la chapa del collar en primer plano"""
    suelo(l,2600,(.055,.062,.095),(0,0,0));l.luz(760,560,1100,CAL,.30)
    for i in range(46):x=(i*197)%1180-50;y=(i*331)%2000-60;l.pts([(x,y),(x+16,y+44),(x+12,y+86)],8,(.10,.115,.165))
    l.pts([(-120,430),(540,520),(1200,410)],250,INK);l.pts([(-120,430),(540,520),(1200,410)],214,ROJO);l.pts([(-120,350),(540,440),(1200,330)],6,(.62,.10,.09));l.pts([(-120,512),(540,602),(1200,492)],6,(.62,.10,.09))
    l.circ(540,628,58,None,34,INK);l.circ(540,628,58,None,20,(.75,.77,.82));a=math.sin(l.t*1.5)*.035;c=l.c;c.save();c.translate(540,640);c.rotate(a);c.translate(-540,-640)
    l.circ(540,985,322,ORO,18);l.circ(540,985,284,None,8,(.60,.45,.20));l.circ(540,724,20,(.05,.05,.07),7);l.luz(430,860,360,(1,.95,.75),.5);n=p.v("n",2)
    l.txt(540,985,"BRUNO",128,(.20,.13,.06),centro=True)
    if n>1:al=min(1,n-1);l.txt(540,1078,"Calle Luna, 11",54,(.24,.16,.08),centro=True,al=al);l.txt(540,1146,"4.º B",54,(.24,.16,.08),centro=True,al=al)
    c.restore();m=p.v("dedo",1)
    if m>0:
        for q in((1010,1120,858,1010),(960,1560,800,1238)):l.pts([(q[0]+220*(2-m),q[1]+240),(q[0],q[1]),(q[2],q[3])],104,INK);l.pts([(q[0]+220*(2-m),q[1]+240),(q[0],q[1]),(q[2],q[3])],82,PIEL)
def fespejo(l,p):
    """el espejo de cerca: ella y, detrás, lo que hay. otro 0-1, cerca 0-1"""
    c=l.c;suelo(l,2600,(.33,.19,.145),(0,0,0));l.red(96,150,888,1500,90,(.52,.40,.22),20);l.red(150,204,780,1392,66,(.085,.105,.165),12);c.save();c.rectangle(160,214,760,1372);c.clip()
    c.set_source_rgb(.06,.07,.105);c.rectangle(100,1250,900,500);c.fill();poly(l,[(330,330),(840,330),(840,1250),(330,1250)],(.016,.018,.03),11,(.15,.175,.24));l.luz(300,500,700,FRIO,.20)
    o=p.v("otro",0);k=p.v("cerca",0)
    if o>0:c.push_group();muneco(l,625-20*k,1010+130*k,1.45+.75*k,"otro","pie",mira=(-.2,.5),boca=p.v("sonrisa",0) or None,bi=(16,8),bd=(-16,-8));c.pop_group_to_source();c.paint_with_alpha(o)
    muneco(l,360,1500,2.05,"vera","pie",p.get("expr","fija"),(p.v("mx",.5),p.v("my",0)),bi=(14,8),bd=(-14,-8))
    l.pts([(200,700),(470,240)],34,(.6,.7,.85),al=.13);l.pts([(200,960),(630,240)],16,(.6,.7,.85),al=.12);c.restore()
# ---------- El plástico en la puerta
def frendija(l,p):
    """canto de la puerta de cerca. cae 0-1: el plástico cae; abre 0-1; mano = quien lo pone; tuya = tu dedo, que se para antes de tocarlo"""
    c=l.c;suelo(l,2600,(.36,.205,.15),(0,0,0));ab=p.v("abre",0);x0=392
    for i in range(7):xx=560+i*100;l.pts([(xx,-60),(xx+14*math.sin(i),900),(xx-6,2000)],6,(.30,.165,.12))
    l.red(610,1010,190,360,26,(.62,.48,.26),13);l.circ(705,1130,60,(.76,.60,.32),12);l.circ(705,1286,19,(.03,.03,.04),7);poly(l,[(694,1290),(716,1290),(724,1336),(686,1336)],(.03,.03,.04),0)
    c.set_source_rgb(.017,.02,.032);c.rectangle(x0-10,-300,34+300*ab,2700);c.fill()
    if ab>0:l.luz(x0+120,900,700,CAL,.65*ab)
    poly(l,[(-300,-300),(x0-10,-300),(x0-10,2400),(-300,2400)],(.205,.135,.11),12)
    for q in(70,250):l.pts([(q,-60),(q+6,900),(q-4,2000)],8,(.155,.10,.082))
    l.pts([(x0+26+300*ab,-300),(x0+26+300*ab,2400)],11,INK);l.luz(760,360,1000,FRIO,.26)
    u=p.v("cae",0);n=p.v("pon",1);px,py=x0+10+30*u,770+1150*u*u
    if n>0:
        q=.5+.5*math.sin(l.t*5);l.luz(px,py,300,ROJO,(.42+.25*q)*n*(1-u));c.save();c.translate(px-260*(1-n),py+120*(1-n));c.rotate(math.radians(-9+140*u))
        l.pts([(-86,-44),(92,-30),(84,48),(-92,34)],9,(.93,.98,1),True,(.72,.88,.97),1.6,False,.80);l.pts([(-62,-22),(58,-12)],8,(1,1,1),al=.9);l.pts([(-66,4),(4,10)],6,(1,1,1),al=.7);c.restore()
        if u<.05:l.circ(px,py,150+12*q,None,10,ROJO,al=.9*n,a=3)
    m=p.v("mano",0)
    if m>0:
        d=(1-m)*430;f=(.006,.008,.016)
        for a,b in(((-160-d,1500+d),(210-d,850+d*.5)),((-190-d,1420+d),(236-d,742+d*.5))):l.pts([a,((a[0]+b[0])/2+40,(a[1]+b[1])/2-60),b,(b[0]+62,b[1]+(18 if b[1]<800 else -22))],86,BORDE);l.pts([a,((a[0]+b[0])/2+40,(a[1]+b[1])/2-60),b,(b[0]+62,b[1]+(18 if b[1]<800 else -22))],72,f)
    t=p.v("tuya",0)
    if t>0:
        d=(1-t)*560;q=[(1180+d,1420+d*.4),(860+d,1010+d*.4),(660+d,846+d*.4)];l.pts(q,112,INK);l.pts(q,90,PIEL)
        for k in range(3):z=[(1200+d,1480+k*70+d*.4),(910+d,1090+k*64+d*.4),(800+d,1010+k*70+d*.4),(850+d,1080+k*66+d*.4)];l.pts(z,96,INK);l.pts(z,76,PIEL)
    if p.get("tag"):al=p.v("tagal",1);l.red(500,560,500,130,20,(.055,.065,.10),9,ROJO,al=al);l.txt(750,650,p["tag"],72,(1,1,1),centro=True,al=al)
PX=(-760,-260,240,740,1240)
def fdesc(l,p):
    """rellano largo, de frente: cinco puertas. brilla 0-5: cuántas marcas se encienden; fig = x de quien las pone; abre = la quinta puerta; linterna"""
    c=l.c;n=p.v("luz",1)
    for co,y0,h0 in(((.215,.235,.245),-900,1864),((.150,.170,.185),960,460),((.125,.13,.155),1420,2300)):c.set_source_rgb(*[q*n for q in co]);c.rectangle(-1900,y0,4600,h0);c.fill()
    l.pts([(-1900,960),(400,962),(2700,964)],9,INK);l.pts([(-1900,1420),(400,1421),(2700,1420)],9,INK)
    for x in(-350,150,650,1150):l.red(x-10,250,100,52,16,tuple(q*(.35+.65*n) for q in(.95,.90,.72)),8);l.luz(x+40,280,560,CAL,.36*n)
    b=p.v("brilla",0);ab=p.v("abre",0)
    for i,x in enumerate(PX):
        l.caja(x-22,428,364,994,[q*n for q in(.15,.105,.09)],15);hoja=[q*(.35+.65*n) for q in((.34,.195,.145) if i%2 else (.30,.20,.17))]
        if i==4 and ab>0:
            c.set_source_rgb(.012,.014,.024);c.rectangle(x,450,320,968);c.fill();o=p.v("ojos",0)
            if o>0:
                c.save();c.rectangle(x,450,130*ab,968);c.clip()
                for k in(0,1):l.luz(x+40+k*46,770,60,(1,1,1),.5*o);l.circ(x+40+k*46,770,12,(1,1,1),0,al=o,a=.8)
                if p.v("sonrisa",0)>0:q=p.v("sonrisa",0);l.pts([(x+63-44*q,826),(x+63,826+26*q),(x+63+44*q,826)],8,(1,1,1))
                c.restore()
            xx=x+130*ab;poly(l,[(xx,450+26*ab),(x+320,450),(x+320,1418),(xx,1418+30*ab)],hoja,12);[poly(l,[(xx+34,q+8),(x+286,q),(x+286,q+r),(xx+34,q+r+10)],[z*.86 for z in hoja],8) for q,r in((510,360),(930,400))];l.circ(xx+34,930,17,ORO,7)
        else:
            l.caja(x,450,320,968,hoja,12);[l.caja(x+40,q,240,r,[z*.86 for z in hoja],8) for q,r in((510,360),(930,400))];l.circ(x+38,930,17,ORO,7)
        l.caja(x+112,466,96,34,ORO,6);l.txt(x+160,494,"4."+"ABCDE"[i],27,INK,centro=True);l.circ(x+160,600,10,(.05,.05,.06),5,ORO)
        poly(l,[(x+18,1440),(x+302,1440),(x+330,1496),(x-10,1496)],[q*n for q in(.36,.27,.20)],8)
        if i<4:
            q=min(1,max(0,b-i));l.pts([(x-13,1086),(x+17,1091),(x+15,1110),(x-15,1105)],4,(.95,1,1),True,(.75,.90,.98),1,False,.95)
            if q>0:l.luz(x+2,1098,170,ROJO,.75*q);l.circ(x+2,1098,(44+5*math.sin(l.t*6+i))*(1.6-.6*q),None,9,ROJO,al=q)
    f=p.get("fig")
    if f is not None:
        fx=p.v("fig");muneco(l,fx,1190,1.18,"otro","pie",espalda=False,mira=(p.v("mf",.9),.3),bi=(16,8),bd=(-54*p.v("brazo",1),-34*p.v("brazo",1)))
        if p.v("linterna",0)>0:l.luz(fx+190,1040,360,(1,.96,.80),.8*p.v("linterna",0))
    if p.get("dia"):dx=p.v("dx",540);l.red(dx-250,130,500,120,18,(.055,.065,.10),8,(.30,.34,.46));l.txt(dx,214,p["dia"],66,(1,1,1),centro=True)
# ---------- Los mismos pasos
def facera(l,p):
    """calle de noche en perspectiva; ella viene hacia nosotros y él detrás. yo / el = x; d = lo cerca que está él"""
    c=l.c;c.set_source_rgb(.045,.06,.125);c.rectangle(-900,-900,2900,3700);c.fill();l.circ(820,210,52,(.93,.91,.80),0);l.luz(820,210,330,FRIO,.45);hy=860
    for k in(-1,1):
        X=lambda u:540+k*(70+1060*u)
        for i,(a,b,h) in enumerate(((.62,1.5,980),(.30,.62,700),(.13,.30,500),(.04,.13,360))):
            co=[(.17,.15,.20),(.145,.14,.195),(.12,.125,.18),(.095,.105,.16)][i];poly(l,[(X(a),hy+a*620),(X(a),hy-h*(.35+a)),(X(b),hy-h*(.35+b)),(X(b),hy+b*620)],co,10)
            for r in range(3):
                for q in(.25,.62):u0=a+(b-a)*q;u1=a+(b-a)*(q+.2);y=lambda u,v:hy-h*(.35+u)*v;v=.24+r*.24;lit=(i*3+r*2+int(q*9)+(k>0))%5==0;poly(l,[(X(u0),y(u0,v)),(X(u0),y(u0,v+.13)),(X(u1),y(u1,v+.13)),(X(u1),y(u1,v))],CAL if lit else (.06,.08,.15),5)
    c.set_source_rgb(.075,.08,.115);[c.line_to(*q) for q in((-900,2400),(520,hy),(560,hy),(1980,2400))];c.fill();c.set_source_rgb(.13,.135,.175)
    for k in(-1,1):[c.line_to(*q) for q in((540+k*20,hy),(540+k*70,hy),(540+k*1900,2400),(540+k*760,2400))];c.fill();l.pts([(540+k*20,hy),(540+k*760,2400)],10,INK)
    for i in range(7):u=(i+.5)/7;y=hy+30+980*u**1.8;l.pts([(540,y),(540,y+10+80*u)],3+16*u,(.62,.62,.56),al=.65)
    if p.get("cebra"):
        for i in range(8):xx=180+i*104;poly(l,[(xx,1330),(xx+58,1330),(xx+44+(xx-540)*.12,1420),(xx-24+(xx-540)*.12,1420)],(.74,.75,.72),0,al=.9)
    for k,u in((-1,.16),(1,.34),(-1,.62)):x=540+k*(70+600*u);y=hy+u*640;h=250+620*u;l.pts([(x,y),(x,y-h),(x-k*70*(.4+u),y-h-14)],8+16*u,INK);l.luz(x-k*70*(.4+u),y-h,170+460*u,CAL,.62);l.circ(x-k*70*(.4+u),y-h-4,8+12*u,(1,.92,.7),0);l.luz(x-k*60,y,120+330*u,CAL,.26)
    if p.get("semaforo",1):l.pts([(930,1560),(930,1010)],24,INK);l.pts([(930,1560),(930,1010)],11,(.26,.29,.36));l.red(880,850,100,190,20,(.05,.055,.08),10);l.circ(930,900,30,ROJO,7);l.luz(930,900,300,ROJO,.6);l.circ(930,985,30,(.06,.14,.10),7)
    d=p.v("d",.2);e=p.v("el",400)
    if p.get("hay",1):z=.30+.62*d;y=hy+110+290*d;o=p.v("quieto",0);muneco(l,e,y+(0 if o else abs(math.sin(l.t*7.4))*-9*z),z,"otro","pie" if o else "anda",mira=(p.v("me",.2),0),bi=(18,10),bd=(-18,-10))
    if p.get("ella",1):
        x=p.v("yo",470);a=math.sin(l.t*7.4)*14;l.c.set_source_rgba(0,0,0,.4);l.c.save();l.c.translate(x,1625);l.c.scale(1,.16);l.c.arc(0,0,150,0,7);l.c.restore();l.c.fill()
        muneco(l,x,1330-abs(math.sin(l.t*7.4))*10,1.16,"irene","anda",p.get("expr","normal"),(p.v("mx",.5),p.v("my",0)),bi=(16+a*.5,12+a),bd=(-16+a*.5,-12+a))
    for i in range(12):yy=(l.t*1400+i*331)%2200-150;xx=(i*137)%1080;l.pts([(xx,yy),(xx-10,yy+58)],3,(.5,.6,.8),al=.28)
def fmira(l,p):
    """alguien mira desde la calle una ventana encendida. fig 0-1"""
    fcalle(l,P(luzv=p.get("luzv",1),coche=0,otro=0,_t=p["_t"]));f=p.v("fig",1)
    if f>0:l.c.push_group();muneco(l,430,1640,1.75,"otro","pie",espalda=True,bi=(14,6),bd=(-14,-6));l.c.pop_group_to_source();l.c.paint_with_alpha(f)
def ffachada(l,p):
    """tienda abierta de noche, vista desde la calle. x = ella; el / d = quien la sigue"""
    c=l.c;suelo(l,1380,(.115,.115,.165),(.085,.088,.12));l.circ(900,190,48,(.93,.91,.80),0);l.luz(900,190,300,FRIO,.4)
    for i in range(3):l.caja(70+i*330,300,200,240,(.06,.08,.15),10);l.pts([(170+i*330,300),(170+i*330,540)],8,INK)
    l.caja(60,600,960,150,(.20,.30,.30),14);l.txt(420,712,"ABIERTO",104,(1,.96,.86),centro=True);l.red(730,618,250,114,20,(.05,.055,.08),9);l.txt(855,704,"24 H",82,ROJO,centro=True);l.luz(855,680,330,ROJO,.5)
    l.caja(90,770,560,600,(.86,.90,.84),15);l.luz(400,1100,1000,(.95,1,.88),.62)
    for r in range(3):
        l.caja(110,930+r*150,520,16,(.40,.44,.44),6)
        for i in range(8):co=[(.86,.70,.36),(.42,.62,.76),(.62,.76,.50),(.74,.52,.36)][(i+r)%4];l.caja(126+i*63,850+r*150,46,78,co,6,a=1.2)
    a=p.v("abre",0);l.caja(690,770,290,606,(.95,.97,.90),15);l.luz(835,1100,520,(.95,1,.88),.45);l.pts([(700+250*0,780),(700+280*(1-a),780+20*a),(700+280*(1-a),1366-10*a),(700,1366)],12,INK,True,(.40,.55,.58),curva=False,al=.75)
    c.set_source_rgba(.95,1,.85,.16);[c.line_to(*q) for q in((690,1380),(980,1380),(1160,1900),(560,1900))];c.fill()
    if p.get("hay",1):z=.55+.5*p.v("d",.2);muneco(l,p.v("el",120),1420+150*p.v("d",.2),z,"otro","anda",mira=(.7,0),bi=(16,8),bd=(-16,-8))
    a_=math.sin(l.t*7.4)*16;muneco(l,p.v("x",560),1440-abs(math.sin(l.t*7.4))*10,1.22,"irene","anda",espalda=True,bi=(18+a_,14),bd=(-18+a_,-14))
def ftienda(l,p):
    """tienda abierta de noche. refl 0-1: quién se ve reflejado en la nevera; ella, tendero"""
    c=l.c;fl=1 if math.sin(l.t*13)<.97 else .7;suelo(l,1400,[q*fl for q in(.50,.56,.55)],(.34,.36,.37));[l.pts([(540+(i-3)*150,1400),(540+(i-3)*420,2050)],6,(.27,.29,.30)) for i in range(7)]
    for x in(230,720):l.red(x,110,300,44,14,(1,1,.95),8);l.luz(x+150,130,560,(.9,1,.95),.42*fl)
    l.caja(470,430,250,970,(.03,.045,.09),18,(.30,.33,.37));l.pts([(595,440),(595,1396)],10,(.30,.33,.37));l.luz(660,700,240,CAL,.4);l.red(452,262,290,120,24,(.05,.055,.08),10);l.txt(597,350,"24 H",84,ROJO,centro=True);l.luz(597,320,330,ROJO,.4)
    l.caja(760,430,330,560,(.40,.45,.45),10)
    for r in range(3):
        l.caja(760,590+r*180,330,18,(.24,.27,.28),6)
        for i in range(5):co=[(.86,.70,.36),(.42,.62,.76),(.62,.76,.50),(.80,.80,.84),(.74,.52,.36)][(i+r*2)%5];l.caja(772+i*63,500+r*180,52,88,co,6,a=1.2)
    x,y,w,h=30,360,400,1040;l.caja(x,y,w,h,(.70,.74,.76),15);l.caja(x+22,y+34,w-44,h-150,(.055,.085,.13),11);c.save();c.rectangle(x+28,y+40,w-56,h-162);c.clip();l.luz(x+200,y+300,520,(.6,.85,1),.40)
    for r in range(5):
        l.pts([(x+20,y+196+r*172),(x+w-20,y+196+r*172)],7,(.35,.45,.52))
        for i in range(7):co=[(.36,.60,.48),(.72,.50,.30),(.50,.62,.80),(.76,.70,.42)][(i+r)%4];q=x+48+i*51;l.pts([(q,y+190+r*172),(q,y+110+r*172)],30,INK,al=.9);l.pts([(q,y+190+r*172),(q,y+110+r*172)],22,co,al=.85);l.pts([(q,y+104+r*172),(q,y+84+r*172)],13,co,al=.85)
    o=p.v("refl",0)
    if o>0:c.push_group();muneco(l,x+220,y+650,1.32,"otro","pie",mira=(.6,.2),boca=p.v("sonrisa",0) or None);c.pop_group_to_source();c.paint_with_alpha(o)
    l.pts([(x+50,y+420),(x+290,y+50)],26,(.85,.95,1),al=.16);l.pts([(x+50,y+640),(x+360,y+130)],12,(.85,.95,1),al=.14);c.restore();l.pts([(x+w-34,y+380),(x+w-34,y+620)],16,INK)
    if p.get("ella",1):muneco(l,p.v("x",500),1330,1.22,"irene","pie",p.get("expr","susto"),(p.v("mx",.8),0),bi=(14,8),bd=(-40*p.v("senala",0)-14,-20*p.v("senala",0)-10))
    if p.get("tendero",1):muneco(l,850,1300,1.22,"tendero","pie",p.get("expr_t","normal"),(p.v("mt",-.8),0),bi=(30,-60),bd=(-16,20))
    l.caja(690,1170,480,60,(.62,.44,.28),12);l.caja(710,1230,460,420,(.44,.30,.20),13);l.red(950,1060,170,112,14,(.16,.18,.22),10);l.caja(970,1030,120,40,(.40,.85,.60),7)
def ftras(l,p):
    """primer plano con alguien detrás. otro 0-1, sonrisa"""
    c=l.c;suelo(l,2600,p.get("fondo",(.16,.20,.22)),(0,0,0));l.luz(200,360,1000,p.get("col",FRIO),.36);o=p.v("otro",0)
    if o>0:
        c.push_group();x,y=800+20*math.sin(l.t*.8),640-10*o;poly(l,[(440,1900),(500,1200),(660,960),(940,960),(1130,1200),(1180,1900)],(0,0,.008),0,curva=True);cara(l,x,y,230,"otro","normal",(-.5,.5),boca=p.v("sonrisa",0) or None);c.pop_group_to_source();c.paint_with_alpha(o)
    q=p.get("quien","irene");rp=ROPA[q];x=400;poly(l,[(-60,1980),(20,1500),(270,1330),(530,1330),(780,1500),(860,1980)],rp,18,curva=True);l.pts([(x,1130),(x,1350)],108,INK);l.pts([(x,1130),(x,1350)],82,PIEL);cara(l,x,930+math.sin(l.t*1.7)*5,280,q,p.get("expr","fija"),(p.v("mx",.6),p.v("my",0)))
def fnumeros(l,p):
    """números de emergencia en grande. filas=[[número,país],...]; n = cuántas se ven"""
    suelo(l,2600,(.055,.075,.145),(0,0,0));l.luz(540,760,1000,FRIO,.30);F=p.get("filas",[]);n=p.v("n",len(F));y=470
    for i,(a,b) in enumerate(F):
        q=min(1,max(0,n-i))
        if q>0:z=1+.12*math.sin(q*math.pi);l.red(540-410*z,y,820*z,330,44,(.93,.92,.88) if not i else (.93,.92,.88),13,INK,al=q);l.txt(540,y+212,a,215*z,(.80,.10,.09),centro=True,al=q);l.txt(540,y+294,b,64,(.12,.15,.25),centro=True,al=q)
        y+=390
def fboton(l,p):
    """cinco toques al botón de encendido. n 0-5"""
    c=l.c;suelo(l,2600,(.07,.09,.16),(0,0,0));l.luz(500,800,1000,FRIO,.34);n=p.v("n",0);k=int(n+1e-6);f=n-k;pu=1 if 0<f<.5 else 0
    q=[(-160,1500),(120,1290),(330,1240)];l.pts(q,230,INK);l.pts(q,204,PIEL);l.red(300,330,480,1010,64,(.03,.035,.055),18,(.28,.32,.42));l.red(326,358,428,954,44,(.09,.13,.24) if k<5 else (.52,.05,.05),6)
    if k<5:l.txt(540,800,str(max(1,k+(1 if pu else 0))) if n>0 else "",330,(1,1,1),centro=True);[l.circ(400+i*70,980,20,ROJO if i<k+pu else (.24,.29,.42),6) for i in range(5)]
    else:l.txt(540,770,"SOS",190,(1,1,1),centro=True);l.txt(540,868,"Llamando a",50,(1,.86,.84),centro=True);l.txt(540,930,"emergencias",50,(1,.86,.84),centro=True);l.luz(540,800,760,ROJO,.5)
    b=782-12*pu;l.red(b,560,30,170,10,ROJO,9);l.luz(b+20,640,220,ROJO,.7)
    d=26*(1-pu);q=[(1200,1080),(980+d,790),(836+d,650)];l.pts(q,112,INK);l.pts(q,90,PIEL)
    for i in range(4):z=[(330-14*i*0,1010+i*86),(250,1030+i*86)];l.pts(z,84,INK);l.pts(z,64,PIEL)
# ---------- La voz de tu madre
def telefono(l,x,y,s=1,al=1):l.red(x-20*s,y-42*s,40*s,84*s,9*s,(.03,.04,.06),7*s);l.luz(x,y,300*s,(.55,.8,1),.5*al)
def fsalita(l,p):
    """madre e hijo en el sofá. tel "yo" | "ella" | "" ; expr, expr_m, mira, mira_m"""
    suelo(l,1360,(.165,.150,.215),(.10,.085,.13))
    for i in range(6):l.pts([(60+i*200,-60),(60+i*200,1356)],6,(.19,.175,.25))
    l.caja(90,300,330,360,(.05,.08,.17),16,(.26,.24,.34));l.circ(330,390,38,(.93,.91,.80),0);l.luz(330,390,230,FRIO,.35);l.pts([(255,305),(255,655)],10,(.26,.24,.34));l.pts([(95,480),(415,480)],10,(.26,.24,.34))
    for k,(x,y,w,h) in enumerate(((560,300,190,230),(800,340,170,190))):l.caja(x,y,w,h,(.40,.30,.20),12);l.caja(x+18,y+18,w-36,h-36,(.55,.60,.58) if k else (.62,.52,.44),6)
    cara(l,655,430,46,"dani","normal",parp=False);cara(l,885,450,38,"madre","normal",parp=False)
    x=1010;l.pts([(x,1360),(x,830)],15,INK);poly(l,[(x-75,830),(x-42,690),(x+42,690),(x+75,830)],CAL,9);l.luz(x,800,800,CAL,.46);l.luz(540,1700,900,FRIO,.22+.05*math.sin(l.t*7))
    s=(.26,.36,.34);l.red(70,900,900,350,64,s,14);l.red(50,1150,940,190,48,(.31,.42,.40),14);l.red(10,1020,135,330,50,s,14);l.red(900,1020,135,330,50,s,14)
    T_=p.get("tel","yo");e=T_=="ella"
    muneco(l,330,1220,1.22,"madre","sent",p.get("expr_m","normal"),(p.v("mira_m",0),p.v("baja_m",.2)),bi=(80,125) if e else (18,-62),bd=(-18,62),boca=p.v("boca_m",0) or None)
    if e:telefono(l,330-106,1220-334,1.15)
    else:poly(l,[(286,1064),(376,1064),(384,1128),(278,1128)],(.62,.30,.42),8,curva=True);l.pts([(300,1060),(270,990)],7,(.8,.8,.84));l.pts([(362,1060),(396,992)],7,(.8,.8,.84))   # calceta
    muneco(l,720,1220,1.22,"dani","sent",p.get("expr","normal"),(p.v("mira",0),p.v("baja",0)),bi=(18,-40),bd=(-80,-125) if T_=="yo" else (-18,40))
    if T_=="yo":telefono(l,720+106,1220-334,1.15)
def fmascara(l,p):
    """quien llama: una figura sin cara con la máscara de la madre. m 0-1: la máscara tapa la cara"""
    c=l.c;suelo(l,2600,(.085,.10,.165),(0,0,0));l.luz(250,520,1000,FRIO,.40);l.luz(900,1300,700,ROJO,.10);m=p.v("m",1);y=790+math.sin(l.t*1.6)*5
    poly(l,[(90,1960),(170,1420),(400,1200),(680,1200),(910,1420),(990,1960)],(0,0,.01),0,curva=True);l.pts([(540,1000),(540,1260)],130,(0,0,.01));cara(l,540,y,268,"otro","normal",(0,.2),boca=p.v("sonrisa",.9*(1-m)) or None)
    for i in range(4):r=((l.t*.7+i/4)%1);l.pts([(858+math.cos(a)*(40+180*r),820+math.sin(a)*(40+180*r)) for a in(-.7,-.35,0,.35,.7)],8,(.6,.85,1),al=.8*(1-r))
    l.red(792,730,58,180,18,(.03,.04,.06),9,(.30,.34,.44));l.luz(820,820,280,(.55,.85,1),.55)
    a=1-m;mx,my=540-300*a,y+330*a;c.save();c.translate(mx,my);c.rotate(math.radians(-24*a));l.pts([(0,250),(10,560),(30,900)],34,INK);l.pts([(0,250),(10,560),(30,900)],20,(.62,.46,.30))
    l.pts([(math.cos(i*math.pi/8)*318,-26+math.sin(i*math.pi/8)*(330 if math.sin(i*math.pi/8)<0 else 318)) for i in range(16)],12,INK,True,(.96,.95,.92),2);cara(l,0,0,250,"madre",p.get("expr","susto"),(0,0),parp=False)
    [l.pts([(k*92,60),(k*96,60+70+60*((l.t*.8+.3*(k>0))%1))],13,(.45,.70,.95)) for k in(-1,1)];c.restore()
    h=(mx+36,my+900 if False else min(1650,my+640));l.pts([(h[0]+330,2000),(h[0]+190,h[1]+110),(h[0]-10,h[1])],120,(.10,.12,.18));l.pts([(h[0]+330,2000),(h[0]+190,h[1]+110),(h[0]-10,h[1])],100,(0,0,.01))
def favisos(l,p):
    """tres sellos rojos que van saliendo. n; textos"""
    fmascara(l,P(m=1,expr="susto",_t=p["_t"]));l.c.set_source_rgba(.03,.04,.08,.72);l.c.rectangle(-900,-900,2900,3700);l.c.fill();n=p.v("n",3);c=l.c
    for i,(t,x,y,a) in enumerate(zip(p.get("textos",["PRISA","DINERO","SECRETO"]),(500,570,520),(470,760,1050),(-6,4,-3))):
        q=min(1,max(0,n-i))
        if q>0:z=1+.6*(1-q);c.save();c.translate(x,y);c.rotate(math.radians(a));c.scale(z,z);l.red(-380,-110,760,216,26,(.96,.95,.92),14,ROJO,al=q);l.txt(0,52,t,150,(.82,.10,.09),centro=True,al=q);c.restore()
def fsusurro(l,p):
    """madre e hijo se dicen la palabra secreta al oído. n = letras escritas"""
    suelo(l,2600,(.15,.14,.215),(0,0,0));l.luz(540,420,1100,CAL,.36)
    for x,q,m in((250,"madre",1),(830,"dani",-1)):poly(l,[(x-310,1980),(x-240,1560),(x-90,1400),(x+90,1400),(x+240,1560),(x+310,1980)],ROPA[q],17,curva=True);l.pts([(x,1230),(x,1420)],100,INK);l.pts([(x,1230),(x,1420)],76,PIEL);cara(l,x+m*20,1070+math.sin(l.t*1.7+m)*5,225,q,"normal",(m*.9,0),boca=.35)
    l.red(150,330,780,330,80,(.96,.95,.92),14);poly(l,[(330,650),(440,650),(330,760)],(.96,.95,.92),0);l.pts([(326,656),(328,762),(444,656)],14,INK,curva=False);n=int(p.v("n",6))
    for i in range(6):x=236+i*122;l.pts([(x-38,590),(x+38,590)],12,(.12,.15,.25));i<n and l.txt(x,560,"*",150,ROJO,centro=True)
ES.update(entrada=fentrada,perrop=fperrop,chapa=fchapa,espejo=fespejo,rendija=frendija,desc=fdesc,acera=facera,tienda=ftienda,mira=fmira,fachada=ffachada,tras=ftras,numeros=fnumeros,boton=fboton,salita=fsalita,mascara=fmascara,avisos=favisos,susurro=fsusurro)
