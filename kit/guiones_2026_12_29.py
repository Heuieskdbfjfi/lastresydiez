"""Guiones del 29-12-2026: El móvil del mar, Las dos cartas (1 y 2) y El ascensor. python3 kit/guiones_2026_12_29.py"""
import json
F=" Historia de ficción. Imágenes creadas por ordenador y voz sintética. Voces: Supertonic 3."
def d(n,p=None,de=(540,960,1.0),a=None,**k):
    o={"dibujo":n,"p":p or {},"de":list(de),"a":list(a or (de[0],de[1],de[2]*1.07))};o.update(k);return o
def l(id,v,t,p=None,**k):
    o=dict(id=id,voz=v,texto=t,**k)
    if isinstance(p,list):o["planos"]=[list(q) for q in p]
    elif p:o["plano"]=p
    return o
def H(id,titulo,desc,com,giro,voces,mus,mini,A,B,pie,quien,lineas):
    json.dump(dict(id=id,titulo=titulo,descripcion=desc+F,comentario=com,giro=giro,etiquetas=["terror","historiasdeterror","suspense"],voces=voces,musica=mus,miniatura=mini,
     fin=dict(pregunta="¿Qué prefieres,|A o B?",A=A,B=B,pie=pie,quien=quien,voz="¿Qué prefieres? ¿A, o be?",seg=2.8,tras=.45),lineas=lineas),open(f"/home/claude/canal/historias/{id}/guion.json","w"),ensure_ascii=False,indent=1)
