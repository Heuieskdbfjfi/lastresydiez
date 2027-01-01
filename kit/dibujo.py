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
# personajes añadidos: se dibujan como uno de los de siempre (base) con otro pelo, otra ropa y algún rasgo propio
NV=dict(viajero=dict(base="chico",pelo=(.10,.10,.14),ropa=(.32,.38,.48),bufanda=1),taxista=dict(base="chico",pelo=(.52,.52,.56),ropa=(.22,.29,.25),bigote=1),
 pata=dict(base="chico",pelo=(.60,.40,.18),ropa=(.34,.50,.45)),vecina=dict(base="madre",ropa=(.50,.36,.54),gafas=1),lara=dict(base="mujer",pelo=(.34,.16,.10),ropa=(.36,.52,.56)))
ROPA=dict(mujer=(.86,.84,.90),hija=(.80,.25,.22),madre=(.35,.42,.58),guardia=(.16,.24,.42),chico=(.70,.45,.20),otro=(0,0,.01));ROPA.update({k:v["ropa"] for k,v in NV.items()})
CHICO=[(.30,.20,.13)]
def bufanda(l,x,y,s,cola=1):
    if cola:l.pts([(x+20*s,y),(x+34*s,y+60*s),(x+26*s,y+125*s)],38*s,INK);l.pts([(x+20*s,y),(x+34*s,y+60*s),(x+26*s,y+122*s)],25*s,ROJO)
    l.pts([(x-40*s,y-6*s),(x,y+12*s),(x+40*s,y-6*s)],44*s,INK);l.pts([(x-40*s,y-6*s),(x,y+12*s),(x+40*s,y-6*s)],30*s,ROJO)
def cara(l,x,y,r,tipo="hija",expr="normal",mira=(0,0),espalda=False,som=False,boca=None,parp=True):
    """cabeza de radio r. tipo: hija madre guardia chico otro, o uno de NV"""
    if tipo in NV:
        q=NV[tipo];b=q["base"];g0=(CHICO[0],PELO.get(b))
        if "pelo" in q:
            if b=="chico":CHICO[0]=q["pelo"]
            else:PELO[b]=q["pelo"]
        cara(l,x,y,r,b,expr,mira,espalda,som,boca,parp);CHICO[0]=g0[0]
        if g0[1]:PELO[b]=g0[1]
        if espalda:return
        mx,my=mira[0]*r*.28,mira[1]*r*.2;w=max(3,r*.07)
        if q.get("bigote"):l.pts([(x+mx-r*.34,y+r*.46+my),(x+mx-r*.16,y+r*.33+my),(x+mx,y+r*.38+my),(x+mx+r*.16,y+r*.33+my),(x+mx+r*.34,y+r*.46+my),(x+mx,y+r*.47+my)],w*.6,INK,True,q["pelo"],a=.8)
        if q.get("gafas"):
            for k in(-1,1):l.circ(x+k*r*.36+mx,y+r*.08+my,r*.30,None,w,(.20,.16,.24),a=.9)
            l.pts([(x+mx-r*.08,y+r*.04+my),(x+mx+r*.08,y+r*.04+my)],w,(.20,.16,.24),a=.9)
        return
    f=INK if tipo=="otro" else PIEL;w=max(4,r*.11)
    if tipo in PELO:l.pts([(x-r*1.02,y+r*1.62),(x-r*1.30,y+r*.5),(x-r*1.18,y-r*.6),(x-r*.7,y-r*1.22),(x,y-r*1.38),(x+r*.7,y-r*1.22),(x+r*1.18,y-r*.6),(x+r*1.30,y+r*.5),(x+r*1.02,y+r*1.62),(x+r*.66,y+r*1.60),(x+r*.86,y+r*.8),(x+r*.5,y+r*.2),(x-r*.5,y+r*.2),(x-r*.86,y+r*.8),(x-r*.66,y+r*1.60)],w,INK,True,PELO[tipo])
    if tipo=="madre":l.circ(x,y-r*1.25,r*.48,(.62,.62,.66),w)
    if espalda and tipo in("chico","guardia"):f=CHICO[0] if tipo=="chico" else (.30,.20,.13)
    l.circ(x,y,r,f,w,(.02,.02,.03) if tipo!="otro" else (.0,.0,.01))
    if tipo in PELO:
        if espalda:l.circ(x,y,r*1.04,PELO[tipo],w)
        else:l.pts([(x-r*.98,y-r*.1),(x-r*.8,y-r*.75),(x-r*.1,y-r*1.02),(x+r*.8,y-r*.75),(x+r*.98,y-r*.1),(x+r*.55,y-r*.5),(x-r*.35,y-r*.55)],w*.7,INK,True,PELO[tipo])
    if tipo=="madre":l.pts([(x-r*1.02,y-r*.0),(x-r*.85,y-r*.8),(x,y-r*1.06),(x+r*.85,y-r*.8),(x+r*1.02,y-r*.0),(x+r*.6,y-r*.55),(x,y-r*.62),(x-r*.6,y-r*.55)] if not espalda else [(x-r,y),(x-r*.7,y-r*.8),(x,y-r*1.04),(x+r*.7,y-r*.8),(x+r,y),(x+r*.6,y+r*.7),(x,y+r*.9),(x-r*.6,y+r*.7)],w*.7,INK,True,(.62,.62,.66))
    if tipo in("chico",):
        l.pts([(x-r*1.0,y-r*.15),(x-r*.9,y-r*.9),(x-r*.2,y-r*1.25),(x+r*.6,y-r*1.15),(x+r*1.02,y-r*.2),(x+r*.5,y-r*.55),(x,y-r*.45),(x-r*.5,y-r*.6)] if not espalda else [(x-r,y+r*.2),(x-r*.9,y-r*.8),(x,y-r*1.18),(x+r*.9,y-r*.8),(x+r,y+r*.2),(x+r*.5,y+r*.6),(x-r*.5,y+r*.6)],w*.7,INK,True,CHICO[0])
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
    f=(.0,.0,.01) if tipo=="otro" else PIEL;w=26*s;ropa=ropa or ROPA[tipo]
    r=math.radians;pt=lambda p,a,d:(p[0]-math.sin(r(a))*d,p[1]+math.cos(r(a))*d);br=math.sin(l.t*2.1)*3*s
    cu=(x+inclina*s,y-215*s+br)
    def seg(q,col,ww):l.pts(q,ww+13*s,INK if tipo!="otro" else (.0,.0,.01));l.pts(q,ww,col)
    if pose=="pie":
        for k in(-1,1):seg([(x+k*16*s,y),(x+k*34*s,y+125*s),(x+k*38*s,y+250*s)],f if tipo=="otro" else (.13,.15,.22),w);l.pts([(x+k*38*s,y+250*s),(x+k*66*s,y+254*s)],w,INK)
    elif pose=="anda":   # andando hacia la cámara (29-12-2026)
        for k in(-1,1):u=max(0,math.sin(l.t*7.4+(0 if k<0 else math.pi)));seg([(x+k*16*s,y),(x+k*(32+10*u)*s,y+(125-26*u)*s),(x+k*(34+2*u)*s,y+(250-58*u)*s)],f if tipo=="otro" else (.13,.15,.22),w);l.pts([(x+k*(34+2*u)*s,y+(250-58*u)*s),(x+k*(58+2*u)*s,y+(256-58*u)*s)],w,INK)
    elif pose=="pata":   # una pierna escayolada, en alto
        seg([(x-22*s,y),(x-62*s,y+70*s),(x-56*s,y+205*s)],(.13,.15,.22),w);q=[(x+22*s,y),(x+130*s,y+16*s),(x+265*s,y+34*s)];seg(q,(.92,.92,.89),w*1.9);seg([q[2],(x+276*s,y-22*s)],(.92,.92,.89),w*1.5)
        l.pts([(x+110*s,y+2*s),(x+128*s,y+26*s),(x+146*s,y+4*s)],5*s,(.25,.35,.60));l.pts([(x+180*s,y+10*s),(x+206*s,y+34*s)],5*s,(.25,.35,.60));l.pts([(x+206*s,y+10*s),(x+180*s,y+34*s)],5*s,(.25,.35,.60))
    else:
        for k in(-1,1):seg([(x+k*22*s,y),(x+k*62*s,y+70*s),(x+k*56*s,y+205*s)],f if tipo=="otro" else (.13,.15,.22),w)
    fal=(tipo in("mujer","lara","novia") and pose in("pie","anda"))
    if fal:l.pts([(cu[0]-40*s,cu[1]+20*s),(cu[0],cu[1]),(cu[0]+40*s,cu[1]+20*s),(x+60*s,y+20*s),(x+92*s,y+160*s),(x,y+172*s),(x-92*s,y+160*s),(x-60*s,y+20*s)],9*s,INK,True,ropa)
    else:l.pts([(cu[0]-46*s,cu[1]+22*s),(cu[0],cu[1]+2*s),(cu[0]+46*s,cu[1]+22*s),(x+44*s,y+8*s),(x,y+22*s),(x-44*s,y+8*s)],9*s,INK,True,ropa)
    for (h,c),k in((bi,-1),(bd,1)):
        a=(cu[0]+k*42*s,cu[1]+32*s);b=pt(a,h,98*s);d=pt(b,h+c,92*s);seg([a,b,d],ropa if tipo!="otro" else f,w*.95);l.circ(*d,17*s,f,7*s)
    if NV.get(tipo,{}).get("bufanda"):bufanda(l,cu[0],cu[1]+6*s,s)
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
    y=860;rp=p.get("ropa") or ROPA[q]
    l.pts([(120,1900),(180,1440),(420,1290),(660,1290),(900,1440),(960,1900)],18,INK,True,rp);l.pts([(540,1090),(540,1310)],110,INK);l.pts([(540,1090),(540,1310)],84,PIEL if q!="otro" else (0,0,.01))
    if NV.get(q,{}).get("bufanda"):bufanda(l,540,1262,3.2)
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
# ---------- El taxi
def _luces(l,x,y,w,h,vel=120):
    c=l.c;c.save();c.rectangle(x,y,w,h);c.clip()
    for i in range(9):
        u=((i*137+l.t*vel*(1+.3*(i%3)))%(w+300))-150;yy=y+h*(.25+.5*((i*53)%100)/100);co=[CAL,FRIO,(.9,.85,.7)][i%3];l.luz(x+u,yy,70+20*(i%3),co,.55);l.circ(x+u,yy,9,co,0)
    c.restore()
