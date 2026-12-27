"""Escenarios horizontales (1920x1080) para los vídeos largos. Mismo estilo que dibujo.py.
escena(nombre, p, t, cam, tl) -> imagen BGR. cam=(x,y,zoom) con centro en 960,540."""
import cairocffi as C,numpy as np,math,random,cv2
import dibujo as d
from dibujo import L,P,INK,PIEL,ROJO,CAL,FRIO,ease,cara,muneco
W,H=1920,1080
VERDE=(.24,.42,.40);PELO=(.10,.085,.12)
_mz={}
def fondo(l,y,pared,su,linea=True):
    c=l.c;c.set_source_rgb(*pared);c.rectangle(-900,-900,3800,3000);c.fill();c.set_source_rgb(*su);c.rectangle(-900,y,3800,2200);c.fill()
    if linea:l.pts([(-800,y),(960,y+2),(2800,y)],9,INK)
def tinte(l,col,al):l.c.set_source_rgba(*col,al);l.c.rectangle(-900,-900,3800,3000);l.c.fill()
def pelo(l,x,y,r,espalda=False,mira=(0,0),expr="normal"):
    """Adrián: pelo negro revuelto y gafas redondas"""
    w=max(4,r*.09)
    if espalda:l.pts([(x-r*1.05,y+r*.5),(x-r*1.12,y-r*.3),(x-r*.8,y-r*1.05),(x-r*.2,y-r*1.32),(x+r*.4,y-r*1.22),(x+r*.95,y-r*.9),(x+r*1.12,y-r*.2),(x+r*1.05,y+r*.6),(x+r*.55,y+r*1.12),(x-r*.55,y+r*1.12)],w,INK,True,PELO);return
    l.pts([(x-r*1.06,y+r*.05),(x-r*1.14,y-r*.5),(x-r*.86,y-r*1.08),(x-r*.42,y-r*1.22),(x-r*.2,y-r*1.48),(x+r*.15,y-r*1.24),(x+r*.6,y-r*1.36),(x+r*.88,y-r*1.0),(x+r*1.16,y-r*.5),(x+r*1.04,y+r*.05),(x+r*.82,y-r*.42),(x+r*.42,y-r*.62),(x+r*.1,y-r*.42),(x-r*.3,y-r*.62),(x-r*.7,y-r*.36)],w,INK,True,PELO)
    mx,my=mira[0]*r*.28,mira[1]*r*.2
    for s in(-1,1):l.circ(x+s*r*.36+mx,y+r*.08+my,r*.30,None,w*.62,(.16,.17,.22),a=1)
    l.pts([(x-r*.07+mx,y+r*.05+my),(x+mx,y+my),(x+r*.07+mx,y+r*.05+my)],w*.6,(.16,.17,.22))
def etiqueta(l,x,y,s):l.caja(x-13*s,y,26*s,20*s,(.93,.93,.90),4*s,a=.8)     # camiseta del revés: se ve la etiqueta
def adri(l,x,y,s=1,pose="pie",expr="normal",mira=(0,0),espalda=False,bi=(20,10),bd=(-20,-10),reves=False,inclina=0):
    cu=muneco(l,x,y,s,"adri",pose,expr,mira,espalda,ropa=VERDE,bi=bi,bd=bd,inclina=inclina);hx,hy=cu[0]+inclina*.4*s,cu[1]-74*s
    pelo(l,hx,hy,80*s,espalda,mira,expr)
    if reves and not espalda:etiqueta(l,cu[0],cu[1]+26*s,s*1.3)
    return hx,hy
def planta(l,x,y,s,v=1,hoja=0,tierra=0):
    """x,y = base de la maceta. v: 1 viva, 0 seca"""
    v=max(0,min(1,v));verde=(.25,.56,.34);seco=(.46,.36,.20);col=tuple(a*v+b*(1-v) for a,b in zip(verde,seco));B=y-150*s
    for i,(a,g) in enumerate(((-62,1.0),(58,1.05),(-34,1.25),(30,1.3),(-8,1.45),(14,1.1),(-50,.75),(46,.8))):
        an=a*(1+.75*(1-v))+(1-v)*22*(1 if a>0 else -1);lg=215*s*g*(.72+.28*v);an=math.radians(an+math.sin(l.t*1.1+i)*1.4);tx,ty=x+math.sin(an)*lg,B-math.cos(an)*lg+(1-v)*95*s*abs(math.sin(an))
        mx,my=(x+tx)/2-10*s*math.sin(an),(B+ty)/2-34*s*v;l.pts([(x,B),(mx,my),(tx,ty)],7*s,tuple(q*.7 for q in col))
        dx,dy=tx-mx,ty-my;n=math.hypot(dx,dy) or 1;nx,ny=-dy/n,dx/n;w=30*s*(.45+.55*v)
        l.pts([(mx,my),(mx+dx*.5+nx*w,my+dy*.5+ny*w),(tx,ty),(mx+dx*.5-nx*w,my+dy*.5-ny*w)],6*s,INK,True,tuple(q*(1-.08*(i%3)) for q in col))
    if hoja>0:
        h=hoja;tx,ty=x+26*s,B-150*s*h;l.pts([(x+4*s,B),(x+6*s,B-70*s*h),(tx-10*s,ty+34*s*h)],8*s,(.30,.62,.34));l.pts([(x+8*s,ty+48*s*h),(x-22*s*h+10*s,ty+8*s),(tx-4*s,ty-46*s*h),(x+66*s*h,ty+2*s)],6*s,INK,True,(.38,.80,.42))
    l.pts([(x-82*s,y-150*s),(x+82*s,y-150*s),(x+60*s,y),(x-60*s,y)],9*s,INK,True,(.60,.34,.24),curva=False);l.caja(x-94*s,y-168*s,188*s,40*s,(.68,.40,.28),9*s)
