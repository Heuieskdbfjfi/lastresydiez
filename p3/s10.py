import os,sys
sys.path.insert(0,"/home/claude/canal/p3");os.chdir("/home/claude/canal/p3")
from room import *
O="/home/claude/canal/img/";Qs=sys.argv[1].split(",");HQ=len(sys.argv)>2
def rr(n,ex=0,sp=26):render(O+("" if HQ else "t_")+n+".png",*((720,1280,sp,ex) if HQ else (360,640,12,ex)))
def luz(p,t,e,s,c=(.9,.95,1)):
    bpy.ops.object.light_add(type="AREA",location=p);l=bpy.context.object;l.data.energy=e;l.data.size=s;l.data.color=c;l.rotation_euler=(Vector(t)-l.location).to_track_quat("-Z","Y").to_euler();return l
def mundo(v=.05):
    w=bpy.data.worlds.new("w");bpy.context.scene.world=w;w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.3,.4,.5,1);w.node_tree.nodes["Background"].inputs[1].default_value=v
SIT={"upperleg01.L":[((1,0,0),-84),((0,1,0),8)],"upperleg01.R":[((1,0,0),-84),((0,1,0),-8)],"lowerleg01.L":[((1,0,0),80)],"lowerleg01.R":[((1,0,0),80)],"spine03":[((1,0,0),8)],"upperarm01.L":[((0,0,1),-32),((1,0,0),-30)],"lowerarm01.L":[((1,0,0),-50)],"upperarm01.R":[((0,0,1),32),((1,0,0),-30)],"lowerarm01.R":[((1,0,0),-50)]}
UP=dict(SIT);UP["upperarm01.R"]=[((0,0,1),-95)];UP["lowerarm01.R"]=[((0,0,1),-55)]
TELE=dict(SIT);TELE["upperarm01.L"]=[((0,0,1),-38),((1,0,0),-8)];TELE["lowerarm01.L"]=[((1,0,0),-55),((0,1,0),-25)];TELE["upperarm01.R"]=[((1,0,0),-30)];TELE["lowerarm01.R"]=[((1,0,0),-105),((0,0,1),-60)]
PIE={"upperarm01.L":[((0,0,1),-36)],"upperarm01.R":[((0,0,1),36)],"head":[((1,0,0),14)],"neck02":[((1,0,0),10)]}
def quien(P,x,y,z,col,giro=0):
    a=set(bpy.data.objects);b=body(P,lambda X:np.c_[X[:,0],-X[:,2],X[:,1]+.82],col=False)
    b.data.materials[1]=noise(mat("ropa",col,.95),200,tuple(q*.8 for q in col),col,.2);n=[o for o in bpy.data.objects if o not in a];e=bpy.data.objects.new("e",None);bpy.context.collection.objects.link(e)
    for o in n:o.parent=e
    e.rotation_euler=(0,0,math.pi+giro);e.location=(x,y,z)
def pantalla(x,y,z,w,h,c,e):
    box(x,y,z,w+.04,.05,h+.04,mat("marco",(.02,.02,.02),.4),.006);m=mat("p",c,.4);b=m.node_tree.nodes["Principled BSDF"];b.inputs["Emission Color"].default_value=(*c,1);b.inputs["Emission Strength"].default_value=e;box(x,y-.03,z,w,.01,h,m,0)
