from room import *
import time,sys
q=len(sys.argv)<2;t=time.time();reset();cuarto()
L=lambda X:np.c_[X[:,0]+.0,X[:,1]+1.02-.0,X[:,2]+.70]
body({"upperarm01.L":[((0,0,1),-32)],"upperarm01.R":[((0,0,1),32)],"lowerarm01.L":[((1,0,0),24)],"lowerarm01.R":[((1,0,0),20)],"neck02":[((0,1,0),-20)],"head":[((0,1,0),-18),((0,0,1),7)]},L,closed=True)
duvet(.02,.52,1.12,2.15,1.95);bpy.ops.wm.save_as_mainfile(filepath="/home/claude/canal/p3/s1.blend");print("sim",time.time()-t,flush=True)
print("OK1")
