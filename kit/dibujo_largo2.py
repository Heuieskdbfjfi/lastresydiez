"""Escenarios de «¿Sobrevivirías a un secuestro?» y tarjetas de decisión A/B para vídeos largos (1920x1080)."""
import cairocffi as C,numpy as np,math,random,cv2
import dibujo_largo as D
from dibujo_largo import *
from dibujo import NV,ROPA
MO=ROPA["tu"]
def venda(l,x,y,r,a=1):
    if a<=0:return
    yy=y+r*.08-(1-a)*r*1.1;l.pts([(x-r*1.02,yy-r*.22),(x,yy-r*.27),(x+r*1.02,yy-r*.22),(x+r*1.02,yy+r*.2),(x,yy+r*.25),(x-r*1.02,yy+r*.2)],max(4,r*.09),INK,True,(.17,.17,.21));l.pts([(x+r*.95,yy),(x+r*1.35,yy+r*.3)],r*.13,INK)
def tu(l,x,y,s=1,pose="pie",expr="normal",mira=(0,0),v=0,**k):
    cu=muneco(l,x,y,s,"tu",pose,expr,mira,**k);hx,hy=cu[0]+k.get("inclina",0)*.4*s,cu[1]-74*s;venda(l,hx,hy,80*s,v);return hx,hy
def fcallev(l,p):
    fondo(l,860,(.045,.065,.14),(.075,.08,.11));r=random.Random(5)
    for i in range(9):
        x=-300+i*290;h=380+r.randint(0,260);l.caja(x,860-h,270,h+10,(.085+.02*(i%2),.095,.15),12)
        for k in range(3):
            for q in range(3):
                if r.random()<.75:l.caja(x+34+k*76,860-h+44+q*110,44,62,CAL if r.random()<.18 else (.05,.065,.12),6)
    l.caja(-900,860,3800,60,(.13,.14,.18),8);l.pts([(520,880),(520,330),(620,300)],18,INK);l.circ(632,306,24,CAL,7);l.luz(632,330,640,CAL,.55);[l.caja(-600+i*330,1010,180,16,(.5,.5,.46),0) for i in range(9)]
    f=p.v("furgo",0);tu(l,900 if f<1 else 880,700,1.0,"pie",p.get("expr","normal"),(.9*f-.2,0),bi=(18+10*math.sin(l.t*5)*(1-f),8),bd=(-18+10*math.sin(l.t*5)*(1-f),-8))
    if f>0:
        x=2150-(1-(1-f)**2)*1080;l.pts([(x,960),(x-10,760),(x+120,560),(x+240,500),(x+980,500),(x+1000,960)],17,INK,True,(.20,.215,.25),curva=False);l.pts([(x+40,735),(x+140,585),(x+235,585),(x+235,735)],11,INK,True,(.06,.09,.15),curva=False)
        a=p.v("abre",0);l.caja(x+290,530,380,410,(.012,.014,.022),13);l.caja(x+290+360*a,530,380,410,(.23,.245,.285),13);l.pts([(x+330+360*a,740),(x+400+360*a,740)],14,INK)
        for q in(170,800):l.circ(x+q,960,82,(.03,.03,.045),16);l.circ(x+q,960,34,(.4,.42,.47),8)
        l.circ(x+18,830,24,(1,.95,.75),7);l.luz(x-60,840,620,(1,.95,.75),.7)
        if p.get("manos") and a>.4:
            for y0,k in((690,0),(790,.7)):hx=940+30*math.sin(l.t*9+k);l.pts([(x+430,y0),(x+240,y0-30),(hx+40,y0+(20 if k else -10))],62,(.0,.0,.01));l.circ(hx+30,y0+(20 if k else -10),34,(0,0,.01),0)
            for xx,yy in((x+440,640),(x+560,690)):l.circ(xx,yy,9,(1,1,1),0);l.circ(xx+42,yy,9,(1,1,1),0)
