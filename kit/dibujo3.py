"""Escenarios del 29-12-2026: El móvil del mar, Las dos cartas y El ascensor. Se cargan solos al final de dibujo.py."""
import math
import dibujo as D
from dibujo import *
C=D.C
NV.update(marino=dict(base="chico",pelo=(.46,.30,.16),ropa=(.66,.56,.30)),nuria=dict(base="mujer",pelo=(.22,.10,.08),ropa=(.74,.58,.28)),
 invitada=dict(base="mujer",pelo=(.66,.68,.74),ropa=(.15,.31,.29)),lucas=dict(base="chico",pelo=(.09,.09,.12),ropa=(.72,.77,.84)))
ROPA.update({k:v["ropa"] for k,v in NV.items()})
MANO="Caveat"
def letra(l,x,y,t,z,col=(.10,.13,.32),centro=False,al=1):
    c=l.c;c.select_font_face(MANO,0,1);c.set_font_size(z)
    if centro:x-=c.text_extents(t)[2]/2
    c.move_to(x,y);c.set_source_rgba(*col,al);c.show_text(t);c.new_path()
def goteo(l,x,y,w,n=5,al=.8):
    for i in range(n):u=(l.t*.8+i*.37)%1;l.pts([(x+w*((i*.41)%1),y+u*230),(x+w*((i*.41)%1),y+u*230+16)],6,(.55,.78,.95),al=al*(1-u))
# ---------- El móvil que volvió del mar
def fmapa(l,p):
    """u 0-1: avance del punto rojo de la playa a casa"""
    c=l.c;c.set_source_rgb(.10,.125,.185);c.rectangle(-900,-900,2900,3700);c.fill()
    for i in range(-3,12):
        l.pts([(-300,i*190+60),(1400,i*190-150)],20,(.165,.20,.285),a=.6);l.pts([(i*200-200,-300),(i*200+130,2200)],15,(.15,.185,.265),a=.6)
    l.pts([(610,320),(850,290),(890,470),(650,510)],0,INK,True,(.10,.20,.17),a=1)
    l.pts([(-300,860),(60,960),(260,1130),(520,1230),(820,1420),(1400,1520),(1400,2500),(-300,2500)],26,(.55,.50,.36),True,(.045,.10,.21),a=1.2)
    for i in range(7):y=1330+i*95;l.pts([(40+i*60,y),(110+i*60,y-14),(180+i*60,y),(250+i*60,y-14)],6,(.10,.19,.34))
    c.select_font_face(MANO,0,1);l.txt(110,1290,"MAR",60,(.20,.33,.52))
    R=[(205,1165),(290,1000),(395,930),(470,800),(600,745),(680,610),(815,560)];u=min(.9999,max(0,p.v("u",0)))*(len(R)-1);k=int(u);f=u-k
    at=lambda k,f:(R[k][0]+(R[min(k+1,6)][0]-R[k][0])*f,R[k][1]+(R[min(k+1,6)][1]-R[k][1])*f);x,y=at(k,f)
    l.pts(R[:k+1]+[(x,y)] if k or f>.02 else [R[0],(R[0][0]+1,R[0][1])],13,ROJO,curva=False,al=.55,a=1)
    l.pts([(815,560),(760,470),(770,410),(815,385),(860,410),(870,470)],10,INK,True,(.93,.91,.86),a=1);l.pts([(790,462),(790,428),(815,405),(840,428),(840,462)],8,INK,True,CAL,curva=False,a=1);l.txt(815,365,"Tu casa",42,(.95,.95,.97),centro=True)
    q=(l.t*1.1)%1;l.circ(x,y,30+95*q,None,8,ROJO,al=1-q);l.luz(x,y,210,ROJO,.6);l.circ(x,y,30,ROJO,9,(1,1,1))
    l.red(60,110,960,170,44,(.06,.075,.12),8,(.22,.27,.38));l.txt(105,182,"Mi móvil antiguo",52,(1,1,1));l.txt(105,244,p.get("estado","Sin señal desde hace 1 año"),38,ROJO if p.get("rojo") else (.62,.70,.82))