pr=lambda q,e="susto",de=(540,900,1.0),a=(540,870,1.2),**k:d("primer",dict(quien=q,expr=e,calida=0,**k),de,a)
S=1440
# ---------------- EL MÓVIL DEL MAR (suelta)
mp=lambda u,de,a,**k:d("mapa",dict(u=u,**k),de,a,sub_y=S)
H("el-movil-del-mar","Se me cayó el móvil al mar hace un año. Esta noche viene hacia mi casa","Un móvil perdido en el fondo del mar vuelve a aparecer en el mapa. Y se mueve, andando, hacia su dueño.",
 "¿Qué prefieres, A o B? A: abrir y cumplir mi palabra. B: hacer como que no estoy. Y vuelve al principio: mira bien la foto de la pared.",
 "Quien trae el móvil es quien lo salvó de ahogarse, y viene a cobrar «te debo la vida»",{"N":9,"V":12},dict(estilo="pulso",semilla=61),
 dict(dibujo="mirilla",p=dict(cerca=.45),lineas=["ME DEBES","LA VIDA"],etiqueta="3:10",foco=[560,860,1.12],brillo=1.45),
 "Abrir y cumplir mi palabra","Hacer como que no estoy","","marino",[
 l("a","N","Hace un año se me cayó el móvil al mar. Esta noche se ha encendido.",[(0,d("cuarto",dict(baja=.2,mira=.2),(560,900,1.0),(580,870,1.12))),(2.1,mp([[0,0],[1,0]],(300,1000,1.25),(260,1060,1.5)))],despues=.35,efectos=[["ola",.2],["mensaje",2.5]]),
 l("b","N","En el mapa, el punto salía del agua.",mp([[.4,0],[2.0,.18]],(330,1060,1.35),(380,1010,1.35),rojo=1,estado="Conectado ahora"),despues=.4),
 l("c","N","Y venía hacia mi casa. Andando.",[(0,mp([[0,.18],[2.4,.62]],(520,840,1.1),(560,800,1.15),rojo=1,estado="En movimiento · a pie")),(1.45,pr("marino","fija",my=[[0,1],[.6,.2]]))],despues=.45,efectos=[["golpe",1.5]]),
 l("d","N","A las tres y diez, entró en mi calle.",mp([[0,.62],[1.8,.93]],(540,900,1.0),(570,800,1.14),rojo=1,estado="A 40 metros de ti"),despues=.35),
 l("e","N","Me asomé. No había nadie. Solo pisadas mojadas.",d("pisadas",dict(n=[[1.6,0],[3.4,12]]),(540,960,1.0),(500,900,1.1)),despues=.3,efectos=[["gota",1.9],["gota",2.4],["gota",2.9],["gota",3.3]]),
 l("f","N","Y llegaban hasta mi portal.",d("pisadas",dict(n=12,luzp=[[1.0,0],[1.15,1]]),(520,800,1.2),(540,420,1.75)),despues=.5,efectos=[["click",1.05],["crujido",1.3]]),
 l("g","N","Llamé a mi propio número. Y sonó detrás de mi puerta.",[(0,d("cuarto",dict(expr="susto",baja=.8),(560,960,1.35),(550,940,1.5))),(1.75,d("puerta",dict(cadena=0,sombra=[[.4,0],[.9,1]]),(540,900,1.05),(540,1150,1.35)))],despues=.7,efectos=[["tono",.5],["vibra",1.9],["vibra",2.6],["vibra",3.3]]),
 l("h","V","Se te cayó esto.",d("mirilla",{},(540,860,1.0),(540,860,1.14)),despues=.5,tel=True,efectos=[["golpe",-.1]]),
 l("i","N","Le pregunté quién era.",pr("marino","susto",(540,890,1.05),(540,870,1.18),mx=[[0,-.6],[.8,.5]]),despues=.4),
 l("j","V","El que te sacó del agua.",[(0,d("mirilla",{},(540,860,1.14),(540,860,1.2))),(.9,d("playa",dict(sale=[[0,.1],[1.5,1]]),(500,960,1.0),(480,900,1.2)))],despues=.6,tel=True,efectos=[["ola",.5]]),
 l("k","N","Aquel día me caí yo también. Desperté en la arena. Solo.",d("playa",dict(arena=1,expr="dormido"),(560,1000,1.0),(620,1250,1.35),sub_y=S),despues=.5,efectos=[["ola",.1]]),
 l("m","V","Me dijiste: te debo la vida.",d("mirilla",dict(cerca=[[0,0],[2.2,.6]]),(540,860,1.1),(540,860,1.2)),despues=.7,tel=True,efectos=[["gota",2.0]]),
 l("n","V","Vengo a por ella.",d("mirilla",dict(cerca=[[0,.6],[.9,1]],sonrisa=[[.9,0],[1.5,.8]]),(540,870,1.2),(540,890,1.5)),despues=.9,tel=True,efectos=[["susto",.9]]),
])
# ---------------- LAS DOS CARTAS (dos partes)
CA=dict(fecha="31 de diciembre de 2027",lineas=["Esta noche se irá la luz.","A las doce sonarán","trece campanadas.",["No te comas la última uva.","r"]])
ca=lambda ve,de,a,**k:d("cartap",dict(CA,ve=ve,**k),de,a,sub_y=S)
H("las-dos-cartas-1","En la caja había dos cartas mías. Yo solo escribí una | Parte 1","Cada Nochevieja se escribe una carta y la abre un año después. Esta noche, en la caja, hay una de más.",
 "¿Qué prefieres, A o B? A: comerme la última uva. B: dejarla en el plato. Mañana, la parte 2. Y vuelve al principio: cuenta las uvas.",
 "Preparó doce uvas y hay trece; el reloj da trece campanadas",{"N":24},dict(estilo="caja",semilla=71),
 dict(dibujo="uvasp",p=dict(roja=1),lineas=["NO TE COMAS","LA ÚLTIMA"],etiqueta="PARTE 1",foco=[540,760,1.1],brillo=1.05),
 "Comerme la última uva","Dejarla en el plato","Mañana, la parte 2","nuria",[
 l("a","N","En la caja había dos cartas mías. Yo solo escribí una.",[(0,d("mesa",{},(480,1000,1.15),(430,1050,1.55))),(2.1,pr("nuria","fija",my=[[0,1],[.7,.1]]))],despues=.4,efectos=[["crujido",.2],["golpe",2.2]]),
 l("b","N","Cada Nochevieja me escribo una carta. Y la abro un año después.",d("mesa",dict(baja=1),(540,900,1.0),(500,920,1.12)),despues=.4),
 l("c","N","La segunda tenía mi letra. Pero la fecha era del año que viene.",[(0,ca(0,(500,760,1.05),(560,700,1.12))),(1.7,ca(0,(620,560,1.35),(610,500,1.42),fr=1))],despues=.45,efectos=[["golpe",1.9]]),
 l("d","N","Decía: esta noche se irá la luz.",ca([[.6,0],[1.4,1]],(500,720,1.05),(480,680,1.15)),despues=.5),
 l("e","N","Y se fue.",d("mesa",dict(luz=[[.25,1],[.32,0]],expr="susto",m=52,baja=0),(500,960,1.1),(470,960,1.25)),despues=.9,efectos=[["click",.28],["golpe",.35]]),
 l("f","N","Encendí una vela, y seguí leyendo.",d("mesa",dict(luz=0,vela=[[.5,0],[.8,1]],m=54,baja=1,expr="fija"),(520,980,1.2),(520,1000,1.35)),despues=.35,efectos=[["tecla",.6]]),
 l("g","N","A las doce sonarán trece campanadas. No te comas la última uva.",ca([[.2,1],[2.0,3],[2.7,3],[3.6,4]],(530,760,1.05),(545,840,1.17),luz=[.8,.8]),despues=.5,efectos=[["golpe",2.8]]),
 l("h","N","Yo había puesto doce uvas. Las conté otra vez.",[(0,d("uvasp",dict(n=12),(540,900,1.0),(540,880,1.06),sub_y=S,luz=[.8,.8])),(1.8,d("uvasp",dict(n=[[0,1],[1.5,12]]),(540,880,1.06),(540,860,1.12),sub_y=S,luz=[.8,.8]))],despues=.35,efectos=[["tecla",2.0],["tecla",2.3],["tecla",2.6],["tecla",2.9]]),
 l("i","N","Había trece.",d("uvasp",dict(roja=1),(540,850,1.15),(540,830,1.6),sub_y=S,luz=[.8,.8]),despues=.8,efectos=[["susto",.4]]),
 l("j","N","Y empezaron las campanadas.",[(0,d("relojp",dict(golpe=1,m=0,luz=0,ref=0,cada=1.1),(540,800,1.0),(540,700,1.2)))],despues=1.5,efectos=[["campanada",-.05],["campanada",1.05],["campanada",2.15]]),
 l("ka","N","Diez.",d("mesa",dict(luz=0,vela=1,h=12,m=0,expr="fija",baja=1,mano=1,n=3),(540,980,1.15),(550,995,1.22)),despues=.55,efectos=[["campanada",-.05]]),
 l("kb","N","Once.",d("mesa",dict(luz=0,vela=1,h=12,m=0,expr="fija",baja=1,mano=1,n=2),(550,995,1.22),(560,1010,1.3)),despues=.55,efectos=[["campanada",-.05]]),
 l("kc","N","Doce.",d("mesa",dict(luz=0,vela=1,h=12,m=0,expr="fija",baja=1,mano=1,n=[[.4,2],[.5,1]]),(560,1010,1.3),(570,1030,1.45)),despues=1.0,efectos=[["campanada",-.05]]),
 l("m","N","En el plato quedaba una.",d("uvasp",dict(sola=1,n=1),(540,880,1.1),(540,840,1.7),sub_y=S,luz=[.8,.8]),despues=1.4,efectos=[]),
 l("n","N","Y sonó la trece.",[(0,d("relojp",dict(golpe=1,m=0,luz=0,cada=9,ref=-9),(540,700,1.2),(540,640,1.6))),(1.0,pr("nuria","susto",(540,890,1.1),(540,860,1.35),mx=[[0,0],[1.0,.9]]))],despues=1.2,efectos=[["campanada",-.5],["susto",1.2]]),
])
H("las-dos-cartas-2","Sonó la campanada trece. Y todos se quedaron quietos | Parte 2","La carta decía: no te comas la última uva. Ella obedeció. Final de la historia.",
 "¿Qué prefieres, A o B? A: comerme la uva y dejarla sola. B: quedarme con ella. Y en la parte 1, mira qué silla está siempre vacía.",
 "La carta la escribió una mujer atrapada un año en esa misma noche, para no estar sola",{"N":24,"E":22},dict(estilo="caja",semilla=78),
 dict(dibujo="plaza",p=dict(quieto=0),lineas=["NADIE","SE MOVÍA"],etiqueta="PARTE 2",foco=[540,860,1.0],brillo=1.35),
 "Comerme la uva y dejarla sola","Quedarme con ella","","nuria",[
 l("a","N","Sonó la campanada trece. Y en la calle, todos se quedaron quietos.",[(0,d("plaza",dict(quieto=1.75),(540,900,1.0),(540,960,1.12))),(3.2,d("plaza",dict(quieto=0),(420,1330,1.5),(560,1330,1.65)))],despues=.4,efectos=[["fuegos",0],["campanada",.1],["golpe",1.75]]),
 l("b","N","Los fuegos artificiales, también.",d("plaza",dict(quieto=0),(360,430,1.4),(640,420,1.55)),despues=.4),
 l("c","N","El reloj no pasaba de las doce. Solo me movía yo.",[(0,d("relojp",dict(quieto=1,luz=0),(540,760,1.05),(540,680,1.25))),(1.9,d("plaza",dict(quieto=0,nuria=1),(540,1000,1.0),(540,1040,1.12)))],despues=.4),
 l("d","N","La carta decía: no te comas la última uva. Y yo obedecí.",[(0,ca(4,(530,800,1.05),(545,860,1.17),luz=[.85,.85])),(2.5,d("uvasp",dict(sola=1,n=1),(540,880,1.1),(540,840,1.4),sub_y=S,luz=[.8,.8]))],despues=.4),
 l("e","N","Le di la vuelta. Por detrás había rayas, hechas a boli.",d("cartap",dict(rayas=[[1.0,20],[3.0,365]]),(420,560,1.5),(540,760,1.05),sub_y=S,luz=[.8,.8]),despues=.35,efectos=[["tecla",1.1],["tecla",1.5],["tecla",1.9],["tecla",2.3],["tecla",2.7]]),
 l("f","N","Trescientas sesenta y cinco. Una por noche.",[(0,d("cartap",dict(rayas=365),(540,760,1.05),(560,900,1.3),sub_y=S,luz=[.8,.8])),(2.0,pr("nuria","susto",my=[[0,1],[.8,0]]))],despues=.45,efectos=[["golpe",2.1]]),
 l("g","N","Alguien llevaba un año entero dentro de esta noche.",d("mesa",dict(luz=0,vela=1,h=12,m=0,quieto=1,n=1,expr="fija",baja=0,mira=[[0,-.4],[2.0,.9]]),(420,960,1.25),(560,950,1.1)),despues=.5),
 l("h","N","Y crujió la silla de enfrente.",d("mesa",dict(luz=0,vela=1,h=12,m=0,quieto=1,n=1,expr="susto",baja=0,invitada=[[1.3,0],[2.2,1]]),(620,960,1.15),(780,960,1.5)),despues=1.0,efectos=[["crujido",.6],["susto",1.9]]),
 l("i","E","Tu letra se copia muy bien. He tenido tiempo.",pr("invitada","fija",(540,900,1.0),(540,870,1.18),sonrisa=[[1.4,0],[2.2,.5]],mx=-.3),despues=.5),
 l("j","E","Perdona. No quería pasar otro año sola.",[(0,d("mesa",dict(luz=0,vela=1,h=12,m=0,quieto=1,n=1,expr="susto",invitada=1,expr_i="normal"),(560,960,1.05),(560,980,1.15))),(1.0,pr("invitada","normal",(540,890,1.1),(540,870,1.2),my=[[0,.9],[1.6,.2]]))],despues=.5),
 l("k","N","La uva empezó a arrugarse.",d("uvasp",dict(sola=1,n=1,arruga=[[.2,0],[1.7,1]]),(540,860,1.3),(540,830,1.8),sub_y=S,luz=[.8,.8]),despues=.5,efectos=[["crujido",.4]]),
 l("m","E","Si te la comes, sales tú. Y yo me quedo aquí.",[(0,pr("invitada","fija",(540,890,1.1),(540,860,1.3))),(1.65,d("mesa",dict(luz=0,vela=[[0,1],[1.6,.55]],h=12,m=0,quieto=1,n=1,expr="susto",invitada=1),(560,980,1.2),(560,1010,1.4)))],despues=.8,efectos=[["golpe",1.7]]),
])
# ---------------- EL ASCENSOR (suelta)
as_=lambda de=(540,900,1.0),a=(540,900,1.1),**p:d("ascensor",p,de,a)
H("el-ascensor","Mi edificio tiene cinco pisos. El ascensor dijo: planta seis","Vuelve a casa de madrugada, solo, y el ascensor se para en una planta que no existe. Historia completa.",
 "¿Qué prefieres, A o B? A: salir yo primero. B: quedarme en el ascensor. Y vuelve al principio: mira bien el espejo.",
 "El ascensor cuenta dos personas a bordo y pide que salga solo una",{"N":11,"M":22},dict(estilo="piano",semilla=83),
 dict(dibujo="panel",p=dict(piso="6",per="2"),lineas=["YO IBA","SOLO"],etiqueta="3:10",foco=[540,640,1.1],brillo=1.2),
 "Salir yo primero","Quedarme en el ascensor","","lucas",[
 l("a","M","Planta seis.",as_((540,930,1.0),(540,900,1.1),piso="6",otro=.30),tel=True,antes=.5,despues=.3,efectos=[["ding",-.48]]),
 l("b","N","Mi edificio solo tiene cinco.",d("panel",dict(piso="6",boton="3"),(540,760,1.0),(540,800,1.12)),despues=.45,efectos=[["golpe",.1]]),
 l("c","N","Volvía de madrugada, solo. Y había pulsado el tres.",[(0,as_((480,940,1.05),(440,900,1.2),piso="6",expr="fija")),(1.9,d("panel",dict(piso="6",boton="3"),(600,900,1.2),(680,960,1.55)))],despues=.4),
 l("d","N","Se abrieron las puertas. Era mi rellano. Mi planta. Mi felpudo.",[(0,d("rell6",dict(abre=[[.3,0],[1.5,1]]),(540,900,1.0),(540,900,1.06))),(2.7,d("rell6",{},(330,1020,1.45),(480,1280,1.55),sub_y=1500))],despues=.4,efectos=[["motor",.1]]),
 l("e","N","Pero en la placa ponía: seis A.",d("rell6",{},(700,800,1.3),(890,640,2.3)),despues=.45,efectos=[["golpe",1.5]]),
 l("f","N","Y mi puerta estaba abierta.",d("rell6",dict(puerta=[[.5,.1],[2.0,.5]],sombra=[[1.7,0],[2.4,1]]),(540,900,1.15),(450,860,1.7)),despues=.8,efectos=[["crujido",.5]]),
 l("f2","N","Dentro estaba puesta mi tele.",[(0,pr("lucas","fija",mx=[[0,-.5],[1,.3]]))],despues=.45),
 l("g","M","Puede salir. Le están esperando.",[(0,d("rell6",dict(puerta=.5,sombra=1),(540,800,1.05),(540,760,1.12))),(1.2,pr("lucas","susto"))],tel=True,despues=.5),
 l("h","N","Pulsé el bajo. Otra vez. Y otra. Nada.",d("panel",dict(piso="6",pulsa=[[.2,0],[.5,1],[.8,.4],[1.3,1],[1.5,.4],[1.9,1]]),(480,950,1.15),(440,1050,1.35)),despues=.5,efectos=[["click",.5],["click",1.3],["click",1.9]]),
 l("i","N","Entonces miré la pantalla de abajo.",[(0,pr("lucas","fija",my=[[0,-.3],[.9,.9]]))],despues=.35),
 l("j","N","Personas a bordo: dos.",d("panel",dict(piso="6",per="2"),(540,760,1.1),(540,740,1.55)),despues=.6,efectos=[["golpe",1.2]]),
 l("k","N","Yo iba solo.",as_((480,860,1.1),(600,760,1.45),piso="6",expr="susto",otro=[[.4,0],[1.3,1]],mira=[[.2,0],[1.0,.9]],falla=.92),despues=1.0,efectos=[["susto",1.1]]),
 l("k2","N","Me di la vuelta. No había nadie. En el espejo, sí.",[(0,pr("lucas","susto",(540,890,1.05),(540,870,1.2),mx=[[0,-.9],[.9,.9]])),(1.75,as_((560,820,1.25),(720,740,1.8),piso="6",expr="susto",otro=1,mira=.9,mo=-.9,sonrisa=[[.8,0],[1.6,.8]]))],despues=.8,efectos=[["golpe",1.9]]),
 l("m","M","Por favor. Que salga solo uno.",[(0,as_((600,760,1.35),(660,740,1.6),piso="6",expr="susto",otro=1,mira=.9,mo=-.9,falla=.92)),(1.0,d("panel",dict(piso="6",per="2",parpa=1),(540,740,1.3),(540,740,1.55)))],tel=True,despues=.7,efectos=[["ding",-.2]]),
])