def fdentro(l,p):
    tr=math.sin(l.t*23)*3;fondo(l,850,(.075,.085,.115),(.05,.055,.075));c=l.c;c.save();c.translate(0,tr)
    for i in range(9):l.pts([(-80+i*260,60),(-80+i*260,850)],16,(.045,.05,.075))
    l.caja(-900,-900,3800,960,(.06,.07,.095),12);l.caja(130,210,330,190,(.04,.06,.12),13,(.03,.035,.05));u=(l.t*.8)%1;c.save();c.rectangle(136,216,318,178);c.clip();l.luz(60+u*520,300,260,CAL,.75);c.restore();l.luz(900*u+100,500,700,CAL,.16)
    q=.35 if p.get("otros") else 0
    for x,s,k in((1150,1.35,0),(1430,1.5,1),(1720,1.35,2)):muneco(l,x,820,s,"otro","sent",mira=(-.8,.1),bi=(24+4*math.sin(l.t*2+k),-40),bd=(-24,40))
    tu(l,640,870,1.15,"sent",p.get("expr","fija"),(.9,-.1),p.v("venda",0),bi=(30,-100),bd=(-30,100));l.pts([(608,838),(672,838)],16,(.70,.62,.45));c.restore()
def fprimer2(l,p):
    di=p.get("dia");fondo(l,1700,(.40,.47,.54) if di else (.085,.105,.175),(0,0,0),False);l.luz(1500,200,1100,(1,.95,.8) if di else CAL,.28);y=520+math.sin(l.t*1.7)*5
    l.pts([(400,1500),(470,1050),(740,940),(1180,940),(1450,1050),(1520,1500)],18,INK,True,MO);l.pts([(960,760),(960,955)],112,INK);l.pts([(960,760),(960,955)],84,PIEL);cara(l,960,y,270,"tu",p.get("expr","normal"),(p.v("mx",0),p.v("my",0)));venda(l,960,y,270,p.v("venda",0))
def fsonidos(l,p):
    c=l.c;c.set_source_rgb(.018,.022,.04);c.rectangle(-900,-900,3800,3000);c.fill();v=p.v("v",0)
    def cap(x,t,a):l.txt(x,800,t,62,(1,1,1),centro=True,al=a)
    a=ease(v);
    if a>0:l.pts([(360,680),(250,600),(420,530),(270,450),(430,370),(330,280)],34,(.32,.36,.46),al=a);l.pts([(360,680),(250,600),(420,530),(270,450),(430,370),(330,280)],5,(1,.85,.5),al=a);cap(340,"3 curvas",a)
    a=ease(v-1)
    if a>0:
        x=960+4*math.sin(l.t*20);l.red(x-170,340,340,290,60,(.30,.42,.60),14,al=a);l.red(x-125,385,250,110,20,(.80,.90,1),10,al=a);[l.circ(x+q,570,22,CAL,8,al=a) for q in(-100,100)];l.pts([(x-210,690),(x+210,690)],14,(.5,.53,.62),al=a);l.luz(x,560,420,CAL,.35*a);cap(960,"1 tren",a)
    a=ease(v-2)
    if a>0:
        c.save();c.translate(1580,320);c.rotate(.22*math.sin(l.t*4.2));l.pts([(-40,0),(-90,120),(-110,270),(-160,330),(160,330),(110,270),(90,120),(40,0)],14,INK,True,(.86,.66,.28));l.circ(0,350,30,(.86,.66,.28),12);c.restore();cap(1580,"4 campanadas",a);l.luz(1580,480,430,CAL,.3*a)