def ftaxi(l,p):
    suelo(l,2600,(.055,.065,.11),(0,0,0));l.red(40,190,1000,1500,150,(.10,.11,.16),16);l.red(200,420,680,300,70,(.05,.08,.17),14);_luces(l,215,435,650,270)
    l.red(110,770,860,640,70,(.23,.17,.20),14)
    for x in(230,650):l.red(x,700,200,110,40,(.23,.17,.20),12)
    l.pts([(560,800),(556,1300)],7,(.13,.09,.12))
    if p.get("otra",1):
        for w,c in((58,INK),(42,ROJO)):l.pts([(528,762),(520,850),(530,950)],w,c);l.pts([(588,762),(596,830),(588,905)],w,c);l.pts([(528,760),(558,750),(588,760)],w,c)
        for x,y in((514,962),(530,966),(546,962),(572,917),(588,921),(604,917)):l.pts([(x,y),(x,y+24)],6,ROJO)
    if p.get("pasajero",1):muneco(l,390,1165,1.12,"viajero","sent",p.get("expr","normal"),(p.v("mira",.5),p.v("baja",0)),bi=(16,-70),bd=(-16,70),inclina=p.v("inclina",0))
    if p.get("movil"):l.red(352,1075,76,120,14,(.03,.04,.06),9);l.luz(390,1070,300,(.45,.85,1),.5)
    l.red(120,1270,360,700,60,(.17,.13,.16),14);l.red(200,1160,200,130,40,(.17,.13,.16),12);l.red(640,1130,360,840,60,(.17,.13,.16),14)
    muneco(l,800,1500,1.55,"taxista","sent",p.get("expr_c","normal"),(p.v("mira_c",0),p.v("baja_c",0)),bi=(24,20),bd=(-24,-20),boca=p.v("sonrisa",0) or None)
    l.circ(800,1560,190,None,46,INK);l.circ(800,1560,190,None,26,(.20,.21,.26));l.pts([(615,1570),(985,1570)],24,(.20,.21,.26))
    l.caja(-60,1720,1200,300,(.08,.085,.12),14);l.red(400,1640,210,88,14,(.02,.05,.04),9);l.txt(424,1702,"3:10",58,(.45,1,.62),True)
    l.pts([(540,190),(540,250)],16,INK);l.red(410,245,260,84,30,(.20,.24,.34),11)
    u=(l.t*.55)%1;x=-300+1700*u;l.luz(x,800,520,CAL,.34)
