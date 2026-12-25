import bpy,bmesh,numpy as np,sys,math,random
from mathutils import Vector,Matrix
import hum
from PIL import Image,ImageDraw,ImageFilter
random.seed(4);np.random.seed(4)
def reset():bpy.ops.wm.read_factory_settings(use_empty=True)
def mat(n,c,r=.6,**k):
    m=bpy.data.materials.new(n);m.use_nodes=True;b=m.node_tree.nodes["Principled BSDF"];b.inputs["Base Color"].default_value=(*c,1);b.inputs["Roughness"].default_value=r
    for a,v in k.items():b.inputs[a].default_value=v
    return m
def noise(m,sc,c1,c2,bump=0,stretch=(1,1,1)):
    t=m.node_tree;b=t.nodes["Principled BSDF"];tc=t.nodes.new("ShaderNodeTexCoord");mp=t.nodes.new("ShaderNodeMapping");mp.inputs["Scale"].default_value=stretch;n=t.nodes.new("ShaderNodeTexNoise");n.inputs["Scale"].default_value=sc;n.inputs["Detail"].default_value=8
    r=t.nodes.new("ShaderNodeValToRGB");r.color_ramp.elements[0].color=(*c1,1);r.color_ramp.elements[1].color=(*c2,1);r.color_ramp.elements[0].position=.3;r.color_ramp.elements[1].position=.7
    t.links.new(tc.outputs["Object"],mp.inputs[0]);t.links.new(mp.outputs[0],n.inputs["Vector"]);t.links.new(n.outputs[0],r.inputs[0]);t.links.new(r.outputs[0],b.inputs["Base Color"])
    if bump:
        bp=t.nodes.new("ShaderNodeBump");bp.inputs["Strength"].default_value=bump;bp.inputs["Distance"].default_value=.01;t.links.new(n.outputs[0],bp.inputs["Height"]);t.links.new(bp.outputs[0],b.inputs["Normal"])
    return m
def box(x,y,z,w,d,h,m,bev=.01,rot=None,seg=2):
    bpy.ops.mesh.primitive_cube_add(size=1,location=(x,y,z));o=bpy.context.object;o.scale=(w,d,h);bpy.ops.object.transform_apply(scale=True,location=False,rotation=False)
    if rot:o.rotation_euler=rot
    if bev:
        q=o.modifiers.new("b","BEVEL");q.width=bev;q.segments=seg
    o.data.materials.append(m);return o
def smooth(o):
    for p in o.data.polygons:p.use_smooth=True
def foto(i,w=300,h=400):
    im=Image.new("RGB",(w,h),[(150,175,190),(190,165,130),(120,140,120)][i]);d=ImageDraw.Draw(im);d.rectangle([0,h*.62,w,h],fill=[(196,178,140),(120,90,70),(80,100,70)][i])
    cx=w*.5;d.ellipse([cx-62,h*.2,cx+62,h*.62],fill=(38,24,18));d.polygon([(cx-60,h*.4),(cx-78,h*.72),(cx+78,h*.72),(cx+60,h*.4)],fill=(38,24,18));d.ellipse([cx-40,h*.25,cx+40,h*.5],fill=(214,170,145));d.polygon([(cx-90,h),(cx-60,h*.62),(cx+60,h*.62),(cx+90,h)],fill=[(170,50,50),(235,235,230),(40,60,110)][i]);d.arc([cx-16,h*.39,cx+16,h*.45],10,170,fill=(140,60,60),width=4)
    for s in(-1,1):d.ellipse([cx+s*17-5,h*.345,cx+s*17+5,h*.365],fill=(30,20,20))
    im=im.filter(ImageFilter.GaussianBlur(6));p=f"/home/claude/canal/p3/f{i}.png";im.save(p);return p
def imgmat(p,em=0):
    m=bpy.data.materials.new("i");m.use_nodes=True;t=m.node_tree;b=t.nodes["Principled BSDF"];q=t.nodes.new("ShaderNodeTexImage");q.image=bpy.data.images.load(p);t.links.new(q.outputs[0],b.inputs["Base Color"]);b.inputs["Roughness"].default_value=.3
    if em:t.links.new(q.outputs[0],b.inputs["Emission Color"]);b.inputs["Emission Strength"].default_value=em
    return m
