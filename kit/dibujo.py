"""Estilo del canal: muñecos de palo en tinta, noche azul y un solo rojo. Todo se dibuja por código y se mueve.
escena(nombre, p, t, cam) -> imagen BGR 1080x1920. p: parámetros; un valor puede ser número o [[segundo,valor],...]"""
import cairocffi as C,numpy as np,math
W,H=1080,1920
INK=(.035,.045,.075);PIEL=(.93,.91,.86);ROJO=(1,.23,.19);CAL=(1,.74,.40);FRIO=(.55,.75,1)
def ease(u):u=min(1,max(0,u));return u*u*(3-2*u)
class P(dict):
    def v(s,k,d=0):
        q=s.get(k,d)
        if not isinstance(q,list):return q
        t=s["_t"]
        if t<=q[0][0]:return q[0][1]
        for (a,x),(b,y) in zip(q,q[1:]):
            if t<b:return x+(y-x)*ease((t-a)/max(1e-6,b-a))
        return q[-1][1]
class L:
    """lápiz tembloroso"""
    def __init__(s,c,t):s.c=c;s.k=int(t*7);s.n=0;s.t=t
    def j(s,a=2.2):
        s.n+=1;h=math.sin(s.n*127.1+s.k*311.7)*43758.5453;return (h-math.floor(h)-.5)*2*a
    def pts(s,P_,w,col,cerrar=False,fill=None,a=2.2,curva=True,al=1):
        c=s.c;q=[(x+s.j(a),y+s.j(a)) for x,y in P_];c.new_path();n=len(q)
        if curva and n>2:
            if cerrar:
                m=lambda i:((q[i%n][0]+q[(i+1)%n][0])/2,(q[i%n][1]+q[(i+1)%n][1])/2);c.move_to(*m(-1))
                for i in range(n):s._q(q[i],m(i))
                c.close_path()
            else:
                c.move_to(*q[0])
                for i in range(1,n-1):s._q(q[i],((q[i][0]+q[i+1][0])/2,(q[i][1]+q[i+1][1])/2) if i<n-2 else q[-1])
        else:
            c.move_to(*q[0]);[c.line_to(*z) for z in q[1:]]
            if cerrar:c.close_path()
        if fill is not None:c.set_source_rgba(*fill,al);c.fill_preserve() if w else c.fill()
        if w:c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.set_line_join(C.LINE_JOIN_ROUND);c.set_source_rgba(*col,al);c.stroke()
        c.new_path()
    def _q(s,m,e):
        x,y=s.c.get_current_point();s.c.curve_to(x+(m[0]-x)*2/3,y+(m[1]-y)*2/3,e[0]+(m[0]-e[0])*2/3,e[1]+(m[1]-e[1])*2/3,*e)
    def caja(s,x,y,w,h,fill,lw=9,col=INK,a=2.5,al=1):s.pts([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],lw,col,True,fill,a,False,al)
    def red(s,x,y,w,h,r,fill,lw=9,col=INK,al=1):s.pts([(x+r,y),(x+w-r,y),(x+w,y),(x+w,y+r),(x+w,y+h-r),(x+w,y+h),(x+w-r,y+h),(x+r,y+h),(x,y+h),(x,y+h-r),(x,y+r),(x,y)],lw,col,True,fill,2,True,al)
    def circ(s,x,y,r,fill,lw=9,col=INK,ry=None,al=1,a=1.6):s.pts([(x+r*math.cos(i*math.pi/6),y+(ry or r)*math.sin(i*math.pi/6)) for i in range(12)],lw,col,True,fill,a,True,al)
    def luz(s,x,y,r,col,al):
        g=C.RadialGradient(x,y,0,x,y,r);[g.add_color_stop_rgba(o,*col,al*(1-o)**2) for o in(0,.2,.4,.6,.8,1)];s.c.set_source(g);s.c.rectangle(x-r,y-r,2*r,2*r);s.c.fill()
    def txt(s,x,y,t,z,col,mono=False,centro=False,al=1):
        c=s.c;c.select_font_face("DejaVu Sans Mono" if mono else "Montserrat",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(z)
        if centro:e=c.text_extents(t);x-=e[2]/2+e[0]
        c.move_to(x,y);c.set_source_rgba(*col,al);c.show_text(t);c.new_path()
PELO=dict(hija=(.36,.16,.14),mujer=(.13,.11,.17))
def cara(l,x,y,r,tipo="hija",expr="normal",mira=(0,0),espalda=False,som=False,boca=None,parp=True):
    """cabeza de radio r. tipo: hija madre guardia chico otro"""
    f=INK if tipo=="otro" else PIEL;w=max(4,r*.11)
    if tipo in PELO:l.pts([(x-r*1.02,y+r*1.62),(x-r*1.30,y+r*.5),(x-r*1.18,y-r*.6),(x-r*.7,y-r*1.22),(x,y-r*1.38),(x+r*.7,y-r*1.22),(x+r*1.18,y-r*.6),(x+r*1.30,y+r*.5),(x+r*1.02,y+r*1.62),(x+r*.66,y+r*1.60),(x+r*.86,y+r*.8),(x+r*.5,y+r*.2),(x-r*.5,y+r*.2),(x-r*.86,y+r*.8),(x-r*.66,y+r*1.60)],w,INK,True,PELO[tipo])
    if tipo=="madre":l.circ(x,y-r*1.25,r*.48,(.62,.62,.66),w)
    if espalda and tipo in("chico","guardia"):f=(.30,.20,.13)
    l.circ(x,y,r,f,w,(.02,.02,.03) if tipo!="otro" else (.0,.0,.01))
    if tipo in PELO:
        if espalda:l.circ(x,y,r*1.04,PELO[tipo],w)
        else:l.pts([(x-r*.98,y-r*.1),(x-r*.8,y-r*.75),(x-r*.1,y-r*1.02),(x+r*.8,y-r*.75),(x+r*.98,y-r*.1),(x+r*.55,y-r*.5),(x-r*.35,y-r*.55)],w*.7,INK,True,PELO[tipo])
    if tipo=="madre":l.pts([(x-r*1.02,y-r*.0),(x-r*.85,y-r*.8),(x,y-r*1.06),(x+r*.85,y-r*.8),(x+r*1.02,y-r*.0),(x+r*.6,y-r*.55),(x,y-r*.62),(x-r*.6,y-r*.55)] if not espalda else [(x-r,y),(x-r*.7,y-r*.8),(x,y-r*1.04),(x+r*.7,y-r*.8),(x+r,y),(x+r*.6,y+r*.7),(x,y+r*.9),(x-r*.6,y+r*.7)],w*.7,INK,True,(.62,.62,.66))
    if tipo in("chico",):
        l.pts([(x-r*1.0,y-r*.15),(x-r*.9,y-r*.9),(x-r*.2,y-r*1.25),(x+r*.6,y-r*1.15),(x+r*1.02,y-r*.2),(x+r*.5,y-r*.55),(x,y-r*.45),(x-r*.5,y-r*.6)] if not espalda else [(x-r,y+r*.2),(x-r*.9,y-r*.8),(x,y-r*1.18),(x+r*.9,y-r*.8),(x+r,y+r*.2),(x+r*.5,y+r*.6),(x-r*.5,y+r*.6)],w*.7,INK,True,(.30,.20,.13))
    if tipo in("guardia",):
        g=(.16,.24,.42);l.pts([(x-r*1.05,y-r*.35),(x-r*1.1,y-r*1.05),(x,y-r*1.45),(x+r*1.1,y-r*1.05),(x+r*1.05,y-r*.35)],w,INK,True,g)
        if not espalda:l.red(x-r*1.15,y-r*.52,r*2.3,r*.26,r*.12,(.08,.12,.22),w*.7);l.circ(x,y-r*.92,r*.17,CAL,w*.5)
        else:l.red(x-r*1.06,y-r*.5,r*2.12,r*.2,r*.1,(.08,.12,.22),w*.6)
    if espalda:return
    mx,my=mira[0]*r*.28,mira[1]*r*.2;ab=1
    if parp and expr not in("susto","fija") and (l.t*.37)%1<.045:ab=.12
    for s in(-1,1):
        ex,ey=x+s*r*.36+mx,y+r*.08+my
        if tipo=="otro":l.luz(ex,ey,r*.5,(1,1,1),.35);l.circ(ex,ey,r*.11,(1,1,1),0)
        elif expr=="dormido":l.pts([(ex-r*.16,ey),(ex,ey+r*.07),(ex+r*.16,ey)],w*.7,INK)
        elif expr in("susto","fija"):l.circ(ex,ey,r*.21,(1,1,1),w*.7,ry=r*.25);l.circ(ex+mira[0]*r*.06,ey+mira[1]*r*.06,r*.065,INK,0,a=.6)
        else:l.circ(ex,ey,r*.10,INK,0,ry=r*.15*ab,a=.7)
        if expr=="susto":l.pts([(ex-r*.17,ey-r*(.40 if s>0 else .34)),(ex+r*.17,ey-r*(.34 if s>0 else .40))],w*.6,INK)
    b=boca or {"normal":"linea","susto":"o","fija":"linea","serio":"linea"}.get(expr,"linea");bx,by=x+mx*.8,y+r*.55+my*.6
    if tipo=="otro":
        if isinstance(boca,(int,float)) and boca>0:l.pts([(bx-r*.6*boca,by-r*.12),(bx,by+r*.16*boca),(bx+r*.6*boca,by-r*.12)],w*.6,(1,1,1))
    elif isinstance(b,(int,float)):l.pts([(bx-r*(.2+.4*b),by-r*.22*b),(bx,by+r*.14*b),(bx+r*(.2+.4*b),by-r*.22*b)],w*.8,INK)
    elif b=="o":l.circ(bx,by+r*.05,r*.10,INK,0,ry=r*.14)
    else:l.pts([(bx-r*.16,by),(bx,by+r*.015),(bx+r*.16,by)],w*.7,INK)
def muneco(l,x,y,s=1,tipo="hija",pose="pie",expr="normal",mira=(0,0),espalda=False,ropa=None,bi=(20,10),bd=(-20,-10),boca=None,inclina=0):
    """x,y = cadera. brazos bi/bd = (hombro, codo) en grados, 0 = hacia abajo, positivo hacia la izquierda de la imagen"""
    f=(.0,.0,.01) if tipo=="otro" else PIEL;w=26*s;ropa=ropa or dict(mujer=(.86,.84,.90),hija=(.80,.25,.22),madre=(.35,.42,.58),guardia=(.16,.24,.42),chico=(.70,.45,.20),otro=(.0,.0,.01))[tipo]
    r=math.radians;pt=lambda p,a,d:(p[0]-math.sin(r(a))*d,p[1]+math.cos(r(a))*d);br=math.sin(l.t*2.1)*3*s
    cu=(x+inclina*s,y-215*s+br)
    def seg(q,col,ww):l.pts(q,ww+13*s,INK if tipo!="otro" else (.0,.0,.01));l.pts(q,ww,col)
    if pose=="pie":
        for k in(-1,1):seg([(x+k*16*s,y),(x+k*34*s,y+125*s),(x+k*38*s,y+250*s)],f if tipo=="otro" else (.13,.15,.22),w);l.pts([(x+k*38*s,y+250*s),(x+k*66*s,y+254*s)],w,INK)
    else:
        for k in(-1,1):seg([(x+k*22*s,y),(x+k*62*s,y+70*s),(x+k*56*s,y+205*s)],f if tipo=="otro" else (.13,.15,.22),w)
    fal=(tipo=="mujer" and pose=="pie")
    if fal:l.pts([(cu[0]-40*s,cu[1]+20*s),(cu[0],cu[1]),(cu[0]+40*s,cu[1]+20*s),(x+60*s,y+20*s),(x+92*s,y+160*s),(x,y+172*s),(x-92*s,y+160*s),(x-60*s,y+20*s)],9*s,INK,True,ropa)
    else:l.pts([(cu[0]-46*s,cu[1]+22*s),(cu[0],cu[1]+2*s),(cu[0]+46*s,cu[1]+22*s),(x+44*s,y+8*s),(x,y+22*s),(x-44*s,y+8*s)],9*s,INK,True,ropa)
    for (h,c),k in((bi,-1),(bd,1)):
        a=(cu[0]+k*42*s,cu[1]+32*s);b=pt(a,h,98*s);d=pt(b,h+c,92*s);seg([a,b,d],ropa if tipo!="otro" else f,w*.95);l.circ(*d,17*s,f,7*s)
    cara(l,cu[0]+inclina*.4*s,cu[1]-74*s,80*s,tipo,expr,mira,espalda,boca=boca);return cu
def suelo(l,y,pared,su):
    l.c.set_source_rgb(*pared);l.c.rectangle(-800,-800,2700,3600);l.c.fill();l.c.set_source_rgb(*su);l.c.rectangle(-800,y,2700,3000);l.c.fill();l.pts([(-700,y),(540,y+2),(1800,y)],9,INK)
def fsofa(l,p):
    suelo(l,1330,(.105,.135,.215),(.07,.085,.14));lu=p.v("luz",1)
    l.caja(120,330,300,360,(.05,.08,.17),16,(.20,.24,.34));l.circ(330,430,44,(.93,.91,.80),0);l.luz(330,430,230,FRIO,.35)
    for i in range(9):yy=(l.t*900+i*211)%340;l.pts([(140+i*31,338+yy*.98),(136+i*31,362+yy*.94)],3,(.45,.55,.75),al=.5)
    l.pts([(270,335),(270,685)],10,(.20,.24,.34));l.pts([(125,510),(415,510)],10,(.20,.24,.34));l.caja(560,400,190,150,(.16,.19,.28),12,(.24,.27,.38));l.pts([(585,520),(640,450),(680,500),(720,470)],7,(.32,.36,.48))
    l.pts([(985,1330),(980,820)],16,INK);l.pts([(910,820),(945,690),(1020,690),(1055,820)],9,INK,True,(CAL[0]*lu,CAL[1]*lu,CAL[2]*lu),curva=False);l.luz(980,800,760,CAL,.42*lu)
    s=(.32,.13,.15);l.red(80,900,880,330,60,s,14);l.red(60,1130,920,190,50,(.38,.16,.18),14);l.red(20,1010,130,330,50,s,14);l.red(890,1010,130,330,50,s,14)
    g=p.v("gira",0);m=p.v("mano",0)
    if p.get("madre",1):muneco(l,690,1190,1.12,"madre","sent",p.get("expr_m","normal"),(-g,0),bi=(28+34*m,20+24*m),bd=(-16,40),boca=p.v("sonrisa",0) or None,inclina=-46*m)
    if p.get("hija",1):
        muneco(l,340,1190,1.12,"hija","sent",p.get("expr_h","normal"),(p.v("mira_h",0),p.v("baja_h",.6)),bi=(18,-75),bd=(-18,75))
        l.red(300,1075,80,128,14,(.03,.04,.06),9);l.luz(340,1080,330,(.45,.95,.8),.45)
def fprimer(l,p):
    q=p.get("quien","madre");suelo(l,2600,p.get("fondo",(.075,.095,.16)),(0,0,0));l.luz(860,500,1100,CAL if p.get("calida",1) else FRIO,.30)
    y=860;rp=dict(mujer=(.86,.84,.90),hija=(.80,.25,.22),madre=(.35,.42,.58),guardia=(.16,.24,.42),chico=(.70,.45,.20),otro=(0,0,.01))[q]
    l.pts([(120,1900),(180,1440),(420,1290),(660,1290),(900,1440),(960,1900)],18,INK,True,rp);l.pts([(540,1090),(540,1310)],110,INK);l.pts([(540,1090),(540,1310)],84,PIEL if q!="otro" else (0,0,.01))
    cara(l,540+p.v("ladeo",0)*40,y+math.sin(l.t*1.7)*5,300,q,p.get("expr","normal"),(p.v("mx",0),p.v("my",0)),p.get("espalda",False),boca=p.v("sonrisa",0) or None)
def fpuerta(l,p):
    suelo(l,1400,(.12,.13,.18),(.06,.065,.10));g=0
    for q in p.get("golpes",[]):
        d=p['_t']-q
        if 0<=d<.3:g=math.sin(d*85)*10*(1-d/.3)
    c=l.c;c.save();c.translate(g,0);l.caja(230,250,620,1150,(.17,.11,.09),26,(.09,.06,.05));l.caja(262,282,556,1112,(.30,.17,.13),10)
    for y,h in((350,420),(850,440)):l.caja(330,y,420,h,(.26,.145,.11),9)
    l.circ(540,560,22,(.05,.05,.06),9,(.62,.48,.26));k=p.v("pomo",0);l.circ(740,905,34,(.72,.56,.30),9);c.save();c.translate(740,905);c.rotate(math.radians(30*k));l.pts([(0,0),(-100,0)],26,INK);l.pts([(0,0),(-100,0)],15,(.72,.56,.30));c.restore()
    l.caja(640,740,140,30,(.62,.48,.26),7)
    ch=p.v("cadena",1)
    if ch>0:
        for i in range(9):u=i/8;l.circ(660+190*u,762+math.sin(u*math.pi)*62,13,None,7,(.75,.77,.82),ry=9)
    c.restore();l.caja(842,732,46,60,(.62,.48,.26),7)
    l.c.set_source_rgba(1,.85,.55,.9);l.c.rectangle(262,1392,556,12);l.c.fill();l.luz(540,1400,520,(1,.8,.45),.5)
    so=p.v("sombra",0)
    if so>0:
        for x in(450,590):l.c.set_source_rgba(.02,.02,.04,so);l.c.rectangle(x,1386,72,22);l.c.fill();l.pts([(x+36,1408),(x+30+(x-540)*.35,1640)],64,(.02,.02,.04),al=.55*so)
def mini(l,x,y,w,h,f,p,cam,n,on,prof):
    c=l.c;c.save();c.rectangle(x,y,w,h);c.clip()
    if f is None:c.set_source_rgb(.02,.03,.03);c.rectangle(x,y,w,h);c.fill()
    else:
        z=max(w/cam[2],h/cam[2]*.0+w/cam[2]);c.translate(x+w/2,y+h/2);c.scale(z,z);c.translate(-cam[0],-cam[1]);f(l,p)
    c.restore();c.set_source_rgba(.25,.75,.55,.16);c.rectangle(x,y,w,h);c.fill();l.txt(x+14,y+38,n,28,(.85,1,.9),True)
    l.caja(x,y,w,h,None,14 if on else 11,ROJO if on else (.05,.06,.08),1.2)
def fpasillo(l,p):
    v=p.get("var",0);b=[(.16,.20,.24),(.22,.18,.20),(.13,.19,.18),(.17,.17,.21)][v];c=l.c;c.set_source_rgb(*b);c.rectangle(-900,-900,2900,3700);c.fill();e=[360,470,720,820]
    c.set_source_rgb(*[q*.55 for q in b]);[c.line_to(*q) for q in((-700,2300),(e[0],e[3]),(e[1]+140,e[3]),(1800,2300))];c.fill();c.set_source_rgb(*[q*.7 for q in b]);[c.line_to(*q) for q in((-700,-500),(e[0],430),(e[1]+140,430),(1800,-500))];c.fill();l.caja(e[0],430,250,390,[q*1.25 for q in b],9)
    for a in((-700,2300,e[0],e[3]),(1800,2300,e[1]+140,e[3]),(-700,-500,e[0],430),(1800,-500,e[1]+140,430)):l.pts([a[:2],a[2:]],9,INK)
    for s in(-1,1):
        for d in(.30,.62):X=lambda u:485+s*(125+u*900);l.pts([(X(d),820+d*1180),(X(d),470-d*150),(X(d*.55),500-d*70),(X(d*.55),820+d*.55*1180)],9,INK,True,(.10,.09,.12),curva=False)
    fl=1 if not p.get("parpadea") else (0 if math.sin(l.t*23)>.6 else 1)
    for y,w in((250,170),(385,70)):l.caja(485-w/2,y,w,w*.16,(.9*fl+.1,.95*fl+.05,.85*fl+.1),6);l.luz(485,y,560*w/170,(.8,1,.9),.4*fl)
    o=p.v("otro",0)
    if o:muneco(l,485,760-20*o,.42+.9*(o-1 if o>1 else 0),"otro","pie")
def fcontrol(l,p,prof=0):
    suelo(l,1500,(.09,.115,.165),(.055,.065,.10));n7=p.get("siete",0);z=p.get("seis",1)
    base=dict(p);base["_t"]=p["_t"]
    esc=[(fpasillo,dict(var=0)),(fpasillo,dict(var=1)),(fpasillo,dict(var=2)),(fpasillo,dict(var=3,parpadea=1)),(fpuerta,dict()),None]
    for i in range(6):
        x=88+(i%3)*306;y=300+(i//3)*250;q=esc[i]
        if i==5:
            if z and prof<2:mini(l,x,y,290,230,lambda l_,p_:fcontrol(l_,p_,prof+1),P(base),(540,950,1080),"6",p.get("on")==6,prof)
            else:mini(l,x,y,290,230,None,None,None,"6",p.get("on")==6,prof)
        else:mini(l,x,y,290,230,q[0],P(q[1],_t=p["_t"]),(500,760,1100),str(i+1),False,prof)
    if n7:l.pts([(540,150),(540,60)],14,INK);s7=p.get("s7");mini(l,395,60,290,215,(lambda l_,p_:fsalon(l_,p_)) if s7 else None,P(s7 if isinstance(s7,dict) else {},_t=p["_t"]),(540,900,1080),"7",p.get("on")==7,prof)
    l.luz(540,560,900,(.45,.9,.85),.30);l.caja(20,1010,1040,44,(.24,.17,.13),12);l.caja(70,1054,900,250,(.15,.11,.10),12)
    l.red(760,955,60,60,10,(.85,.83,.78),8);l.pts([(822,970),(846,985),(822,1004)],8,INK);l.red(420,985,240,26,8,(.07,.08,.10),7)
    if p.get("guardia",1):
        m=p.v("mano",0);muneco(l,540,1300,1.35,"guardia","sent",espalda=True,bi=(16,-10),bd=(-20-135*m,-14-14*m));l.red(395,1150,290,270,60,(.06,.065,.09),13);l.pts([(540,1420),(540,1540)],24,INK);l.pts([(420,1560),(540,1530),(660,1560)],22,INK)
    else:l.red(395,1080,290,340,60,(.06,.065,.09),13);l.pts([(540,1420),(540,1540)],24,INK);l.pts([(420,1560),(540,1530),(660,1560)],22,INK)
    o=p.v("otro",0)
    if o>0:muneco(l,790,1350,1.75*(.9+.1*o),"otro","pie",espalda=True)
def fsalon(l,p):
    suelo(l,1330,(.20,.15,.14),(.11,.08,.08));l.caja(300,430,480,290,(.55,.70,.85),16);l.luz(540,570,800,FRIO,.35+.08*math.sin(l.t*9));l.caja(260,760,560,90,(.13,.09,.08),10)
    l.pts([(130,1330),(130,700)],14,INK);l.pts([(60,700),(95,580),(165,580),(200,700)],9,INK,True,CAL,curva=False);l.luz(130,690,520,CAL,.4)
    muneco(l,540,1200,1.2,"chico","sent",espalda=True,bi=(18,10),bd=(-40,-125));l.red(628,915,34,70,8,(.03,.04,.06),7)
    s=(.20,.27,.25);l.red(170,1020,740,330,60,s,14);l.red(120,1040,120,330,50,s,14);l.red(840,1040,120,330,50,s,14)
    o=p.v("otro",0)
    if o>0:muneco(l,330 if not p.get("centro") else 700,1330,1.7,"guardia","pie",espalda=True)
def cuadro(l,x,y,w,h,q):
    l.caja(x,y,w,h,(.10,.09,.11),12);l.caja(x+16,y+16,w-32,h-32,{0:(.42,.30,.30),1:(.36,.40,.36),2:(.28,.34,.46)}[q[1]],5);c=l.c;c.save();c.rectangle(x+16,y+16,w-32,h-32);c.clip()
    if q[0]!="vacio":l.pts([(x+w*.14,y+h),(x+w*.24,y+h*.74),(x+w*.5,y+h*.70),(x+w*.76,y+h*.74),(x+w*.86,y+h)],7,INK,True,[(.80,.25,.22),(.86,.84,.90),(.25,.40,.66)][q[1]]);cara(l,x+w*.5,y+h*.46,w*.21,q[0],"normal",parp=False)
    c.restore()
def fcama(l,p):
    n=p.v("luz",0);cw=p.get("pared",(.15,.18,.27));suelo(l,1450,[q*(1+.75*n) for q in cw],(.08,.085,.13));ti=p.get("fotos","borrosa")
    if p.get("cuadros",1):
        for i,(x,y,w,h) in enumerate(((220,300,180,230),(440,250,200,270),(680,300,180,230))):
            cuadro(l,x,y,w,h,(("mujer" if ti=="ella" else "vacio"),i))
            if ti=="borrosa":l.circ(x+w/2,y+h*.45,w*.2,(.05,.05,.08),0,al=.75)
    l.red(150,640,780,420,50,(.23,.14,.11),14);[l.red(x,870,300,150,60,(.80,.82,.88),10) for x in(215,565)]
    l.pts([(975,1450),(975,980)],12,INK);l.caja(945,1060,190,390,(.20,.13,.11),11);l.pts([(985,1000),(1010,880),(1075,880),(1100,1000)],9,INK,True,(CAL if n>.3 else (.40,.36,.33)),curva=False)
    if n>0:l.luz(1040,980,1100,CAL,.5*n)
    q=p.get("quien","chico");s=p.get("pose","duerme");col=p.get("color",(.36,.46,.68))
    if s=="duerme" and q:
        l.c.save();l.c.translate(390,930);l.c.rotate(math.radians(-8));cara(l,0,0,88,q,p.get("expr","dormido"),(p.v("mira",0),0));l.c.restore()
    if s=="sentado":muneco(l,520,1120,1.25,q,"sent",p.get("expr","susto"),(p.v("mira",0),0),bi=(24,-14),bd=(-46,-122));l.red(600,772,36,74,8,(.03,.04,.06),7);l.luz(620,810,300,(.55,.8,1),.5)
    b=0 if not q or s!="duerme" else math.sin(l.t*1.6)*7;l.pts([(140,1050),(260,1010-b),(400,985-b),(560,1010),(760,1020),(940,1040),(985,1300),(960,1470),(700,1445),(430,1475),(150,1450),(100,1300)],14,INK,True,col);l.pts([(300,1120),(360,1250),(340,1400)],7,[c*.6 for c in col]);l.pts([(720,1110),(690,1260),(730,1400)],7,[c*.6 for c in col])
    if n<1:l.luz(150,300,1100,FRIO,.20*(1-n))
    r=p.get("rendijas",0)
    if r:
        for i in range(-3,16):y=i*142+30;l.c.set_source_rgba(.01,.012,.02,.97);l.c.rectangle(-600,y,2300,62);l.c.fill()
def farmario(l,p):
    n=p.v("luz",0);suelo(l,1450,[q*(1+.8*n) for q in(.14,.17,.25)],(.08,.085,.13));w=[q*(.55+.65*n) for q in(.62,.52,.42)];a=p.v("abre",0)
    l.caja(130,250,820,1190,[q*.8 for q in w],18);l.caja(165,290,750,1120,(.015,.017,.03),8)
    def hoja(x,an,esp):
        an=max(26,an);x0=x if not esp else x-an;l.caja(x0,290,an,1120,w,11)
        for i in range(24):
            y=335+i*43
            if 11<=i<=12:continue
            l.pts([(x0+an*.12,y),(x0+an*.88,y)],12,[q*.45 for q in w],a=1)
    q=p.get("quien","mujer")
    if a>.05 and q:muneco(l,725,1130,1.35,q,"pie",p.get("expr","susto"),(p.v("mira",-.4),0),bi=(16,10),bd=(-16,-10))
    hoja(168,372,False);hoja(912,372*(1-a*.93),True);o=p.v("ojos",0)
    if o>0 and a<.05:
        for x in(690,770):l.c.save();l.c.rectangle(560,p.get("oy",690)-9,340,20);l.c.clip();l.circ(x,p.get("oy",690),22,(1,1,1),0,al=o);l.circ(x,p.get("oy",690),8,INK,0,al=o);l.c.restore()
    if n>0:l.luz(100,500,1200,CAL,.35*n)
    else:l.luz(100,300,1100,FRIO,.2)
    if p.get("cama",1):l.pts([(-100,1700),(120,1500),(330,1560),(560,1490),(820,1570),(1180,1500),(1200,2000),(-100,2000)],14,INK,True,(.36,.46,.68))
def fllaves(l,p):
    suelo(l,2600,(.17,.115,.09),(0,0,0));l.luz(760,500,1300,CAL,.4);N=int(p.v("n",40));R=230
    for i in range(12):l.pts([(-50,i*170),(1130,i*170+20)],5,(.12,.08,.06))
    l.circ(540,830,R,None,20,INK);l.circ(540,830,R,None,10,(.75,.77,.82))
    for i in range(N):
        a=i*2.39996;m=[(.80,.62,.30),(.72,.74,.80),(.55,.42,.30)][i%3];c=l.c;c.save();c.translate(540+R*math.cos(a),830+R*math.sin(a));c.rotate(a+math.sin(l.t*3+i)*.05);lg=170+(i*37)%70
        l.pts([(30,0),(lg,0)],26,INK);l.pts([(30,0),(lg,0)],14,m);[l.pts([(lg-12-24*k,0),(lg-12-24*k,26+(i*7+k*11)%14)],13,m) for k in range(3)];l.circ(22,0,30,None,24,INK);l.circ(22,0,30,None,13,m);c.restore()
ES=dict(sofa=fsofa,primer=fprimer,puerta=fpuerta,pasillo=fpasillo,control=fcontrol,salon=fsalon,cama=fcama,armario=farmario,llaves=fllaves)
try:_V
except NameError:
    yy,xx=np.mgrid[0:H,0:W];_V=(255*(1-.60*np.clip(np.hypot((xx-W/2)/W*1.1,(yy-H*.47)/H*1.1)-.20,0,1)**1.2)).astype(np.uint8)[...,None].repeat(3,2)
def escena(n,p,t,cam=(540,960,1),luz=1,vig=None,tl=None):
    import cv2
    s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);x,y,z=cam;x+=math.sin(t*.9)*4;y+=math.sin(t*1.3+1)*4;c.translate(W/2,H/2);c.scale(z,z);c.translate(-x,-y);l=L(c,t);ES[n](l,P(p,_t=t if tl is None else tl))
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy();a=cv2.multiply(a,_V,scale=luz/255)
    if vig:
        g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY);g=cv2.merge([cv2.convertScaleAbs(g,alpha=.92),cv2.convertScaleAbs(g,alpha=1.18,beta=6),cv2.convertScaleAbs(g,alpha=.86)]);a=cv2.addWeighted(a,.60,g,.95,8);a[(int(t*30)%6)::6]=a[(int(t*30)%6)::6]//2+a[(int(t*30)%6)::6]//4
        s=C.ImageSurface.create_for_data(bytearray(np.dstack([a,np.full((H,W),255,np.uint8)]).tobytes()),C.FORMAT_RGB24,W,H,W*4);c=C.Context(s);l=L(c,t);q=vig.get("reloj",[3,10,0]);q=q[0]*3600+q[1]*60+q[2]+int(t);l.txt(60,200,vig["n"],62,(.9,1,.93),True);h=f"{q//3600:02d}:{q//60%60:02d}:{q%60:02d}";l.txt(690,200,h,62,(.9,1,.93),True)
        if vig.get("t"):l.txt(60,262,vig["t"],40,(.7,.85,.75),True)
        if int(t*1.6)%2:l.circ(640,180,16,ROJO,0)
        a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy()
    return a