def fretro(l,p):
    suelo(l,2600,(.045,.06,.115),(0,0,0));c=l.c
    c.set_source_rgb(.03,.035,.055);[c.line_to(*q) for q in((-700,2300),(470,1010),(610,1010),(1800,2300))];c.fill()
    for i in range(6):
        u=((i/6+l.t*.42)%1)**2.2;y=1015+u*1100;l.pts([(540,y),(540,y+18+110*u)],5+26*u,(.75,.75,.70),al=.8)
    for i in range(7):
        u=((i/7+l.t*.30)%1)**2.4
        for k in(-1,1):x=540+k*(110+900*u);y=1000-560*u;l.pts([(x,1010+u*620),(x,y),(x-k*60*(.2+u),y-10)],4+16*u,INK);l.luz(x-k*60*(.2+u),y,80+420*u,CAL,.55)
    l.pts([(540,-60),(540,520)],34,INK);l.red(90,500,900,390,110,(.06,.065,.09),22);c.save();c.rectangle(130,535,820,320);c.clip();c.set_source_rgb(.10,.12,.19);c.rectangle(100,500,900,400);c.fill();l.luz(300,600,560,FRIO,.25)
    q=p.get("quien","taxista")
    if q:cara(l,540,650+math.sin(l.t*1.7)*3,262,q,p.get("expr","normal"),(p.v("mx",0),p.v("my",0)),boca=None)
    c.restore();l.luz(-200+1500*((l.t*.5)%1),700,500,CAL,.28);l.red(118,524,844,342,96,None,8,(.30,.34,.44))
def fcalle(l,p):
    n=p.v("luzv",0);suelo(l,1500,(.05,.07,.14),(.07,.075,.11));l.circ(170,190,58,(.93,.91,.80),0);l.luz(170,190,300,FRIO,.4)
    l.caja(190,120,820,1385,(.21,.18,.22),16);l.caja(160,90,880,60,(.15,.13,.17),12)
    for f in range(3):
        for k in range(3):
            x=265+k*245;y=230+f*330;lit=(k==1 and f==1);a=n if lit else 0
            l.caja(x-14,y-14,188,258,(.12,.10,.13),9);l.caja(x,y,160,230,(.07+.93*a,.10+.70*a,.18+.30*a),9)
            if lit:
                if n>.05:l.luz(x+80,y+115,520,CAL,.55*n)
                o=p.v("otro",0)
                if o>0:
                    c=l.c;c.save();c.rectangle(x+4,y+4,152,222);c.clip();c.push_group();muneco(l,x+80,y+285,.86,"viajero","pie","fija",(p.v("mo",0),.9),bi=(16,10),bd=(-16-p.v("mano",0)*130,-10));c.pop_group_to_source();c.paint_with_alpha(o);c.restore()
            if not lit or not p.v("otro",0):l.pts([(x+80,y),(x+80,y+230)],7,INK)
            l.caja(x-22,y+240,204,20,(.28,.25,.30),7)
    l.caja(500,1215,200,290,(.17,.11,.09),14);l.circ(672,1370,11,(.72,.56,.30),5);l.caja(560,1150,80,54,(.90,.88,.82),7);l.txt(600,1194,"11",40,INK,centro=True)
    if p.get("coche",1):
        l.pts([(150,1610),(170,1490),(330,1470),(420,1360),(700,1360),(800,1475),(950,1500),(965,1610)],14,INK,True,(.86,.86,.84),curva=False)
        l.pts([(365,1470),(435,1385),(545,1385),(545,1470)],9,INK,True,(.10,.14,.24),curva=False);l.pts([(572,1470),(572,1385),(690,1385),(765,1470)],9,INK,True,(.10,.14,.24),curva=False)
        l.red(490,1306,140,52,12,(.10,.30,.18),9);l.txt(560,1345,"TAXI",34,(.6,1,.7),centro=True);l.luz(560,1330,170,(.4,1,.6),.35)
        for x in(300,810):l.circ(x,1615,70,(.05,.05,.07),12);l.circ(x,1615,28,(.5,.52,.56),7)
        l.luz(985,1540,420,CAL,.5)
# ---------- Los pasos
def zapato(l,x,y,s,giro=0,col=(.36,.38,.46),al=1):
    c=l.c;c.save();c.translate(x,y);c.scale(s,s*.62);c.rotate(giro);l.pts([(-22,-60),(0,-74),(24,-56),(26,-8),(16,22),(-14,22),(-24,-8)],0,INK,True,col,1,al=al);l.pts([(-14,38),(14,38),(16,72),(0,82),(-15,72)],0,INK,True,col,1,al=al);c.restore()
def fsala(l,p):
    suelo(l,1330,(.13,.145,.20),(.085,.08,.11));lu=p.v("luz",.8)
    l.caja(70,360,290,970,(.02,.024,.04),16,(.20,.18,.20))
    o=p.v("otro",0)
    if o>0:c=l.c;c.save();c.rectangle(80,370,270,950);c.clip();muneco(l,215,1130,.95,"otro","pie");c.restore()
    l.caja(560,330,330,230,(.17,.20,.29),12,(.24,.27,.38));l.pts([(590,520),(660,430),(720,500),(790,410),(860,520)],7,(.34,.38,.50))
    l.pts([(985,1330),(980,820)],16,INK);l.pts([(910,820),(945,690),(1020,690),(1055,820)],9,INK,True,tuple(q*lu for q in CAL),curva=False);l.luz(980,800,820,CAL,.45*lu)
    s=(.20,.27,.25);l.caja(330,1210,640,90,(.012,.014,.025),0)
    b=p.v("bajo",0)
    if b>0:
        for x in(560,612):l.circ(x,1258,12,(1,1,1),0,al=b);l.circ(x+2,1258,5,INK,0,al=b)
    for x in(345,950):l.pts([(x,1200),(x,1300)],22,INK)
    l.red(330,850,640,300,60,s,14);l.red(310,1080,680,130,40,(.24,.32,.30),14);l.red(270,960,120,250,46,s,14);l.red(910,960,120,250,46,s,14)
    l.red(790,1240,190,90,30,(.40,.27,.18),12)
    muneco(l,575,1130,1.05,"pata","pata",p.get("expr","normal"),(p.v("mira",0),p.v("baja",0)),bi=(24,-60),bd=(-24,60),boca=None)
    l.pts([(1010,1330),(1045,760)],20,INK);l.pts([(1010,1330),(1045,760)],9,(.66,.52,.34));l.pts([(1005,770),(1082,775)],24,INK)
    if p.get("harina"):l.pts([(60,1335),(370,1335),(420,1480),(-60,1480)],0,INK,True,(.84,.85,.90),curva=False)