def slats(X,Y,w,z0,z1,m,ry=0,flip=1):  # puerta de lamas, bisagra en X
    e=bpy.data.objects.new("h",None);bpy.context.collection.objects.link(e);e.location=(X,Y,0);P=[]
    s=flip
    for a in(.03,w-.03):P.append(box(s*a,0,(z0+z1)/2,.06,.03,z1-z0,m,.004))
    for z in(z0+.05,z1-.05,(z0+z1)/2):P.append(box(s*w/2,0,z,w-.1,.03,.1,m,.004))
    z=z0+.13
    while z<z1-.1:
        if abs(z-(z0+z1)/2)>.07:P.append(box(s*w/2,0,z,w-.11,.045,.007,m,.002,(math.radians(-38),0,0)))
        z+=.042
    for o in P:o.parent=e
    e.rotation_euler=(0,0,ry);return e
def body(P,place,shirt=True,closed=False,hair=True,col=True):
    B=dict(P)
    if closed:
        for s in "LR":B[f"orbicularis03.{s}"]=[((1,0,0),24)];B[f"orbicularis04.{s}"]=[((1,0,0),-4)]
    X=place(hum.pose(B));idx=np.unique(np.concatenate(hum.F));mp={int(a):i for i,a in enumerate(idx)}
    me=bpy.data.meshes.new("body");me.from_pydata([tuple(q) for q in X[idx]],[],[[mp[a] for a in f] for f in hum.F]);o=bpy.data.objects.new("body",me);bpy.context.collection.objects.link(o);smooth(o)
    sk=mat("piel",(.62,.40,.30),.5,**{"Subsurface Weight":.18,"Subsurface Scale":.01});noise(sk,60,(.52,.31,.23),(.68,.45,.34),.12);me.materials.append(sk);me.materials.append(noise(mat("cam",(.1,.1,.12),.9),220,(.10,.10,.12),(.17,.17,.19),.25));me.materials.append(noise(mat("pan",(.05,.06,.09),.9),200,(.04,.05,.08),(.08,.09,.13),.25))
    dom={};bw=np.zeros(len(hum.V))
    for b,l in hum.W.items():
        for i,w in l:
            if w>bw[i]:bw[i]=w;dom[i]=b
    cl=set();
    for k,f in enumerate(hum.F):
        n=[dom.get(a,"") for a in f];q=n[0]
        if any(s in q for s in("spine","clavicle","breast","upperarm01","shoulder","pectoral")) :me.polygons[k].material_index=1;cl.update(mp[a] for a in f)
        elif any(s in q for s in("pelvis","upperleg","lowerleg","root")):me.polygons[k].material_index=2;cl.update(mp[a] for a in f)
    me.update();N=[v.normal.copy() for v in me.vertices]
    for i in cl:me.vertices[i].co+=N[i]*.011
    s=o.modifiers.new("s","SUBSURF");s.levels=1;s.render_levels=2
    for sd in "LR":
        c=place(np.array([hum.pose(B)[hum.JT[hum.bones[f"eye.{sd}"]["head"]]].mean(0)]))[0];bpy.ops.mesh.primitive_uv_sphere_add(radius=.0123,location=tuple(c));smooth(bpy.context.object);bpy.context.object.data.materials.append(mat("ojo",(.5,.48,.45),.1))
    if hair:
        Y=hum.V;h=[i for i in idx if dom.get(i,"") in("head",) or "temporalis" in dom.get(i,"") or "oculi" in dom.get(i,"")]
        J=hum.J(hum.bones["head"]["head"]);sc=[mp[i] for i in idx if Y[i][1]>J[1]+.72-.35*(Y[i][2]<.2)-.35*(Y[i][2]<-.2) and (Y[i][2]<1.0 or Y[i][1]>J[1]+1.22) and abs(Y[i][0])<1.2]
        S=set(sc);fs=[p for p in me.polygons if all(v in S for v in p.vertices)]
        cu=bpy.data.curves.new("pelo","CURVE");cu.dimensions="3D";cu.bevel_depth=.00045;cu.bevel_resolution=0;ar=np.array([p.area for p in fs]);ar/=ar.sum();up=place(np.array([[0,0,0],[0,1,0],[0,0,1.]]));fw=Vector(up[2]-up[0]);upv=Vector(up[1]-up[0])
        for q in np.random.choice(len(fs),9000,p=ar):
            p=fs[q];w=np.random.dirichlet(np.ones(len(p.vertices)));c=sum((me.vertices[v].co*float(a) for v,a in zip(p.vertices,w)),Vector());n=p.normal;d=(n*.55+fw*.5+upv*-.12+Vector(np.random.normal(0,.28,3))).normalized();sp=cu.splines.new("POLY");sp.points.add(3);ln=random.uniform(.022,.045)
            for k in range(4):a=k/3;z=c+n*(.002+.012*a)+d*ln*a-upv*.006*a*a;sp.points[k].co=(*z,1);sp.points[k].radius=1-.75*a
        ho=bpy.data.objects.new("pelo",cu);bpy.context.collection.objects.link(ho);cu.materials.append(mat("pelo",(.022,.014,.010),.42))
    if col:o.modifiers.new("c","COLLISION");o.collision.thickness_outer=.012;o.collision.cloth_friction=30
    return o
