"""Guiones del 1-1-2027: No te acuestes (¿qué haces si…?) y La audioguía (ficción). python3 kit/guiones_2027_01_01.py"""
import json,os
FIC=" Historia de ficción. Imágenes creadas por ordenador y voz sintética. Voces: Supertonic 3."
UTIL="\n\nSituación inventada con consejos reales. Dibujos hechos por ordenador y voz sintética. Voces: Supertonic 3."
def d(n,p=None,de=(540,960,1.0),a=None,**k):
    o={"dibujo":n,"p":p or {},"de":list(de),"a":list(a or (de[0],de[1],de[2]*1.07))};o.update(k);return o
def l(id,v,t,p=None,**k):
    o=dict(id=id,voz=v,texto=t,**k)
    if isinstance(p,list):o["planos"]=[list(q) for q in p]
    elif p:o["plano"]=p
    return o
def H(id,titulo,desc,com,giro,voces,mus,mini,A,B,quien,lineas,tras,cola=FIC,etiquetas=("terror","historiasdeterror","suspense")):
    os.makedirs(f"/home/claude/canal/historias/{id}",exist_ok=True)
    json.dump(dict(id=id,titulo=titulo,descripcion=desc+cola,comentario=com,giro=giro,etiquetas=list(etiquetas),voces=voces,musica=mus,miniatura=mini,
     fin=dict(pregunta="¿Qué prefieres,|A o B?",A=A,B=B,pie="",quien=quien,voz="¿Qué prefieres? ¿A, o be?",corto=1,tras=tras),lineas=lineas),open(f"/home/claude/canal/historias/{id}/guion.json","w"),ensure_ascii=False,indent=1)
S=1440
# ---------------- NO TE ACUESTES (¿qué haces si…?)
ja=lambda de,a,sub_y=1240,**p:d("jaqueca",p,de,a,sub_y=sub_y);co=lambda de,a,**p:d("corte",p,de,a);fu=lambda de,a,**p:d("fuera",p,de,a);ac=lambda de,a,**p:d("acostado",p,de,a)
H("no-te-acuestes","¿A todos en casa les duele la cabeza? No te acuestes","Qué hacer si a todos en casa les duele la cabeza a la vez: puede ser monóxido de carbono, un gas que no se ve ni se huele. Salgan todos a la calle, llamen desde fuera y no vuelvan a entrar hasta que los servicios de emergencia lo permitan.\n\nFuentes: Agencia de Protección Ambiental (EPA), Comisión de Seguridad de Productos (CPSC) y CDC de Estados Unidos; Instituto Nacional de Toxicología (Ministerio de Justicia de España).\nEn España, 112. En México, 911.",
 "¿Qué prefieres, A o B? A: entrar a buscarte. B: esperar a los bomberos. Lo que piden los servicios de emergencia es la B: no volver a entrar. Y vuelve al principio: cuenta las tazas.",
 "En la calle falta uno: quien mira el vídeo se fue a dormir; había cuatro tazas y tres personas",{"N":22,"M":24},dict(estilo="piano",semilla=113),
 dict(dibujo="jaqueca",p=dict(gas=.3),lineas=["NO TE","ACUESTES"],etiqueta="3:10",foco=[540,1010,1.12],brillo=1.45),
 "Entrar a buscarte","Esperar a los bomberos","nadia",[
 l("a","N","¿A todos en casa les duele la cabeza? No te acuestes.",ja((540,1000,1.0),(540,1060,1.09),gas=.25,sub_y=S),antes=.15,despues=.3,efectos=[["golpe",2.2]]),
 l("b","N","Puede que no vuelvas a despertar.",co((540,980,1.0),(400,900,1.3),gas=[[0,.35],[1.9,1]]),despues=.45,efectos=[["golpe",1.2]]),
 l("c","N","Todos creen que es gripe. Pero la gripe no llega a todos la misma noche.",[(0,ja((230,1000,1.7),(540,1000,1.5),gas=.4)),(1.9,ja((540,1000,1.25),(780,1030,1.55),gas=[[0,.4],[2,.8]]))],despues=.4),
 l("d","N","Es un gas. No se ve, y no huele. Sale de una estufa, de un calentador, de un brasero.",d("estufa",dict(gas=[[.9,1],[2.2,0]]),(540,1000,1.0),(540,1130,1.14)),despues=.4,efectos=[["crujido",.2]]),
 l("e","N","La pista: sales a la calle, y se te pasa.",co((860,1240,1.9),(960,1260,1.75),gas=.9,camas=["leo","madre",None],puerta=1,fuera=[["nadia",[[.5,905],[1.9,1060]]]]),despues=.4,efectos=[["pisa",.6]]),
 l("f","N","Salgan todos. Ahora. No busques de dónde viene.",co((560,1150,1.12),(700,1180,1.25),gas=1,camas=["leo",None,None],puerta=1,fuera=[["nadia",[[0,520],[1.9,1010]]],["tomas",[[.2,360],[2.1,860]]],["madre",[[.3,220],[2.3,700]]]]),despues=.35,efectos=[["corre",.2]]),
 l("g","N","Y llama desde la calle. Ciento doce en España. Nueve once en México.",d("numeros",dict(filas=[["112","España"],["911","México"]],n=[[1.55,0],[1.85,1],[3.1,1],[3.35,2]]),(540,900,1.0),(540,880,1.08),sub_y=S),sub="Y llama desde la calle. 112 en España. 911 en México.",despues=.35,efectos=[["tecla",1.65],["tecla",3.15]]),
 l("h","N","Nadie vuelve a entrar hasta que los bomberos lo digan.",fu((700,1120,1.15),(760,1100,1.3),bomb=1,mx=.8),despues=.45),
 l("i","N","Y ahora, cuéntalos. Uno. Dos. Tres.",fu((500,1080,1.0),(500,1080,1.08),n=[[.95,0],[1.1,1],[1.48,1],[1.63,2],[2.0,2],[2.15,3]],expr="fija"),despues=.5,efectos=[["tecla",.98],["tecla",1.5],["tecla",2.02]]),
 l("j","N","Falta uno.",fu((500,1080,1.05),(430,930,1.35),giran=1,vent=[[0,0],[.8,1]]),despues=.5,efectos=[["golpe",.3]]),
 l("k","N","Tú te fuiste a dormir.",[(0,co((400,900,1.5),(260,880,2.5),gas=1,camas=["leo",None,None],puerta=1)),(1.1,ac((540,820,1.05),(540,740,1.25),gas=1))],despues=.5),
 l("m","M","¡Despierta!",ac((540,720,1.3),(540,640,1.75),gas=.8,ojos=[[.45,0],[.5,1]],tira=[[.45,0],[.5,1],[.9,0]]),efectos=[["susto",.45]]),
 ],1.0,UTIL,("seguridad","quehacersi","suspense"))
