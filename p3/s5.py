import os,sys;os.environ["MUJER"]="1"
from room import *
D="/home/claude/canal/p3/lit/";m=sys.argv[1];HQ=len(sys.argv)>2 and sys.argv[2]=="f"
def look(l,t):l.rotation_euler=(Vector(t)-l.location).to_track_quat("-Z","Y").to_euler()
def luz(p,t,e,s,c=(1,.72,.42)):
    bpy.ops.object.light_add(type="AREA",location=p);l=bpy.context.object;l.data.energy=e;l.data.size=s;l.data.color=c;look(l,t);return l
def mujer(L,cl=(.42,.41,.38),pose=None,melena=5200):
    b=body(pose or {"upperarm01.L":[((0,0,1),-34)],"upperarm01.R":[((0,0,1),34)],"head":[((0,0,1),6)],"neck02":[((1,0,0),4)]},L,hair=False,col=False)
    b.data.materials[1]=mat("camison",cl,.95);b.data.materials[2]=b.data.materials[1]
    PO=pose or {"upperarm01.L":[((0,0,1),-34)],"upperarm01.R":[((0,0,1),34)],"head":[((0,0,1),6)],"neck02":[((1,0,0),4)]};X=hum.pose(PO)
    ir=mat("iris",(.03,.018,.01),.08)
    for sd in "LR":
        q=hum.bones[f"eye.{sd}"];c,d=[Vector(L(np.array([X[hum.JT[q[e]]].mean(0)]))[0]) for e in("head","tail")];d=(d-c).normalized()
        bpy.ops.mesh.primitive_uv_sphere_add(radius=.0068,location=c+d*.0068);smooth(bpy.context.object);bpy.context.object.data.materials.append(ir)
    co=np.array([v.co[:] for v in b.data.vertices]);hj=L(np.array([X[hum.JT[hum.bones["head"]["head"]]].mean(0)]))[0];cx0=hj[0]
    cz=co[abs(co[:,0]-cx0)<.12][:,2].max();sk=co[(co[:,2]>cz-.09)&(co[:,2]<cz-.05)&(abs(co[:,0]-cx0)<.12)];cx=(sk[:,0].max()+sk[:,0].min())/2;cyh=(sk[:,1].max()+sk[:,1].min())/2;rx=np.ptp(sk[:,0])/2;ry=np.ptp(sk[:,1])/2;C=Vector((cx,cyh,cz-.095));top=Vector((cx,cyh,cz))
    M=mat("mel",(.030,.016,.010),.38)
    bpy.ops.mesh.primitive_uv_sphere_add(segments=200,ring_count=120,radius=1,location=(0,0,0));o=bpy.context.object;bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-.35 or (v.co.y>.40+.10*abs(v.co.x) and v.co.z<.93) or (v.co.y>.05 and v.co.z<-.05) or (v.co.y>.16 and v.co.z<.42)],context="VERTS");bm.to_mesh(o.data);o.scale=(rx+.004,ry+.004,.099);o.location=C;smooth(o);o.data.materials.append(M)
    cu=bpy.data.curves.new("melena","CURVE");cu.dimensions="3D";cu.bevel_depth=.0009;cu.bevel_resolution=0
    from mathutils.bvhtree import BVHTree
    bv=BVHTree.FromPolygons([v.co for v in b.data.vertices],[p.vertices for p in b.data.polygons])
    for i in range(melena):
        a0=random.uniform(-math.pi/2,1.5*math.pi);p=random.uniform(0,.97)
        if math.sin(a0)*p>.46:continue
        a1=a0
        if math.sin(a0)>-.05:a1=random.uniform(-.45,.12) if math.cos(a0)>0 else math.pi-random.uniform(-.45,.12)
        s=cu.splines.new("POLY");s.points.add(8);g=random.uniform(.003,.013);ph0=math.asin(p);ln=random.uniform(.24,.32)
        for k in range(9):
            t=k/8;ph=ph0+(1.62-ph0)*min(1,t*2.2);dn=max(0,t-.45)/.55*ln;a=a0+(a1-a0)*min(1,t*2.6);w=1+.12*dn/ln
            q=Vector((C.x+math.cos(a)*math.sin(ph)*(rx+g)*w+random.gauss(0,.0016),C.y+math.sin(a)*math.sin(ph)*(ry+g+.016*max(0,math.sin(a)))+random.gauss(0,.0016),C.z+math.cos(ph)*(.099+g)-dn))
            if k<7:
                lo,no,_,ds=bv.find_nearest(q)
                if lo is not None and (q-lo).dot(no)<g*.8:q=lo+no*(g*.8+.001)
            s.points[k].co=(*q,1)
    h=bpy.data.objects.new("melena",cu);bpy.context.collection.objects.link(h);cu.materials.append(M)
    zs=cz-np.array([.365,.38,.40,.43,.46,.50,.56,.64,.74,.86,1.0,1.14]);tq=co[(co[:,2]<cz-.38)&(co[:,2]>cz-.6)&(abs(co[:,0]-cx0)<.14)];bx=cx0;cy=(tq[:,1].min()+tq[:,1].max())/2;vs=[];qx=qy=0;nn=120
    for q,z in enumerate(zs):
        g=co[(abs(co[:,2]-z)<.02)&(abs(co[:,0]-bx)<.145)]
        if len(g):qx=max(qx,abs(g[:,0]-bx).max()+.004+.003*min(q,4));qy=max(qy,abs(g[:,1]-cy).max()+.002+.004*min(q,4))
        k=max(0,q-4)/(len(zs)-5);rx2=qx*(1+.30*k);ry2=qy*(1+.35*k)
        for u in range(nn):
            w=2*math.pi*u/nn;f=1+(.010+.055*k)*math.sin(w*13+1.2*math.sin(w*3))*min(1,q/3);c_,s_=math.cos(w),math.sin(w);vs.append((bx+rx2*f*math.copysign(abs(c_)**.8,c_),cy+ry2*f*math.copysign(abs(s_)**.8,s_),z))
    fs=[(q*nn+u,q*nn+(u+1)%nn,(q+1)*nn+(u+1)%nn,(q+1)*nn+u) for q in range(len(zs)-1) for u in range(nn)];me=bpy.data.meshes.new("bata");me.from_pydata(vs,[],fs);o=bpy.data.objects.new("bata",me);bpy.context.collection.objects.link(o);smooth(o);bt=noise(mat("bat",cl,.95),180,tuple(q*.92 for q in cl),cl,.2);me.materials.append(bt);t=o.modifiers.new("t","SOLIDIFY");t.thickness=.004;t=o.modifiers.new("s","SUBSURF");t.levels=t.render_levels=1
    b.data.materials[1]=bt
    for v in b.data.vertices:
        if abs(v.co.x-bx)<.145 and cz-1.12<v.co.z<cz-.385:k=min(1,(cz-.385-v.co.z)/.03)*.16;v.co.x=bx+(v.co.x-bx)*(1-k);v.co.y=cy+(v.co.y-cy)*(1-k*1.2)
    n=co[(abs(co[:,2]-(cz-.262))<.012)&(abs(co[:,0]-bx)<.075)];bpy.ops.mesh.primitive_torus_add(major_radius=1,minor_radius=.16,major_segments=48,minor_segments=10,location=(bx,(n[:,1].min()+n[:,1].max())/2,cz-.236),rotation=(math.radians(-14),0,0));o=bpy.context.object;o.scale=(.080,np.ptp(n[:,1])/2+.012,.10);smooth(o);o.data.materials.append(bt)
    b.data.materials[2]=b.data.materials[0]
    return top