def duvet(x,y,z,w,d,frames=70,n=84,fold=None):
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=n,y_subdivisions=n,size=1,location=(x,y,z));o=bpy.context.object;o.scale=(w,d,1);bpy.ops.object.transform_apply(scale=True)
    for v in o.data.vertices:v.co.z+=.025*math.sin(v.co.x*7+1.3*v.co.y*3)+.02*random.random()
    c=o.modifiers.new("cl","CLOTH");s=c.settings;s.quality=6;s.mass=.45;s.tension_stiffness=12;s.compression_stiffness=12;s.bending_stiffness=1.6;s.air_damping=2;c.collision_settings.collision_quality=3;c.collision_settings.distance_min=.012;c.collision_settings.use_self_collision=False
    sc=bpy.context.scene;sc.frame_end=frames;c.point_cache.frame_end=frames
    for f in range(1,frames+1):sc.frame_set(f)
    dg=bpy.context.evaluated_depsgraph_get();me=bpy.data.meshes.new_from_object(o.evaluated_get(dg));q=bpy.data.objects.new("edredon",me);bpy.context.collection.objects.link(q);q.matrix_world=o.matrix_world;bpy.data.objects.remove(o);smooth(q)
    t=q.modifiers.new("t","SOLIDIFY");t.thickness=.045;t.offset=1;b=q.modifiers.new("s","SUBSURF");b.levels=1;b.render_levels=1
    tx=bpy.data.textures.new("ar","CLOUDS");tx.noise_scale=.13;dp=q.modifiers.new("d","DISPLACE");dp.texture=tx;dp.strength=.028;q.data.materials.append(noise(mat("tela",(.4,.42,.46),.95,**{"Sheen Weight":.4}),300,(.36,.38,.42),(.46,.48,.52),.15));return q