def fmesa(l,p):
    fondo(l,700,(.055,.06,.085),(.05,.05,.065));l.pts([(960,-300),(960,60)],9,INK);l.pts([(830,150),(900,50),(1020,50),(1090,150)],12,INK,True,(.20,.30,.28),curva=False);l.circ(960,158,30,(1,.95,.75),6);l.luz(960,260,1000,CAL,.75)
    muneco(l,960,900,2.05,"otro","pie",mira=(0,.5),bi=(26,-30),bd=(-26,30));l.pts([(120,860),(460,650),(1460,650),(1800,860),(1840,1300),(80,1300)],18,INK,True,(.34,.24,.17),curva=False);l.luz(960,760,700,CAL,.35);n=p.v("cosas",0)
    if n>=.8:l.red(560,740,180,120,18,(.42,.24,.16),11);l.pts([(560,790),(740,790)],7,INK);l.caja(640,722,80,34,(.80,.85,.80),6)
    if n>=1.7:l.red(840,730,96,160,18,(.05,.06,.09),10);l.caja(852,752,72,110,(.16,.24,.36),4)
    if n>=2.7:l.circ(1060,790,30,None,11,(.75,.77,.82));[l.pts([(1080,800+q*8),(1160,820+q*26)],15,(.80,.62,.30)) for q in(-1,1)]
    if n>=3.7:l.caja(1260,745,130,86,(.88,.86,.80),8);l.circ(1298,782,20,(.45,.55,.65),5);[l.pts([(1330,765+q*20),(1376,765+q*20)],5,(.4,.42,.5)) for q in range(3)]
def fcuarto(l,p):
    no=p.get("noche",0);k=.62 if no else 1;fondo(l,800,[q*k for q in(.24,.235,.235)],[q*k for q in(.15,.14,.14)]);r=random.Random(3)
    for i in range(14):x,y=r.randint(-100,2000),r.randint(60,760);l.pts([(x,y),(x+r.randint(20,70),y+r.randint(-16,16))],5,[q*k*.8 for q in(.24,.235,.235)])
    ap=.45+.55*(math.sin(l.t*19)<.96);l.pts([(960,-200),(960,150)],8,INK);l.circ(960,186,34,[q*(ap if not no else .5) for q in(1,.93,.68)],9);l.luz(960,200,1250,CAL,(.62 if not no else .30)*ap)
    n=int(p.v("rayas",0))
    for i in range(n):
        g,h=divmod(i,5);x=430+g*150+h*24;y=330
        if h<4:l.pts([(x,y),(x+4,y+84)],9,(.82,.80,.76))
        else:l.pts([(x-108,y+66),(x+4,y+14)],9,(.82,.80,.76))
    l.caja(1080,280,210,230,[q*k for q in(.10,.10,.13)],13);[l.pts([(1062,y0),(1308,y0+dy)],40,INK) or l.pts([(1062,y0),(1308,y0+dy)],27,[q*k for q in(.42,.30,.20)]) for y0,dy in((320,18),(392,-14),(462,10))]
    a=p.get("abierta",0);re=p.get("rendija",0);x,y,w,h=1400,260,290,545;l.caja(x-24,y-24,w+48,h+28,(.10,.10,.12),14)
    if a or re:l.c.set_source_rgb(*((.55,.50,.40) if a else (1,.92,.70)));l.c.rectangle(x,y,w,h);l.c.fill()
    if p.get("visita"):muneco(l,1510,700,1.25,"otro","pie",mira=(-.9,.2),bi=(26,-20),bd=(-20,-10));l.red(1392,772,44,78,10,(.55,.78,.95),8)
    if a:l.pts([(x+w,y),(x+w+150,y-46),(x+w+150,y+h+80),(x+w,y+h)],14,INK,True,(.27,.29,.33),curva=False)
    else:
        g=34 if re else 0;l.caja(x+g,y,w-g,h,(.27,.29,.33),13);[l.circ(x+g+30+q*(w-g-60),y+30+z_*(h-60),7,(.12,.13,.16),0) for q in(0,1) for z_ in(0,.5,1)];l.circ(x+50+g,y+300,17,(.62,.60,.55),7);l.caja(x+100+g,y+90,130,46,(.12,.13,.16),7)
        if re:l.luz(x+g/2,y+h/2,520,(1,.92,.7),.8);l.pts([(x+4,y+h),(x-150,y+h+170),(x-60,y+h+170),(x+g,y+h)],0,INK,True,(1,.92,.7),curva=False,al=.35)
    l.red(330,800,680,120,44,[q*k for q in(.55,.53,.50)],14);l.pts([(390,800),(420,915)],5,(.4,.38,.36));l.red(350,770,170,60,26,[q*k for q in(.72,.71,.68)],10);[l.pts([(560+i*90,806),(566+i*90,914)],5,[q*k for q in(.42,.40,.38)]) for i in range(5)]
    if p.get("plato"):l.circ(1190,885,92,[q*k*1.1 for q in(.82,.83,.86)],10,ry=30);l.circ(1190,872,52,(.72,.52,.30),7,ry=20);l.red(1310,800,54,84,10,(.60,.78,.90),8)
    if p.get("pose")=="flexion":
        b=26*(.5+.5*math.sin(l.t*3.4));yy=800+b;l.pts([(720,yy-10),(900,yy+22),(1080,yy+60),(1230,925)],56,INK);l.pts([(900,yy+22),(1080,yy+60),(1230,925)],38,(.13,.15,.22));l.pts([(720,yy-10),(900,yy+22)],74,INK);l.pts([(720,yy-10),(900,yy+22)],56,MO)
        l.pts([(715,yy+4),(690+b,yy+60),(706,925)],36,INK);l.pts([(715,yy+4),(690+b,yy+60),(706,925)],22,MO);l.circ(706,928,18,PIEL,8);cara(l,634,yy-44,80,"tu","fija",(-.6,.4))
    else:
        o=p.get("oye",0) or p.get("mirap",0) or p.get("visita",0);tu(l,660,800,1.12,"sent","fija" if o else p.get("expr","normal"),(.9 if o else .1,-.2 if p.get("oye") else (.1 if o else .6)),bi=(20,-40),bd=(-20-28*p.get("come",0)-20*p.get("habla",0),40+70*p.get("come",0)))
        if p.get("come"):l.circ(742,592+6*math.sin(l.t*6),20,(.72,.52,.30),7)
    if no:tinte(l,(.01,.02,.06),.22)