def ventana(l,x,y,w,h,lluvia=1):
    l.caja(x,y,w,h,(.05,.08,.17),16,(.20,.24,.34));l.circ(x+w*.7,y+h*.28,36,(.93,.91,.80),0);l.luz(x+w*.7,y+h*.28,230,FRIO,.35)
    if lluvia:
        for i in range(8):yy=(l.t*800+i*211)%(h-40);l.pts([(x+20+i*(w-40)/8,y+8+yy),(x+16+i*(w-40)/8,y+32+yy)],3,(.45,.55,.75),al=.5)
    l.pts([(x+w/2,y+5),(x+w/2,y+h-5)],10,(.20,.24,.34));l.pts([(x+5,y+h/2),(x+w-5,y+h/2)],10,(.20,.24,.34))
def fcuarto(l,p):
    """él en la cama con el móvil; en la pared, una foto suya en la playa (alguien al fondo, dentro del agua)"""
    suelo(l,1380,(.115,.15,.20),(.075,.085,.125));ventana(l,80,330,290,400)
    x,y=600,300;l.caja(x,y,340,330,(.30,.21,.15),13);l.caja(x+26,y+26,288,278,(.42,.55,.66),6);l.c.set_source_rgb(.16,.33,.46);l.c.rectangle(x+29,y+130,282,80);l.c.fill();l.c.set_source_rgb(.78,.68,.48);l.c.rectangle(x+29,y+210,282,91);l.c.fill()
    c=l.c;c.save();c.rectangle(x+30,y+30,280,270);c.clip();cara(l,x+110,y+175,44,"marino","normal",(.1,0),parp=False);l.pts([(x+110,y+222),(x+110,y+320)],58,INK);l.pts([(x+110,y+226),(x+110,y+320)],42,ROPA["marino"])
    s=p.v("figura",1);l.circ(x+248,y+132,15,(.02,.02,.03),0,al=s);l.pts([(x+226,y+172),(x+234,y+150),(x+262,y+150),(x+270,y+172)],0,INK,True,(.02,.02,.03),al=s);[l.circ(x+248+k*5,y+131,2.6,(1,1,1),0,al=s,a=.2) for k in(-1,1)];c.restore()
    l.red(60,900,150,560,30,(.24,.15,.12),14);l.red(90,1170,960,270,50,(.32,.42,.52),14);l.red(120,1100,330,120,40,(.80,.82,.88),11);l.pts([(400,1190),(430,1300),(415,1420)],7,(.20,.27,.35));l.pts([(800,1190),(780,1300),(800,1420)],7,(.20,.27,.35))
    m=p.v("mano",1);muneco(l,610,1190,1.25,"marino","sent",p.get("expr","normal"),(p.v("mira",-.4),p.v("baja",.7)),bi=(18+16*m,-20-85*m),bd=(-20,-12));q=(530,1035)
    if m>.5:l.red(q[0]-34,q[1]-72,68,122,14,(.03,.04,.06),9);l.luz(q[0],q[1]-20,430,ROJO if p.get("rojo") else (.5,.8,1),.5)
def fplaya(l,p):
    """sale 0-1: una silueta sale del agua. arena=1: él, tumbado"""
    suelo(l,820,(.045,.065,.145),(.045,.10,.19));c=l.c;[l.circ((q*173)%1080,(q*97)%620,3,(.8,.85,1),0,al=.6) for q in range(24)];l.circ(790,300,70,(.93,.91,.80),0);l.luz(790,300,480,FRIO,.5)
    for i in range(9):y=850+i*42;w=60+i*26;l.pts([(790-w+math.sin(l.t*1.6+i)*16,y),(790,y+5),(790+w+math.sin(l.t*1.3+i)*16,y)],6,(.55,.66,.82),al=.45)
    s=p.v("sale",0)
    if s>0:
        x=470;yy=1420-330*s;c.save();c.rectangle(-900,-900,2900,2080);c.clip();muneco(l,x,yy,1.25,"otro","pie",bi=(14,6),bd=(-14-20*p.v("mano",0),-6-105*p.v("mano",0)));c.restore();goteo(l,x-60,yy-150,130)
        if p.v("mano",0)>.5:l.luz(x+178,yy-265,330,ROJO,.7);l.red(x+154,yy-315,48,84,10,(.9,.25,.22),7)
        for k in range(3):q=(l.t*.7+k/3)%1;l.circ(x,1180,90+170*q,None,6,(.6,.75,.92),ry=(90+170*q)*.16,al=.7*(1-q))
    o=math.sin(l.t*1.2)*22;l.pts([(-300,1270+o),(100,1230+o),(380,1262+o),(700,1225+o),(1000,1258+o),(1400,1230+o),(1400,2500),(-300,2500)],12,(.72,.82,.92),True,(.36,.32,.26))
    for i in range(12):l.circ((i*211)%1000+40,1420+(i*137)%420,6,(.27,.24,.19),0)
    if p.get("arena"):
        c.save();c.translate(560,1420);c.rotate(math.radians(84));muneco(l,0,0,1.2,"marino","pie",p.get("expr","dormido"),bi=(40,20),bd=(-30,-10));c.restore();l.pts([(250,1500),(420,1530),(640,1520),(860,1540)],8,(.25,.22,.18))
