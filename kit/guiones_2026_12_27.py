"""Guiones del 27-12-2026: El taxi, Los pasos (parte 1) y El cartel (parte 1). python3 kit/guiones_2026_12_27.py"""
import json
F=" Historia de ficción. Imágenes creadas por ordenador y voz sintética. Voces: Supertonic 3."
def d(n,p=None,de=(540,960,1.0),a=None,**k):
    o={"dibujo":n,"p":p or {},"de":list(de),"a":list(a or (de[0],de[1],de[2]*1.07))};o.update(k);return o
def mv(z=(1.0,1.05),**m):return {"movil":m,"zoom":list(z)}
def l(id,v,t,p=None,**k):
    o=dict(id=id,voz=v,texto=t,**k)
    if isinstance(p,list):o["planos"]=[list(q) for q in p]
    elif p:o["plano"]=p
    return o
def H(id,titulo,desc,com,giro,voces,mus,mini,A,B,pie,quien,lineas):
    json.dump(dict(id=id,titulo=titulo,descripcion=desc+F,comentario=com,giro=giro,etiquetas=["terror","historiasdeterror","suspense"],voces=voces,musica=mus,miniatura=mini,
     fin=dict(pregunta="¿Qué prefieres,|A o B?",A=A,B=B,pie=pie,quien=quien,voz="¿Qué prefieres? ¿A, o be?",seg=2.8,tras=.45),lineas=lineas),open(f"/home/claude/canal/historias/{id}/guion.json","w"),ensure_ascii=False,indent=1)