def fvisitante(l,p):
    fondo(l,1700,(.12,.115,.12),(0,0,0),False);l.luz(960,120,1200,CAL,.55);y=500+math.sin(l.t*1.5)*5;l.pts([(360,1500),(440,1040),(730,920),(1190,920),(1480,1040),(1560,1500)],0,INK,True,(0,0,.01));l.pts([(960,760),(960,960)],120,(0,0,.01));cara(l,960,y,280,"otro","normal",(0,0))
def frendija(l,p):
    fondo(l,1700,(.02,.022,.032),(0,0,0),False);c=l.c;c.set_source_rgb(1,.90,.66);c.rectangle(900,-900,120,3000);c.fill();l.luz(960,540,900,(1,.88,.6),.75);a=p.v("alguien",0)
    if a>0:
        x=960+(1-a)*90;c.save();c.rectangle(900,-900,120,3000);c.clip();l.pts([(x-140,1400),(x-120,760),(x+120,760),(x+140,1400)],0,INK,True,(0,0,.01),curva=False);l.circ(x,500,190,(0,0,.01),0);c.restore();l.circ(x-6,490,25,(1,1,1),0,al=a);l.circ(x-6,490,9,INK,0,al=a)
    l.caja(-900,-900,1800,3000,(.055,.06,.08),16);l.caja(1020,-900,1800,3000,(.20,.215,.25),16);l.circ(1130,600,34,(.62,.60,.55),11)