def fpisadas(l,p):
    """portal de noche, visto desde arriba. n pisadas mojadas que van de la calle a la puerta"""
    c=l.c;c.set_source_rgb(.115,.13,.18);c.rectangle(-900,-900,2900,3700);c.fill()
    for i in range(-2,14):
        l.pts([(-300,560+i*150),(1400,560+i*150)],6,(.085,.095,.135))
        for k in range(8):xx=k*180-90+(i%2)*90;l.pts([(xx,560+i*150),(xx,710+i*150)],6,(.085,.095,.135))
    c.set_source_rgb(.20,.17,.20);c.rectangle(-900,-900,2900,1420);c.fill();l.pts([(-300,522),(1400,522)],14,INK)
    l.caja(370,60,340,460,(.13,.09,.08),22,(.30,.24,.20));l.caja(400,90,280,430,(.95,.76,.42) if p.v("luzp",0)>.5 else (.05,.07,.12),9);l.pts([(540,90),(540,520)],12,INK);l.circ(518,320,10,(.72,.56,.30),4);l.caja(330,520,420,46,(.30,.29,.33),12)
    for x in(80,820):l.caja(x,120,190,250,(.06,.09,.17),13);l.pts([(x+95,122),(x+95,368)],8,INK)
    l.luz(800,700,1000,CAL,.42);l.pts([(985,2200),(985,250)],30,INK);l.pts([(985,2200),(985,250)],16,(.24,.27,.34));l.red(900,190,170,80,24,CAL,11);l.luz(985,260,460,CAL,.7)
    N=p.v("n",0)
    for i in range(int(N)):
        u=i/11;xx=250+290*u+(-1)**i*(46-14*u);yy=1760-1130*u;zapato(l,xx,yy,1.35-.55*u,.35-.3*u,(.33,.47,.64),al=.95);l.luz(xx,yy,90,FRIO,.25)
    for i in range(10):yy=(l.t*1300+i*331)%2200-150;xx=(i*137)%1080;l.pts([(xx,yy),(xx-8,yy+60)],4,(.5,.6,.8),al=.4)
def fmirilla(l,p):
    """lo que se ve por la mirilla. cerca 0-1; gotea; cara=1 enseña ojos y sonrisa"""
    c=l.c;suelo(l,1230,(.20,.22,.23),(.12,.12,.15));fl=1 if math.sin(l.t*19)<.90 else .4;l.luz(540,420,900,(.9,1,.9),.45*fl);l.caja(470,395,140,28,(.9*fl,.95*fl,.85*fl),7)
    for i in range(5):l.pts([(780+i*54,1230-i*60),(780+i*54,1170-i*60),(834+i*54,1170-i*60)],10,INK,curva=False)
    l.caja(250,640,190,590,(.26,.16,.13),13);l.circ(415,940,11,(.72,.56,.30),5);k=p.v("cerca",0);z=1.05+1.05*k;y=1130+470*k
    l.circ(540,1262+30*k,190+70*k,(.28,.38,.50),0,ry=34);muneco(l,540,y,z,"otro","pie",mira=(p.v("mx",0),0),bi=(14,6),bd=(-26,-128),boca=p.v("sonrisa",0) or None);goteo(l,470-60*k,y-120*z,150+110*k,8)
    hx,hy=540+124*z,y-206*z;l.red(hx-20*z,hy-40*z,40*z,76*z,10,(.92,.28,.24),7);l.luz(hx,hy,300,ROJO,.6)
    c.save();c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.set_source_rgb(.018,.02,.03);c.rectangle(-900,-900,2900,3700);c.new_sub_path();c.arc(540,860,440,0,2*math.pi);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING);c.restore();l.circ(540,860,448,None,34,(.30,.24,.14),a=2);l.circ(540,860,430,None,8,(.55,.44,.24),a=2)
