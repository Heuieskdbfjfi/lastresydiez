import hum,numpy as np,itertools
base={"upperleg01.L":[((1,0,0),-84),((0,1,0),10)],"upperleg01.R":[((1,0,0),-84),((0,1,0),-10)],"spine03":[((1,0,0),10)],"spine01":[((1,0,0),8)],"neck02":[((1,0,0),6)],"head":[((0,0,1),7),((1,0,0),-6)]}
# solo calcular articulaciones
def jt(P,names):
    T={}
    for b in hum.order:
        h=hum.J(hum.bones[b]["head"]);R=np.eye(3)
        for ax,d in P.get(b,[]):R=hum.rot(ax,np.radians(d))@R
        L=np.eye(4);L[:3,:3]=R;L[:3,3]=h-R@h;p=hum.bones[b]["parent"];T[b]=(T[p]@L) if p else L
    return [ (T[b]@np.r_[hum.J(hum.bones[b][e]),1])[:3] for b,e in names]
fin=[b for b in hum.order if "finger3-1.R" in b][0];best=None
hd=jt(base,[("head","head")])[0];ear=hd+np.array([-1.0,.75,.35])
for a,b,c,d in itertools.product((0,15,30),(-70,-50,-30,-10),(-150,-135,-120,-105),(-60,-30,0,30,60,90)):
    P=dict(base);P["upperarm01.R"]=[((0,0,1),a),((1,0,0),b)];P["lowerarm01.R"]=[((1,0,0),c),((0,0,1),d)]
    f,w=jt(P,[(fin,"head"),("lowerarm01.R","head")]);e=np.linalg.norm(f-ear)+.15*max(0,w[1]-4.5)
    if best is None or e<best[0]:best=(e,(a,b,c,d),f,ear,w)
print(best)