def frescate(l,p):
    a=p.v("luz",0);fondo(l,800,[q*(.45+1.0*a) for q in(.24,.235,.235)],[q*(.45+.8*a) for q in(.15,.14,.14)]);x,y,w,h=1240,200,420,605;l.caja(x-24,y-24,w+48,h+28,(.10,.10,.12),14);l.c.set_source_rgb(*[q*(.05+.95*a) for q in(1,.98,.9)]);l.c.rectangle(x,y,w,h);l.c.fill()
    if a>.05:
        l.pts([(x-30,820),(x-420,900),(x-360,960),(x+60,860)],12,INK,True,(.27,.29,.33),curva=False);f=.75+.25*math.sin(l.t*21)
        if p.get("poli"):
            for xx,s,k in((1360,1.25,0),(1560,1.3,1)):muneco(l,xx,770,s,"guardia","pie","fija",(-.8,.2),bi=(76,14),bd=(40,40));l.c.set_source_rgba(1,1,.9,.16);l.c.move_to(xx-190,560);l.c.line_to(xx-1100,440+k*160);l.c.line_to(xx-1100,900+k*60);l.c.close_path();l.c.fill();l.red(xx-250,545,80,30,8,(.1,.1,.12),7)
        l.luz(x+w/2,480,1300,(1,.98,.92),.75*a*f)
    l.red(330,800,680,120,44,(.55,.53,.50),14)
    if p.get("suelo"):
        yy=950;l.pts([(620,yy),(820,yy+14),(1010,yy+20)],54,INK);l.pts([(820,yy+14),(1010,yy+20)],38,(.13,.15,.22));l.pts([(620,yy),(820,yy+14)],78,INK);l.pts([(620,yy),(820,yy+14)],60,MO)
        for s_ in(-1,1):l.pts([(640,yy-10+s_*14),(540,yy-46+s_*40),(440,yy-30+s_*52)],34,INK);l.pts([(640,yy-10+s_*14),(540,yy-46+s_*40),(440,yy-30+s_*52)],21,MO);l.circ(426,yy-30+s_*54,22,PIEL,9)
        cara(l,540,yy-10,80,"tu","fija",(-.5,.2))
    else:tu(l,640,800,1.12,"sent","susto",(.9,-.1),bi=(40,-120),bd=(-50,-120))
def fmarcador(l,p):
    c=l.c;c.set_source_rgb(.045,.06,.12);c.rectangle(-900,-900,3800,3000);c.fill();l.luz(960,300,1100,FRIO,.3);l.txt(960,330,"¿CUÁNTAS HAS ACERTADO?" if p.get("fin") else "8 DECISIONES",104,(1,1,1),centro=True)
    for i in range(8):
        x=330+i*180;s=1+.05*math.sin(l.t*3+i*.8);l.circ(x,560,68*s,(.12,.16,.28) if not p.get("fin") else (.13,.42,.33),10,MO if not p.get("fin") else (.55,.95,.75));l.txt(x,586,str(i+1),70,(1,1,1),centro=True)
    if p.get("fin"):
        for x,a,b in((400,"0 a 3","No sales de la furgoneta"),(960,"4 a 6","Tienes opciones"),(1520,"7 u 8","Vuelves a casa")):l.txt(x,770,a,66,CAL,centro=True);l.txt(x,836,b,38,(.85,.9,1),centro=True)
    else:l.txt(960,760,"Un punto por acierto",58,CAL,centro=True)
def ftitulo2(l,p):
    fcuarto(l,P(dict(rayas=8,noche=1,mirap=1),_t=0));tinte(l,(.01,.015,.04),.62);l.txt(960,470,"¿SOBREVIVIRÍAS",150,(1,1,1),centro=True);l.txt(960,640,"A UN SECUESTRO?",150,ROJO,centro=True);l.txt(960,770,"Decide tú: A o B",58,CAL,centro=True)