# ---------- Las dos cartas
def fuego(l,x,y,r,col,t):
    """fuego artificial. t: segundos de su explosión (fijo = congelado)"""
    u=(t%1.9)/1.9;e=1-(1-u)**3;al=max(0,1-u**2.5)
    for i in range(14):a=i*math.pi/7;l.pts([(x+math.cos(a)*r*e*.45,y+math.sin(a)*r*e*.45),(x+math.cos(a)*r*e,y+math.sin(a)*r*e+26*u)],8,col,al=al,a=1);l.circ(x+math.cos(a)*r*e,y+math.sin(a)*r*e+26*u,7,(1,1,.9),0,al=al,a=.5)
    l.luz(x,y,r*2,col,.5*al)
def uvas(l,x,y,n,s=1,al=1):
    P_=[(-2,0),(-1,0),(0,0),(1,0),(2,0),(-1.5,-.8),(-.5,-.8),(.5,-.8),(1.5,-.8),(-1,-1.6),(0,-1.6),(1,-1.6),(0,-2.4)]
    for i in range(int(n)):
        a,b=P_[i] if n>=2 else (0,0);l.circ(x+a*31*s,y+b*31*s,17*s,(.52,.70,.34),5*s,a=.8*s,al=al);l.circ(x+a*31*s-5*s,y+b*31*s-6*s,4*s,(.82,.93,.66),0,a=.3,al=al)
def relojp(l,x,y,s,h,m,pend=1):
    c=l.c;c.save();c.translate(x,y);c.scale(s,s);l.pts([(-120,-110),(0,-200),(120,-110)],13,INK,True,(.30,.18,.12),curva=False);l.caja(-105,-112,210,460,(.27,.16,.11),13);l.caja(-76,120,152,200,(.07,.05,.05),9);a=math.sin(l.t*3.1)*.34*pend
    l.pts([(0,122),(math.sin(a)*145,122+math.cos(a)*140)],8,(.72,.56,.30));l.circ(math.sin(a)*145,122+math.cos(a)*140,25,(.80,.62,.32),7);l.circ(0,0,88,(.92,.89,.80),10)
    for i in range(12):q=i*math.pi/6;l.pts([(math.sin(q)*66,-math.cos(q)*66),(math.sin(q)*77,-math.cos(q)*77)],6 if i%3 else 10,INK,a=.6)
    qh=(h%12+m/60)*math.pi/6;qm=m*math.pi/30;l.pts([(0,0),(math.sin(qh)*40,-math.cos(qh)*40)],11,INK,a=.6);l.pts([(0,0),(math.sin(qm)*62,-math.cos(qm)*62)],7,INK,a=.6);l.circ(0,0,8,ROJO,0);c.restore()
def fmesa(l,p):
    """mesa de Nochevieja. n uvas, luz, caja 0/1, cartas, invitada 0-1, quieto=1 fuegos congelados, h/m hora"""
    lu=p.v("luz",1);ve=p.v("vela",0);b=(.20,.155,.165);k=.34+.66*lu;suelo(l,1400,[q*k for q in b],[q*k for q in(.12,.09,.095)])
    x,y,w,h=640,270,350,440;l.caja(x,y,w,h,(.035,.05,.13),17,(.26,.22,.26));c=l.c;c.save();c.rectangle(x+9,y+9,w-18,h-18);c.clip()
    for i in range(6):l.caja(x-20+i*66,y+h-90-(i*47)%70,62,200,(.02,.03,.07),0)
    for i,(a,b_,r,co) in enumerate(((.35,.3,90,ROJO),(.72,.45,75,CAL),(.5,.62,60,FRIO))):fuego(l,x+w*a,y+h*b_,r,co,.75+.1*i if p.get("quieto") else l.t+i*.7)
    c.restore();l.pts([(x+w/2,y),(x+w/2,y+h)],10,(.26,.22,.26))
    relojp(l,330,440,.95,p.v("h",11),p.v("m",48),0 if p.get("quieto") else 1)
    if lu>.05:l.pts([(540,-200),(540,120)],9,INK);l.pts([(440,190),(480,110),(600,110),(640,190)],10,INK,True,tuple(q*lu for q in CAL),curva=False);l.luz(540,200,1150,CAL,.42*lu)
    for sx in(215,865):l.red(sx-85,820,170,470,30,[q*k for q in(.34,.20,.16)],13);[l.pts([(sx-60+i*40,850),(sx-60+i*40,1100)],9,[q*k for q in(.20,.12,.10)]) for i in range(4)]
    iv=p.v("invitada",0)
    if iv>0:
        c.push_group();muneco(l,865,1215,1.28,"invitada","sent",p.get("expr_i","fija"),(p.v("mira_i",-.9),0),bi=(34,-104),bd=(-16,20),boca=p.v("sonrisa",0) or None);c.pop_group_to_source();c.paint_with_alpha(min(1,iv))
    m=p.v("mano",0);muneco(l,215,1215,1.28,"nuria","sent",p.get("expr","normal"),(p.v("mira",.8),p.v("baja",.4)),bi=(16,-20),bd=(-34-14*m,-60-10*m))
    l.caja(70,1190,940,40,[q*k for q in(.46,.28,.18)],13);l.caja(110,1230,860,120,[q*k for q in(.74,.72,.70)],11);[l.pts([(150+i*110,1236),(142+i*110,1344)],6,[q*k for q in(.55,.53,.52)]) for i in range(8)]
    for q in(150,920):l.pts([(q,1350),(q,1590)],30,INK);l.pts([(q,1350),(q,1590)],16,[z*k for z in(.40,.24,.16)])
    if p.get("caja",1):l.caja(300,1096,170,96,(.36,.42,.52),10);l.pts([(300,1096),(312,1030),(482,1030),(470,1096)],10,INK,True,(.44,.50,.60),curva=False);l.pts([(330,1094),(345,1046),(440,1052),(436,1094)],6,INK,True,(.92,.90,.82),curva=False)
    pl=p.v("platox",585);l.circ(pl,1178,100,(.90,.90,.93),9,ry=20);uvas(l,pl,1160,p.v("n",13),.86)
    l.caja(738,1080,26,112,(.93,.90,.82),7)
    if ve>0:l.pts([(751,1072),(738,1046),(751,1008+math.sin(l.t*9)*5),(764,1046)],5,INK,True,(1,.80,.38));l.luz(751,1040,780+18*math.sin(l.t*11),CAL,.62*ve)
    if lu<.5:l.luz(810,480,900,FRIO,.22)