def cuarto(ajar=(0,0),wardrobe=True,moon=1.0):
    wall=noise(mat("pared",(.42,.42,.40),.9),14,(.40,.39,.37),(.46,.45,.43),.12);wood=noise(mat("suelo",(.2,.12,.07),.45),6,(.12,.07,.04),(.24,.15,.09),.1,(9,1,1));wh=noise(mat("lam",(.5,.46,.40),.55),20,(.46,.42,.36),(.56,.52,.45),.06,(1,1,9));dk=noise(mat("nog",(.1,.06,.04),.4),8,(.07,.04,.025),(.15,.09,.055),.05,(1,9,1))
    box(0,0,-.05,4.2,5,.1,wood,0);box(0,2.15,1.35,4.2,.1,2.7,wall,0);box(2.05,0,1.35,.1,5,2.7,wall,0);box(0,0,2.75,4.2,5,.1,wall,0)
    box(-2.05,-1.4,1.35,.1,2.2,2.7,wall,0);box(-2.05,1.75,1.35,.1,.9,2.7,wall,0);box(-2.05,.5,.45,.1,1.7,.9,wall,0);box(-2.05,.5,2.5,.1,1.7,.5,wall,0);box(0,-2.55,1.35,4.2,.1,2.7,wall,0)
    for y in(-.3,.5,1.3):box(-2.03,y,1.57,.05,.05,1.4,wh,.004)
    box(-2.03,.5,1.57,.05,1.6,.05,wh,.004)
    for y0,y1 in((-.42,.02),(1.05,1.5)):  # cortinas
        n=60;vs=[];
        for i in range(n+1):
            a=i/n;vs+=[(-1.93+.035*math.sin(a*30),y0+(y1-y0)*a,2.35),(-1.93+.05*math.sin(a*30+.4),y0+(y1-y0)*a,.12)]
        me=bpy.data.meshes.new("c");me.from_pydata(vs,[],[(2*i,2*i+2,2*i+3,2*i+1) for i in range(n)]);o=bpy.data.objects.new("c",me);bpy.context.collection.objects.link(o);smooth(o);me.materials.append(mat("cort",(.30,.30,.33),.95,**{"Transmission Weight":.0}))
    box(0,2.04,.62,1.75,.08,1.15,dk,.02);box(0,.95,.2,1.62,2.1,.26,dk,.02);mt=box(0,.95,.45,1.55,2.05,.26,mat("col",(.55,.55,.53),.95),.07,None,5);mt.modifiers.new("c","COLLISION");mt.collision.thickness_outer=.015;mt.collision.cloth_friction=20
    pl=noise(mat("alm",(.6,.6,.58),.95),260,(.55,.55,.53),(.64,.64,.62),.1)
    for x,r in((-.38,.05),(.4,-.09)):
        p=box(x,1.68,.655,.66,.44,.17,pl,.08,(.16,0,r),6);q=p.modifiers.new("s","SUBSURF");q.levels=q.render_levels=2;smooth(p)
    for x in(-1.13,1.13):box(x,1.85,.27,.46,.42,.5,dk,.012);box(x,1.63,.36,.38,.012,.17,mat("t",(.12,.075,.05),.4),.004)
    bpy.ops.mesh.primitive_cone_add(radius1=.13,radius2=.085,depth=.19,location=(1.13,1.88,.88),end_fill_type="NOTHING");bpy.context.object.data.materials.append(mat("pan",(.5,.45,.36),.9));bpy.ops.mesh.primitive_cylinder_add(radius=.018,depth=.3,location=(1.13,1.88,.66));bpy.context.object.data.materials.append(mat("met",(.3,.25,.18),.3,Metallic=.9))
    bpy.ops.mesh.primitive_cylinder_add(radius=.034,depth=.11,location=(-1.05,1.78,.575));bpy.context.object.data.materials.append(mat("v",(.8,.85,.9),.03,**{"Transmission Weight":.95}))
    for i,(x,z,w,h) in enumerate(((-.52,1.72,.30,.40),(0,1.80,.36,.48),(.52,1.70,.30,.40))):
        box(x,2.085,z,w+.05,.03,h+.05,mat("m",(.03,.03,.03),.35),.004);bpy.ops.mesh.primitive_plane_add(size=1,location=(x,2.066,z),rotation=(math.pi/2,0,0));o=bpy.context.object;o.scale=(w,h,1);o.data.materials.append(imgmat(foto(i)))
    if wardrobe:
        for x in(-.92,.92):box(x,-2.2,1.1,.04,.62,2.2,wh,.004)
        box(0,-2.2,2.22,1.9,.64,.06,wh,.004);box(0,-1.9,.05,1.84,.04,.1,wh,.004)
        slats(-.9,-1.88,.895,.11,2.18,wh,-ajar[0]);slats(.9,-1.88,.895,.11,2.18,wh,ajar[1],-1)
        box(0,-2.49,1.1,1.84,.02,2.2,mat("neg",(.02,.02,.02),.9),0)
        for i in range(0):
            o=box(-.75+i*.18,-2.22,1.35,.035,.44,1.0+.15*random.random(),mat("rop",[(.10,.03,.04),(.05,.06,.10),(.13,.12,.10),(.04,.04,.04)][i%4],.95),.015,(0,0,random.uniform(-.2,.2)))
    bpy.ops.object.light_add(type="AREA",location=(-3.3,.2,3.2));l=bpy.context.object;l.data.energy=230*moon;l.data.size=1.0;l.data.color=(.50,.66,1);l.rotation_euler=(Vector((.2,.9,.4))-l.location).to_track_quat("-Z","Y").to_euler()
    bpy.ops.object.light_add(type="AREA",location=(-2.7,1.3,.9));l=bpy.context.object;l.data.energy=5*moon;l.data.size=.8;l.data.color=(1,.55,.22);l.rotation_euler=(0,-math.pi/2,0)
    w=bpy.data.worlds.new("w");bpy.context.scene.world=w;w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.08,.12,.2,1);w.node_tree.nodes["Background"].inputs[1].default_value=.10
def cam(p,t,lens=28,fst=None,foc=None):
    bpy.ops.object.camera_add(location=p);c=bpy.context.object;c.rotation_euler=(Vector(t)-Vector(p)).to_track_quat("-Z","Y").to_euler();c.data.lens=lens;c.data.sensor_width=36;c.data.sensor_fit="VERTICAL";c.data.sensor_height=36;c.data.clip_start=.01
    if fst:c.data.dof.use_dof=True;c.data.dof.aperture_fstop=fst;c.data.dof.focus_distance=foc
    bpy.context.scene.camera=c;return c
def render(p,w=1080,h=1920,sp=64,ex=0):
    s=bpy.context.scene;s.render.engine="CYCLES";s.cycles.samples=sp;s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.cycles.sample_clamp_indirect=3;s.render.resolution_x=w;s.render.resolution_y=h;s.view_settings.view_transform="AgX";s.view_settings.exposure=ex;s.render.image_settings.file_format="PNG";s.render.filepath=p;bpy.ops.render.render(write_still=True)