def frellano(l,p):
    suelo(l,1430,(.17,.19,.20),(.10,.105,.13));fl=1 if math.sin(l.t*17)<.93 else .35;l.caja(440,170,200,34,(.9*fl,.95*fl,.85*fl),7);l.luz(540,200,1000,(.85,1,.9),.36*fl)
    l.caja(120,400,430,1030,(.03,.035,.055),24,(.13,.09,.08));l.luz(330,800,420,CAL,.25);l.caja(20,410,112,1015,(.30,.17,.13),12)
    l.caja(600,560,110,64,(.80,.66,.36),8);l.txt(655,607,"4 B",40,INK,centro=True)
    for i in range(5):l.pts([(760+i*70,1430-i*74),(760+i*70,1356-i*74),(830+i*70,1356-i*74)],11,INK,curva=False)
    l.pts([(740,1180),(1100,800)],16,(.30,.22,.17))
    muneco(l,335,1170,1.14,"pata","pie",p.get("expr","normal"),(p.v("mira",.8),0),bi=(30,6),bd=(-30,-6))
    x,y,s=335,1170,1.14;q=[(x+16*s,y+30),(x+34*s,y+125*s),(x+38*s,y+240*s)];l.pts(q,70,INK);l.pts(q,54,(.92,.92,.89));l.pts([(x+20,y+110),(x+42,y+136)],6,(.25,.35,.60));l.pts([(x+44,y+108),(x+20,y+138)],6,(.25,.35,.60))
    for k in(-1,1):l.pts([(335+k*88,985),(335+k*122,1425)],22,INK);l.pts([(335+k*88,985),(335+k*122,1425)],10,(.66,.52,.34))
    m=p.v("manos",0);muneco(l,745,1180,1.14,"vecina","pie",p.get("expr_v","normal"),(-.8,p.v("baja_v",0)),bi=(16+30*m,10+95*m),bd=(-16-10*m,-10-110*m))
def fharina(l,p):
    c=l.c;g=p.v("luz",0);b=[q*(.55+.75*g) for q in(.19,.21,.29)];c.set_source_rgb(*b);c.rectangle(-900,-900,2900,3700);c.fill()
    c.set_source_rgb(*[q*.75 for q in b]);[c.line_to(*q) for q in((-700,-600),(420,470),(660,470),(1780,-600))];c.fill();h=[q*(.55+.45*g) for q in(.86,.87,.92)];c.set_source_rgb(*h);[c.line_to(*q) for q in((-700,2300),(420,900),(660,900),(1780,2300))];c.fill()
    l.caja(420,470,240,430,(.012,.014,.024),10)
    for a in((-700,2300,420,900),(1780,2300,660,900),(-700,-600,420,470),(1780,-600,660,470)):l.pts([a[:2],a[2:]],10,INK)
    for d in(.12,.40):
        X=lambda u:420-1120*u
        l.pts([(X(d),900+d*1400),(X(d),560-d*340),(X(d*.45),530-d*60),(X(d*.45),900+d*.45*1400)],10,INK,True,(.12,.09,.10),curva=False)
    o=p.v("otro",0)
    if o>0:muneco(l,540,790,.62,"otro","pie")
    N=p.v("n",0)
    for i in range(int(N)):
        u=(i+1)/10;z=.16+1.15*u**1.7;zapato(l,540+(-1)**i*(26+120*u**1.5),925+820*u**1.7,z,math.pi+.08*(-1)**i,tuple(q*.42 for q in h))
    if g>0:l.luz(540,300,1200,CAL,.25*g)
    else:l.luz(300,500,1100,FRIO,.16)
def fbajo(l,p):
    suelo(l,900,(.13,.145,.20),(.80,.81,.86));l.luz(980,300,1100,CAL,.35);s=(.20,.27,.25);l.c.set_source_rgb(.012,.014,.025);l.c.rectangle(-300,690,1700,300);l.c.fill()
    l.red(-260,60,1600,420,60,s,16);l.red(-300,420,1680,300,50,(.24,.32,.30),16)
    for i in range(28):l.pts([(-280+i*62,716),(-282+i*62,762)],7,(.30,.36,.33))
    for x in(60,1020):l.pts([(x,730),(x,985)],54,INK)
    l.c.set_source_rgba(0,0,0,.35);l.c.rectangle(-300,985,1700,40);l.c.fill()
    for i in range(7):
        if i<p.v("n",7):u=i/6;zapato(l,300+u*240+(-1)**i*88*(1-.35*u),1800-u*770,1.55-.62*u,.25,(.40,.41,.50))
    b=p.v("ojos",0)
    if b>0:
        for x in(520,610):l.circ(x,850,20,(1,1,1),0,al=b);l.circ(x,852,8,INK,0,al=b)
# ---------- El cartel
def papel(l,x,y,w,ropa=None,tira=1):
    h=w*1.42;l.caja(x,y,w,h,(.93,.92,.87),max(5,w*.014),a=1.6);k=w/600
    l.caja(x+30*k,y+34*k,540*k,104*k,INK,0,a=1);l.txt(x+300*k,y+108*k,"DESAPARECIDA",62*k,(.96,.95,.90),centro=True)
    c=l.c;l.caja(x+120*k,y+165*k,360*k,380*k,(.42,.50,.60),7*k,a=1.4);c.save();c.rectangle(x+124*k,y+169*k,352*k,372*k);c.clip()
    l.pts([(x+150*k,y+560*k),(x+190*k,y+470*k),(x+300*k,y+440*k),(x+410*k,y+470*k),(x+450*k,y+560*k)],9*k,INK,True,ropa or ROPA["lara"]);l.pts([(x+300*k,y+400*k),(x+300*k,y+460*k)],40*k,PIEL);cara(l,x+300*k,y+335*k,92*k,"lara","normal",parp=False);c.restore()
    l.txt(x+300*k,y+612*k,"Vista por última vez con",37*k,INK,centro=True);l.txt(x+300*k,y+668*k,"un abrigo rojo",52*k,(.78,.10,.08),centro=True);l.txt(x+300*k,y+722*k,"Si la has visto, llama",34*k,INK,centro=True)
    if tira:
        for i in range(8):
            xx=x+(12+i*72)*k;l.pts([(xx,y+752*k),(xx,y+h)],4*k,INK,a=1)
            for j in range(3):l.pts([(xx+(20+j*15)*k,y+770*k),(xx+(20+j*15)*k,y+836*k)],5*k,(.4,.4,.45),a=1)
    for a,b in((.04,.0),(.86,.0)):l.caja(x+a*w,y-14*k,62*k,34*k,(.80,.76,.55),0,al=.85)