def fcartap(l,p):
    """carta en primer plano. fecha, lineas (texto o [texto,"rojo"]), ve = cuántas líneas se leen, rayas = la cara de atrás con n rayas"""
    suelo(l,2600,(.30,.185,.125),(0,0,0));[l.pts([(-50,i*210),(1130,i*210+26)],6,(.22,.13,.09)) for i in range(11)];l.luz(780,420,1300,CAL,.42);c=l.c;c.save();c.translate(540,800);c.rotate(math.radians(-2.2));c.translate(-540,-800)
    c.set_source_rgba(0,0,0,.35);c.rectangle(128,268,850,1130);c.fill();l.caja(110,240,850,1130,(.94,.915,.84),9,a=1.6);N=p.v("rayas",0)
    if not N:
        for i in range(10):l.pts([(150,430+i*92),(920,430+i*92)],3,(.72,.76,.84),a=.6)
        letra(l,905-len(p.get("fecha",""))*24.5,345,p.get("fecha",""),70,ROJO if p.get("fr") else (.10,.13,.32));y=510;ve=p.v("ve",9)
        for i,q in enumerate(p.get("lineas",[])):
            tx,co=(q,(.10,.13,.32)) if isinstance(q,str) else (q[0],(.86,.10,.10));al=min(1,max(0,ve-i))
            letra(l,165,y,tx,80,co,al=al)
            if not isinstance(q,str) and al>.6:e=c.text_extents(tx)[2];l.pts([(165,y+24),(165+e/2,y+30),(165+e,y+20)],9,ROJO)
            y+=118
    else:
        for i in range(int(N)):
            g,r=divmod(i,5);xx=165+(g%11)*70;yy=310+(g//11)*138
            if r<4:l.pts([(xx+r*12,yy),(xx+r*12-3,yy+92)],5,(.10,.13,.32),a=.9)
            else:l.pts([(xx-9,yy+72),(xx+46,yy+20)],5,(.10,.13,.32),a=.9)
    c.restore()
def fuvasp(l,p):
    """plato visto desde arriba, uvas en círculo para contarlas"""
    suelo(l,2600,(.70,.67,.64),(0,0,0));[l.pts([(-60,i*230),(1140,i*230)],10,(.62,.24,.22),al=.55) for i in range(10)];[l.pts([(i*230,-60),(i*230,2000)],10,(.62,.24,.22),al=.40) for i in range(6)];l.luz(540,760,1300,CAL,.30)
    l.c.set_source_rgba(0,0,0,.28);l.c.arc(560,860,420,0,7);l.c.fill();l.circ(540,830,412,(.93,.93,.96),13);l.circ(540,830,300,None,7,(.74,.77,.84));n=int(p.v("n",13));sr=p.get("roja",0)
    for i in range(n):
        a=-math.pi/2+i*2*math.pi/12;x,y=(540+math.cos(a)*255,830+math.sin(a)*255) if i<12 else (540,830);r=46
        if i==12 or p.get("sola"):x,y=540,830;r=62
        co=(.52,.70,.34);ar=p.v("arruga",0) if p.get("sola") else 0;co=tuple(u*(1-ar)+w*ar for u,w in zip(co,(.36,.27,.22)))
        l.circ(x,y,r*(1-.12*ar),co,10,ry=r*(1.08-.2*ar));l.circ(x-r*.3,y-r*.34,r*.2,(.85,.95,.70),0,al=1-ar)
        if ar>.2:[l.pts([(x-28+q*18,y-34),(x-20+q*18,y),(x-30+q*18,y+34)],5,(.20,.13,.11),al=ar) for q in range(4)]
        if i==12 and sr:q=.5+.5*math.sin(l.t*7);l.circ(x,y,96+8*q,None,11,ROJO,a=3)
        if not p.get("sola") and p.get("num",1) :l.txt(540+math.cos(a)*362 if i<12 else 540,830+math.sin(a)*362+15 if i<12 else 830+158,str(i+1),42,ROJO if i==12 else (.30,.32,.42),centro=True)
def frelojp(l,p):
    suelo(l,2600,(.185,.145,.155),(0,0,0));l.luz(300,400,1200,CAL if p.v("luz",1)>.5 else FRIO,.34);g=max(0,1-((p["_t"]-p.get("ref",0))%p.get("cada",1.0))*3)*p.get("golpe",0);relojp(l,540+math.sin(l.t*80)*7*g,640,2.55,p.v("h",12),p.v("m",0),0 if p.get("quieto") else 1)
    if g>0:l.circ(540,640,250+150*(1-g),None,10,CAL,al=g*.7)
def fplaza(l,p):
    """la plaza desde el balcón. quieto = segundo del plano en que todo se para"""
    q=p.get("quieto",99);t=min(p["_t"],q);suelo(l,980,(.04,.055,.135),(.12,.115,.15));c=l.c;fr=.75 if p["_t"]>q-.8 else None
    for i,(x,y,r,co) in enumerate(((250,330,210,ROJO),(800,250,190,CAL),(560,520,150,FRIO))):fuego(l,x,y,r,co,(.62+.12*i) if q<=0 else (t+i*.6 if t<q-.2 else .62+.12*i))
    for i,(x,w,h) in enumerate(((-60,250,420),(190,190,330),(690,200,360),(890,260,460))):
        l.caja(x,980-h,w,h,(.17,.14,.19),13)
        for a in range(3):
            for b in range(2):l.caja(x+30+b*(w/2-14),1010-h+a*105,46,62,CAL if (a+b+i)%3 else (.06,.08,.15),6)
    l.caja(400,470,270,512,(.25,.20,.22),14);l.pts([(380,474),(535,330),(690,474)],13,INK,True,(.17,.13,.17),curva=False);l.circ(535,610,92,(.94,.91,.80),11);l.luz(535,610,340,CAL,.5);l.pts([(535,610),(535,540)],10,INK,a=.5);l.pts([(535,610),(535,560)],15,INK,a=.5);l.caja(480,800,110,182,(.08,.06,.07),9)
    T_=["chico","hija","madre","lara","pata","viajero","vecina","novia"];v=dict(l.__dict__);l.t=t
    for f,(yy,s,n) in enumerate(((1120,.55,6),(1300,.78,5),(1560,1.12,4))):
        for i in range(n):
            x=(i+.5)*1080/n+(-1)**f*34;br=0 if t>=q else math.sin(t*6+i*1.7+f)*9;ab=0 if t>=q else abs(math.sin(t*5+i+f))*16*s;ti=T_[(i*3+f*2)%8]
            muneco(l,x,yy-ab,s,ti,"pie","normal",(0,-.8),bi=(20,10),bd=(-140+br,-20),boca=.7);hx,hy=x+(42+math.sin(math.radians(140-br))*98+math.sin(math.radians(160-br))*92)*s,yy-ab-(183+math.cos(math.radians(40+br))*98+math.cos(math.radians(20+br))*92)*s;l.pts([(hx-13*s,hy-62*s),(hx+13*s,hy-62*s),(hx+6*s,hy),(hx-6*s,hy)],5*s,INK,True,(.95,.84,.50),curva=False)
    for i in range(26):
        y=((i*179+(t*260 if t<q else q*260))%1900)-60;l.caja((i*97)%1080,y,16,16,[ROJO,CAL,FRIO][i%3],0,a=1)
    l.t=v["t"];l.pts([(-60,1690),(1140,1690)],34,INK);l.pts([(-60,1690),(1140,1690)],18,(.30,.31,.38));[l.pts([(i*110-20,1690),(i*110-20,2100)],20,INK) for i in range(11)]
    if p.get("nuria"):muneco(l,540,1890,1.7,"nuria","pie",espalda=True,bi=(38,-20),bd=(-38,20))
# ---------- El ascensor
def pantalla(l,x,y,w,piso,per=None,k=1):
    h=w*.62;l.red(x,y,w,h,18,(.02,.025,.03),11,(.35,.37,.42));l.txt(x+w*.30,y+h*.80,piso,h*.82,ROJO,True,centro=True);u=(l.t*.8)%1
    l.pts([(x+w*.70,y+h*.62-10*u),(x+w*.78,y+h*.36-10*u),(x+w*.86,y+h*.62-10*u)],9*k,ROJO,curva=False);l.luz(x+w*.35,y+h*.5,w*1.1,ROJO,.35)
def fascensor(l,p):
    """dentro del ascensor, mirando al espejo del fondo. piso, per(sonas), otro = segunda figura en el espejo"""
    c=l.c;suelo(l,1460,(.30,.32,.36),(.13,.13,.15));fl=1 if math.sin(l.t*21)<p.get("falla",.97) else .25
    l.pts([(-300,-300),(170,150),(170,1430),(-300,2000)],13,INK,True,(.22,.235,.27),curva=False);l.pts([(1380,-300),(910,150),(910,1430),(1380,2000)],13,INK,True,(.22,.235,.27),curva=False);l.pts([(-300,2000),(170,1430),(910,1430),(1380,2000)],13,INK,True,(.14,.13,.15),curva=False)
    l.caja(170,150,740,1280,(.27,.29,.33),14);l.caja(215,330,650,700,(.135,.165,.215),15,(.48,.50,.55));l.caja(215,1090,650,30,(.55,.57,.62),9);l.red(400,60,280,56,20,(.95*fl,.95*fl,.88*fl),9);l.luz(540,90,1150,(.92,1,.95),.50*fl)
    c.save();c.rectangle(224,339,632,682);c.clip();o=p.v("otro",0)
    if o>0:c.push_group();muneco(l,p.v("ox",785),1130,1.35,"otro","pie",mira=(p.v("mo",-.4),0),boca=p.v("sonrisa",0) or None);c.pop_group_to_source();c.paint_with_alpha(o)
    muneco(l,610,1085,1.0,"lucas","pie",espalda=True);l.pts([(235,520),(420,345)],16,(.5,.6,.75),al=.18);l.pts([(235,640),(540,345)],9,(.5,.6,.75),al=.15);c.restore()
    l.caja(935,620,90,470,(.42,.44,.49),11);[l.circ(980,1040-i*74,25,CAL if p.get("boton")==i else (.80,.81,.84),7) for i in range(6)];pantalla(l,390,170,300,p.get("piso","3"),k=.8)
    if p.get("lucas",1):
        muneco(l,p.v("x",350),1440,1.50,"lucas","pie",p.get("expr","normal"),(p.v("mira",.3),p.v("baja",0)),bi=(16,8),bd=(-18-30*p.v("mano",0),-8-20*p.v("mano",0)));x=p.v("x",350);l.pts([(x-9,1130),(x+9,1130),(x+16,1290),(x,1330),(x-16,1290)],7,INK,True,(.18,.22,.36),curva=False)
    if fl<1:c.set_source_rgba(0,0,0,.30);c.rectangle(-900,-900,2900,3700);c.fill()
def fpanel(l,p):
    """botonera de cerca. piso; per = número de personas; boton encendido; pulsa = dedo 0-1 sobre el bajo"""
    suelo(l,2600,(.33,.35,.39),(0,0,0));l.luz(300,300,1300,(.92,1,.95),.34);[l.pts([(i*140-30,-40),(i*140-30,2000)],3,(.27,.29,.33)) for i in range(9)];l.red(170,130,740,1640,40,(.24,.255,.29),15);pantalla(l,260,200,560,p.get("piso","6"))
    if p.get("per"):
        q=(l.t%.9)<.62 or not p.get("parpa");l.red(260,590,560,250,18,(.02,.025,.03),11,(.35,.37,.42));l.txt(540,660,"PERSONAS A BORDO",42,(.95,.62,.30),True,centro=True)
        if q:l.txt(540,812,p["per"],150,ROJO,True,centro=True);l.luz(540,760,420,ROJO,.35)
        y0=930;Y=[["4","5"],["2","3"],["B","1"]];dy=235
    else:y0=690;Y=[["4","5"],["2","3"],["B","1"]];dy=250
    for i,f in enumerate(Y):
        for k,b in enumerate(f):
            x,y=390+k*300,y0+i*dy+60;on=p.get("boton")==b and not p.get("muerto");l.circ(x,y,92,CAL if on else (.80,.81,.85),13);l.circ(x,y,74,None,5,(.55,.57,.62));l.txt(x,y+32,b,92,INK,centro=True)
            if on:l.luz(x,y,260,CAL,.6)
    if p.get("pulsa") is not None:u=p.v("pulsa",0);x,y=390,y0+2*dy+60;o=70*(1-u);l.pts([(x-10+o,y+20+o*2),(x+90+o,y+190+o*2),(x+240+o,y+520)],92,INK);l.pts([(x-10+o,y+20+o*2),(x+90+o,y+190+o*2),(x+240+o,y+520)],70,PIEL)
def frell6(l,p):
    """puertas del ascensor (abre 0-1) y, detrás, un rellano igual que el suyo. puerta 0-1 entornada, sombra dentro"""
    c=l.c;suelo(l,1330,(.20,.215,.20),(.12,.115,.13));l.luz(540,260,950,CAL,.38);l.caja(300,390,480,940,(.10,.07,.06),20,(.13,.09,.08));k=p.v("puerta",0)
    c.set_source_rgb(.03,.03,.045);c.rectangle(312,402,456,920);c.fill()
    if k>0:
        l.luz(420,900,520,CAL,.7*k);o=p.v("sombra",0)
        if o>0:c.save();c.rectangle(312,402,456*min(1,k*1.0),920);c.clip();muneco(l,412,1175,1.12,"otro","pie",mira=(.2,0));c.restore()
    x0=312+250*k;l.pts([(768,402),(x0,402+34*k),(x0,1322+44*k),(768,1322)],13,INK,True,(.34,.19,.14),curva=False);w=768-x0
    for y,h in((450,330),(850,380)):l.pts([(x0+w*.18,y+10*k),(768-w*.16,y),(768-w*.16,y+h),(x0+w*.18,y+h+12*k)],8,INK,True,(.28,.155,.12),curva=False)
    l.circ(x0+w*.12,890,22,(.72,.56,.30),8);l.red(840,560,130,92,12,(.80,.66,.36),9);l.txt(905,626,p.get("placa","6 A"),50,INK,centro=True);l.circ(905,760,24,(.85,.85,.82),8);l.circ(905,760,9,ROJO,0)
    l.pts([(270,1372),(810,1372),(860,1470),(220,1470)],10,INK,True,(.42,.30,.20),curva=False);l.txt(540,1440,"HOLA",58,(.20,.13,.09),centro=True)
    l.red(80,1010,130,270,24,(.45,.27,.20),11);l.pts([(145,1010),(90,850),(60,800)],12,INK);[l.pts([(145,1010),(145+a,1010-b),(145+a*1.5,1010-b*1.15)],22,(.18,.36,.24)) for a,b in((-60,170),(-15,240),(40,190),(70,110))]
    a=p.v("abre",1);g=-620*a
    for s in(-1,1):
        x=540-540-200+g if s<0 else 540-g;l.caja(x,-100,740,2200,(.36,.38,.43),15);xx=540+s*(26-g);l.pts([(xx,-100),(xx,2100)],7,(.24,.26,.30));[l.pts([(xx+s*q,-100),(xx+s*q,2100)],4,(.30,.32,.37)) for q in(130,260,390)]
    l.caja(-60,-120,1200,270,(.24,.255,.29),14);pantalla(l,440,10,200,p.get("piso","6"),k=.6)
ES.update(mapa=fmapa,cuarto=fcuarto,playa=fplaya,pisadas=fpisadas,mirilla=fmirilla,mesa=fmesa,cartap=fcartap,uvasp=fuvasp,relojp=frelojp,plaza=fplaza,ascensor=fascensor,panel=fpanel,rell6=frell6)
