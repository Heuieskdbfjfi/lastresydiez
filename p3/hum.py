import numpy as np,json,os
G="female" if os.environ.get("MUJER") else "male"
B="/home/claude/canal/p3/mh/"
V=[];F=[];g=None
for l in open(B+"base.obj"):
    if l[:2]=="v ":V.append([float(q) for q in l.split()[1:4]])
    elif l[:2]=="g ":g=l.split()[1]
    elif l[:2]=="f " and g=="body":F.append([int(q.split("/")[0])-1 for q in l.split()[1:]])
V=np.array(V)
def tgt(f,w):
    for l in open(B+f):
        if l.strip() and l[0]!="#":a=l.split();V[int(a[0])]+=w*np.array([float(q) for q in a[1:4]])
tgt(f"caucasian-{G}-young.target",1);tgt(f"universal-{G}-young-averagemuscle-averageweight.target",1)
SK=json.load(open(B+"default.mhskel"));W=json.load(open(B+"default_weights.mhw"))["weights"];JT=SK["joints"]
J=lambda n:V[JT[n]].mean(0)
bones=SK["bones"];order=[];
def add(b):
    if b in order:return
    p=bones[b]["parent"]
    if p:add(p)
    order.append(b)
[add(b) for b in bones]
def rot(ax,a):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]]);return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
def pose(P):  # {hueso:(eje,grados)} rotaciones en ejes del mundo de reposo
    T={}
    for b in order:
        h=J(bones[b]["head"]);R=np.eye(3)
        for ax,d in P.get(b,[]):R=rot(ax,np.radians(d))@R
        L=np.eye(4);L[:3,:3]=R;L[:3,3]=h-R@h
        p=bones[b]["parent"];T[b]=(T[p]@L) if p else L
    out=np.zeros_like(V);ws=np.zeros(len(V));H=np.c_[V,np.ones(len(V))]
    for b,l in W.items():
        if not l:continue
        i=np.array([q[0] for q in l]);w=np.array([q[1] for q in l]);out[i]+=w[:,None]*(H[i]@T[b].T)[:,:3];ws[i]+=w
    m=ws>1e-6;out[m]/=ws[m][:,None];out[~m]=V[~m];return out*.1  # metros, Y arriba
if __name__=="__main__":
    b=np.unique(np.concatenate(F));print(len(F),V[b].min(0),V[b].max(0));print([q for q in order if any(s in q for s in("arm","leg","neck","head","spine","clav"))]);[print(k,J(bones[k]["head"]).round(1)) for k in("upperarm01.L","lowerarm01.L","upperleg01.L","lowerleg01.L","head","neck01")]
