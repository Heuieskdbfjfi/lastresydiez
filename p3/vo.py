import sys;sys.path.insert(0,"/home/claude/canal")
from pv import *
from asr2 import asr
import soundfile as sf,json,difflib,re,librosa,os
FX={"3":"tres","10":"diez","20":"veinte","6":"sexto","6º":"sexto"}
def nz(s):
    w=re.sub(r"[^a-záéíóúñü0-9º ]"," ",s.lower()).split();return [FX.get(q,q) for q in w]
N,O=sys.argv[1],"alba"
L=[("a","Vivo solo. Y a las tres y diez de la madrugada, me llegó una foto.",N),
("b","Era yo. Durmiendo.",N),
("c","Número desconocido. Le escribí: ¿Quién eres?",N),
("d","Tardó un poco en contestar.",N),
("e","No enciendas la luz.",N),
("f","Vivo en un sexto. Y la puerta estaba cerrada por dentro, con cadena.",N),
("g","Entonces amplié la foto. Esas rayas negras no eran un filtro.",N),
("h","Eran las puertas de mi armario.",N),
("i","Llamé a emergencias, muy bajito.",N),
("j","Emergencias, dígame.",O),
("k","Hay alguien en mi casa. Está en el armario.",N),
("l","¿Me dice la dirección?",O),
("m","Se la di. Y hubo un silencio muy largo.",N),
("n","Señor, ya nos han llamado desde esa dirección, hace veinte minutos.",O),
("o","Una mujer, escondida en su armario.",O),
("p","Dice que un desconocido ha entrado en su casa. Y se ha dormido en su cama.",O)]
os.makedirs(f"/home/claude/canal/p3/vo_{N}",exist_ok=True);D={}
for k,t,v in L:
    b=None
    for sd in range(5):
        x,sr=say("... "+t,v,[.35,.5,.6,.45,.7][sd],sd+11);i=np.where(np.abs(x)>.015*np.abs(x).max())[0];x=x[max(0,i[0]-700):i[-1]+2400]
        a=asr(x,sr);r=difflib.SequenceMatcher(None,nz(t),nz(a)).ratio()
        s=r+.02*min(1.5,float(np.std(x)/.1)) 
        if b is None or s>b[0]:b=(s,x,a,r)
        if r>.985 and sd>=1:break
    sf.write(f"/home/claude/canal/p3/vo_{N}/{k}.wav",b[1]/np.abs(b[1]).max()*.85,sr);D[k]=round(len(b[1])/sr,2);print(k,D[k],round(b[3],2),b[2],flush=True)
json.dump(D,open(f"/home/claude/canal/p3/vo_{N}/dur.json","w"));print("TOTAL",sum(D.values()))
