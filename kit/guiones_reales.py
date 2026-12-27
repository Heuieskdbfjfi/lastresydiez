"""Casos reales y «qué hacer si» (27-12-2026). python3 kit/guiones_reales.py"""
import json,os
R="\n\nBasado en hechos reales. Recreación con dibujos hechos por ordenador y voz sintética. Voces: Supertonic 3."
C="\n\nSituación inventada con consejos reales. Dibujos hechos por ordenador y voz sintética. Voces: Supertonic 3."
def d(n,p=None,de=(540,960,1.0),a=None,**k):
    o={"dibujo":n,"p":p or {},"de":list(de),"a":list(a or (de[0],de[1],de[2]*1.07))};o.update(k);return o
def mv(z=(1.0,1.05),**m):return {"movil":m,"zoom":list(z)}
def l(id,v,t,p=None,**k):
    o=dict(id=id,voz=v,texto=t,**k)
    if isinstance(p,list):o["planos"]=[list(q) for q in p]
    elif p:o["plano"]=p
    return o
def H(id,titulo,desc,com,giro,eti,voces,mus,mini,A,B,quien,lineas,seg=2.8):
    os.makedirs(f"/home/claude/canal/historias/{id}",exist_ok=True)
    json.dump(dict(id=id,titulo=titulo,descripcion=desc,comentario=com,giro=giro,etiquetas=eti,voces=voces,musica=mus,miniatura=mini,fin=dict(pregunta="¿Qué prefieres,|A o B?",A=A,B=B,pie="",quien=quien,voz="¿Qué prefieres? ¿A, o be?",seg=seg,tras=.45),lineas=lineas),open(f"/home/claude/canal/historias/{id}/guion.json","w"),ensure_ascii=False,indent=1)
