import os,sys;_mira="mira" in sys.argv;os.environ["MUJER"]="1";sys.argv=["s5.py","nada"]+sys.argv[1:]
exec(open("/home/claude/canal/p3/s5.py").read().split('if m=="cama"')[0])
reset();noise(mat("w",(.3,.33,.33),.9),14,(.28,.31,.31),(.34,.37,.37),.1);box(0,1.2,1.35,5,.1,2.7,bpy.data.materials["w"],0)
sf=noise(mat("sofa",(.16,.10,.08),.9),120,(.13,.08,.06),(.19,.12,.10),.25)
for x in(-.75,.05,.85):
    o=box(x,.72,.80,.78,.26,.62,sf,.10,(-.14,0,0),6);q=o.modifiers.new("s","SUBSURF");q.levels=q.render_levels=2;smooth(o)
box(0,.55,.30,2.7,.95,.40,sf,.10,None,6)
box(1.05,1.13,1.75,.5,.03,.38,mat("m",(.03,.03,.03),.35),.004)
L=lambda X:np.c_[-X[:,0]-.05,-(-X[:,2])*1.0+.0+0*X[:,0],X[:,1]+.82-.50]
L=lambda X:np.c_[X[:,0]-.05,-X[:,2]+.42,X[:,1]+.82-.48]
def mujer2():
    # la función mujer() trabaja mirando a +y; se construye así y se gira todo
    a=set(bpy.data.objects);t=mujer(lambda X:np.c_[-X[:,0],X[:,2],X[:,1]+.82],(.20,.24,.30));n=[o for o in bpy.data.objects if o not in a]
    e=bpy.data.objects.new("giro",None);bpy.context.collection.objects.link(e)
    for o in n:o.parent=e
    e.rotation_euler=(0,0,math.pi+(.30 if _mira else -.02));e.location=(-.08,.40,-.50);return t.z-.50
z=mujer2()
luz((-.7,-1.5,1.0),(0,.4,1.1),16,.7,(.45,.65,1));luz((1.7,.3,1.9),(0,.6,1),7,.2,(1,.62,.32))
w=bpy.data.worlds.new("w");bpy.context.scene.world=w;w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.08,.12,.2,1);w.node_tree.nodes["Background"].inputs[1].default_value=.08
bpy.data.materials["mel"].node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value=(.22,.21,.20,1)
cam((.26,-.62,1.20),(-.02,.42,z-.13),46,3.2,1.05);rr("sofa_mira" if _mira else "sofa",ex=1.15)