def rr(n,w=720,h=1280,sp=28,ex=.4):
    if HQ:render(D+n+".png",w,h,sp,ex)
    else:render(D+"t_"+n+".png",405,720,14,ex)
def abrir():
    bpy.ops.wm.open_mainfile(filepath="/home/claude/canal/p3/"+("s6.blend" if os.path.exists("/home/claude/canal/p3/s6.blend") else "s1.blend"))
    for o in list(bpy.data.objects):
        if o.name.startswith(("body","pelo","Sphere")) or o.type=="CAMERA":bpy.data.objects.remove(o)
    luz((0,-.2,2.65),(0,-.2,0),75,.5);luz((1.13,1.88,1.02),(1.0,1.5,2.4),9,.15,(1,.6,.3))
if m=="cama":
    reset();cuarto();duvet(.02,.42,1.0,2.2,1.9,55,70);bpy.ops.wm.save_as_mainfile(filepath="/home/claude/canal/p3/s6.blend")
elif m=="retrato":
    for i,(c,bg) in enumerate((((.45,.05,.05),(.35,.45,.50)),((.75,.74,.70),(.50,.40,.30)),((.05,.09,.25),(.25,.33,.25)))):
        reset();box(0,-1.6,1.4,6,.1,6,mat("fondo",bg,.9),0);L=lambda X:np.c_[-X[:,0],X[:,2],X[:,1]+.82];t=mujer(L,c,{"upperarm01.L":[((0,0,1),-34)],"upperarm01.R":[((0,0,1),34)],"head":[((0,0,1),(-5,4,7)[i]),((0,1,0),(14,0,-16)[i])]})
        luz((1.2,2.2,2.6),(0,0,1.6),70,1.2,(1,.93,.85));luz((-1.6,1.6,1.8),(0,0,1.5),22,1.5,(.8,.9,1));cam((0,1.25,t.z-.02),(0,0,t.z-.07),50);render(D+f"ret{i}.png",450,600,40,.2)
elif m in("cuarto","fotos"):
    abrir()
    for i in range(3):
        im=[q for q in bpy.data.images if f"f{i}.png" in (q.filepath+q.name)][0];im.unpack(method="REMOVE") if im.packed_file else 0;im.filepath=D+f"ret{i}.png";im.reload()
    if m=="cuarto":cam((.05,-.95,1.66),(.02,1.6,1.06),24);rr("cuarto")
    else:cam((.0,-.05,1.62),(.0,2.06,1.72),29);rr("fotos",810,1440,30)
else:
    abrir();E_=[o for o in bpy.data.objects if o.type=="EMPTY"];E_.sort(key=lambda o:o.location.x);R=E_[0]
    if m=="cerrado":cam((.10,1.30,1.45),(-.16,-1.95,1.28),35);rr("cerrado")
    elif m=="abre":
        L=lambda X:np.c_[-X[:,0]-.42,X[:,2]-2.20,(X[:,1]+.82)*.955+.06];mujer(L);cam((.10,1.0,1.45),(-.30,-1.95,1.28),38)
        for i in ([0,6,11] if not HQ else range(12)):
            u=i/11;u=u*u*(3-2*u);R.rotation_euler=(0,0,1.55*u);render(D+f"ab{i:02d}.png",540,960,14,.4) if HQ else rr(f"ab{i:02d}")
    elif m=="ella":
        R.rotation_euler=(0,0,1.75);L=lambda X:np.c_[-X[:,0]-.35,X[:,2]-1.62,(X[:,1]+.82)*.955+.0]
        t=mujer(L,melena=7000);cam((-.18,-.35,1.52),(-.35,-1.62,t.z-.20),42,3.2,1.28);rr("ella",sp=36)