def fcartel(l,p):
    suelo(l,2600,(.21,.20,.19),(0,0,0))
    for i in range(12):l.pts([(-100,i*190+30),(1200,i*190+36)],5,(.15,.145,.14))
    l.luz(300,250,1300,CAL,.30);l.c.set_source_rgba(0,0,0,.35);l.c.rectangle(168,p.get("y",320)+22,770,1090);l.c.fill();papel(l,150,p.get("y",320),770)
    f=(l.t%5.2)
    if f<.12:l.c.set_source_rgba(0,0,0,.45);l.c.rectangle(-200,-200,1700,2600);l.c.fill()
def fportal(l,p):
    suelo(l,1420,(.20,.19,.185),(.10,.095,.11));l.caja(380,120,240,40,(.95,.86,.62),8);l.luz(500,150,1150,CAL,.42)
    for f in range(4):
        for k in range(3):l.caja(50+k*108,520+f*92,102,86,(.42,.36,.28),7);l.pts([(68+k*108,546+f*92),(134+k*108,546+f*92)],6,INK);l.circ(128+k*108,582+f*92,6,INK,0)
    l.caja(735,330,330,1090,(.05,.075,.15),22,(.30,.24,.18));l.luz(900,760,460,FRIO,.30);l.pts([(790,1405),(1010,360)],5,(.4,.5,.7),al=.35)
    o=p.v("otro",0)
    if o>0:c=l.c;c.save();c.rectangle(748,343,304,1064);c.clip();muneco(l,925,1190,1.02,"otro","pie",bi=(14,10),bd=(-20,-70));l.caja(822,1080,70,96,(.80,.80,.78),6);c.restore()
    l.pts([(806,340),(806,1410)],16,INK);l.pts([(778,840),(778,960)],18,(.72,.56,.30))
    papel(l,425,560,230,tira=1)
    if p.get("lara",1):
        mano=p.v("telefono",0);muneco(l,p.get("x",330),1185,1.18,"lara","pie",p.get("expr","normal"),(p.v("mira",.7),p.v("baja",0)),espalda=p.get("espalda",False),bi=(16,8),bd=(-18-26*mano,-8-128*mano))
def abrigo(l,x,y,s):
    r=(.93,.20,.17);l.pts([(x-70*s,y),(x-190*s,y+60*s),(x-270*s,y+500*s),(x-186*s,y+520*s),(x-135*s,y+190*s)],12*s,INK,True,tuple(q*.9 for q in r),curva=False);l.pts([(x+70*s,y),(x+190*s,y+60*s),(x+270*s,y+500*s),(x+186*s,y+520*s),(x+135*s,y+190*s)],12*s,INK,True,tuple(q*.9 for q in r),curva=False)
    l.pts([(x-90*s,y),(x+90*s,y),(x+150*s,y+90*s),(x+185*s,y+640*s),(x-185*s,y+640*s),(x-150*s,y+90*s)],13*s,INK,True,r,curva=False);l.pts([(x,y+120*s),(x,y+636*s)],8*s,(.45,.05,.05))
    for k in(-1,1):l.pts([(x+k*88*s,y),(x,y+130*s),(x+k*36*s,y+175*s),(x+k*120*s,y+60*s)],9*s,INK,True,tuple(q*.78 for q in r),curva=False);l.red(x+(k*98-52)*s,y+400*s,104*s,120*s,14*s,tuple(q*.86 for q in r),8*s)
    for i in range(3):l.circ(x+26*s,y+(230+i*110)*s,13*s,(.12,.05,.06),4*s)
def fcaja(l,p):
    suelo(l,1330,(.17,.19,.20),(.10,.105,.13));l.luz(540,150,1100,(.9,1,.92),.34);l.caja(250,210,580,1120,(.10,.12,.11),24,(.08,.09,.09));l.caja(280,240,520,1088,(.15,.30,.29),10)
    for y,h in((320,360),(790,430)):l.caja(345,y,390,h,(.12,.25,.245),9)
    l.circ(540,470,20,(.05,.05,.06),9,(.62,.48,.26));l.circ(755,770,26,(.72,.56,.30),8);l.pts([(170,1370),(910,1370),(980,1520),(100,1520)],10,INK,True,(.33,.25,.19),curva=False)
    a=p.v("abre",0);x,y=310,1130;l.caja(x,y,460,300,(.62,.47,.31),13);l.caja(x+205,y,50,300,(.50,.37,.24),0,a=1)
    if a>0:
        l.c.set_source_rgb(.10,.07,.06);l.c.rectangle(x+10,y-34*a,440,40*a);l.c.fill();l.pts([(x+30,y+14),(x+90,y-46*a),(x+190,y-30*a),(x+280,y-62*a),(x+400,y-34*a),(x+430,y+14)],11,INK,True,(.93,.20,.17));l.luz(x+230,y-20,330,ROJO,.35*a)
        for k,xx in((-1,x),(1,x+460)):l.pts([(xx,y),(xx+k*130*a,y-90*a),(xx+k*150*a,y-50*a),(xx,y+26)],11,INK,True,(.68,.52,.35),curva=False)
    else:l.pts([(x-12,y),(x+472,y),(x+472,y+44),(x-12,y+44)],12,INK,True,(.68,.52,.35),curva=False)
    if p.get("lara"):muneco(l,150,1180,1.18,"lara","pie",p.get("expr","susto"),(.8,.8),bi=(16,8),bd=(-18,-20))
def fabrigo(l,p):
    suelo(l,2600,(.12,.14,.18),(0,0,0));l.luz(540,300,1200,(.9,1,.92),.28)
    m=p.v("suena",0);c=l.c;abrigo(l,540,330,1.45)
    if m>0:
        g=math.sin(l.t*70)*5*m if (l.t%1.1)<.6 else 0;x,y=682,985;c.save();c.translate(g,0);l.red(x-46,y-120,92,150,16,(.03,.04,.06),9);l.red(x-34,y-104,68,90,8,(.55,.9,1),0);l.pts([(x-74,y-20),(x+74,y-20),(x+70,y+92),(x-70,y+92)],10,INK,True,(.80,.17,.146),curva=False);c.restore();l.luz(x,y-70,360,(.5,.85,1),.75*m)