pr=lambda q,e="susto",de=(540,900,1.0),a=(540,870,1.2),**k:d("primer",dict(quien=q,expr=e,calida=0,**k),de,a)
cam=lambda t,r:dict(n="CÁMARA 1",t=t,reloj=r)
H("armario-japon","Le faltaba comida en la nevera. No vivía solo | Caso real",
 "Un hombre que vivía solo echaba en falta comida. Puso cámaras y descubrió por qué. Ocurrió en Kasuya (Fukuoka, Japón) en mayo de 2008.\n\nFuentes: NBC News, AP (Dawn), Irish Examiner y China Daily, mayo y junio de 2008. Según la policía, la mujer no estuvo allí todos los días de ese año."+R,
 "¿Qué prefieres, A o B? A: denunciarla. B: ayudarla. Y vuelve al principio: cuando él duerme, mira el armario.","Llevaba un año viviendo en su armario",["casosreales","terror","misterio"],{"N":12},dict(estilo="pulso",semilla=51),
 dict(dibujo="dormjp",p=dict(ojos=1),lineas=["NO VIVÍA","SOLO"],etiqueta="CASO REAL",foco=[540,860,1.12],brillo=1.5),"Denunciarla","Ayudarla","solo",[
 l("a","N","Este hombre vivía solo. Y cada vez le faltaba más comida.",[(0,d("nevera",dict(n=[[0,6],[2.6,3]],mano=.3),(540,900,1.0),(700,860,1.25))),(2.0,d("nevera",dict(n=3,expr="fija",mano=0),(720,820,1.4),(780,820,1.7)))],despues=.35,efectos=[["click",.05],["golpe",2.4]]),
 l("b","N","Pasó de verdad. En Japón, en dos mil ocho.",d("dormjp",dict(ojos=[[1.2,0],[1.6,1]]),(540,1060,1.0),(540,960,1.12)),despues=.4),
 l("c","N","La puerta no estaba forzada. No faltaba dinero. Solo comida.",[(0,d("casa",{},(540,1000,1.0),(540,1080,1.2))),(2.6,pr("solo","normal",(540,920,1.0),(540,890,1.12),mx=.3))],despues=.4),
 l("d","N","Así que puso cámaras, conectadas a su móvil.",d("nevera",dict(quien="",ab=0),(540,900,1.0),(540,880,1.06),cam=cam("COCINA",[21,40,5])),despues=.35,efectos=[["click",.2]]),
 l("e","N","Un día, estando fuera de casa, miró la pantalla.",pr("solo","normal",(540,920,1.0),(540,950,1.15),my=1),despues=.35),
 l("f","N","Alguien caminaba por su cocina.",d("nevera",dict(quien="sin",n=3,x=[[0,-120],[2.4,430]],mano=[[1.8,0],[2.6,1]]),(540,900,1.0),(520,880,1.18),cam=cam("COCINA",[22,12,30])),despues=.9,efectos=[["pisa",.2],["susto",1.6]]),
 l("g","N","Llamó a la policía. Cuando llegaron, la puerta estaba cerrada con llave. Y las ventanas, también.",d("casa",dict(poli=1),(540,1050,1.0),(540,1080,1.25)),despues=.45,efectos=[["golpes",1.5]]),
 l("h","N","Quien fuera, seguía dentro.",d("casa",dict(ojos=[[.5,0],[1.0,1]]),(640,1000,1.5),(740,990,2.2)),despues=.7,efectos=[["golpe",1.1]]),
 l("i","N","Buscaron por toda la casa. Y en una habitación, abrieron el armario.",[(0,d("dormjp",dict(duerme=0,poli=1,luz=.5),(540,960,1.0),(540,900,1.15))),(2.3,d("dormjp",dict(duerme=0,luz=.7,abre=[[1.0,0],[2.0,1]],ella=1),(600,700,1.3),(690,640,1.8)))],despues=.5,efectos=[["crujido",3.0],["susto",3.9]]),
 l("j","N","Había una mujer. Encogida, en la parte de arriba. Con su propio colchón.",d("dormjp",dict(duerme=0,luz=.8,abre=1,ella=1,mira=[[0,-.6],[1.5,.2]]),(700,640,1.9),(720,640,2.3)),despues=.45),
 l("k","N","No tenía casa. Entró un día en que él se dejó la puerta abierta.",[(0,pr("sin","normal",(540,920,1.0),(540,890,1.12),my=.5)),(1.5,d("casa",{},(540,1150,1.6),(540,1170,2.0)))],despues=.4),
 l("m","N","De eso hacía un año.",pr("solo","susto",(540,890,1.1),(540,860,1.4)),despues=.9,efectos=[["golpe",.9]]),
])
H("hombre-pared","Vivió 30 años detrás de una pared de su casa | Caso real",
 "Manuel Cortés, último alcalde republicano de Mijas (Málaga), estuvo escondido en su propia casa desde el final de la Guerra Civil hasta 1969. Hoy se puede visitar una recreación de su escondite en la Casa Museo de Mijas.\n\nFuentes: Ayuntamiento de Mijas (Turismo), revista Time (1969) y Ronald Fraser, «Escondido»."+R,
 "¿Qué prefieres, A o B? A: vivir escondido. B: arriesgarte a salir. Se le conoce como «el topo de Mijas», y su escondite se puede visitar.","Vio la boda de su hija por un agujero",["casosreales","historiadeespaña","misterio"],{"N":11},dict(estilo="piano",semilla=52,volumen=.3),
 dict(dibujo="hueco",p=dict(corte=1,juliana=1,luz=.8,expr="fija"),lineas=["30 AÑOS","AHÍ DENTRO"],etiqueta="CASO REAL",foco=[600,1080,1.15],brillo=1.05),"Vivir escondido","Arriesgarme a salir","manuelv",[
 l("a","N","Detrás de esta pared, vivió un hombre durante treinta años.",d("hueco",dict(corte=[[1.7,0],[2.7,1]],expr="fija",luz=.85),(540,980,1.0),(690,1130,1.45)),despues=.4,efectos=[["golpe",2.4]]),
 l("b","N","Mijas, Málaga. Año mil novecientos treinta y nueve.",d("hueco",dict(corte=0,nina=1),(540,980,1.05),(440,1000,1.15)),despues=.35),
 l("c","N","La guerra acababa de terminar. Manuel había sido el alcalde de los que perdieron. Y si lo encontraban, podía costarle la vida.",[(0,pr("manuel","normal",(540,920,1.0),(540,890,1.1),mx=-.3)),(4.3,pr("manuel","fija",(540,890,1.1),(540,860,1.3),mx=[[0,.6],[.6,-.7]]))],despues=.4),
 l("d","N","Así que abrió un hueco bajo la escalera de su casa. Y lo tapó, para que pareciera pared.",d("hueco",dict(juliana=0,corte=[[2.6,1],[3.8,0]],mira=-.8),(700,1130,1.5),(620,1050,1.15)),despues=.4,efectos=[["golpes",.6],["crujido",2.7]]),
 l("e","N","Solo lo sabían dos personas. Su mujer, y su hija.",d("hueco",dict(corte=0,nina=1,mira_j=[[0,.6],[1.5,-.4]]),(300,1250,1.5),(260,1300,1.7)),despues=.4),
 l("f","N","No podía toser. No podía pisar fuerte. Salía de noche, a estirar las piernas.",[(0,d("hueco",dict(juliana=0,corte=1,luz=.35,expr="fija",mira=[[0,-.8],[1.6,.6]]),(760,1180,1.8),(770,1170,2.1))),(3.0,d("pasillo",dict(var=1,otro=1),(500,800,1.0),(490,740,1.3)))],despues=.4,efectos=[["pisa",3.3]]),
 l("g","N","Fuera, la vida seguía. Y un día, su hija se casó.",[(0,d("hueco",dict(juliana=0,corte=1,luz=.7,quien="manuelv"),(740,1150,1.5),(780,1100,1.9))),(1.9,d("agujero",dict(x=[[0,330],[3.4,700]]),(540,900,.95),(540,900,1.15)))],despues=.5),
 l("h","N","Su padre miraba cómo salía de casa. Por un agujero.",d("agujero",dict(x=[[0,520],[2.6,900]]),(540,900,1.15),(540,900,1.45)),despues=.8),
 l("i","N","En mil novecientos sesenta y nueve, llegó el perdón. Y abrió la puerta.",[(0,pr("manuelv","fija",(540,890,1.1),(540,870,1.2),mx=.4)),(2.7,d("sol",dict(abre=[[.2,.05],[1.6,1]]),(540,960,1.0),(540,900,1.12)))],despues=.5,efectos=[["crujido",2.9]]),
 l("j","N","Habían pasado treinta años. Y dijo que se le había olvidado andar.",d("sol",dict(abre=1),(540,940,1.1),(540,1250,1.5)),despues=.9),
])
H("voz-1977","Una voz interrumpió las noticias. Nunca se supo quién era | Caso real",
 "El 26 de noviembre de 1977, a las 17:10, una voz sustituyó durante unos minutos el sonido de las noticias en el sur de Inglaterra. Nadie fue identificado.\n\nFuentes: Wikipedia (Southern Television broadcast interruption, con prensa de la época) y Discovery UK. La frase que se oye es una recreación: los periódicos no se pusieron de acuerdo en las palabras exactas."+R,
 "¿Qué prefieres, A o B? A: pensar que fue una broma. B: pensar que fue un aviso. Vuelve a mirar la antena: hay alguien.","Al acabar, la televisión siguió con dibujos animados; nadie supo quién fue",["casosreales","misterio","terror"],{"N":9,"V":11},dict(estilo="pulso",semilla=53),
 dict(dibujo="tele",p=dict(onda=1),lineas=["¿QUIÉN","HABLABA?"],etiqueta="CASO REAL · 1977",foco=[540,860,1.12],brillo=1.3),"Pensar que fue una broma","Pensar que fue un aviso","hija",[
 l("a","N","Una voz se coló en las noticias. Casi cincuenta años después, nadie sabe de quién era.",[(0,d("tele",dict(onda=[[.8,0],[1.4,1]]),(540,960,1.0),(500,860,1.35))),(3.4,d("antena",{},(540,900,1.0),(540,760,1.15)))],despues=.4,efectos=[["golpe",1.4]]),
 l("b","N","Inglaterra, mil novecientos setenta y siete. Sábado, cinco y diez de la tarde.",d("tele",{},(540,1050,1.0),(520,960,1.12)),despues=.35),
 l("c","N","El presentador sigue moviendo los labios. Pero ya no se oye su voz.",d("tele",dict(onda=[[2.0,0],[3.0,.55]],familia=0),(490,850,1.5),(485,850,1.9)),despues=.5,efectos=[["click",2.1]]),
 l("d","N","Se oye otra.",d("tele",dict(onda=1,familia=0),(485,850,1.9),(485,850,2.2)),despues=.4,efectos=[["susto",.7]]),
 l("e","V","Dejad las armas. Os queda poco tiempo.",d("tele",dict(onda=1),(540,980,1.0),(520,900,1.2)),despues=.6,tel=1),
 l("f","N","Decía venir de fuera de la Tierra. Y habló durante varios minutos.",[(0,pr("hija","susto",(540,900,1.05),(540,880,1.2),mx=-.3)),(2.3,d("tele",dict(onda=1),(520,900,1.2),(500,870,1.4)))],despues=.4),
 l("g","N","Luego, se fue. Y empezaron los dibujos animados.",d("tele",dict(pantalla="dibujos"),(540,960,1.05),(520,900,1.25)),despues=.6,efectos=[["click",.05]]),
 l("h","N","La policía recibió decenas de llamadas.",mv((1.0,1.06),v="call",nombre="Policía",ck="17:20",desde=12),despues=.35,efectos=[["tono",0]]),
 l("i","N","Los técnicos descubrieron cómo se hizo. Alguien había puesto un pequeño emisor, muy cerca de esta antena.",d("antena",dict(hombre=[[2.6,0],[4.2,1]]),(540,820,1.0),(380,1250,1.45)),despues=.45,efectos=[["pisa",2.9]]),
 l("j","N","Lo que nunca descubrieron fue quién.",d("antena",dict(hombre=1),(300,1350,1.7),(230,1350,2.5)),despues=.9,efectos=[["golpe",1.6]]),
])
H("ruido-en-casa","3:10. Vives solo. Acabas de oír tu puerta. ¿Qué haces?",
 "Qué hacer si crees que hay alguien en tu casa: no salgas a mirar, no te enfrentes, sal solo si puedes hacerlo sin cruzarte con nadie y, si no, enciérrate y llama al 112 (también valen el 091 y el 062).\n\nAlertCops es la aplicación oficial del Ministerio del Interior para avisar por escrito. Hay que instalarla y registrarse antes. No funciona en Cataluña ni en el País Vasco: allí, 112. Si puedes hablar, llama siempre al 112.\n\nFuentes: Ministerio del Interior, Guardia Civil, Policía Nacional y Consumer."+C,
 "¿Qué prefieres, A o B? A: encerrarte y llamar. B: salir corriendo de casa. Y dime: ¿en qué segundo suena la puerta por segunda vez?","La puerta suena dos veces en el vídeo",["quehacersi","terror","seguridad"],{"N":24},dict(estilo="pulso",semilla=54),
 dict(dibujo="puerta",p=dict(sombra=1,pomo=.8),lineas=["¿QUÉ HACES","AHORA?"],etiqueta="3:10",foco=[540,960,1.1],brillo=1.35),"Encerrarme y llamar","Salir corriendo","tu",[
 l("a","N","Son las tres y diez. Vives solo. Y acabas de oír tu puerta.",[(0,d("cama",dict(quien="tu",expr="fija",cuadros=0),(420,1000,1.3),(400,960,1.6))),(2.2,d("puerta",dict(pomo=[[.5,0],[.9,1],[1.6,0]],cadena=0),(540,900,1.0),(640,900,1.35)))],despues=.6,efectos=[["crujido",2.6]]),
 l("b","N","Tienes diez segundos para decidir.",pr("tu","susto",(540,900,1.0),(540,870,1.2),mx=[[0,-.6],[1.0,.6]]),despues=.4,efectos=[["golpe",.6],["tecla",1.9],["tecla",2.3]]),
 l("c","N","Lo primero que vas a querer hacer es salir a mirar. No lo hagas.",[(0,d("pasillo",dict(var=0),(500,800,1.0),(490,760,1.3))),(2.2,d("pasillo",dict(var=0,otro=[[.4,0],[.5,1]]),(490,760,1.3),(490,740,1.7)))],despues=.5,efectos=[["golpe",2.7]]),
 l("d","N","Si puedes salir a la calle sin cruzarte con nadie, sal.",d("sol",dict(quien="tu",abre=1),(540,960,1.0),(540,920,1.1),luz=[.55,.6]),despues=.35),
 l("e","N","Si no, quédate en tu cuarto. Cierra la puerta. Y pon el móvil en silencio.",[(0,d("puerta",dict(cadena=1),(660,820,1.6),(700,800,1.9))),(2.9,pr("tu","fija",(540,930,1.0),(540,960,1.12),my=1))],despues=.9,efectos=[["click",2.0],["crujido",4.6]]),
 l("f","N","Llama al ciento doce. Habla bajo. Y di primero dónde estás.",mv((1.0,1.07),v="call",nombre="112",ck="3:11",desde=2),despues=.4,efectos=[["tono",0]]),
 l("g","N","Si no puedes hablar, hay una aplicación oficial para escribir a la policía. Se llama AlertCops.",mv((1.0,1.05),v="ch2",nombre="Policía",ck="3:12",st="en línea",ms=[{"de":"me","t":"Hay alguien en mi casa","h":"3:12"},{"de":"ot","t":"Vemos tu ubicación. ¿Dónde estás ahora?","h":"3:12","en":2.0},{"de":"me","t":"En mi cuarto. Encerrado","h":"3:12","en":3.6}]),despues=.35,efectos=[["mensaje",1.9]]),
 l("h","N","Pero hay que instalarla antes. Hoy.",mv((1.05,1.12),v="ch2",nombre="Policía",ck="3:12",st="en línea",ms=[{"de":"me","t":"Hay alguien en mi casa","h":"3:12"},{"de":"ot","t":"Vemos tu ubicación. ¿Dónde estás ahora?","h":"3:12"},{"de":"me","t":"En mi cuarto. Encerrado","h":"3:12"},{"de":"ot","t":"Vamos para allá","h":"3:13"}]),despues=.45),
 l("i","N","Y no te enfrentes. Nada de lo que tienes vale más que tú.",d("puerta",dict(sombra=[[1.0,0],[2.0,1]]),(540,1200,1.1),(540,1330,1.5)),despues=.6),
 l("j","N","Por cierto. En este vídeo, la puerta ha sonado dos veces.",d("puerta",dict(sombra=1),(540,1000,1.0),(540,930,1.12)),despues=.4,efectos=[["golpe",2.6]]),
 l("k","N","¿Has oído la segunda?",pr("tu","fija",(540,890,1.1),(540,860,1.35),mx=[[.3,0],[1.0,.9]]),despues=.7),
])