AZ=(.05,.07,.13)
def sala(P,otro=False):
    reset();mundo();wl=noise(mat("w",(.34,.36,.36),.9),12,(.3,.32,.32),(.38,.4,.4),.1);box(0,0,-.05,4.4,5,.1,noise(mat("s",(.2,.2,.21),.6),30,(.17,.17,.18),(.23,.23,.24)),0)
    box(0,1.6,1.4,4.4,.1,2.9,wl,0);box(-2,0,1.4,.1,5,2.9,wl,0);box(2,0,1.4,.1,5,2.9,wl,0)
    dk=mat("mesa",(.12,.10,.09),.5);box(0,1.05,.72,2.6,.75,.05,dk,.01);[box(x,1.05,.35,.05,.7,.7,dk,.005) for x in(-1.2,1.2)]
    for i in range(6):pantalla(-.72+(i%3)*.72,1.45,1.12+(i//3)*.48,.62,.40,(.35,.5,.5),1.6)
    box(.55,.92,.76,.38,.15,.02,mat("tec",(.05,.05,.05),.6),.006);bpy.ops.mesh.primitive_cylinder_add(radius=.04,depth=.1,location=(-.7,.9,.80));bpy.context.object.data.materials.append(mat("taza",(.7,.7,.68),.3))
    si=mat("silla",(.04,.04,.045),.8);box(0,.18,.46,.52,.5,.08,si,.03);box(0,-.10,.86,.48,.07,.56,si,.03);box(0,.18,.25,.06,.06,.4,si,.005);box(0,.18,.05,.6,.08,.05,si,.01);box(0,.18,.05,.08,.6,.05,si,.01)
    quien(P,0,.16,-.36,AZ)
    if otro:quien(PIE,.40,-.62,0,(.03,.03,.035),.12)
    box(0,0,2.9,4.4,5,.1,wl,0);luz((0,-.2,2.78),(0,.2,0),26,.6);cam((1.15,-2.2,2.45),(0,.55,.90),27)
def casa(otro=False):
    reset();mundo();wl=noise(mat("w",(.42,.36,.30),.9),12,(.38,.32,.27),(.46,.4,.33),.1);box(0,0,-.05,5,6,.1,noise(mat("s",(.2,.12,.07),.5),6,(.14,.08,.05),(.24,.15,.09),.05,(9,1,1)),0)
    box(0,2.6,1.4,5,.1,2.9,wl,0);box(-2.3,0,1.4,.1,6,2.9,wl,0);box(2.3,0,1.4,.1,6,2.9,wl,0);sf=noise(mat("sofa",(.18,.22,.20),.9),110,(.14,.18,.16),(.21,.25,.23),.2)
    box(0,.25,.30,1.9,.9,.42,sf,.08,None,5);box(0,-.20,.62,1.9,.22,.55,sf,.09,None,5);[box(x,.25,.5,.2,.9,.5,sf,.07,None,5) for x in(-1,1)]
    pantalla(0,2.5,1.15,1.25,.7,(.35,.45,.6),2.2);box(0,2.35,.3,1.6,.4,.5,mat("mu",(.12,.08,.05),.5),.01);box(-1.7,1.9,.7,.05,.05,1.4,mat("pie",(.1,.1,.1),.4),.005);luz((-1.7,1.9,1.5),(0,0,.5),16,.25,(1,.65,.35))
    quien(TELE,0,.22,-.30,(.30,.10,.09));box(.13,.24,1.04,.012,.05,.13,mat('tel',(.02,.02,.02),.3),.004,(.3,0,0))
    if otro:quien(PIE,-.12,-.86,0,AZ,-.05)
    box(0,0,2.9,5,6,.1,wl,0);luz((0,0,2.75),(0,0,0),12,.6,(1,.8,.6));cam((1.2,-2.55,2.4),(0,.6,.85),27)
def pasillo(v):
    reset();mundo(.03);wl=noise(mat("w",[(.40,.42,.40),(.30,.33,.38),(.42,.38,.33),(.33,.36,.33)][v],.8),10,(.3,.32,.3),(.42,.43,.41),.08);W=[1.0,1.5,.8,2.2][v]
    box(0,4,-.05,2*W,12,.1,noise(mat("s",(.25,.25,.25),.35),20,(.2,.2,.2),(.3,.3,.3)),0);box(0,4,2.65,2*W,12,.1,wl,0);box(0,10,1.3,2*W,.1,2.7,wl,0)
    for s in(-1,1):
        box(s*(W+.05),4,1.3,.1,12,2.7,wl,0)
        for y in(1.2,3.6,6.0,8.4):
            if v!=3:box(s*W,y,1.02,.03,.9,2.04,mat("pt",(.22,.15,.10) if v!=1 else (.25,.27,.3),.5),.01)
            else:box(s*(W-.35),y,1.3,.35,.35,2.6,wl,.01)
    for y in(2,5.5,9):
        if not(v==1 and y==5.5):luz((0,y,2.58),(0,y,0),14 if v!=2 else 7,.35)
    cam((W*.55,-1.6,2.35),(-.1,5,.9),24)
F=dict(sala=lambda:(sala(SIT),rr("sala",.6)),salamano=lambda:(sala(UP),rr("salamano",.6)),saladose=lambda:(sala(SIT,True),rr("saladose",.6)),casa=lambda:(casa(),rr("casa",.8)),casados=lambda:(casa(True),rr("casados",.8)))
for i in range(4):F[f"pasillo{i}"]=(lambda i=i:(pasillo(i),rr(f"pasillo{i}",.8,18)))
for q in Qs:F[q]();print("HECHO",q,flush=True)