pr=lambda q,e="susto",de=(540,900,1.0),a=(540,870,1.2),**k:d("primer",dict(quien=q,expr=e,calida=0,**k),de,a)
# ---------------- EL TAXI (suelta)
H("el-taxi","El taxista ya sabía mi dirección. Yo no se la había dicho","Coge un taxi de madrugada. El conductor ya lo ha llevado a casa esa misma noche.",
 "¿Qué prefieres, A o B? A: bajarme y subir a casa. B: quedarme en el taxi. Y vuelve al principio: ¿viste lo que había en el asiento, a su lado?",
 "El taxista ya había llevado a casa a otro igual que él, que le pidió no traer al siguiente",{"N":9,"C":12},dict(estilo="pulso",semilla=31),
 dict(dibujo="retro",p={},lineas=["YA TE HE","LLEVADO"],etiqueta="3:10 · TAXI",foco=[540,860,1.12],brillo=1.35),
 "Bajarme y subir a casa","Quedarme en el taxi","","viajero",[
 l("a","N","Cogí un taxi de madrugada. Y el conductor ya sabía mi dirección.",[(0,d("taxi",{},(540,960,1.06),(540,930,1.2))),(1.75,d("retro",{},(540,800,1.0),(540,740,1.2)))],despues=.35,efectos=[["golpe",2.9]]),
 l("b","N","Yo no se la había dicho.",pr("viajero","fija",mx=[[0,0],[1,.6]]),despues=.4),
 l("c","C","Calle del Olmo, once. ¿Verdad?",d("retro",dict(mx=[[0,0],[1.4,-.5]]),(540,740,1.15),(540,720,1.32)),despues=.5),
 l("d","N","Le pregunté cómo lo sabía.",d("taxi",dict(mira_c=-.4),(470,900,1.25),(420,880,1.45)),despues=.35),
 l("e","C","Porque a usted ya le he llevado esta noche.",d("retro",dict(expr="fija"),(540,730,1.2),(540,710,1.5)),despues=.6,efectos=[["susto",2.0]]),
 l("f","N","Abrí el móvil. Había un viaje a mi nombre.",[(0,d("taxi",dict(expr="susto",movil=1,baja=.8),(430,930,1.4),(400,960,1.7))),(1.3,mv((1.0,1.06),v="lock",nombre="Taxi",h="3:10",d="martes, 29 de diciembre",p="Viaje terminado a las 2:10",entra=.1))],despues=.2,efectos=[["mensaje",1.4]]),
 l("g","N","Había terminado una hora antes.",mv((1.06,1.14),v="lock",nombre="Taxi",h="3:10",d="martes, 29 de diciembre",p="Viaje terminado a las 2:10",entra=-2),despues=.5,efectos=[["golpe",.3]]),
 l("h","C","Iba usted muy callado. Con esa misma bufanda.",[(0,d("retro",dict(mx=-.3),(540,730,1.2),(540,720,1.32))),(1.6,d("primer",dict(quien="viajero",expr="susto",calida=0,my=[[.3,0],[1.0,1]]),(540,960,1.0),(540,1140,1.45)))],despues=.6),
 l("i","N","Llegamos a mi calle. Mi ventana tenía la luz encendida.",[(0,d("calle",dict(luzv=[[1.6,0],[1.9,1]]),(540,1050,1.05),(560,900,1.25)))],despues=.35,efectos=[["click",1.7]]),
 l("j","N","Y había alguien dentro. Con mi bufanda.",d("calle",dict(luzv=1,otro=[[.5,0],[1.2,1]],mano=[[1.9,0],[3.0,1]]),(570,720,1.7),(585,690,2.9)),despues=.7,efectos=[["susto",1.0]]),
 l("k","C","Al bajar, me pidió una cosa.",d("taxi",dict(expr="susto",mira_c=-.5,mira=.9),(700,960,1.25),(760,930,1.5)),despues=.45),
 l("m","C","Me dijo: si luego se sube otro igual que yo, no lo traiga.",d("retro",dict(expr="fija"),(540,730,1.25),(540,705,1.75)),despues=.45),
 l("n","N","Y el taxi cerró los seguros.",[(0,pr("viajero","susto",(540,880,1.1),(540,860,1.35),mx=[[0,-.7],[.8,.8],[1.6,-.7]]))],despues=.6,efectos=[["click",1.35],["click",1.45],["golpe",1.5]]),
])
# ---------------- LOS PASOS (votada, parte 1)
H("los-pasos-1","Mi vecina dice que corro de madrugada. Tengo la pierna rota | Parte 1","No se ha levantado del sofá en tres semanas. Pero alguien corre por su casa cada noche.",
 "¿Qué prefieres, A o B? A: mirar debajo del sofá. B: llamar a mi vecina. La opción más votada será la parte 2. Y mira otra vez el sofá del principio.",
 "Las huellas en la harina acaban debajo del sofá donde duerme",{"N":11,"V":24},dict(estilo="caja",semilla=41),
 dict(dibujo="bajo",p=dict(ojos=1),lineas=["NO ERAN","MIS PASOS"],etiqueta="PARTE 1",foco=[560,1000,1.05],brillo=1.0),
 "Mirar debajo del sofá","Llamar a mi vecina","Seguimos con la más votada","pata",[
 l("a","N","Mi vecina dice que corro por casa de madrugada. Tengo la pierna rota.",[(0,d("rellano",dict(expr="normal",manos=[[0,.2],[.8,1]]),(620,960,1.15),(560,960,1.05))),(2.3,d("sala",dict(bajo=[[.7,0],[1.0,1]],luz=.7),(560,960,1.05),(680,1040,1.5)))],despues=.4,efectos=[["golpe",3.3]]),
 l("b","N","Llevo tres semanas durmiendo en el sofá.",d("sala",dict(baja=.7,luz=.7),(600,960,1.35),(580,940,1.2)),despues=.4),
 l("c","V","Anoche, otra vez. A las tres y diez. De una punta a la otra.",[(0,pr("vecina","normal",(540,930,1.0),(540,900,1.12),mx=-.4)),(2.4,d("rellano",dict(manos=1),(640,950,1.2),(640,940,1.3)))],despues=.35),
 l("d","N","Le señalé la pierna. Y se quedó blanca.",[(0,d("rellano",dict(expr="normal",baja_v=[[.6,0],[1.1,1]]),(400,1250,1.6),(400,1290,1.8))),(1.5,pr("vecina","susto",(540,900,1.05),(540,870,1.2),my=[[0,1],[.9,0]]))],despues=.5),
 l("e","V","Entonces, ¿quién baja cada mañana a pedirme perdón?",[(0,pr("vecina","fija",(540,890,1.15),(540,860,1.35))),(2.2,pr("pata","susto",(540,890,1.05),(540,870,1.2)))],despues=.8,efectos=[["susto",2.4]]),
 l("e2","N","Yo no había bajado ni una sola vez.",d("rellano",dict(expr="susto",expr_v="susto",manos=.3),(540,960,1.1),(480,940,1.3)),despues=.5),
 l("f","N","Esa noche, llené el pasillo de harina. Y apagué la luz.",d("harina",{},(540,1000,1.0),(540,900,1.2)),despues=.4),
 l("g","N","A las tres y diez, alguien corrió.",[(0,d("sala",dict(luz=.12,harina=1,expr="fija",mira=-.9),(480,960,1.15),(330,900,1.5)))],despues=2.0,efectos=[["corre",1.75]]),
 l("h","N","Encendí la luz. Había huellas.",[(0,d("harina",dict(luz=[[.55,0],[.75,1]],n=[[.55,0],[2.6,10]]),(540,800,1.35),(540,1000,1.0)))],despues=.5,efectos=[["click",.6],["golpe",1.4]]),
 l("i","N","Venían hacia mí. Y no volvían.",[(0,d("harina",dict(luz=1,n=10),(540,900,1.05),(540,1150,1.35))),(1.35,pr("pata","susto",(540,880,1.1),(540,860,1.3),my=[[.3,0],[1.1,1]]))],despues=.5),
 l("j","N","Acababan debajo de mi sofá.",d("bajo",dict(n=[[0,2],[1.6,7]]),(540,1150,1.0),(560,900,1.45)),despues=1.0,efectos=[["susto",1.3],["crujido",1.9]]),
])
# ---------------- EL CARTEL (votada, parte 1)
tl=lambda s,z=(1.0,1.08):mv(z,v="call",nombre="Número del cartel",ck="3:11",desde=s)
H("el-cartel-1","Hay un cartel de desaparecida en mi portal. La de la foto soy yo | Parte 1","Llama al número del cartel para decir que está bien. Y le contestan que ese cartel no debería estar ahí todavía.",
 "¿Qué prefieres, A o B? A: contestar la llamada. B: tirar el abrigo y huir. La opción más votada será la parte 2. Y vuelve al principio: ¿quién estaba detrás del cristal?",
 "El cartel no se ponía hasta mañana, y el abrigo rojo la espera en su puerta",{"N":24,"P":9},dict(estilo="piano",semilla=51),
 dict(dibujo="cartel",p=dict(y=110),lineas=["ESA SOY YO"],etiqueta="PARTE 1",foco=[540,860,1.02],brillo=1.0),
 "Contestar la llamada","Tirar el abrigo y huir","Seguimos con la más votada","lara",[
 l("a","N","En mi portal hay un cartel de desaparecida. La de la foto soy yo.",[(0,d("portal",dict(otro=[[1.6,1],[2.2,0]]),(560,900,1.05),(560,860,1.2))),(2.5,d("cartel",{},(540,1050,1.05),(540,1075,1.2),sub_y=1440))],despues=.4,efectos=[["golpe",2.7]]),
 l("b","N","Decía: vista por última vez, con un abrigo rojo.",d("cartel",{},(540,1075,1.2),(540,1095,1.32),sub_y=1440),despues=.4),
 l("c","N","Yo no tengo ningún abrigo rojo.",pr("lara","fija",(540,930,1.0),(540,900,1.12)),despues=.4),
 l("e","N","Llamé al número. Contestó un hombre.",[(0,d("portal",dict(telefono=1,expr="normal"),(400,900,1.3),(370,880,1.45))),(1.3,tl(0))],despues=.35,efectos=[["tono",.9]]),
 l("f","P","¿La ha encontrado?",tl(2),tel=True,despues=.35),
 l("g","N","Soy yo. Estoy bien. Estoy delante del cartel.",d("portal",dict(telefono=1,expr="normal"),(420,880,1.4),(440,860,1.55)),despues=.7),
 l("h","P","Qué raro.",tl(9),tel=True,despues=.6),
 l("i","P","Ese cartel no se pone hasta mañana.",[(0,tl(11,(1.05,1.12))),(1.2,pr("lara","susto",(540,890,1.05),(540,860,1.3)))],tel=True,despues=.7,efectos=[["susto",1.5]]),
 l("j","N","Colgué, y subí corriendo a casa.",d("portal",dict(expr="susto",mira=-.8),(330,900,1.45),(250,860,1.7)),despues=.9,efectos=[["corre",1.2]]),
 l("k","N","En mi puerta había una caja. Dentro, un abrigo rojo. De mi talla.",[(0,d("caja",dict(lara=1,expr="fija"),(480,960,1.05),(520,1000,1.15))),(1.75,d("caja",dict(lara=1,abre=[[.1,0],[.7,1]]),(500,1080,1.35),(540,1110,1.7)))],despues=.5,efectos=[["crujido",1.6],["golpe",2.4]]),
 l("m","N","Y en el bolsillo, empezó a sonar un móvil.",d("abrigo",dict(suena=[[1.0,0],[1.3,1]]),(540,900,1.0),(660,960,1.6)),despues=1.3,efectos=[["vibra",1.2],["vibra",1.8],["vibra",2.9],["vibra",3.5]]),
])