def final(t,preg,A,B,pie="",quien="chico",fondo=None):
    """pregunta final: sobre la última escena desenfocada, con el personaje mirando las dos opciones"""
    import cv2
    if fondo is not None:
        u=ease(t/.35);f=cv2.resize(cv2.GaussianBlur(cv2.resize(fondo,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),9),(W,H));f=cv2.addWeighted(fondo,1-u,cv2.convertScaleAbs(f,alpha=.42),u,0)
    else:f=np.zeros((H,W,3),np.uint8);f[:]=(19,11,9)
    buf=bytearray(np.dstack([f,np.full((H,W),255,np.uint8)]).tobytes());s=C.ImageSurface.create_for_data(buf,C.FORMAT_RGB24,W,H,W*4);c=C.Context(s);l=L(c,t)
    def lin(tx,z,an):
        c.select_font_face("Montserrat",0,1);c.set_font_size(z);o=[];q=""
        for w in tx.split():
            if c.text_extents((q+" "+w).strip())[2]>an and q:o.append(q);q=w
            else:q=(q+" "+w).strip()
        return o+[q]
    def salto(x):x=min(1,max(0,x));return 1+2.2*(x-1)**3+1.2*(x-1)**2   # entra con un pequeño rebote
    y0=360
    if t>.1:
        Lp=[z for p_ in preg.split('|') for z in lin(p_,104,900)];u=ease((t-.1)/.3);y=y0+(1-u)*40
        for q in Lp:
            for dx,dy in((0,7),(4,4),(-4,4)):l.txt(540+dx,y+dy,q,104,(0,0,0),centro=True,al=.7*u)
            l.txt(540,y,q,104,(1,1,1),centro=True,al=u);y+=112
        y0+=112*len(Lp)-40
    for i,(k,tx,col) in enumerate((("A",A,ROJO),("B",B,(.96,.80,.42)))):
        x=(t-.55-.35*i)/.4;M=lin(tx,58,640);h=max(176,76+70*len(M))
        if x>0:
            z=salto(x)*(1+.012*math.sin(t*4+i*2));c.save();c.translate(540,y0+h/2);c.scale(z,z);c.translate(-540,-y0-h/2)
            l.red(74,y0,932,h,52,(.10,.13,.21),0);l.red(74,y0,932,h,52,None,10,col);l.circ(178,y0+h/2,62,col,0);l.txt(178,y0+h/2+30,k,86,INK,centro=True)
            for j,q in enumerate(M):l.txt(276,y0+h/2+20+70*(j-(len(M)-1)/2),q,58,(1,1,1))
            c.restore()
        y0+=h+34
    if t>1.4:l.txt(540,y0+52,"Te leo en los comentarios",50,CAL,centro=True,al=ease((t-1.4)/.3))
    if pie and t>1.7:l.txt(540,y0+120,pie,44,(.80,.86,.97),centro=True,al=ease((t-1.7)/.3))
    u=ease((t-.3)/.45)
    if u>0:
        yy=1500+(1-u)*520;mx=-.9 if (t%1.8)<.9 else .9;rp=dict(mujer=(.86,.84,.90),hija=(.80,.25,.22),madre=(.35,.42,.58),guardia=(.16,.24,.42),chico=(.70,.45,.20),otro=(0,0,.01)).get(quien,(.7,.45,.2))
        l.pts([(330,2050),(360,yy+190),(470,yy+140),(610,yy+140),(720,yy+190),(750,2050)],13,INK,True,rp);l.pts([(540,yy+80),(540,yy+150)],62,INK);l.pts([(540,yy+80),(540,yy+150)],44,PIEL if quien!="otro" else (0,0,.01));cara(l,540,yy,125,quien,"normal",(mx,-.7))
    return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy()
def votada(fr,t,letra,texto):
    """cartel de los primeros segundos: «La opción más votada fue...». Solo con votos reales contados."""
    u=ease(t/.25)*ease((3.0-t)/.3)
    if u<=0:return fr
    buf=bytearray(np.dstack([fr,np.full((H,W),255,np.uint8)]).tobytes());s=C.ImageSurface.create_for_data(buf,C.FORMAT_RGB24,W,H,W*4);c=C.Context(s);l=L(c,t);col=ROJO if letra=="A" else (.96,.80,.42)
    c.translate(0,-60*(1-u));l.red(74,250,932,230,52,(.10,.13,.21),0,al=.95*u);l.red(74,250,932,230,52,None,10,col,al=u);l.circ(186,365,68,col,0,al=u);l.txt(186,398,letra,94,INK,centro=True,al=u);l.txt(290,335,"La opción más votada fue",42,CAL,al=u)
    c.select_font_face("Montserrat",0,1);z=58;c.set_font_size(z)
    while c.text_extents(texto)[2]>680:z-=2;c.set_font_size(z)
    l.txt(290,415,texto,z,(1,1,1),al=u);return np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3].copy()
