"""Primeros guiones con el plan viral (29-12-2026): El perro, El plástico, Los mismos pasos y La voz de tu madre. python3 kit/guiones_2026_12_29b.py
Cada uno cabe entero en un Short, empieza por lo imposible o lo peligroso y acaba con la tarjeta corta (corto=1)."""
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
TRAS={"el-perro":.8,"el-plastico":1.0,"los-mismos-pasos":1.35,"la-voz-de-tu-madre":.9}   # segundos entre la última frase y la tarjeta (con corto=1 no cuenta el «despues»)
def H(id,titulo,desc,com,giro,voces,mus,mini,A,B,quien,lineas,cola=FIC,etiquetas=("terror","historiasdeterror","suspense")):
    tras=TRAS[id]
    os.makedirs(f"/home/claude/canal/historias/{id}",exist_ok=True)
    json.dump(dict(id=id,titulo=titulo,descripcion=desc+cola,comentario=com,giro=giro,etiquetas=list(etiquetas),voces=voces,musica=mus,miniatura=mini,
     fin=dict(pregunta="¿Qué prefieres,|A o B?",A=A,B=B,pie="",quien=quien,voz="¿Qué prefieres? ¿A, o be?",corto=1,tras=tras),lineas=lineas),open(f"/home/claude/canal/historias/{id}/guion.json","w"),ensure_ascii=False,indent=1)