ES=dict(taxi=ftaxi,retro=fretro,calle=fcalle,sala=fsala,rellano=frellano,harina=fharina,bajo=fbajo,cartel=fcartel,portal=fportal,caja=fcaja,abrigo=fabrigo,sofa=fsofa,primer=fprimer,puerta=fpuerta,pasillo=fpasillo,control=fcontrol,salon=fsalon,cama=fcama,armario=farmario,llaves=fllaves)
# ---------- Casos reales y «qué hacer si»
NV.update(solo=dict(base="chico",pelo=(.16,.16,.20),ropa=(.40,.46,.56),gafas=1),sin=dict(base="mujer",pelo=(.30,.29,.32),ropa=(.60,.54,.46)),manuel=dict(base="chico",pelo=(.13,.10,.09),ropa=(.42,.34,.26)),manuelv=dict(base="chico",pelo=(.62,.62,.64),ropa=(.42,.34,.26)),
 juliana=dict(base="mujer",pelo=(.12,.09,.09),ropa=(.18,.19,.26)),novia=dict(base="mujer",pelo=(.20,.13,.10),ropa=(.95,.95,.97)),tu=dict(base="chico",pelo=(.22,.15,.12),ropa=(.80,.62,.22)),locutor=dict(base="chico",pelo=(.24,.17,.12),ropa=(.30,.32,.42)))
ROPA.update({k:v["ropa"] for k,v in NV.items()})
def fnevera(l,p):
    suelo(l,1400,(.14,.18,.21),(.08,.09,.12))
    for i in range(6):
        for k in range(4):l.caja(60+i*92,560+k*92,90,90,(.19,.25,.29) if (i+k)%2 else (.17,.23,.27),4,(.11,.15,.18),a=1)
    l.caja(150,250,300,240,(.05,.08,.17),14,(.20,.24,.34));l.circ(370,320,30,(.93,.91,.80),0);l.luz(370,320,200,FRIO,.4)
    l.caja(-60,960,640,50,(.36,.29,.25),12);l.caja(-60,1010,620,390,(.23,.17,.15),12);[l.caja(q,1050,180,300,(.28,.21,.18),8) for q in(20,230)];l.pts([(330,958),(330,880),(400,880),(400,912)],14,(.6,.65,.7))
    ab=p.v("ab",1);l.red(620,330,380,1070,30,(.62,.66,.70),16)
    if ab>.05:
        l.caja(646,360,328,1010,(.87,.92,.93),9);l.luz(810,800,760,(.85,.95,1),.6*ab);[l.caja(646,q,328,14,(.66,.74,.78),4) for q in(620,860,1100)];n=int(p.v("n",4))
        o=[(700,540,lambda x,y:l.red(x-36,y-20,72,98,14,(.86,.52,.30),7)),(830,560,lambda x,y:l.circ(x,y+24,36,(.62,.80,.50),7)),(920,540,lambda x,y:l.caja(x-24,y-30,48,108,(.93,.93,.96),7)),(720,790,lambda x,y:l.caja(x-46,y+10,110,58,(.90,.76,.42),7)),(880,780,lambda x,y:l.circ(x,y+40,40,(.85,.84,.80),7,ry=28)),(780,1030,lambda x,y:l.red(x-50,y+4,120,64,20,(.55,.70,.55),7))]
        for x,y,g in o[:n]:g(x,y)
        l.pts([(1000,330),(1180,260),(1180,1480),(1000,1400)],16,INK,True,(.55,.59,.64),curva=False)
    else:l.pts([(620,640),(1000,640)],9,INK);l.pts([(664,470),(664,580)],16,INK);l.pts([(664,700),(664,900)],16,INK)
    q=p.get("quien","solo")
    if q:x=p.v("x",430);muneco(l,x,1230,1.3,q,"pie",p.get("expr","normal"),(p.v("mx",.8),p.v("my",0)),bi=(14,8),bd=(-46*p.v("mano",1)-10,-24))
def fdormjp(l,p):
    n=p.v("luz",0);suelo(l,1330,[q*(1+.8*n) for q in(.17,.18,.22)],[q*(1+.6*n) for q in(.17,.17,.13)])
    for x in(150,540,930):l.pts([(x,1330),(540+(x-540)*1.9,2000)],7,(.10,.10,.08))
    l.pts([(-200,1560),(1280,1565)],7,(.10,.10,.08));m=[q*(1+.6*n) for q in(.42,.31,.21)];pa=[q*(.62+.5*n) for q in(.80,.78,.70)]
    l.caja(110,250,860,1080,m,18);l.caja(140,285,800,1015,(.018,.018,.03),8);l.caja(140,770,800,34,m,9)
    e=p.v("ella",0)
    if e>0:
        l.red(560,700,360,70,24,(.55,.60,.70),10);x,y=700,640;l.pts([(x+20,y+40),(x+120,y-20),(x+200,y+20),(x+190,y+60),(x+30,y+66)],12,INK,True,ROPA["sin"]);l.pts([(x+170,y+20),(x+110,y+62),(x+60,y+50)],40,INK);l.pts([(x+170,y+20),(x+110,y+62),(x+60,y+50)],26,(.20,.20,.26));cara(l,x-10,y+6,64,"sin",p.get("expr","susto"),(p.v("mira",-.6),0));l.pts([(x+40,y+50),(x-2,y+66)],24,INK);l.pts([(x+40,y+50),(x-2,y+66)],13,PIEL)
    a=p.v("abre",0);o=p.v("ojos",0)
    if o>0 and a<.05:
        for x in(557,581):l.circ(x,560,9,(1,1,1),0,al=o);l.circ(x+1,560,4,INK,0,al=o)
    g=60 if o>0 or p.get("rendija") else 0
    for k,(yy,hh) in enumerate(((285,485),(804,496))):
        for q in(0,1):
            x=140+q*400+(g*.9 if q and not k else 0);x=x-(400*a if q and not k else 0);l.caja(x,yy,404 if not(q and not k and g) else 404-g*.9,hh,pa,11,(.10,.08,.07))
            l.circ(x+(360 if not q else 44),yy+hh/2,17,(.15,.12,.10),6)
    if p.get("duerme",1):
        b=math.sin(l.t*1.6)*6;l.red(190,1560,700,250,60,(.86,.86,.88),13);l.red(230,1490,230,120,44,(.78,.80,.86),10);c=l.c;c.save();c.translate(345,1520);c.rotate(math.radians(-6));cara(l,0,0,76,"solo","dormido");c.restore();l.pts([(250,1610-b),(500,1590-b),(860,1610-b),(900,1800),(560,1830),(220,1800)],13,INK,True,(.34,.42,.60))
    if p.get("poli"):muneco(l,250,1330,1.45,"guardia","pie",espalda=True,bi=(20,8),bd=(-30-60*a,-20));muneco(l,880,1420,1.6,"guardia","pie",espalda=True,bi=(20,8),bd=(-20,-8))
    l.luz(200,300,1100,FRIO,.18*(1-n))
    if n:l.luz(640,620,900,(1,.95,.8),.5*n)