def ventana(l,x,y,w,h,dia=False,tarde=False):
    l.caja(x,y,w,h,(.62,.74,.84) if dia else (.05,.08,.17),16,(.20,.24,.34));c=l.c;c.save();c.rectangle(x+8,y+8,w-16,h-16);c.clip()
    if not dia:
        l.circ(x+w*.72,y+h*.24,w*.10,(.93,.91,.80),0);l.luz(x+w*.72,y+h*.24,w*.7,FRIO,.4)
    r=random.Random(4)
    for i in range(6):
        bw=w*.2;bx=x+i*bw*.86-10;bh=h*(.22+.3*r.random());c.set_source_rgb(*((.46,.56,.66) if dia else (.03,.045,.10)));c.rectangle(bx,y+h-bh,bw,bh);c.fill()
        for k in range(5):
            if r.random()<.5 and not dia:c.set_source_rgba(*CAL,.55);c.rectangle(bx+10+(k%2)*28,y+h-bh+16+(k//2)*34,14,18);c.fill()
    c.restore();l.pts([(x+w/2,y+6),(x+w/2,y+h-6)],10,(.20,.24,.34));l.pts([(x+6,y+h*.5),(x+w-6,y+h*.5)],10,(.20,.24,.34))
def estante(l,x,y,w,h):
    l.caja(x,y,w,h,(.26,.17,.13),13);r=random.Random(7);n=4
    for k in range(n):
        yy=y+18+k*(h-26)/n;hh=(h-26)/n-14;l.caja(x+18,yy,w-36,hh,(.12,.085,.08),6);q=x+28
        while q<x+w-70:
            b=r.choice((18,24,30));a=hh*r.uniform(.6,.9);cl=r.choice(((.34,.42,.55),(.50,.42,.28),(.30,.46,.42),(.55,.52,.50),(.38,.30,.44)))
            if r.random()<.82:l.caja(q,yy+hh-a,b,a,cl,4,a=1)
            q+=b+3
def espejo(l,x,y,w,h,aliento=0,vaho=0):
    l.red(x-20,y-20,w+40,h+40,40,(.44,.32,.18),13);l.red(x,y,w,h,26,(.13,.19,.27),9);c=l.c;c.save();c.rectangle(x+6,y+6,w-12,h-12);c.clip()
    for k in(0,70):l.pts([(x-40+k,y+h*.62),(x+w*.8+k,y-40)],26 if k else 46,(.55,.68,.82),al=.10)
    if aliento:l.circ(x+w*.5,y+h*.27,34+6*math.sin(l.t*1.3),(.78,.86,.94),0,al=.13+.08*math.sin(l.t*1.3))
    if vaho:l.luz(x+w*.5,y+h*.28,w*.55,(.85,.92,1),.75*vaho)
    c.restore()
def movil(l,x,y,s,gira=0):l.red(x-18*s,y-34*s,36*s,68*s,8*s,(.03,.04,.06),6*s)
# ---------- escenarios
def fsalon(l,p):
    dia=p.get("dia",0);fondo(l,800,(.36,.42,.48) if dia else (.115,.15,.235),(.26,.24,.24) if dia else (.075,.09,.15));ventana(l,170,150,330,360,dia)
    l.caja(1130,170,190,140,(.17,.20,.30),11);l.pts([(1150,290),(1200,220),(1240,265),(1290,195)],7,(.45,.52,.62));l.caja(1345,200,110,110,(.17,.20,.30),11);l.circ(1400,255,26,(.50,.42,.28),5)
    l.caja(-120,120,190,682,(.045,.055,.09),14)                                     # hueco del pasillo
    if p.get("espejo"):espejo(l,-60,240,70,380,1)
    l.pts([(1180,800),(1180,470)],14,INK);l.pts([(1110,470),(1140,350),(1220,350),(1250,470)],9,INK,True,CAL if not dia else (.75,.70,.60),curva=False)
    if not dia:l.luz(1180,470,760,CAL,.45)
    so=(.30,.37,.46);l.red(520,470,640,300,56,so,14);l.red(490,650,700,170,46,tuple(q*1.12 for q in so),14);l.red(455,560,110,290,46,so,14);l.red(1115,560,110,290,46,so,14)
    mant=(.70,.60,.46);l.pts([(930,462),(1080,458),(1092,640),(1070,745),(950,752),(938,640)],10,INK,True,mant);[l.pts([(944,q),(1086,q-4)],6,(.52,.42,.32)) for q in(520,590,680)]
    l.circ(1010,640,30,(.36,.22,.13),0,ry=24);l.circ(1010,640,17,mant,0,ry=13)
    if p.get("adri"):
        e=p.get("expr","normal");po=p.get("portatil");hx,hy=adri(l,790,745,1.0,"sent",e,(0,.7 if po else 0),bi=(16,-62) if po else (18,-20),bd=(-16,62) if po else (-18,20))
        if po:l.pts([(680,716),(900,716),(884,600),(696,600)],8,INK,True,(.16,.18,.24),curva=False);l.pts([(660,730),(920,730)],14,INK);l.luz(790,560,380,(.6,.8,1),.75)
    if p.get("pie"):adri(l,1290,770,1.12,"pie","fija",(.9,.4),bi=(12,6),bd=(-14,-34));
    planta(l,1590,905,1.12,p.v("vida",1),p.v("hoja",0));l.caja(1470,905,240,26,(.24,.16,.12),9);[l.pts([(q,930),(q,1010)],13,INK) for q in(1495,1685)]
def fmaceta(l,p):
    dia=p.get("dia",0);fondo(l,900,(.40,.46,.52) if dia else (.12,.155,.24),(.30,.21,.16) if dia else (.17,.115,.09));l.luz(1500,200,1200,(1,.95,.8) if dia else FRIO,.35)
    for i in range(5):l.pts([(-200,950+i*42),(2200,955+i*42)],4,(.12,.08,.065))
    planta(l,960,930,2.35,p.v("vida",1),p.v("hoja",0));m=p.v("mano",0)
    if m>0:
        x,y=1010+(1-m)*640,545-(1-m)*130;l.pts([(x+760,y-330),(x+300,y-130),(x+80,y-30)],104,INK);l.pts([(x+760,y-330),(x+300,y-130),(x+80,y-30)],80,VERDE)
        l.circ(x+62,y-22,48,PIEL,10);l.pts([(x+40,y-10),(x+6,y+24)],40,INK);l.pts([(x+40,y-10),(x+6,y+24)],24,PIEL)
        if m>.97:l.circ(958,585,9,(.55,.75,1),0);l.circ(990,592,6,(.55,.75,1),0);l.circ(925,592,6,(.55,.75,1),0)
def fcocina(l,p):
    fondo(l,860,(.15,.20,.25),(.085,.10,.14));
    for i in range(12):
        for k in range(3):l.caja(120+i*92,400+k*62,90,60,(.20,.27,.32) if (i+k)%2 else (.18,.245,.295),3,(.12,.16,.20),a=1)
    ventana(l,560,110,330,220);l.caja(100,590,1130,44,(.34,.28,.24),12);l.caja(120,634,1090,240,(.22,.17,.15),12)
    for q in(160,430,700,970):l.caja(q,664,220,180,(.27,.20,.17),8);l.circ(q+196,750,9,(.6,.55,.45),4)
    l.pts([(330,592),(350,640),(690,640),(710,592)],10,INK,True,(.42,.47,.53),curva=False);l.pts([(520,590),(520,470),(600,470),(600,510)],20,INK);l.pts([(520,590),(520,470),(600,470),(600,510)],9,(.62,.67,.73))
    l.red(425,520,86,84,14,(.90,.72,.34),9);l.pts([(425,540),(396,548),(400,585),(426,588)],11,INK);l.circ(468,560,17,(.10,.13,.21),0);l.circ(475,555,14,(.90,.72,.34),0)   # la taza de la luna
    if (l.t%2.2)<.5:l.circ(600,520+(l.t%2.2)*150,6,(.65,.8,1),0)
    ab=p.get("nevera",0);l.red(1290,180,330,690,26,(.62,.66,.70),14)
    if ab:
        l.caja(1312,205,286,640,(.86,.91,.92),9);l.luz(1450,480,620,(.85,.95,1),.55);[l.caja(1312,q,286,12,(.66,.74,.78),4) for q in(400,560,720)]
        n=int(p.v("yog",1))
        for i in range(n):l.pts([(1345+i*66,346),(1395+i*66,346),(1388+i*66,398),(1352+i*66,398)],6,INK,True,(.93,.90,.88),curva=False);l.pts([(1343+i*66,344),(1397+i*66,344)],9,(.45,.62,.80))
        l.caja(1500,470,56,90,(.55,.70,.55),6);l.pts([(1350,560),(1360,520),(1420,520),(1430,560)],6,INK,True,(.80,.68,.42),curva=False)
        l.pts([(1620,180),(1850,130),(1850,930),(1620,870)],14,INK,True,(.55,.59,.64),curva=False)
    else:l.pts([(1290,430),(1620,430)],8,INK);l.pts([(1330,330),(1330,400)],14,INK);l.pts([(1330,460),(1330,600)],14,INK)
    if p.get("adri"):
        if ab:adri(l,1130,800,1.15,"pie","normal",(.9,.2),bi=(14,8),bd=(-52,-20))
        else:adri(l,960,810,1.15,"pie","fija",(-.8,.2),bi=(40,60),bd=(-14,-8))
    s=p.v("sombra",0)
    if s>0:muneco(l,250-(1-s)*420,800,1.35,"otro","pie",mira=(.8,0));l.red(330-(1-s)*420,610,34,60,8,(.02,.02,.03),5,(.3,.4,.5))
def fdormitorio(l,p):
    fondo(l,840,(.125,.155,.245),(.075,.09,.145));l.caja(-900,-900,3800,1010,(.165,.195,.29),12)      # techo
    tr=p.v("trampa",0);l.pts([(760,40),(1160,40),(1190,100),(730,100)],9,INK,True,(.145,.17,.255) if tr<.02 else (.01,.012,.02),curva=False)
    if tr>.02:
        if tr>.6:
            al=ease((tr-.6)/.4);[ (l.circ(x,66,15,(1,1,1),0,ry=13,al=al),l.circ(x,71,6,INK,0,al=al)) for x in(925,985)]
        g=34*tr;l.pts([(760,40),(1160,40),(1190,100-g*1.1),(730,100-g*1.1)],9,INK,True,(.145,.17,.255),curva=False) if tr<.6 else l.pts([(748,60),(730,100),(736,100+230*(tr-.6)),(752,60+200*(tr-.6))],9,INK,True,(.20,.23,.33),curva=False)
    ventana(l,230,230,280,330);l.caja(1420,560,170,290,(.22,.15,.12),11);l.red(1440,490,130,66,12,(.04,.05,.07),9);l.txt(1505,536,"3:10",42,ROJO,True,True);l.luz(1505,520,260,ROJO,.35)
    l.red(560,520,800,240,44,(.24,.155,.12),14);[l.red(q,610,300,120,46,(.80,.82,.88),10) for q in(620,990)]
    a=p.get("adri")
    if a=="mira":cara(l,800,650,84,"adri","fija",(.25,-1.6));pelo(l,800,650,84,False,(.25,-1.6))
    if a=="sentado":hx,hy=adri(l,790,800,1.05,"sent","normal",(.1,.9),bi=(16,-66),bd=(-16,66));l.red(752,690,76,46,8,(.03,.04,.06),7);l.luz(790,650,420,(.6,.8,1),.75)
    b=math.sin(l.t*1.6)*4;l.pts([(560,760),(700,722-b),(960,712-b),(1220,722),(1370,760),(1410,960),(1200,985),(960,975),(700,988),(520,960)],14,INK,True,(.30,.38,.58));l.pts([(720,790),(780,870),(760,950)],7,(.20,.25,.40));l.pts([(1160,790),(1130,880),(1170,950)],7,(.20,.25,.40))
    l.luz(330,300,1100,FRIO,.22)
def freloj(l,p):
    fondo(l,760,(.055,.07,.12),(.13,.09,.075));l.red(560,330,800,400,56,(.03,.035,.05),18);l.luz(960,530,900,ROJO,.35);l.txt(960,625,"3:10" if (l.t*1.0)%1<.62 else "3 10",270,ROJO,True,True);l.txt(1240,385,"dom",30,(.55,.18,.16),True)
    l.pts([(620,730),(640,770),(700,770)],14,INK);l.pts([(1300,730),(1280,770),(1220,770)],14,INK)
def ffachada(l,p):
    ta=p.get("tarde",0);c=l.c;g=C.LinearGradient(0,-300,0,1100)
    for o,k in(((0,(.16,.15,.30)),(.6,(.52,.30,.34)),(1,(.80,.48,.34))) if ta else ((0,(.03,.045,.11)),(1,(.10,.14,.25)))):g.add_color_stop_rgb(o,*k)
    c.set_source(g);c.rectangle(-900,-900,3800,3000);c.fill()
    if not ta:l.circ(1560,170,62,(.93,.91,.80),0);l.luz(1560,170,420,FRIO,.4);[l.circ(q*173%1900,(q*97)%340,2.4,(.8,.85,1),0,al=.6) for q in range(26)]
    for x,w,h in((-120,420,520),(1500,470,600)):l.caja(x,980-h,w,h+40,(.07,.09,.15) if not ta else (.20,.15,.22),12)
    l.caja(440,60,1040,940,(.19,.17,.20) if not ta else (.36,.24,.24),14);l.caja(410,30,1100,46,(.24,.21,.23),12)
    for f in range(4):
        for k in range(4):
            x,y=510+k*245,120+f*205;mio=(f==1 and k in(1,2));on=mio and not ta;l.caja(x,y,150,135,(CAL if on else (.06,.08,.14)),10);l.pts([(x+75,y+4),(x+75,y+131)],7,INK);l.caja(x-14,y+135,178,16,(.13,.12,.15),7)
            if on:l.luz(x+75,y+70,230,CAL,.5)
        if f==1:
            x,y=510+3*245,120+f*205
            if (l.t%5)<4.3:l.circ(x+48,y+66,6,(1,1,1),0,al=.55);l.circ(x+72,y+66,6,(1,1,1),0,al=.55)      # detalle escondido: ojos en la ventana de al lado
    l.caja(890,850,150,150,(.10,.08,.08),12);l.pts([(1700,1000),(1700,640),(1640,610)],16,INK);l.circ(1630,618,22,CAL,7);l.luz(1630,630,420,CAL,.5)
    c.set_source_rgb(.05,.06,.09);c.rectangle(-900,1000,3800,900);c.fill();l.pts([(-800,1000),(960,1002),(2800,1000)],10,INK)
# --- el anuncio
def foto(l,x,y,w,h,k,p):
    c=l.c;c.save();c.rectangle(x,y,w,h);c.clip();zz=w/1920
    q={1:("salon",dict(espejo=1)),2:("cocina",{}),3:("maceta",{}),4:("dormitorio",{}),5:("pared",dict(dia=1)),6:("mirada",dict(peine=1,papel=1))}[k];c.translate(x+w/2,y+h/2);c.scale(zz*1.04,zz*1.04);c.translate(-960,-560);ES[q[0]](l,P(q[1],_t=0));c.restore()
    c.set_source_rgba(1,1,1,.05);c.rectangle(x,y,w,h);c.fill();l.caja(x,y,w,h,None,8,(.70,.73,.78),1)
def web(l,p):
    c=l.c;c.set_source_rgb(.80,.83,.88);c.rectangle(-900,-900,3800,3000);c.fill();b=p.v("baja",0);T_=(.12,.15,.22);G_=(.38,.42,.50)
    c.save();c.translate(0,-620*ease(b));lista=p.get("lista")
    if lista:
        l.txt(150,250,"Pisos y habitaciones · Página 2",46,T_)
        for i in range(4):
            y=310+i*300;l.caja(140,y,1640,270,(.93,.94,.96),6,(.62,.66,.72))
            if i==1:foto(l,160,y+18,416,234,1,p)
            else:
                l.caja(160,y+18,416,234,[(.55,.60,.66),0,(.62,.56,.50),(.5,.58,.54)][i],5);l.caja(230,y+110,270,90,(.42,.46,.52),6);l.caja(420,y+50,70,60,(.70,.76,.82),5)
            l.txt(620,y+80,("Estudio céntrico","Habitación interior","Piso con terraza","Ático luminoso")[i],46,T_);l.txt(620,y+146,("650 € al mes","300 € al mes","900 € al mes","1.100 € al mes")[i],42,(.12,.42,.36));l.caja(620,y+184,520,18,(.76,.79,.84),0);l.caja(620,y+216,380,18,(.76,.79,.84),0)
        c.restore()
    else:
        k=p.get("foto",1);l.txt(150,226,"Anuncio 310",34,G_);l.caja(140,250,1010,570,(.10,.12,.16),0);ca=p.v("carga",1)
        if ca>.02:foto(l,144,254,1002,562,k,p)
        if ca<1:c.set_source_rgba(.10,.12,.16,1-ca);c.rectangle(144,254,1002,562);c.fill();a=l.t*5;l.pts([(645+40*math.cos(a+q*.4),535+40*math.sin(a+q*.4)) for q in range(9)],9,(.8,.84,.9)) if ca<.5 else None
        l.red(960,742,160,56,24,(.08,.10,.15),0,al=.8);l.txt(1040,783,f"{p.get('cuenta',k)} / 7",34,(1,1,1),centro=True);l.circ(196,535,34,(1,1,1),0,al=.75);l.pts([(206,517),(188,535),(206,553)],8,T_);l.circ(1094,535,34,(1,1,1),0,al=.75);l.pts([(1084,517),(1102,535),(1084,553)],8,T_)
        for i in range(7):l.caja(144+i*146,840,132,80,[(.36,.42,.52),(.30,.42,.46),(.36,.50,.40),(.30,.34,.48),(.44,.36,.30),(.40,.40,.44),(.20,.26,.34)][i],7 if i+1==p.get("cuenta",k) else 3,ROJO if i+1==p.get("cuenta",k) else (.55,.58,.64),1)
        e=p.v("estado",0);l.txt(1200,300,"Habitación interior",56,T_);l.txt(1200,384,"300 € al mes",60,(.12,.42,.36));cl=(.12,.50,.36) if e<.5 else ROJO;tx="DISPONIBLE" if e<.5 else "ALQUILADA";zz=1.0 if e<.5 or e>=1 else 1.2
        l.red(1200,414,340 if e<.5 else 330,68,22,cl,0);l.txt(1222,462,tx,42,(1,1,1));n=p.get("texto",0);y=560
        for i,q in enumerate(("Tranquila. Sin ventana a la calle.","Ideal para persona silenciosa.","Se comparte piso con un chico.","No molesta.")):
            hot=(n==2 and i>=2) or(n==1 and i<2)
            if hot:l.caja(1190,y-42,len(q)*18.6+26,58,(1,.88,.55),0)
            l.txt(1200,y,q,34,T_ if hot or not n else G_);y+=66
        l.red(1200,820,520,86,26,(.16,.24,.40),0);l.txt(1460,876,"Escribir al anuncio",40,(1,1,1),centro=True)
        l.txt(150,1040,"Plano de la vivienda",48,T_);l.caja(140,1080,1640,560,(.09,.13,.22),6);c.save();c.rectangle(140,1080,1640,560);c.clip();c.translate(960,1360);c.scale(.58,.58);c.translate(-960,-540);habit(l,P(dict(ve=4,roja=ease((b-.6)/.4)),_t=0));c.restore();c.restore()
    c.set_source_rgb(.16,.20,.30);c.rectangle(-900,-900,3800,1040);c.fill();l.circ(170,90,14,(.45,.52,.64),0);l.circ(215,90,14,(.45,.52,.64),0);l.circ(260,90,14,(.45,.52,.64),0);l.red(320,56,1120,66,30,(.24,.29,.40),0);l.txt(360,102,"habitaciones baratas",36,(.80,.85,.94));l.txt(1600,104,"3:10" if not p.get("hora") else p["hora"],40,(.80,.85,.94),True)
MU=(.72,.80,.92)
SAL=[("Salón",300,170,620,420),("Cocina",300,590,620,320),("Baño",920,610,333,300),("Mi cuarto",920,170,333,310)]
def habit(l,p):
    c=l.c;ve=p.v("ve",4)
    for i,(n,x,y,w,h) in enumerate(SAL):
        a=max(0,min(1,ve-i));c.set_source_rgba(.20,.29,.46,.25+.55*a);c.rectangle(x,y,w,h);c.fill();l.caja(x,y,w,h,None,12,MU,1.6,al=.25+.75*a)
        if a>0:l.txt(x+w/2,y+h/2+16,n,46,(1,1,1),centro=True,al=a)
    if ve>=1:l.red(420,220,300,90,20,None,5,MU,al=.4)
    if ve>=2:l.caja(320,840,300,50,None,5,MU,al=.4)
    if ve>=4:l.red(960,205,150,95,16,None,5,MU,al=.5)
    c.set_source_rgba(.20,.29,.46,.5);c.rectangle(920,480,333,130);c.fill();l.txt(1086,560,"Pasillo",34,MU,centro=True,al=.7);l.pts([(920,530),(920,580)],16,(.09,.13,.22));l.pts([(300,640),(300,730)],18,(.09,.13,.22));l.pts([(300,640),(228,700)],7,MU,al=.7)
    r=p.v("roja",0)
    if p.get("tapiada"):
        l.caja(1253,300,367,480,(.12,.16,.25),10,MU,1.6,al=.8);[l.pts([(1253+i*46,300),(1253+max(0,i*46-480),300+min(480,i*46))],4,MU,al=.35) for i in range(1,8)];l.txt(1436,552,"Tapiada",42,MU,centro=True,al=.7)
    elif r>0:
        q=.85+.15*math.sin(l.t*3);c.set_source_rgba(*ROJO,.80*r*q);c.rectangle(1253,300,367,480);c.fill();l.caja(1253,300,367,480,None,13,ROJO,1.6,al=r);l.luz(1436,540,520,ROJO,.35*r);l.txt(1436,575,"?",120,(1,1,1),centro=True,al=r)
    tc=p.v("techo",0)
    if tc>0:
        q=.85+.15*math.sin(l.t*3);k=1.5-.5*tc;c.save();c.translate(1086,325);c.scale(k,k);c.translate(-1086,-325);c.set_source_rgba(.82+.1*q,.19,.16,tc);c.rectangle(920,170,333,310);c.fill();l.caja(920,170,333,310,None,13,ROJO,1.6,al=tc);l.txt(1086,325,"ENCIMA DE",42,(1,1,1),centro=True,al=tc);l.txt(1086,378,"MI CUARTO",42,(1,1,1),centro=True,al=tc);c.restore();l.luz(1086,325,520,ROJO,.4*tc)
def fplano(l,p):
    c=l.c;c.set_source_rgb(.075,.105,.18);c.rectangle(-900,-900,3800,3000);c.fill();c.set_source_rgba(.4,.55,.8,.10);c.set_line_width(2)
    for i in range(-20,70):c.move_to(i*60,-900);c.line_to(i*60,2100);c.move_to(-900,i*60);c.line_to(2900,i*60)
    c.stroke();habit(l,p)
    if p.get("flecha") and p.v("roja",0)>.3:
        l.caja(1225,430,30,220,(.50,.36,.24),7);l.txt(1240,412,"estantería",30,CAL,centro=True)
    m=p.v("med",0)
    def cota(x1,x2,y,tx,col,u):
        x2=x1+(x2-x1)*ease(u);l.pts([(x1,y),((x1+x2)/2,y),(x2,y)],9,col);[l.pts([(q,y-26),(q,y+26)],9,col) for q in(x1,x2)]
        if u>.6:l.txt((x1+x2)/2,y+(-26 if y<500 else 66),tx,58,col,centro=True)
    if m>0:cota(300,1620,118,"9 metros por fuera",CAL,m)
    if m>1:cota(300,1253,955,"6,5 metros por dentro",(.60,.90,.80),m-1)
    if m>2:cota(1262,1620,955,"2,5 ¿?",ROJO,m-2)
def ftitulo(l,p):
    c=l.c;c.set_source_rgb(.02,.027,.05);c.rectangle(-900,-900,3800,3000);c.fill();c.save();c.translate(960,560);c.scale(1.25,1.25);c.translate(-960,-540);c.push_group();habit(l,P(dict(ve=4,roja=1),_t=0));c.pop_group_to_source();c.paint_with_alpha(.20);c.restore()
    l.txt(960,480,"ANUNCIO",130,(1,1,1),centro=True);l.txt(960,690,"3:10",230,ROJO,centro=True);l.txt(960,800,"Las Tres y Diez",48,(.70,.78,.92),centro=True)
# --- pasillo
def fpared(l,p):
    dia=p.get("dia",0);osc=p.get("oscuro",0);fondo(l,880,(.38,.42,.46) if dia else (.17,.205,.29),(.27,.22,.20) if dia else (.10,.10,.14));c=l.c
    l.caja(-900,840,3800,40,(.13,.15,.21) if not dia else (.30,.33,.37),7);l.caja(120,250,270,630,(.05,.06,.10),15);l.luz(250,560,420,CAL,.25)
    e=p.v("est",0)
    if e:l.caja(640,300,340,540,(.20,.24,.335) if not dia else (.42,.46,.50),0);[l.pts([(640,300+k*2),(640,840-k)],3,(.13,.16,.23)) for k in(0,)];l.pts([(980,300),(980,840)],3,(.13,.16,.23))
    estante(l,640+e,290,340,590);ab=p.v("abre",0);x,y,w,h=1190,240,260,600
    if ab>.02:
        c.set_source_rgb(.95,.66,.34);c.rectangle(x,y,w,h);c.fill();l.caja(x,y,w,h,(.55,.36,.22),13);l.caja(x+20,y+330,150,140,(.40,.28,.24),8);l.circ(x+178,y+180,30,CAL,8);l.luz(x+130,y+250,760,CAL,.85*ab)
        k=1-.80*ab;xx=x+w;l.pts([(xx,y-20),(xx-w*k,y-20-40*ab),(xx-w*k,y+h+20+46*ab),(xx,y+h+20)],14,INK,True,(.44,.32,.18),curva=False);l.pts([(xx-14*k,y+4),(xx-w*k+14*k,y-4-30*ab),(xx-w*k+14*k,y+h+30*ab),(xx-14*k,y+h-4)],8,INK,True,(.13,.19,.27),curva=False)
    else:espejo(l,x,y,w,h,p.get("aliento",0),p.v("vaho",0))
    if p.get("poli"):muneco(l,760,790,1.3,"guardia","pie",espalda=True,bi=(24,10),bd=(-120+10*math.sin(l.t*9),-30));muneco(l,1010,800,1.22,"guardia","pie","normal",(-.6,0),bi=(26,-60),bd=(-26,60))
    ax=p.v("ax",None)
    if ax is not None:
        g=0
        for q in p.get("golpes",[]):
            dd=p["_t"]-q+.12
            if 0<=dd<.24:g=math.sin(dd/.24*math.pi)
        br=p.get("brazo",0);adri(l,ax-250 if br and ax<1000 else ax-120 if br else ax,800,1.3,"pie",p.get("expr","normal"),(p.v("mx",0),p.v("my",0)),bool(p.get("espalda")),bi=(18,8),bd=(-74-16*g,-18+16*g) if br else (-18,-8),reves=p.get("reves",0))
    if osc:tinte(l,(.01,.02,.06),osc)
def ftunel(l,p):
    c=l.c;b=(.13,.165,.245);c.set_source_rgb(*b);c.rectangle(-900,-900,3800,3000);c.fill();x0,x1,y0,y1=790,1130,250,640
    for q,k in((((-900,1500),(x0,y1),(x1,y1),(2820,1500),(2820,2100),(-900,2100)),.55),(((-900,-500),(x0,y0),(x1,y0),(2820,-500)),.72)):c.set_source_rgb(*[z_*k for z_ in b]);[c.line_to(*z_) for z_ in q];c.close_path();c.fill()
    l.caja(x0,y0,x1-x0,y1-y0,[q*1.2 for q in b],9)
    for a in((-900,1500,x0,y1),(2820,1500,x1,y1),(-900,-500,x0,y0),(2820,-500,x1,y0)):l.pts([a[:2],a[2:]],10,INK)
    estante(l,806,330,130,308);espejo(l,985,320,100,290,1,p.v("vaho",0));l.pts([(300,1010),(300,60),(560,170),(560,805)],12,INK,True,(.06,.075,.12),curva=False);l.pts([(1620,1010),(1620,60),(1360,170),(1360,805)],12,INK,True,(.06,.075,.12),curva=False)
    l.luz(1035,460,300,FRIO,.25);l.luz(960,1080,760,(.5,.75,1),.55);adri(l,840,1110,1.55,"sent",espalda=True,bi=(14,-50),bd=(-14,50))
def fmirada(l,p):
    """lo que se ve desde dentro del espejo"""
    b=(.30,.34,.42) if p.get("papel") else (.16,.20,.29);fondo(l,1500,b,(.1,.1,.13));l.caja(150,140,360,1300,[q*.6 for q in b],13);l.caja(1430,250,260,300,(.50,.45,.36),12);l.luz(960,200,1100,CAL,.30)
    y=600+math.sin(l.t*1.7)*5;e=p.get("expr","normal");l.pts([(420,1500),(500,1120),(760,1010),(1160,1010),(1420,1120),(1500,1500)],18,INK,True,VERDE);l.pts([(960,850),(960,1020)],120,INK);l.pts([(960,850),(960,1020)],92,PIEL);cara(l,960,y,290,"adri",e,(0,0));pelo(l,960,y,290)
    if not p.get("peine"):etiqueta(l,960,1030,3.2)
    if p.get("peine"):
        k=math.sin(l.t*3)*40 if p["_t"]>0 else 0;x=1180+k;l.pts([(1560,1500),(1500,900),(x+70,330)],92,INK);l.pts([(1560,1500),(1500,900),(x+70,330)],68,VERDE);l.circ(x+50,300,56,PIEL,12);l.red(x-150,232,210,40,12,(.75,.55,.30),9);[l.pts([(x-140+q*20,270),(x-140+q*20,318)],7,(.75,.55,.30)) for q in range(10)]
    if p.get("mano"):
        k=math.sin(l.t*4)*70;l.circ(700+k,430,92,PIEL,13);[l.pts([(660+k+q*28,370),(640+k+q*32,262+abs(q-1.5)*16)],46,INK) for q in range(4)];[l.pts([(660+k+q*28,370),(640+k+q*32,262+abs(q-1.5)*16)],28,PIEL) for q in range(4)]
    v=p.v("vaho",0)
    if v:q=.75+.25*math.sin(l.t*2.2);l.luz(960,900,760,(.85,.92,1),.85*q);l.luz(900,820,420,(.9,.95,1),.6*q)
    c=l.c
    if not p.get("papel"):tinte(l,(.02,.04,.10),.28)
    c.set_source_rgb(.012,.014,.024);c.rectangle(-900,-900,1120,3000);c.rectangle(1700,-900,1120,3000);c.rectangle(-900,-900,3800,930);c.fill();[l.pts([(q,-200),(q,1400)],16,(.05,.045,.05)) for q in(220,1700)]
def fcristal(l,p):
    """el espejo de cerca, visto por Adrián"""
    fondo(l,1500,(.12,.15,.23),(.1,.1,.1));l.red(430,-60,1060,1400,60,(.44,.32,.18),20);l.red(490,0,940,1300,40,(.13,.18,.26),12);c=l.c;c.save();c.rectangle(500,8,920,1200);c.clip()
    c.push_group();y=620;l.pts([(560,1400),(620,1110),(820,1010),(1100,1010),(1300,1110),(1360,1400)],16,INK,True,VERDE);cara(l,960,y,240,"adri","fija",(0,0));pelo(l,960,y,240);etiqueta(l,960,1015,2.6);c.pop_group_to_source();c.paint_with_alpha(.62)
    for k in(0,190):l.pts([(420+k,900),(1200+k,-60)],70 if k else 110,(.6,.75,.9),al=.07)
    v=p.v("vaho",0);q=.8+.2*math.sin(l.t*1.6);l.luz(960,520,560,(.88,.94,1),.95*v*q);l.luz(930,500,300,(.95,.98,1),.75*v*q);c.restore()
    m=p.v("mano",0)
    if m>0:
        k=-190+380*m;x=960+k;l.pts([(x+420,1500),(x+260,900),(x+40,620)],120,INK);l.pts([(x+420,1500),(x+260,900),(x+40,620)],92,VERDE);l.circ(x+10,560,92,PIEL,14);[(l.pts([(x-40+q_*30,500),(x-60+q_*34,390+abs(q_-1.5)*16)],46,INK),l.pts([(x-40+q_*30,500),(x-60+q_*34,390+abs(q_-1.5)*16)],28,PIEL)) for q_ in range(4)]
def frellano(l,p):
    fondo(l,850,(.24,.25,.27),(.15,.14,.15));l.caja(-900,560,3800,290,(.17,.20,.21),9);l.caja(260,190,330,660,(.13,.09,.08),20);l.caja(290,215,270,632,(.33,.20,.15),10);[l.caja(325,q,200,220,(.28,.165,.125),8) for q in(270,560)];l.circ(530,540,17,(.72,.56,.30),7);l.txt(425,165,"3.º B",40,CAL,centro=True);l.circ(425,330,11,(.05,.05,.06),5,(.62,.48,.26))
    for i in range(6):l.pts([(1560+i*70,850-i*62),(1630+i*70,850-i*62),(1630+i*70,788-i*62)],10,INK)
    l.pts([(1540,640),(1990,240)],20,INK);l.pts([(1540,640),(1990,240)],9,(.50,.36,.24));l.circ(1010,60,40,(.95,.92,.80),8);l.luz(1010,80,900,(1,.9,.7),.42)
    ci=p.v("cinta",0)
    if ci>0:
        x2=600+860*ci;l.pts([(600,800),(x2,800)],20,INK);l.pts([(600,800),(x2,800)],12,(.95,.80,.30));[l.pts([(q,794),(q,804)],3,INK) for q in range(620,int(x2),36)];adri(l,x2+70,840,1.15,"sent","normal",(-.8,.6),bi=(36,-6),bd=(-20,30),reves=1);l.red(x2-6,776,50,46,10,(.75,.25,.2) if 0 else (.30,.42,.60),8)
    elif p.get("corre"):
        t=p["_t"];x=640+t*330;k=math.sin(t*14)*34;adri(l,x,770+abs(math.sin(t*14))*14,1.25,"pie","susto",(.3,0),bi=(30+k,40),bd=(-30+k,-40),reves=1,inclina=18)
def fondo_medio(l,izq,col):
    c=l.c;c.save();c.rectangle(-900 if izq else 960,-900,1860 if izq else 1900,3000);c.clip();c.set_source_rgb(*col);c.rectangle(-900,-900,3800,3000);c.fill()
def fllamada(l,p):
    c=l.c;h=p.get("habla")
    for izq in(True,False):
        fondo_medio(l,izq,(.15,.20,.31) if izq else (.30,.23,.18));x=480 if izq else 1440;y=520+math.sin(l.t*1.7+(0 if izq else 1))*5;l.luz(x-200 if izq else x+200,200,900,FRIO if izq else CAL,.35);on=(h=="adri")==izq
        rp=VERDE if izq else (.46,.40,.36);l.pts([(x-380,1300),(x-330,960),(x-150,850),(x+150,850),(x+330,960),(x+380,1300)],16,INK,True,rp);l.pts([(x,720),(x,860)],92,INK);l.pts([(x,720),(x,860)],68,PIEL);ab="o" if on and math.sin(l.t*17)>-.1 else None
        if izq:cara(l,x,y,220,"adri","susto" if h!="adri" else "normal",(.4,0),boca=ab);pelo(l,x,y,220,False,(.4,0))
        else:
            cara(l,x,y,220,"casero",p.get("expr","normal"),(-.4,0),boca=ab);[l.pts([(x+s*225,y-60),(x+s*240,y-10),(x+s*215,y+60)],46,(.60,.60,.62)) for s in(-1,1)]
            l.pts([(x-100,y+92),(x-60,y+66),(x-20,y+84),(x+20,y+66),(x+66,y+92),(x-18,y+100)],9,INK,True,(.60,.60,.62))
        s=1 if izq else -1;l.red(x-s*232-28,y-60,56,150,16,(.03,.04,.06),9);l.circ(x-s*232,y+90,46,PIEL,11);c.restore()
    l.pts([(960,-200),(960,1300)],16,INK)
def fprimer(l,p):
    q=p.get("quien","adri");pa=p.get("pantalla");gu=q=="guardia";fondo(l,1700,(.20,.235,.31) if gu else (.09,.115,.19),(0,0,0),False)
    if not gu:
        l.caja(1380,120,300,700,(.12,.15,.23),10);l.caja(240,180,260,200,(.12,.15,.23),10)
    l.luz(1500,250,1100,CAL,.25);y=520+math.sin(l.t*1.7)*5;x=960
    if pa:l.luz(960,1150,1100,(.5,.78,1),.8)
    rp=(.16,.24,.42) if gu else VERDE;l.pts([(400,1500),(470,1050),(740,940),(1180,940),(1450,1050),(1520,1500)],18,INK,True,rp);l.pts([(x,760),(x,955)],112,INK);l.pts([(x,760),(x,955)],84,PIEL)
    m=(p.v("mx",0),p.v("my",0));cara(l,x,y,270,q,p.get("expr","normal"),m,boca=("o" if gu and math.sin(l.t*17)>0 else None))
    if q=="adri":
        pelo(l,x,y,270,False,m)
        if p.get("reves"):etiqueta(l,960,962,3.4);l.pts([(740,965),(850,1010),(960,1022),(1070,1010),(1180,965)],7,(.15,.28,.27))
        if pa:
            for s in(-1,1):l.pts([(x+s*97-34+m[0]*70,y+4+m[1]*54),(x+s*97-10+m[0]*70,y-18+m[1]*54)],13,(.75,.90,1),al=.75)
def fchat(l,p):
    c=l.c;c.set_source_rgb(.045,.06,.11);c.rectangle(-900,-900,3800,3000);c.fill();l.luz(700,700,1000,(.4,.65,1),.5)
    x,y=300,560+math.sin(l.t*1.7)*4;M=p.get("ms",[]);u=M[-1][0] if M else 1;ex="normal" if len(M)<7 else "susto";l.pts([(-60,1400),(-10,980),(150,880),(450,880),(610,980),(660,1400)],16,INK,True,VERDE);l.pts([(x,740),(x,890)],86,INK);l.pts([(x,740),(x,890)],62,PIEL);mi=(.95,.25);cara(l,x,y,205,"adri",ex,mi);pelo(l,x,y,205,False,mi);etiqueta(l,x,890,2.4)
    l.red(690,-120,1130,1330,60,(.025,.035,.06),14);l.red(716,-100,1078,1290,46,(.10,.125,.19),0);c.set_source_rgb(.135,.165,.25);c.rectangle(716,30,1078,112);c.fill();l.circ(792,86,36,(.34,.10,.10),0);l.txt(792,102,"?",44,(1,.7,.65),centro=True);l.txt(850,82,"Habitación interior",40,(1,1,1));l.txt(850,124,"escribiendo…" if p.v("escribe",0)>.5 else "en línea",28,(.50,.85,.72))
    c.save();c.rectangle(716,144,1078,800);c.clip();c.select_font_face("Montserrat",0,1);z=44;c.set_font_size(z);B=[]
    for yo,tx in M:
        o=[];q=""
        for w in tx.split():
            if c.text_extents((q+" "+w).strip())[2]>700 and q:o.append(q);q=w
            else:q=(q+" "+w).strip()
        o.append(q);B.append((yo,o,max(c.text_extents(k)[2] for k in o)+64,len(o)*58+44))
    if p.v("escribe",0)>.5:B.append((0,None,170,92))
    en=1 if p.get("quieto") else ease(p["_t"]/.22);tot=sum(b[3]+20 for b in B)-(1-en)*(B[-1][3]+20 if B[-1][1] else 0);yy=min(176,900-tot)
    for i,(yo,o,w,h) in enumerate(B):
        u=i==len(B)-1 and o is not None;al=en if u else 1;xx=1764-w if yo else 746;l.red(xx,yy+(1-al)*30,w,h,34,(.20,.38,.62) if yo else (.23,.26,.36),0,al=al)
        if o is None:
            for k in range(3):l.circ(xx+48+k*38,yy+46+7*math.sin(l.t*7-k*.8),10,(.80,.85,.95),0)
        else:
            for k,q in enumerate(o):l.txt(xx+32,yy+62+k*58+(1-al)*30,q,z,(1,1,1),al=al)
        yy+=h+20
    c.restore()
def foculta(l,p):
    fondo(l,800,(.27,.19,.16),(.17,.115,.095));l.luz(560,430,1200,CAL,.55);l.caja(1560,150,230,660,(.10,.15,.23),18,(.30,.21,.12));c=l.c;c.save();c.rectangle(1572,162,206,636);c.clip();c.set_source_rgb(.15,.20,.30);c.rectangle(1560,150,230,660);c.fill();l.pts([(1572,810),(1650,640),(1720,640),(1800,810)],8,INK);l.caja(1650,360,70,280,(.10,.13,.20),7);l.luz(1685,430,300,FRIO,.5);c.restore();l.txt(1675,125,"",20,CAL)
    k=math.sin(l.t*1.4)*16;l.caja(180,150,230,300,(.05,.08,.17),15,(.18,.13,.11));l.circ(330,220,24,(.93,.91,.80),0);l.luz(330,220,170,FRIO,.4);l.pts([(410,150),(500+k,190),(520+k*1.4,460),(420,455)],10,INK,True,(.60,.56,.52),al=.95);l.pts([(182,150),(150+k*.4,300),(176+k*.5,456),(212,452),(204,150)],9,INK,True,(.60,.56,.52))
    l.red(150,560,640,200,34,(.22,.14,.11),13);l.red(180,590,190,86,34,(.86,.86,.88),9);l.pts([(330,612),(560,600),(780,618),(790,770),(560,780),(320,770)],12,INK,True,(.46,.52,.62));l.red(560,612,110,76,6,(.16,.20,.32),9);l.txt(615,662,"·",40,CAL,centro=True)
    l.caja(830,140,330,330,(.82,.79,.72),10);l.txt(995,190,"Adrián",44,(.25,.2,.2),centro=True)
    for i in range(20):
        x,y=850+(i%5)*60,212+(i//5)*60;l.caja(x,y,50,48,(.90,.87,.80),4,(.45,.40,.36),1)
        if i%5==3:l.circ(x+25,y+24,12,(.25,.50,.60),0)
        elif i%3:l.pts([(x+9,y+16),(x+40,y+16)],4,(.5,.45,.42));l.pts([(x+9,y+30),(x+32,y+30)],4,(.5,.45,.42))
    l.caja(860,640,270,26,(.33,.21,.15),10);[l.pts([(q,665),(q,850)],13,INK) for q in(885,1105)];l.red(955,585,74,58,12,(.80,.82,.86),8);l.pts([(1029,598),(1050,604),(1046,628),(1026,630)],8,INK)
    for i in range(3):l.pts([(975+i*18+math.sin(l.t*2+i+q*.9)*7,575-q*26) for q in range(5)],7,(.95,.95,1),al=.45)
    l.pts([(1098,640),(1098,560)],9,INK);l.pts([(1060,560),(1078,490),(1118,490),(1136,560)],8,INK,True,CAL,curva=False);l.luz(1098,540,430,CAL,.75)
    ma=(.45,.29,.20);l.pts([(1290,430),(1290,860)],24,INK);l.pts([(1290,430),(1290,860)],12,ma);l.pts([(1300,450),(1300,630)],8,INK);l.caja(1282,430,30,210,ma,8);l.caja(1286,640,190,28,ma,10);l.pts([(1460,668),(1470,870)],22,INK);l.pts([(1460,668),(1470,870)],10,ma);l.pts([(1330,668),(1335,850)],20,INK)
    l.pts([(1330,636),(1400,622),(1470,638)],16,(.62,.34,.30))
PAG=[["Día 1. Se ha mudado un chico.","Cierra fuerte las puertas.","Creo que se llama Adrián.","Día 3. Tiene una planta.","No sabe cuidarla.","Lo haré yo."],["Día 12.","Se ha dejado las llaves dentro.","Le he abierto yo.","Cree que no cerró bien."],["Día 400.","Hoy ha llorado.","Le he dejado","el último yogur."],["Día 1090.","Ha encontrado el anuncio.","Qué pena.","Era buen compañero."],["","La planta se riega","los jueves."]]
def flibreta(l,p):
    fondo(l,1700,(.30,.35,.44),(0,0,0),False);[l.pts([(-300,q*170+40),(960,q*170),(2300,q*170+60)],8,(.24,.28,.37)) for q in range(8)];l.luz(1500,120,1300,CAL,.5)
    if p.get("cerrada"):
        l.red(700,190,520,700,26,(.13,.17,.29),16);l.pts([(760,196),(760,884)],10,(.08,.10,.18));l.caja(815,322,350,140,(.88,.85,.78),8);c=l.c;c.select_font_face("Caveat",0,1);c.set_font_size(74);c.set_source_rgb(.2,.18,.24);e=c.text_extents("Compañero");c.move_to(990-e[2]/2,415);c.show_text("Compañero");c.new_path();return
    k=p.get("pag",0);l.red(330,110,1260,860,26,(.13,.17,.29),16);l.caja(360,136,1200,808,(.92,.89,.81),9)
    [l.pts([(390,270+q*92),(1530,270+q*92)],3,(.70,.74,.80),a=.8) for q in range(7)];l.pts([(500,140),(500,940)],4,(.86,.55,.50),a=.8);[l.circ(424,230+q*150,13,(.30,.35,.44),5) for q in range(5)]
    T=PAG[k];n=sum(map(len,T));u=p.v("u",1)*n;c=l.c;c.select_font_face("Caveat",0,1);z=90 if k else 76;c.set_font_size(z);dy=184 if k else 92;y=258 if not k else 350
    if k==4:c.set_font_size(140);y=330;dy=184
    for i,q in enumerate(T):
        r=q[:max(0,int(u))];u-=len(q);c.move_to(528,y+i*(dy if k in(0,4) else 138));c.set_source_rgb(.14,.16,.32);c.show_text(r);c.new_path()
def fladrillos(l,p):
    fondo(l,880,(.38,.42,.46),(.27,.22,.20));c=l.c;x,y,w,h=700,170,520,710;l.caja(x,y,w,h,(.55,.36,.22),16);l.luz(960,500,520,CAL,.6);n=p.v("n",0)
    for f in range(int(n)):
        yy=y+h-(f+1)*88;o=(f%2)*65
        for i in range(-1,5):
            a=max(x,x+i*130+o);b=min(x+w,x+(i+1)*130+o)
            if b-a>12:l.caja(a+3,yy+4,b-a-6,80,((.50,.44,.42),(.46,.41,.40),(.54,.47,.44))[(i+f)%3],7)
    l.caja(x-20,y-20,w+40,h+30,None,16,(.30,.33,.37));adri(l,480,810,1.3,"pie","fija",(.8,0),bi=(16,8),bd=(-70+12*math.sin(l.t*6),-10));l.caja(330,820,150,60,(.42,.40,.40),10)
ES=dict(salon=fsalon,maceta=fmaceta,cocina=fcocina,dormitorio=fdormitorio,reloj=freloj,fachada=ffachada,web=web,plano=fplano,titulo=ftitulo,pared=fpared,tunel=ftunel,mirada=fmirada,cristal=fcristal,rellano=frellano,llamada=fllamada,primer=fprimer,chat=fchat,oculta=foculta,libreta=flibreta,ladrillos=fladrillos)
CLARA={"web","plano","chat","titulo","libreta"}
yy,xx=np.mgrid[0:H,0:W];_r=np.hypot((xx-W/2)/W*1.25,(yy-H*.5)/H*1.0)
_V={k:(255*(1-f*np.clip(_r-.22,0,1)**1.2)).astype(np.uint8)[...,None].repeat(3,2) for k,f in((0,.95),(1,.55))}
_g=np.random.default_rng(3);GR=[cv2.resize(np.clip(_g.normal(12,1.6,(H//2+60,W//2+60)),0,24).astype(np.uint8),(W+120,H+120)) for _ in range(6)];GR=[cv2.merge([q]*3) for q in GR]
def grano(a,i):
    q=GR[i%6];x,y=(i*37)%119,(i*53)%119;return cv2.subtract(cv2.add(a,q[y:y+H,x:x+W]),(12,12,12,0))
def escena(n,p,t,cam=(960,540,1),tl=0):
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);x,y,z=cam;x+=math.sin(t*.9)*3;y+=math.sin(t*1.3+1)*3;c.translate(W/2,H/2);c.scale(z,z);c.translate(-x,-y);ES[n](L(c,t),P(p,_t=tl))
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy();return cv2.multiply(a,_V[1 if n in CLARA else 0],scale=max(p.get("luz",1) if not isinstance(p.get("luz",1),list) else 1,.0)**.6/255 if n in("salon","cocina") else 1/255)
FINAL={}
def final(t,A,B,fondo,pie="Te leo en los comentarios",quien="adri"):
    u=ease(t/.4);f=cv2.resize(cv2.GaussianBlur(cv2.resize(fondo,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9),(W,H));f=cv2.addWeighted(fondo,1-u,cv2.convertScaleAbs(f,alpha=.40),u,0)
    buf=bytearray(np.dstack([f,np.full((H,W),255,np.uint8)]).tobytes());s=C.ImageSurface.create_for_data(buf,C.FORMAT_RGB24,W,H,W*4);c=C.Context(s);l=L(c,t);salto=lambda x:(lambda x:1+2.2*(x-1)**3+1.2*(x-1)**2)(min(1,max(0,x)))
    if t>.1:u=ease((t-.1)/.3);l.txt(960,206+(1-u)*30,"¿Qué prefieres, A o B?",112,(0,0,0),centro=True,al=.7*u);l.txt(960,200+(1-u)*30,"¿Qué prefieres, A o B?",112,(1,1,1),centro=True,al=u)
    for i,(k,tx,col) in enumerate((("A",A,ROJO),("B",B,(.96,.80,.42)))):
        x=(t-.55-.35*i)/.4
        if x>0:
            xc=520+i*880;z=salto(x)*(1+.012*math.sin(t*4+i*2));c.save();c.translate(xc,380);c.scale(z,z);c.translate(-xc,-380);l.red(xc-400,290,800,180,52,(.10,.13,.21),0);l.red(xc-400,290,800,180,52,None,10,col);l.circ(xc-306,380,60,col,0);l.txt(xc-306,410,k,84,INK,centro=True);l.txt(xc-215,400,tx,58,(1,1,1));c.restore()
    if t>1.4:l.txt(960,570,pie,50,CAL,centro=True,al=ease((t-1.4)/.3))
    u=ease((t-.3)/.45)
    if u>0 and quien in FINAL:FINAL[quien](l,c,t,u)
    elif u>0:y=800+(1-u)*420;mx=-.9 if (t%1.8)<.9 else .9;l.pts([(700,1300),(740,y+210),(870,y+150),(1050,y+150),(1180,y+210),(1220,1300)],13,INK,True,VERDE);l.pts([(960,y+80),(960,y+160)],62,INK);l.pts([(960,y+80),(960,y+160)],44,PIEL);cara(l,960,y,130,"adri","normal",(mx,-.8));pelo(l,960,y,130,False,(mx,-.8));etiqueta(l,960,y+158,1.6)
    return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy()
