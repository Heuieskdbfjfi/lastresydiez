from room import *
import sys
bpy.ops.wm.open_mainfile(filepath="/home/claude/canal/p3/s4.blend")
for o in list(bpy.data.objects):
    if o.name.startswith("h") and o.type=="EMPTY":
        for c in list(o.children):bpy.data.objects.remove(c)
    elif o.type=="CAMERA":bpy.data.objects.remove(o)
d=mat("barra",(.02,.018,.016),.8)
for i in range(16):box(0,-1.86,1.047+i*.088,2.4,.05,.012,d,.002,(math.radians(-35),0,0))
cam((.0,-2.36,1.75),(0.0,1.10,1.02),36,2.4,3.3);f=len(sys.argv)>1;render("/home/claude/canal/p3/"+("sentado.png" if f else "r4.png"),*((1080,1920,80) if f else (405,720,24)),ex=2.9)
