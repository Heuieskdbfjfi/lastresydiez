from room import *
import sys;D="/home/claude/canal/p3/lit/"
if sys.argv[1]=="llaves":
    reset();HQ=len(sys.argv)>2
    box(0,0,-.02,1.2,1.2,.04,noise(mat("mesa",(.1,.06,.04),.35),8,(.07,.04,.025),(.15,.09,.055),.05,(1,9,1)),0)
    M=[mat("k1",(.62,.60,.56),.28,Metallic=1),mat("k2",(.60,.43,.18),.3,Metallic=1),mat("k3",(.35,.33,.31),.4,Metallic=1)]
    def anillo(R,r,x,y,z,m,rot=(0,0,0)):
        bpy.ops.mesh.primitive_torus_add(major_radius=R,minor_radius=r,major_segments=64,minor_segments=8,location=(x,y,z),rotation=rot);o=bpy.context.object;smooth(o);o.data.materials.append(m);return o
    anillo(.055,.0022,0,0,.018,M[0])
    for i in range(40):
        a=2*math.pi*i/40+random.gauss(0,.05);m=random.choice(M);e=bpy.data.objects.new("k",None);bpy.context.collection.objects.link(e);l=random.uniform(.026,.036);P=[]
        P.append(anillo(.0085,.0026,.066,0,0,m));P[-1].scale=(1,1,.6)
        P.append(box(.066+.010+l/2,0,0,l,.005,.0022,m,.0006))
        for q in range(5):P.append(box(.066+.010+l-.004-q*.0042,.0035,0,.0028,random.uniform(.002,.005),.002,m,.0003))
        for o in P:o.parent=e
        e.rotation_euler=(random.gauss(0,.35),random.uniform(-.02,.16),a);e.location=(0,0,.008+.012*(i%4)+random.uniform(0,.004))
    box(.09,-.13,.004,.075,.10,.001,mat("nota",(.75,.72,.62),.9),0,(0,0,.3))
    def lz(p,en,s,c):
        bpy.ops.object.light_add(type="AREA",location=p);q=bpy.context.object;q.data.energy=en;q.data.size=s;q.data.color=c;q.rotation_euler=(Vector((0,0,0))-Vector(p)).to_track_quat("-Z","Y").to_euler()
    lz((.35,.35,.45),3.2,.12,(1,.72,.42));lz((-.5,-.2,.4),.6,.3,(.6,.75,1));cam((.02,-.20,.36),(0,-.005,0),50,4,.41)
    render(D+("llaves.png" if HQ else "t_llaves.png"),*((720,1280,36,.3) if HQ else (405,720,16,.3)))
else:
    C=[(.45,.10,.10),(.10,.16,.30),(.50,.47,.40),(.12,.25,.16),(.55,.40,.12),(.30,.18,.35),(.12,.12,.13),(.50,.30,.28)];W=[(.42,.42,.40),(.20,.28,.32),(.45,.36,.26),(.30,.34,.27),(.38,.28,.28),(.22,.22,.27),(.48,.46,.42),(.25,.32,.36)];V=[(0,-1.5,1.7),(-1.4,-.6,1.75),(1.5,-.7,1.7),(-.7,-1.2,2.1),(.8,-1.4,1.5),(1.6,.2,1.6),(-1.6,.2,1.5),(.1,-.7,2.35)]
    for i in range(8):
        bpy.ops.wm.open_mainfile(filepath="/home/claude/canal/p3/s1.blend")
        for o in bpy.data.objects:
            if o.name.startswith("edredon"):o.data.materials.clear();o.data.materials.append(mat("e",C[i],.95))
        p=noise(mat("w",W[i],.9),14,tuple(q*.9 for q in W[i]),W[i],.1);old=bpy.data.materials["pared"]
        for o in bpy.data.objects:
            if o.type=="MESH":
                for s in o.material_slots:
                    if s.material==old:s.material=p
        hp=[(.02,.014,.01),(.25,.14,.05),(.10,.05,.02),(.35,.33,.31)][i%4];q=bpy.data.materials.get("pelo")
        if q:q.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(*hp,1)
        for o in list(bpy.data.objects):
            if o.type=="MESH" and any(s.material and s.material.name.startswith("i") for s in o.material_slots) or o.type=="CAMERA":bpy.data.objects.remove(o)
        cam(V[i],(.05,1.35,.72),30);render(D+f"cama{i}.png",420,560,16,2.6)
