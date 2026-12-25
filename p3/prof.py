import sys;sys.argv=["x","n"]
import comp,cProfile,pstats,time
t=time.time();P=cProfile.Profile();P.enable()
for i in range(5,int(comp.END*30),40):comp.frame(i)
P.disable();print(int(comp.END*30/1),(time.time()-t));pstats.Stats(P).sort_stats("tottime").print_stats(9)
