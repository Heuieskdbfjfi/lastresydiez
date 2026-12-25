from room import *
import sys
reset();wall=noise(mat("p",(.4,.4,.38),.9),14,(.36,.35,.33),(.44,.43,.41),.12);dw=noise(mat("d",(.16,.09,.05),.45),5,(.10,.055,.03),(.19,.11,.065),.08,(12,1,1));mt=mat("laton",(.55,.42,.2),.28,Metallic=1);st=mat("ac",(.6,.6,.62),.25,Metallic=1);fl=noise(mat("s",(.2,.12,.07),.4),6,(.12,.07,.04),(.24,.15,.09),.1,(1,9,1))
box(0,0,-.05,3,5,.1,fl,0);box(-1.0,1.05,1.35,1.1,.12,2.8,wall,0);box(1.0,1.05,1.35,1.1,.12,2.8,wall,0);box(0,1.05,2.45,3,.12,.7,wall,0);box(-1.5,0,1.35,.1,3,2.8,wall,0);box(1.5,0,1.35,.1,3,2.8,wall,0)
box(0,1.03,1.055,.88,.05,2.08,dw,.004)
for z,h in((1.62,.72),(.6,.78)):box(0,1.0,z,.62,.02,h,dw,.012);box(0,.992,z,.5,.02,h-.14,dw,.014)
for x in(-.49,.49):box(x,.99,1.07,.09,.05,2.16,dw,.008)
box(0,.99,2.16,1.07,.05,.1,dw,.008)
box(.35,.985,1.02,.05,.02,.22,mt,.006);bpy.ops.mesh.primitive_cylinder_add(radius=.010,depth=.13,location=(.30,.945,1.05),rotation=(0,math.pi/2,0));bpy.context.object.data.materials.append(mt);smooth(bpy.context.object)
bpy.ops.mesh.primitive_cylinder_add(radius=.018,depth=.02,location=(0,.985,1.52),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mt)
bpy.ops.mesh.primitive_cylinder_add(radius=.028,depth=.02,location=(.35,.98,1.27),rotation=(math.pi/2,0,0));bpy.context.object.data.materials.append(mt)
box(0,.985,1.72,.13,.012,.07,mt,.004)
bpy.ops.object.text_add(location=(0,.976,1.697),rotation=(math.pi/2,0,0));o=bpy.context.object;o.data.body="?";o.data.align_x="CENTER";o.data.size=.075;o.data.materials.append(mat("n",(.02,.02,.02),.5))
box(0,.62,.012,.72,.42,.024,noise(mat("felpudo",(.10,.07,.05),1),300,(.06,.045,.03),(.15,.11,.08),.4),.006)
bpy.ops.object.light_add(type="AREA",location=(0,1.6,.02),rotation=(math.pi/2,0,0));l=bpy.context.object;l.data.shape="RECTANGLE";l.data.size=.9;l.data.size_y=.03;l.data.energy=6;l.data.color=(1,.72,.38)
bpy.ops.object.light_add(type="AREA",location=(-1.1,-1.6,2.3));l=bpy.context.object;l.data.energy=11;l.data.size=.4;l.data.color=(.5,.66,1);l.rotation_euler=(Vector((.2,1,1.2))-l.location).to_track_quat("-Z","Y").to_euler()
w=bpy.data.worlds.new("w");bpy.context.scene.world=w;w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.08,.12,.2,1);w.node_tree.nodes["Background"].inputs[1].default_value=.05
cam((-.12,-1.25,1.45),(.0,1,1.12),30);render("/home/claude/canal/p3/lit/fuera.png",720,1280,30,ex=1.6)