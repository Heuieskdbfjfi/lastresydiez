from room import *
import sys
bpy.ops.wm.open_mainfile(filepath="/home/claude/canal/p3/s1.blend")
for o in list(bpy.data.objects):
    if o.name.startswith("h") and o.type=="EMPTY":
        for c in list(o.children):bpy.data.objects.remove(c)
d=mat("barra",(.02,.018,.016),.8)
for i in range(16):box(0,-1.86,1.12+i*.088,2.4,.05,.012,d,.002,(math.radians(-35),0,0))
for o in list(bpy.data.objects):
    if o.type=="CAMERA":bpy.data.objects.remove(o)
cam((.0,-2.36,2.02),(0.02,1.18,.70),33,2.4,3.85)
f=len(sys.argv)>1;render("/home/claude/canal/p3/"+("foto.png" if f else "r1.png"),*((1080,1920,80) if f else (405,720,24)),ex=3.4)