def fcasa(l,p):
    suelo(l,1420,(.045,.065,.14),(.09,.10,.12));l.circ(850,250,56,(.93,.91,.80),0);l.luz(850,250,300,FRIO,.4)
    l.caja(120,760,840,665,(.34,.31,.29),16);l.pts([(40,780),(230,520),(850,520),(1040,780)],16,INK,True,(.16,.18,.25),curva=False);[l.pts([(120+i*108,775),(262+i*70,525)],6,(.10,.11,.16)) for i in range(9)]
    for x in(180,690):l.caja(x,900,210,230,(.07,.10,.18),13);l.pts([(x+105,905),(x+105,1125)],9,INK);l.pts([(x+5,1015),(x+205,1015)],9,INK)
    l.caja(440,900,200,525,(.27,.18,.14),14);l.circ(612,1170,15,(.72,.56,.30),6);o=p.v("ojos",0)
    if o>0:[ (l.circ(x,985,10,(1,1,1),0,al=o),l.circ(x,985,4,INK,0,al=o)) for x in(730,766)]
    if p.get("poli"):
        k=math.sin(l.t*7)>0;l.luz(60,1300,900,(.25,.45,1) if k else ROJO,.5);muneco(l,350,1330,1.15,"guardia","pie",espalda=True,bi=(18,8),bd=(-60-14*math.sin(l.t*10),-30));muneco(l,800,1370,1.2,"guardia","pie",espalda=True)
def fhueco(l,p):
    """escalera encalada con el hueco tapado. corte 0-1 deja ver dentro"""
    n=p.v("luz",1);suelo(l,1430,[q*n for q in(.66,.64,.60)],(.36,.22,.16));k=p.v("corte",0)
    for i in range(7):x=330+i*100;y=1430-i*120;l.pts([(x,1430),(x,y-120),(1400,y-120),(1400,1430)],11,INK,True,[q*n*(.86 if i%2 else .90) for q in(.72,.70,.66)],curva=False)
    l.pts([(300,1220),(1080,290)],17,INK);l.pts([(300,1220),(1080,290)],8,(.40,.26,.18));[l.pts([(330+i*100,1310-i*120),(330+i*100,1190-i*120)],9,(.25,.17,.13)) for i in range(8)]
    c=l.c;hx=[(560,1428),(560,1180),(960,700),(960,1428)]
    if k>0:
        c.push_group();l.pts(hx,14,INK,True,(.04,.045,.08),curva=False);l.luz(760,1200,360,CAL,.35);muneco(l,790,1310,1.0,p.get("quien","manuel"),"sent",p.get("expr","normal"),(p.v("mira",-.5),0),bi=(30,-95),bd=(-30,95));l.caja(590,1380,70,46,(.75,.70,.62),7);c.pop_group_to_source();c.paint_with_alpha(k)
    l.pts(hx+[hx[0]],7 if k<.5 else 14,(.50,.48,.45) if k<.5 else INK,al=.55 if k<.5 else 1,curva=False)
    if p.get("juliana",1):muneco(l,300,1310,1.18,"juliana","pie",p.get("expr_j","normal"),(p.v("mira_j",.6),0),bi=(22,-40),bd=(-34,30));l.pts([(250,1180),(390,1560)],18,INK);l.pts([(250,1180),(390,1560)],8,(.62,.48,.30));l.pts([(370,1520),(340,1620),(450,1620),(410,1520)],10,INK,True,(.78,.64,.36))
    if p.get("nina"):muneco(l,150,1440,.62,"hija","pie","normal",(.7,-.2))
    l.caja(90,560,220,300,(.80,.90,.98),14,(.30,.22,.17));l.pts([(200,565),(200,855)],9,(.30,.22,.17));l.luz(200,700,900,(1,.95,.8),.35*n)
def fagujero(l,p):
    c=l.c;c.save();x,y=540+math.sin(l.t*1.3)*6,900;c.new_path();c.arc(x,y,330,0,7);c.clip();c.set_source_rgb(.62,.80,.96);c.rectangle(-900,-900,2900,3700);c.fill();c.set_source_rgb(.88,.84,.76);c.rectangle(-900,1130,2900,2000);c.fill()
    for i,(xx,w,h) in enumerate(((80,240,520),(330,190,400),(800,260,560))):l.caja(xx,1140-h,w,h,(.95,.94,.90),11);l.caja(xx+60,1140-h+90,70,100,(.25,.42,.60),8);l.pts([(xx-14,1140-h),(xx+w/2,1070-h),(xx+w+14,1140-h)],12,INK,True,(.72,.36,.24),curva=False)
    b=p.v("x",560);muneco(l,b,1130,.72,"novia","pie",p.get("expr","normal"),(p.v("mira",.5),0),bi=(30,-70),bd=(-30,70));l.pts([(b-54,930),(b-96,1080),(b-84,1200)],34,(1,1,1),al=.7);[l.circ(b+q,1010+r,13,co,5) for q,r,co in((-10,0,(.95,.60,.66)),(10,-8,(1,.85,.5)),(0,14,(.95,.95,.98)))];muneco(l,b-150,1140,.70,"juliana","pie","normal",(.6,0));c.restore()
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD);c.set_source_rgb(.022,.025,.04);c.rectangle(-900,-900,2900,3700);c.new_sub_path();c.arc(x,y,322,0,2*math.pi);c.fill();c.set_fill_rule(C.FILL_RULE_WINDING);l.circ(x,y,328,None,26,(.10,.095,.10),a=7);l.luz(x,y,620,(1,.95,.8),.22)
    o=p.v("ojo",0)
def fsol(l,p):
    a=p.v("abre",1);suelo(l,1450,(.10,.10,.13),(.13,.10,.09));c=l.c;w=60+440*a;c.set_source_rgb(1,.97,.86);c.rectangle(540-w/2,330,w,1120);c.fill();c.set_source_rgba(1,.95,.8,.55*a);c.move_to(540-w/2,1450);c.line_to(540+w/2,1450);c.line_to(540+w*1.5,2100);c.line_to(540-w*1.5,2100);c.close_path();c.fill();l.luz(540,860,1100,(1,.95,.78),.75*a);l.caja(270,310,540,1145,None,22,(.17,.12,.10))
    if p.get("quien","manuelv"):
        muneco(l,540,1300,1.4,p.get("quien","manuelv"),"pie",p.get("expr","fija"),espalda=bool(p.get("espalda",1)),bi=(24+10*math.sin(l.t*3),8),bd=(-24,-8))