# ---------------- LA AUDIOGUÍA (ficción)
ga=lambda de,a,**p:d("galeria",p,de,a);ob=lambda de,a,**p:d("obra",p,de,a);es=lambda de,a,**p:d("escucha",p,de,a)
H("la-audioguia","La audioguía del museo dijo mi nombre. Yo estaba sola","Se queda dormida en un museo y despierta con los auriculares puestos. La voz ya sabe cómo se llama. Historia completa.",
 "¿Qué prefieres, A o B? A: mirar atrás. B: quitarme los auriculares. Y vuelve al principio: ¿qué nombre hay debajo del marco vacío?",
 "Quien desobedece acaba en un cuadro, y quien obedece también: el marco vacío era para ella, y la voz le habla ya al siguiente, que eres tú",{"N":24,"G":12},dict(estilo="caja",semilla=118),
 dict(dibujo="escucha",p=dict(otro=.9,sonrisa=.8,expr="susto",ondas=0),lineas=["NO MIRES","ATRÁS"],etiqueta="3:10",foco=[560,860,1.05],brillo=1.45),
 "Mirar atrás","Quitarme los auriculares","nora",[
 l("a","N","La audioguía del museo acaba de decir mi nombre.",[(0,ga((620,960,.92),(700,960,1.05),nora=560,expr="fija",mx=.3)),(1.7,es((470,900,1.05),(440,890,1.18),expr="susto",mx=[[0,0],[.5,.6]]))],antes=.15,despues=.3,efectos=[["golpe",1.8]]),
 l("b","G","Nora. No mires atrás.",es((440,890,1.18),(430,880,1.34),expr="fija",mx=[[0,.6],[.8,0]]),tel=True,despues=.45,efectos=[["click",-.15]]),
 l("c","N","Son las tres y diez. Me quedé dormida, y han cerrado.",ga((300,960,.82),(820,960,.9),nora=[[0,420],[2.6,600]],anda=1,expr="susto",mx=.8),despues=.4,efectos=[["pisa",.2],["pisa",1.5]]),
 l("d","G","Obra número nueve. Julián. Se quitó los auriculares.",ob((540,900,1.0),(540,830,1.28),n=9,quien="Julián"),tel=True,despues=.4,efectos=[["golpe",1.6]]),
 l("e","G","Obra número diez. Elena. Miró atrás.",ob((540,900,1.0),(600,800,1.32),n=10,quien="Elena",otro=[[1.5,.15],[2.3,1]]),tel=True,despues=.45,efectos=[["susto",2.2]]),
 l("f","N","El marco once está vacío. Pero ya tiene mi nombre.",[(0,ob((540,960,1.0),(540,1000,1.06),n=11,quien="Nora",nombre=0)),(1.9,ob((540,1260,1.3),(540,1420,1.9),n=11,quien="Nora"))],despues=.4,efectos=[["golpe",2.3]]),
 l("g","G","Acércate, Nora. La pintura todavía está fresca.",[(0,ga((900,900,1.15),(1040,820,1.5),nora=[[0,760],[2.2,900]],espalda=True,anda=1,foco=1))],tel=True,despues=.4,efectos=[["pisa",.3],["pisa",1.6]]),
 l("h","N","No miro. No me los quito. Hago todo lo que dice.",es((460,900,1.05),(560,860,1.16),expr="susto",ondas=0,otro=[[1.3,0],[2.9,1]],sonrisa=[[2.6,0],[3.2,.8]]),despues=.7,efectos=[["crujido",1.4],["susto",2.8]]),
 l("i","G","Obra número once. Nora. Obedeció.",[(0,ob((540,900,1.25),(540,930,1.0),n=12,num="11",quien="Nora",gotea=1,my=.1))],tel=True,antes=.3,despues=.5,efectos=[["click",-.3],["golpe",1.9]]),
 l("j","G","Y ahora tú. No mires atrás.",[(0,ga((1050,1000,.95),(1050,900,1.12),dia=1,nora=None,once=12,visita=1050)),(1.15,ob((540,800,1.35),(540,690,2.0),n=12,num="11",quien="Nora",my=[[0,.6],[.4,0]]))],tel=True,efectos=[["golpe",1.15]]),
 ],1.1)
