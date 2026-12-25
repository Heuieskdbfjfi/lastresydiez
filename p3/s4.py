from room import *
import time
reset();cuarto()
# sentado en la cama, de cara al armario, móvil en la oreja
L=lambda X:np.c_[X[:,0],-X[:,2]+1.28,X[:,1]+.70]
P={"upperleg01.L":[((1,0,0),-84),((0,1,0),10)],"upperleg01.R":[((1,0,0),-84),((0,1,0),-10)],"lowerleg01.L":[((1,0,0),14)],"lowerleg01.R":[((1,0,0),14)],"spine03":[((1,0,0),10)],"spine01":[((1,0,0),8)],"neck02":[((1,0,0),6)],"head":[((0,0,1),7),((1,0,0),-6)],
"upperarm01.L":[((0,0,1),-34),((1,0,0),-22)],"lowerarm01.L":[((1,0,0),-38)],
"upperarm01.R":[((1,0,0),-30)],"lowerarm01.R":[((1,0,0),-105),((0,0,1),-60)]}
body(P,L)
hd=hum.pose(P);h=L(hd)[hum.JT[hum.bones["wrist.R"]["head"]]].mean(0) if "wrist.R" in hum.bones else None;print("muñeca",h,"cabeza",L(hd)[hum.JT[hum.bones["head"]["head"]]].mean(0),flush=True)
e=L(np.array([[-.128,.775,.192]]))[0]
ph=box(*e,.009,.075,.152,mat("tel",(.02,.02,.02),.3),.006,(math.radians(28),math.radians(-9),0))
bpy.ops.mesh.primitive_plane_add(size=1,location=(e[0]+.0062,e[1],e[2]),rotation=(math.radians(28),math.radians(81),0));sc=bpy.context.object;sc.scale=(.14,.068,1);m=mat("pant",(0,0,0),.4);m.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value=(.75,.88,1,1);m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value=9;sc.data.materials.append(m)
duvet(.02,.30,1.10,2.15,1.45,55,70)
bpy.ops.wm.save_as_mainfile(filepath="/home/claude/canal/p3/s4.blend");print("SIM OK")