def fvieja(l,x,y,w,h,p):
    c=l.c;c.save();c.rectangle(x,y,w,h);c.clip();m=p.get("pantalla","presentador");k=p.v("onda",0);v=math.sin(l.t*31)*7*k
    if m=="dibujos":
        c.set_source_rgb(.98,.84,.45);c.rectangle(x,y,w,h);c.fill()
        for i in range(8):an=i*math.pi/4+l.t;l.pts([(x+w/2,y+h/2),(x+w/2+math.cos(an)*w,y+h/2+math.sin(an)*w),(x+w/2+math.cos(an+.38)*w,y+h/2+math.sin(an+.38)*w)],0,INK,True,(.95,.55,.35),curva=False)
        l.circ(x+w*.5,y+h*.5,h*.30,(1,1,1),9);l.circ(x+w*.44,y+h*.45,9,INK,0);l.circ(x+w*.56,y+h*.45,9,INK,0);l.pts([(x+w*.42,y+h*.56),(x+w*.5,y+h*.64),(x+w*.58,y+h*.56)],8,INK)
    else:
        c.set_source_rgb(.38,.42,.50);c.rectangle(x,y,w,h);c.fill();l.caja(x+w*.62,y+h*.12,w*.28,h*.34,(.62,.66,.74),6);bo="o" if math.sin(l.t*15)>-.1 else None
        l.pts([(x+w*.12+v,y+h*1.1),(x+w*.2+v,y+h*.80),(x+w*.42,y+h*.74),(x+w*.64+v,y+h*.80),(x+w*.72+v,y+h*1.1)],9,INK,True,ROPA["locutor"]);cara(l,x+w*.42+v,y+h*.46,h*.235,"locutor","normal",(0,0),boca=bo);l.caja(x-10,y+h*.84,w+20,h*.2,(.16,.18,.26),7);l.txt(x+w*.5,y+h*.95,"NOTICIAS",h*.09,(.9,.92,.96),centro=True)
        if k>0:
            for i in range(26):yy=y+((i*53+l.t*420)%h);c.set_source_rgba(.95,.97,1,.10+.35*k*((i*37)%10)/10);c.rectangle(x,yy,w,3+(i%4)*3);c.fill()
            if k>.6:l.pts([(x+i*w/40,y+h*.5+math.sin(i*1.1+l.t*22)*h*.16*abs(math.sin(l.t*3.1+i*.2))) for i in range(41)],10,(.45,1,.72),al=.9)
    c.restore()
def ftele(l,p):
    suelo(l,1330,(.21,.155,.12),(.13,.095,.085))
    for i in range(7):
        for k in range(6):l.circ(80+i*160+(k%2)*80,200+k*190,42,None,9,(.28,.20,.14))
    l.pts([(270,1330),(230,1430)],22,INK);l.pts([(810,1330),(850,1430)],22,INK);l.red(180,560,720,780,50,(.36,.22,.14),18);l.red(235,625,500,440,90,(.05,.05,.06),18);fvieja(l,258,648,454,394,p);l.caja(765,650,100,390,(.24,.15,.10),9);l.circ(815,710,30,(.75,.70,.60),8);l.circ(815,800,30,(.75,.70,.60),8);[l.pts([(782,880+i*26),(848,880+i*26)],7,INK) for i in range(6)]
    l.pts([(540,560),(400,330)],9,(.70,.72,.78));l.pts([(540,560),(690,310)],9,(.70,.72,.78));l.luz(485,840,900,(.6,.8,1) if p.get("pantalla")!="dibujos" else CAL,.45+.12*math.sin(l.t*13)*p.v("onda",0))
    if p.get("familia",1):
        l.red(60,1450,960,520,80,(.20,.27,.25),16)
        for x,q,s in((290,"madre",1.0),(560,"chico",1.12),(800,"hija",.86)):cara(l,x,1420-70*s,92*s,q,espalda=True)
def fantena(l,p):
    suelo(l,1500,(.05,.07,.15),(.05,.075,.075));[l.circ((q*173)%1080,(q*97)%700,3,(.8,.85,1),0,al=.6) for q in range(30)];l.pts([(-300,1650),(100,1430),(540,1290),(980,1420),(1400,1640),(1400,2300),(-300,2300)],14,INK,True,(.075,.12,.11))
    for k in(-1,1):l.pts([(540+k*90,1310),(540+k*12,260)],14,INK);l.pts([(540+k*90,1310),(540+k*12,260)],6,(.55,.58,.66))
    for i in range(9):y=1290-i*115;w=88-i*8.6;l.pts([(540-w,y),(540+w-8,y-112)],6,(.50,.53,.62));l.pts([(540+w,y),(540-w+8,y-112)],6,(.50,.53,.62))
    a=.4+.6*(math.sin(l.t*3.2)>0);l.circ(540,245,18,ROJO,7);l.luz(540,245,330,ROJO,.7*a)
    for i in range(3):r=((l.t*.6+i/3)%1);l.circ(540,245,60+r*420,None,6,(.6,.8,1),al=.5*(1-r))
    h=p.v("hombre",0)
    if h>0:
        x=200+(1-h)*-300;muneco(l,x,1500,.8,"otro","pie",mira=(.6,-.4),bi=(20,8),bd=(-40,-20));l.caja(x+80,1590,130,100,(.20,.22,.26),10);l.pts([(x+190,1590),(x+225,1450)],8,(.7,.72,.78));l.circ(x+110,1625,9,(.4,1,.6),0);l.pts([(x+250,1480),(x+290,1440)],7,(.45,1,.72));l.pts([(x+262,1520),(x+330,1470)],7,(.45,1,.72))
ES.update(nevera=fnevera,dormjp=fdormjp,casa=fcasa,hueco=fhueco,agujero=fagujero,sol=fsol,tele=ftele,antena=fantena)
import dibujo3   # escenarios del 29-12-2026
import dibujo4   # escenarios del 29-12-2026 (plan viral)
import dibujo5   # escenarios del 1-1-2027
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
        yy=1500+(1-u)*520;mx=-.9 if (t%1.8)<.9 else .9;rp=ROPA.get(quien,(.7,.45,.2))
        l.pts([(330,2050),(360,yy+190),(470,yy+140),(610,yy+140),(720,yy+190),(750,2050)],13,INK,True,rp);l.pts([(540,yy+80),(540,yy+150)],62,INK);l.pts([(540,yy+80),(540,yy+150)],44,PIEL if quien!="otro" else (0,0,.01))
        if NV.get(quien,{}).get("bufanda"):bufanda(l,540,yy+150,1.4)
        cara(l,540,yy,125,quien,"normal",(mx,-.7))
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
