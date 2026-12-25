from room import *
import sys,time
bpy.ops.wm.open_mainfile(filepath="/home/claude/canal/p3/s1.blend")
for o in list(bpy.data.objects):
    if o.name.startswith(("body","pelo","Sphere")) or o.type=="CAMERA":bpy.data.objects.remove(o)
E_=[o for o in bpy.data.objects if o.type=="EMPTY"];E_.sort(key=lambda o:o.location.x);R=E_[0]   # hoja a la derecha de la imagen
# figura dentro del armario
L=lambda X:np.c_[-X[:,0]-.20,X[:,2]-2.27,(X[:,1]+.82)*.955+.06]
b=body({"upperarm01.L":[((0,0,1),-34)],"upperarm01.R":[((0,0,1),34)],"head":[((0,0,1),9)],"neck02":[((1,0,0),7)]},L,hair=False,col=False)
b.data.materials[1]=mat("camison",(.42,.41,.38),.95);b.data.materials[2]=b.data.materials[1]
hd=L(np.array([hum.J(hum.bones["head"]["head"])*.1]))[0];top=Vector(hd)+Vector((0,-.01,.10))
cu=bpy.data.curves.new("melena","CURVE");cu.dimensions="3D";cu.bevel_depth=.0007;cu.bevel_resolution=0
for i in range(5200):
    a=random.uniform(0,2*math.pi);p=random.uniform(0,.95);dx,dy=math.cos(a)*p,math.sin(a)*p
    if dy>.52 and abs(dx)<.42 :continue
    s=cu.splines.new("POLY");s.points.add(5);r=.098
    for k in range(6):
        t=k/5;ph=math.asin(min(1,p))+(1.75-math.asin(min(1,p)))*min(1,t*2.6);dn=max(0,t-.38)*.62;x=math.cos(a)*math.sin(ph)*(r+.012);y=math.sin(a)*math.sin(ph)*(r+.02);z=math.cos(ph)*(r+.02)
        s.points[k].co=(top.x+x*(1+.25*dn)+random.gauss(0,.004),top.y+y+random.gauss(0,.004),top.z+z-dn,1)
h=bpy.data.objects.new("melena",cu);bpy.context.collection.objects.link(h);cu.materials.append(mat("mel",(.012,.008,.007),.4))
bpy.ops.object.light_add(type="AREA",location=(-1.5,.6,2.0));l=bpy.context.object;l.data.energy=9;l.data.size=.5;l.data.color=(.5,.66,1);l.rotation_euler=(Vector((-.3,-2.1,1.3))-l.location).to_track_quat("-Z","Y").to_euler()
cam((.10,1.30,1.45),(-.16,-1.95,1.28),35)
m=sys.argv[1]
def ang(a):R.rotation_euler=(0,0,a)
if m=="t":
    for i,a in enumerate((0,.38)):ang(a);render(f"/home/claude/canal/p3/r3_{i}.png",405,720,24,ex=1.7)
elif m=="still":ang(0);render("/home/claude/canal/p3/arm0.png",1080,1920,56,ex=1.7)
else:
    a,b=map(int,sys.argv[2:4])
    for i in range(a,b):
        u=i/22;u=u*u*(3-2*u);ang(.40*u);render(f"/home/claude/canal/p3/arm/{i:03d}.png",540,960,16,ex=1.7)