def fnegro(l,p):l.c.set_source_rgb(.006,.008,.014);l.c.rectangle(-900,-900,3800,3000);l.c.fill()
def ftucasa(l,p):
    di=p.get("dia",0);fondo(l,820,(.46,.50,.52) if di else (.125,.155,.245),(.32,.25,.21) if di else (.075,.09,.145));ventana(l,1230,150,420,430,di);l.pts([(1200,130),(1680,130)],16,(.5,.38,.27));l.pts([(1215,140),(1240,360),(1200,620)],54,(.45,.35,.45));l.pts([(1668,140),(1650,360),(1690,620)],54,(.45,.35,.45))
    l.caja(250,190,230,170,(.17,.20,.30),11);l.pts([(270,340),(330,260),(380,310),(450,230)],7,(.45,.52,.62));l.red(330,520,760,230,44,(.24,.155,.12),14);[l.red(q,600,280,120,46,(.86,.88,.93),10) for q in(390,740)]
    if p.get("despierto"):tu(l,640,800,1.05,"sent",p.get("expr","normal"),(.9,-.1),bi=(16,-30),bd=(-16,30))
    else:cara(l,560,640,82,"tu","dormido")
    b=math.sin(l.t*1.6)*4;l.pts([(330,750),(480,716-b),(740,704-b),(960,716),(1110,750),(1150,950),(940,975),(700,965),(430,978),(290,950)],14,INK,True,(.36,.50,.52));l.luz(1430,350,900,(1,.95,.8) if di else FRIO,.35)
def fvista(l,p):
    c=l.c;g=C.LinearGradient(0,-200,0,900);g.add_color_stop_rgb(0,.30,.34,.50);g.add_color_stop_rgb(1,.86,.62,.46);c.set_source(g);c.rectangle(-900,-900,3800,3000);c.fill();c.set_source_rgb(.24,.27,.28);c.rectangle(-900,640,3800,2000);c.fill()
    for x,w,h in((-80,260,230),(420,200,170),(640,260,260),(930,190,200)):l.caja(x,650-h,w,h,(.36,.32,.38),10)
    l.pts([(230,650),(230,250),(290,130),(350,250),(350,650)],13,INK,True,(.50,.43,.40),curva=False);l.caja(256,280,68,90,(.10,.10,.14),9);c.save();c.translate(290,300);c.rotate(.25*math.sin(l.t*4.2));l.pts([(-8,0),(-22,44),(22,44),(8,0)],6,INK,True,(.90,.70,.30));c.restore()
    l.pts([(-400,700),(960,690),(2400,705)],16,(.13,.13,.16));[l.pts([(-300+i*90,690),(-306+i*90,712)],9,(.42,.34,.28)) for i in range(28)];q=[(1010,1300),(840,1010),(560,930),(860,850),(1010,800),(780,750),(820,706)];l.pts(q,74,(.13,.14,.17));l.pts(q,5,(.95,.85,.5))
    x0=1150;l.caja(x0,40,640,1300,(.27,.22,.24),17);l.caja(x0-24,14,690,46,(.20,.17,.19),12);a=p.v("bombilla",0)
    for f in range(5):
        for k in range(3):
            x,y=x0+60+k*190,110+f*190;m=f==1 and k==1;l.caja(x,y,130,120,[u*(1-a)+v*a for u,v in zip((.09,.10,.15),(.36,.30,.20))] if m else (.09,.10,.15),10);l.caja(x-10,y+120,150,14,(.18,.15,.17),6)
            if m:
                n=p.v("alguien",0)
                if a>0:l.pts([(x+65,y+4),(x+65,y+26)],4,INK);l.circ(x+65,y+34,9,(1,.93,.68),4,al=a);l.luz(x+65,y+36,190,CAL,.8*a)
                if n>0:c.save();c.rectangle(x+5,y+5,120,110);c.clip();yy=y+82+(1-n)*70;l.circ(x+68,yy,30,(0,0,.01),0);l.pts([(x+20,yy+80),(x+40,yy+34),(x+96,yy+34),(x+116,yy+80)],0,INK,True,(0,0,.01));l.circ(x+58,yy,4.5,(1,1,1),0,a=.3);l.circ(x+76,yy,4.5,(1,1,1),0,a=.3);c.restore()
            else:l.pts([(x+65,y+4),(x+65,y+116)],6,INK)