pr=lambda q,e="susto",de=(540,900,1.0),a=(540,870,1.2),**k:d("primer",dict(quien=q,expr=e,calida=0,**k),de,a)
mv=lambda z=(1,1.06),**k:{"movil":k,"zoom":list(z)}
S=1440
# ---------------- EL PERRO (ficción)
en=lambda de,a,**p:d("entrada",p,de,a)
ch=lambda *ms:mv((1,1.015),v="ch2",nombre="Casero",ck="3:24",st="en línea",ms=list(ms))
P1=dict(de="me",t="Hay un perro negro en mi casa. Collar rojo. ¿Es tuyo?",h="3:23")
H("el-perro","Mi perro lleva una hora gruñendo. Yo no tengo perro","Aparece un perro en su casa a las 3:10, con todo cerrado por dentro. En el collar pone su dirección. Historia completa.",
 "¿Qué prefieres, A o B? A: quedarme con Bruno. B: salir corriendo. Y vuelve al principio: mira bien el espejo.",
 "El perro murió hace seis años cuidando esa casa; no gruñe a la puerta, gruñe a lo que el espejo enseña detrás de ella",{"N":24},dict(estilo="pulso",semilla=94),
 dict(dibujo="perrop",p=dict(dientes=.8),lineas=["YO NO TENGO","PERRO"],etiqueta="3:10",foco=[540,860,1.05],brillo=1.45),
 "Quedarme con Bruno","Salir corriendo","vera",[
 l("a","N","Mi perro lleva una hora gruñéndole a la puerta.",en((540,1000,1.0),(570,1010,1.15),ojos=.42),antes=.3,despues=.3,efectos=[["grune",-.3]]),
 l("b","N","Yo no tengo perro.",pr("vera","fija",(540,890,1.02),(540,870,1.16)),despues=.5,efectos=[["golpe",.12]]),
 l("c","N","Apareció a las tres y diez. Con todo cerrado por dentro.",[(0,d("perrop",dict(mx=[[0,-.5],[.8,.1]]),(540,900,1.0),(540,850,1.13))),(1.95,en((870,770,1.9),(880,750,2.3),ojos=.42))],despues=.35,efectos=[["grune",.1],["llaves",2.3]]),
 l("d","N","En el collar pone Bruno. Y mi dirección.",d("chapa",dict(n=[[1.75,1],[2.1,2]],dedo=[[0,.2],[.5,1]]),(540,900,1.0),(540,960,1.22),sub_y=S),despues=.4,efectos=[["golpe",1.9]]),
 l("e","N","Le escribo a mi casero.",ch(dict(P1,en=.1),dict(esc=1,en=.9)),despues=.35,efectos=[["tecla",.1],["tecla",.25]]),
 l("f","N","Y me contesta: Bruno murió hace seis años. Cuidando esa casa.",ch(P1,dict(de="ot",t="¿Bruno?",h="3:24"),dict(de="ot",t="Murió hace seis años.",h="3:24",en=1.15),dict(de="ot",t="Cuidando esa casa.",h="3:24",en=2.9)),despues=.5,efectos=[["mensaje",.05],["mensaje",1.15],["mensaje",2.9]]),
 l("g","N","Vuelvo a mirarlo. Y entonces lo entiendo.",[(0,pr("vera","fija",(540,890,1.05),(540,870,1.14),my=[[0,.2],[.6,.9]])),(1.25,d("perrop",dict(mx=[[0,.1],[.7,.8]],my=[[0,0],[.7,-.9]],dientes=.25),(540,880,1.05),(540,820,1.25)))],despues=.35,efectos=[["grune",1.0]]),
 l("h","N","No mira la puerta. Mira el espejo.",[(0,en((540,1000,1.0),(610,930,1.22),ojos=.42)),(1.15,d("espejo",dict(otro=0,expr="fija",mx=[[0,0],[1.2,.8]]),(540,900,1.0),(560,820,1.12)))],despues=.35,efectos=[["golpe",1.2]]),
 l("i","N","Mira lo que hay detrás de mí.",d("espejo",dict(otro=[[.55,0],[1.3,1]],cerca=[[1.2,0],[2.6,.55]],expr="susto",mx=.8),(560,820,1.12),(610,760,1.32)),despues=.8,efectos=[["susto",.95]]),
 l("j","N","Y Bruno se pone delante de mí.",[(0,en((560,1010,1.0),(560,1010,1.12),fig=1,expr="susto",x=[[0,170],[.7,340]],boca=[[.6,0],[1.0,1]],sonrisa=.5)),(1.35,d("perrop",dict(dientes=[[0,.3],[.45,1]],my=-.3,mx=.5),(540,900,1.05),(540,880,1.35)))],despues=.7,efectos=[["grune",.0],["grune",1.4]]),
])
# ---------------- EL PLÁSTICO EN LA PUERTA (¿qué haces si…?)
re_=lambda de,a,**p:d("rendija",p,de,a);de_=lambda de,a,**p:d("desc",p,de,a)
H("el-plastico","Si encuentras este plástico en tu puerta, no lo quites","Así comprueban algunos ladrones si una casa está vacía. Esto es lo que pide hacer la Policía si lo encuentras.\n\nFuentes: Policía Nacional y Ministerio del Interior (notas del 30 de junio de 2022 y del 17 de agosto de 2026).\nEn España, 091 o 112. En México, 911.",
 "¿Qué prefieres, A o B? A: llamar a la policía. B: llamar a esa puerta. Y vuelve atrás: mira de dónde sale el lunes.",
 "Todas las puertas del rellano tienen la marca menos una: la de quien las pone",{"N":12},dict(estilo="piano",semilla=97),
 dict(dibujo="rendija",p=dict(),lineas=["NO LO","QUITES"],etiqueta="MIRA TU PUERTA",foco=[470,860,1.35],brillo=1.35),
 "Llamar a la policía","Llamar a esa puerta","hugo",[
 l("a","N","Si encuentras este plástico en tu puerta, no lo quites.",re_((560,900,1.02),(500,830,1.28),tuya=[[1.3,0],[2.1,.8],[2.5,.8],[3.0,.55]]),antes=.12,despues=.35,efectos=[["golpe",.1]]),
 l("b","N","Alguien lo ha puesto ahí. Quiere saber si estás en casa.",[(0,re_((500,830,1.05),(470,800,1.22),mano=[[0,0],[.7,1],[1.3,1],[1.9,0]],pon=[[.5,0],[.9,1]])),(1.75,de_((90,960,1.05),(120,940,1.25),fig=60,linterna=[[0,0],[.3,1]]))],despues=.4,efectos=[["pisa",-.1],["plic",.9]]),
 l("c","N","Si abres, el plástico se cae.",re_((500,880,1.05),(500,960,1.12),abre=[[.5,0],[1.3,.7]],cae=[[.75,0],[1.6,1]]),despues=.35,efectos=[["crujido",.35],["plic",1.55]]),
 l("d","N","Y si dos días después sigue ahí, la casa está vacía.",[(0,de_((900,960,.86),(700,960,.92),dia="LUNES",dx=800,fig=[[0,1130],[1.4,640]],brazo=0,abre=.55,mf=-.9)),(1.5,de_((90,960,1.05),(130,960,1.32),dia="MIÉRCOLES",dx=130,fig=60,linterna=[[.3,0],[.5,1]],brilla=[[1.0,2],[1.4,3]]))],despues=.4,efectos=[["pisa",.1],["click",1.95],["golpe",2.6]]),
 l("e","N","La policía los llama testigos.",re_((560,860,1.05),(600,800,1.2),tag="TESTIGO",tagal=[[1.1,0],[1.3,1]]),despues=.4,efectos=[["golpe",1.2]]),
 l("f","N","No toques nada. Y llama.",re_((500,830,1.2),(480,800,1.32),tuya=[[0,.8],[.7,0]]),despues=.15),
 l("g","N","Cero noventa y uno en España. Nueve once en México.",d("numeros",dict(filas=[["091","España"],["911","México"]],n=[[-.1,0],[.2,1],[1.85,1],[2.15,2]]),(540,900,1.0),(540,880,1.08),sub_y=S),sub="091 en España. 911 en México.",despues=.35,efectos=[["tecla",.1],["tecla",2.0]]),
 l("h","N","Y ahora, mira las puertas de tus vecinos.",de_((-560,960,1.0),(420,960,1.0),brilla=[[.3,0],[2.4,4]]),despues=.3,efectos=[["tecla",.5],["tecla",1.1],["tecla",1.7],["tecla",2.3]]),
 l("i","N","Todas lo tienen.",de_((260,960,.80),(330,960,.86),brilla=4),despues=.45,efectos=[["golpe",.2]]),
 l("j","N","Todas… menos una.",de_((980,960,1.02),(1350,860,1.55),brilla=4,abre=[[.7,0],[1.45,1]],ojos=[[1.15,0],[1.55,1]],sonrisa=[[1.75,0],[2.2,.8]]),despues=1.2,efectos=[["crujido",.65],["susto",1.35]]),
],UTIL,("seguridad","terror","suspense"))
# ---------------- LOS MISMOS PASOS (¿qué haces si…?)
ac=lambda de,a,**p:d("acera",p,de,a);ti=lambda de,a,**p:d("tienda",p,de,a)
H("los-mismos-pasos","Llevas tres calles oyendo los mismos pasos. No vayas a casa","Qué hacer si crees que alguien te sigue andando, paso a paso.\n\nFuentes: ProtectUK y Policía de Irlanda del Norte (qué hacer si te siguen), Policía Montada de Canadá, Universidad de Kent (no ir a casa) y Policía Nacional (llamar a emergencias con cinco toques, 2023).\nMira hoy en los ajustes de tu teléfono si la llamada de emergencia con el botón está activada. En España, 112. En México, 911.",
 "¿Qué prefieres, A o B? A: quedarme en la tienda. B: salir corriendo. Y vuelve atrás: mira bien la nevera.",
 "Quien la seguía ya no está en la calle: ha entrado con ella",{"N":9,"T":11},dict(estilo="pulso",semilla=101),
 dict(dibujo="acera",p=dict(d=.75,el=770,yo=360,expr="susto"),lineas=["NO VAYAS","A TU CASA"],etiqueta="TE SIGUEN",foco=[540,980,1.1],brillo=1.5),
 "Quedarme en la tienda","Salir corriendo","irene",[
 l("a","N","Llevas tres calles oyendo los mismos pasos.",ac((540,960,1.0),(520,1000,1.16),d=[[0,.05],[2.6,.22]],el=650,yo=380,mx=[[1.0,.2],[1.6,1]]),antes=.15,despues=.35,efectos=[["dospasos",-.1]]),
 l("b","N","No corras a tu casa. Le enseñas dónde vives.",[(0,pr("irene","susto",(540,890,1.03),(540,870,1.15),mx=[[0,0],[.5,1]])),(1.45,d("mira",dict(fig=[[.2,0],[.7,1]]),(540,1000,1.0),(520,900,1.14)))],despues=.35,efectos=[["golpe",1.7]]),
 l("c","N","Cruza la calle. Y vuelve a cruzar.",ac((540,980,1.02),(540,1000,1.08),cebra=1,d=.32,yo=[[0,330],[1.0,770],[1.45,770],[2.4,330]],el=[[.55,330],[1.5,770],[1.9,770],[2.9,480]],expr="susto",mx=[[0,-.6],[1.2,.6],[1.6,-.8]]),despues=.35,efectos=[["dospasos",0]]),
 l("d","N","Si él también cruza, no es casualidad.",ac((540,1000,1.05),(560,960,1.3),cebra=1,d=[[0,.35],[2.2,.62]],el=[[0,520],[1.0,720]],yo=350,expr="susto",mx=.9),despues=.4,efectos=[["golpe",1.3]]),
 l("e","N","Ve donde haya luz y gente. Entra, y dilo: me están siguiendo.",[(0,d("fachada",dict(x=[[0,420],[1.7,790]],el=[[0,60],[1.7,300]],d=.15),(540,1000,1.0),(640,1000,1.14))),(1.75,ti((560,980,1.05),(600,960,1.18),refl=.22,x=[[0,560],[.4,500]],senala=[[1.0,0],[1.4,1]]))],despues=.4,efectos=[["timbre",1.7]]),
 l("f","N","Y llama. Ciento doce en España. Nueve once en México.",d("numeros",dict(filas=[["112","España"],["911","México"]],n=[[.05,0],[.35,1],[2.1,1],[2.4,2]]),(540,900,1.0),(540,880,1.08),sub_y=S),sub="Y llama. 112 en España. 911 en México.",despues=.35,efectos=[["tecla",.3],["tecla",2.3]]),
 l("g","N","En muchos teléfonos, cinco toques al botón de encendido llaman solos.",d("boton",dict(n=[[1.0,0],[3.1,5]]),(540,900,1.0),(560,820,1.12),sub_y=S),despues=.4,efectos=[["click",1.1],["click",1.5],["click",1.9],["click",2.35],["click",2.8]]),
 l("h","N","Miras a la calle. Ya no hay nadie.",[(0,ti((640,980,1.15),(660,960,1.25),refl=.35,mx=[[0,.8],[.5,-.2]],expr="fija")),(.85,ti((600,900,1.6),(596,880,2.1),refl=.5,ella=0))],despues=.55),
 l("i","T","¿Quién? ¿El que ha entrado contigo?",[(0,ti((800,960,1.7),(790,940,1.85),refl=.6,mt=[[0,-.6],[.5,-1]],expr_t="fija",ella=0)),(.70,ti((330,900,1.55),(260,870,1.95),refl=[[0,.6],[.35,1]],sonrisa=[[.5,0],[.8,.7]],expr="fija",mx=-.9)),(1.55,d("tras",dict(quien="irene",expr="susto",otro=[[0,.25],[.22,1]],sonrisa=[[.45,0],[.85,.85]],mx=[[0,0],[.4,1]]),(540,900,1.0),(600,820,1.22)))],efectos=[["golpe",.7],["susto",1.55]]),
],UTIL,("seguridad","terror","suspense"))
# ---------------- LA VOZ DE TU MADRE (¿qué haces si…?)
sa=lambda de,a,**p:d("salita",p,de,a);ma=lambda de,a,**p:d("mascara",p,de,a)
H("la-voz-de-tu-madre","Te llama tu madre llorando. Está sentada a tu lado","La estafa de la voz clonada: cómo reconocerla y qué hacer.\n\nFuentes: INCIBE (caso real publicado el 17 de febrero de 2026), Comisión Federal de Comercio de Estados Unidos y Banco de España.\nSi te pasa: en España, 017 (INCIBE, gratis). En México, 088 (Guardia Nacional).",
 "¿Qué prefieres, A o B? A: colgar enseguida. B: seguirle el juego. Y mándaselo a tu madre: mañana la pueden llamar a ella.",
 "La siguiente llamada es para la madre, con la voz del hijo",{"N":11,"M":24,"T":9},dict(estilo="caja",semilla=106),
 dict(dibujo="mascara",p=dict(m=1),lineas=["NO ES","TU MADRE"],etiqueta="3:10",foco=[540,840,1.08],brillo=1.35),
 "Colgar enseguida","Seguirle el juego","dani",[
 l("a","M","Hijo… soy yo. Ayúdame.",[(0,sa((775,885,2.15),(785,880,2.3),expr="susto",mira=.35)),(1.0,mv((1.0,1.05),v="call",nombre="Número desconocido",ck="3:10",desde=1))],tel=True,tiembla=1,antes=.12,despues=.3),
 l("b","N","Es la voz de tu madre. Llorando.",sa((800,900,1.75),(780,900,1.6),expr="susto",mira=.2),despues=.35),
 l("c","N","Y tu madre está sentada a tu lado.",sa((760,900,1.55),(520,940,1.12),expr="susto",mira=[[.7,.2],[1.2,-.9]],mira_m=[[1.4,0],[1.9,.8]]),despues=.6,efectos=[["golpe",1.35]]),
 l("d","N","No es ella. Es una máquina que le ha copiado la voz.",ma((540,860,1.12),(540,900,1.0),m=[[1.2,1],[2.2,0]]),despues=.4,efectos=[["susto",1.7]]),
 l("e","N","Le basta con un audio corto.",mv((1,1.08),v="ch2",nombre="Mamá",ck="19:42",st="en línea",ms=[dict(de="ot",t="Hijo, compra pan",h="19:40"),dict(audio="0:08",suena=[.2,0,1])]),despues=.35,efectos=[["mensaje",.05]]),
 l("f","M","He tenido un accidente. Necesito dinero. No se lo digas a nadie.",[(0,ma((540,880,1.0),(540,850,1.25),m=1))],tel=True,tiembla=1,robot=1,despues=.3),
 l("g","N","Prisa, dinero y secreto. Eso la delata.",d("avisos",dict(n=[[0,0],[.25,1],[.6,1],[.85,2],[1.2,2],[1.45,3]]),(540,860,1.0),(540,840,1.08)),despues=.35,efectos=[["click",.2],["click",.8],["click",1.4]]),
 l("h","N","Cuelga. Y llama tú, a su número de siempre.",[(0,pr("dani","fija",(540,890,1.05),(540,870,1.15),mx=[[0,.6],[.5,-.2]])),(1.0,mv((1,1.08),v="call",nombre="Mamá",ck="3:12"))],despues=.35,efectos=[["click",.15],["tono",1.5]]),
 l("i","N","Y hoy mismo, acuerda con ella una palabra secreta.",d("susurro",dict(n=[[1.4,0],[2.8,6]]),(540,960,1.0),(540,900,1.08)),despues=.4,efectos=[["tecla",1.6],["tecla",1.85],["tecla",2.1],["tecla",2.35],["tecla",2.6]]),
 l("j","N","Porque mañana llamarán a tu madre.",[(0,sa((420,930,1.35),(360,920,1.6),tel="",expr="normal",mira=-.4)),(1.75,sa((380,900,1.75),(400,900,1.85),tel="ella",expr="fija",mira=-.9,mira_m=.1))],despues=.45,efectos=[["ring",.55]]),
 l("k","T","Mamá… soy yo. Ayúdame.",sa((420,900,1.7),(690,880,1.85),tel="ella",expr="susto",mira=-.9,mira_m=[[.8,0],[1.4,.9]]),tel=True,tiembla=1,despues=.9,efectos=[["golpe",.9]]),
],UTIL,("seguridad","terror","suspense"))