D.ES.update(callev=fcallev,dentro=fdentro,primer=fprimer2,sonidos=fsonidos,mesa=fmesa,cuarto=fcuarto,visitante=fvisitante,rendija=frendija,rescate=frescate,marcador=fmarcador,titulo=ftitulo2,negro=fnegro,tucasa=ftucasa,vista=fvista);D.CLARA|={"marcador"}
AM=(.96,.80,.42)
def tarjetas(fr,t,n,A,B,fin,sol=None):
    """n: número de decisión. fin: segundo en que acaba la cuenta atrás. sol: letra correcta (ya resuelta)"""
    u=ease(t/.25)*(1 if sol is None else ease((2.6-t)/.3))
    if u<=0:return fr
    fr=cv2.addWeighted(fr,1-.45*u,fr*0,0,0) if sol is None else cv2.addWeighted(fr,1-.30*u,fr*0,0,0)
    buf=bytearray(np.dstack([fr,np.full((H,W),255,np.uint8)]).tobytes());s=C.ImageSurface.create_for_data(buf,C.FORMAT_RGB24,W,H,W*4);c=C.Context(s);l=L(c,t)
    if sol is None:l.red(710,70,500,84,36,(.05,.07,.14),0,al=.85*u);l.txt(960,130,f"Decisión {n} de 8",52,(1,1,1),centro=True,al=u)
    for i,(k,tx,col) in enumerate((("A",A,ROJO),("B",B,AM))):
        xc=510+i*900;ok=sol==k;al=u if sol is None or ok else .30*u;y=560 if sol is None else 200;zz=1 if sol is None else (1.05 if ok else .92);c.save();c.translate(xc,y);c.scale(zz,zz);c.translate(-xc,-y)
        l.red(xc-420,y-92,840,184,52,(.10,.13,.21) if not ok else (.08,.34,.26),0,al=al);l.red(xc-420,y-92,840,184,52,None,10,col if not ok else (.45,.95,.70),al=al);l.circ(xc-322,y,62,col,0,al=al);l.txt(xc-322,y+31,k,86,INK,centro=True,al=al);c.select_font_face("Montserrat",0,1);z=56;c.set_font_size(z)
        while c.text_extents(tx)[2]>560:z-=2;c.set_font_size(z)
        l.txt(xc-236,y+19,tx,z,(1,1,1),al=al)
        if ok:l.pts([(xc+330,y+2),(xc+356,y+30),(xc+396,y-32)],15,(.45,.95,.70),al=al)
        c.restore()
    if sol is None:
        r=fin-t
        if 0<r<=3.05:l.circ(960,810,76,(.05,.07,.14),0,al=.9);c.new_path();c.set_line_width(13);c.set_source_rgba(*CAL,1);c.arc(960,810,68,-math.pi/2,-math.pi/2+2*math.pi*r/3);c.stroke();l.txt(960,842,str(int(math.ceil(r))),92,(1,1,1),centro=True)
    return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy()
def final_tu(l,c,t,u):
    y=800+(1-u)*420;mx=-.9 if (t%1.8)<.9 else .9;l.pts([(700,1300),(740,y+210),(870,y+150),(1050,y+150),(1180,y+210),(1220,1300)],13,INK,True,MO);l.pts([(960,y+80),(960,y+160)],62,INK);l.pts([(960,y+80),(960,y+160)],44,PIEL);cara(l,960,y,130,"tu","normal",(mx,-.8))
D.FINAL["tu"]=final_tu
