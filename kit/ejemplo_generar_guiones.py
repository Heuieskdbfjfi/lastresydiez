import json,os
F=" Historia de ficción. Imágenes creadas por ordenador y voz sintética. Voces: Supertonic 3."
I="/home/claude/canal/img/"
def d(n,p=None,de=(540,960,1.0),a=None,**k):
    o={"dibujo":n,"p":p or {},"de":list(de),"a":list(a or (de[0],de[1],de[2]*1.07))};o.update(k);return o
def cam(n,nom,p=None,de=(540,960,1.0),a=None,t="",r=(3,10,0)):return d(n,p,de,a,cam=dict(n=nom,t=t,reloj=list(r)))
def mv(z=(1.0,1.05),**m):return {"movil":m,"zoom":list(z)}
def call(ck,s,nom="Marcos",z=(1.0,1.08)):return mv(z,v="call",nombre=nom,ck=ck,desde=s)
def l(id,v,t,p=None,**k):
    o=dict(id=id,voz=v,texto=t,**k)
    if isinstance(p,list):o["planos"]=p
    elif p:o["plano"]=p
    return o
G={}
def H(id,titulo,desc,com,giro,voces,mini,fin,lineas):G[id]=dict(id=id,titulo=titulo,descripcion=desc+F,comentario=com,giro=giro,etiquetas=["terror","historiasdeterror","suspense"],voces=voces,miniatura=mini,fin=dict(dict(seg=3.2,tras=.5),**fin),lineas=lineas)
foto=dict(rendijas=1)
# ---------------- LA FOTO
V={"N":12,"O":22,"M":24};E="Emergencias"
def chat(ms,ck="3:10",st="en línea",z=(1.0,1.03)):return dict(sub_y=1440,**mv(z,v="ch2",nombre="Número desconocido",ck=ck,st=st,ms=ms))
im={"de":"ot","img":I+"foto.png","h":"3:10"};q={"de":"me","t":"¿Quién eres?","h":"3:11"}
H("la-foto-1","Vivo solo. ¿Quién ha hecho esta foto? | Parte 1","Un hombre que vive solo recibe a las 3:10 una foto de sí mismo durmiendo.","¿Qué harías tú? A: salir corriendo de casa. B: abrir el armario. Y fíjate en el armario: ¿la viste antes que él?","La mujer del armario dice que el intruso es él",V,dict(dibujo="armario",p=dict(ojos=1),lineas=["¿QUIÉN HA","HECHO ESTO?"],etiqueta="PARTE 1",foco=[620,800,1.25],brillo=1.7),
 dict(pregunta="¿Qué harías tú?",A="Salgo corriendo de casa",B="Abro el armario",pie="Mañana, la parte 2",voz="¿A, o be?"),[
 l("a","N","Vivo solo. Y a las tres y diez de la madrugada, me llegó una foto.",[[0,d("cama",foto,(400,900,1.5),(400,880,1.7))],[1.3,mv((1.0,1.04),v="lock",nombre="Número desconocido",h="3:10",d="domingo, 27 de diciembre",p="📷 Foto",entra=.5)]],despues=.35,efectos=[["mensaje",1.9],["vibra",1.95]]),
 l("b","N","Era yo, durmiendo.",d("cama",foto,(540,900,1.05),(420,900,1.6)),despues=.5,efectos=[["golpe",-.05]]),
 l("c","N","Número desconocido. Escribí: ¿Quién eres?",chat([im,dict(q,en=2.2)],"3:11"),despues=.4,efectos=[["tecla",2.2]]),
 l("d","N","Tardó un rato en contestar.",chat([im,q,{"de":"ot","esc":1,"en":.5}],"3:12","escribiendo…"),despues=.8),
 l("e","N","No enciendas la luz.",nosub=1,p=chat([im,q,{"de":"ot","t":"No enciendas la luz.","h":"3:12"}],"3:12",z=(1.02,1.1)),despues=.7,efectos=[["mensaje",-.1],["golpe",0]]),
 l("f","N","Vivo en un sexto. Y la puerta estaba cerrada por dentro, con cadena.",[[0,d("cama",dict(pose="sentado",expr="susto",mira=[[0,-.6],[1.5,.8]]),(520,900,1.25))],[1.6,d("puerta",{},(540,850,1.05),(660,800,1.7))]],despues=.4),
 l("g","N","Entonces amplié la foto. Esas rayas negras no eran un filtro.",d("cama",foto,(540,900,1.0),(400,900,2.6)),despues=.3),
 l("h","N","Eran las puertas de mi armario.",d("armario",dict(ojos=[[0,0],[1.5,0],[1.8,1]]),(540,900,1.0),(700,760,1.5)),despues=.8,efectos=[["susto",.1],["crujido",1.5]]),
 l("i","N","Y llamé a emergencias, muy bajito.",[[0,d("cama",dict(pose="sentado",expr="susto",mira=.7),(520,880,1.3),(520,860,1.5))],[1.7,call("3:14",0,E)]],despues=1.4,efectos=[["tono",2.3]]),
 l("j","O","Emergencias, dígame.",call("3:14",1,E),tel=True,despues=.2),
 l("k","N","Hay alguien en mi casa. Está en el armario.",d("armario",dict(ojos=1),(680,800,1.3),(720,740,1.8)),despues=.25),
 l("l","O","Deme su dirección, por favor.",call("3:14",6,E),tel=True,despues=.25),
 l("m","N","Se la di. Y hubo un silencio muy largo.",d("primer",dict(quien="chico",expr="susto",mx=[[0,0],[1.5,.8],[2.3,0]],calida=0),(540,900,1.0),(540,860,1.2)),despues=1.0),
 l("n","O","Señor, ya nos han llamado desde esa dirección, hace veinte minutos.",call("3:15",11,E),tel=True,despues=.4,efectos=[["golpe",2.0]]),
 l("o","O","Una mujer, escondida en su armario.",d("armario",dict(ojos=1,abre=[[1.2,0],[2.6,.12]]),(640,850,1.1),(740,740,1.8)),tel=True,despues=.5,efectos=[["crujido",1.2]]),
 l("p","O","Dice que un desconocido ha entrado en su casa. Y se ha dormido en su cama.",[[0,d("cama",dict(pose="sentado",expr="susto",mira=[[0,0],[2.4,.9]],rendijas=1),(520,860,1.3),(520,820,1.7))]],tel=True,despues=.5,efectos=[["susto",2.6]])])
H("la-foto-2","En mi pared hay tres fotos. No salgo en ninguna | Parte 2","Enciende la luz para demostrar que esa es su casa. Y entonces mira las fotos de la pared.","¿A quién crees? A: a él, es su casa. B: a ella, él es el intruso.","La dueña de la casa es ella",V,dict(dibujo="cama",p=dict(luz=1,fotos="ella",quien=None),lineas=["NO SALGO","EN NINGUNA"],etiqueta="PARTE 2",foco=[540,640,1.55],brillo=1.25),
 dict(pregunta="¿A quién crees?",A="A él: es su casa",B="A ella: él es el intruso",pie="Mañana, el final",voz="¿A, o be?"),[
 l("a","N","Hay una mujer en mi armario. Y dice que esta casa es suya.",d("armario",dict(ojos=1),(700,740,1.9),(560,880,1.1)),despues=.35),
 l("b","O","Señor, no cuelgue. ¿Está seguro de que esa es su casa?",call("3:15",31,E),tel=True,despues=.25),
 l("c","N","Claro que sí. Es mi cama. Es mi armario.",d("cama",dict(pose="sentado",expr="normal",mira=[[0,0],[1.1,-.8],[2.0,.8]]),(520,900,1.2)),despues=.3),
 l("d","N","En la pared tengo tres fotos mías.",d("cama",dict(quien=None),(540,700,1.1),(540,480,1.7)),despues=.4),
 l("e","O","Pues encienda la luz, y mírelas.",call("3:15",44,E),tel=True,despues=.5),
 l("f","N","Y encendí la luz.",d("cama",dict(quien=None,luz=[[1.15,0],[1.2,1]],fotos="ella"),(540,860,1.0),(540,700,1.2)),despues=.8,efectos=[["click",1.15],["golpe",1.2]]),
 l("g","N","En las tres fotos salía la misma mujer.",d("cama",dict(quien=None,luz=1,fotos="ella"),(330,430,2.4),(760,430,2.4)),despues=.6),
 l("h","N","Y en ninguna estaba yo.",d("cama",dict(quien=None,luz=1,fotos="ella"),(540,400,2.4),(540,390,3.6)),despues=.8,efectos=[["golpe",-.1]]),
 l("i","O","Señor, ¿cuánto tiempo lleva viviendo ahí?",call("3:16",56,E),tel=True,despues=.5),
 l("j","N","Abrí la boca para contestar. Y no lo sabía.",d("primer",dict(quien="chico",expr="susto",mx=[[0,0],[1.6,-.7],[2.4,.6]]),(540,900,1.0),(540,870,1.25)),despues=.7),
 l("k","N","Entonces, se abrió el armario.",d("armario",dict(luz=1,abre=[[1.0,0],[3.0,1]],mira=-.5),(540,900,1.0),(640,850,1.2)),despues=1.5,efectos=[["crujido",1.0],["crujido",1.9]]),
 l("l","N","Era ella. La mujer de las fotos.",d("armario",dict(luz=1,abre=1,mira=-.5),(640,850,1.2),(715,800,2.1)),despues=.6,efectos=[["susto",.05]]),
 l("m","M","Por favor, no me haga daño.",d("primer",dict(quien="mujer",expr="susto",mx=-.2),(540,920,1.0),(540,900,1.1)),color=True,despues=.4),
 l("n","M","Coja lo que quiera. Como la otra vez.",[[0,d("primer",dict(quien="mujer",expr="susto",mx=0),(540,900,1.1),(540,880,1.25))],[1.35,d("primer",dict(quien="chico",expr="susto",calida=0),(540,880,1.2),(540,860,1.4))]],color=True,despues=.6,efectos=[["golpe",1.35]])])
def ver(i,f,z=(1.0,1.1)):return mv(z,v="ver",f=I+f"cama{i}.png",h="3:10",d=f)
H("la-foto-3","40 fotos de camas en mi móvil. Todas a las 3:10 | Parte 3","Abre la galería para demostrar que vive allí. Hay cuarenta fotos y ninguna es suya. Final de la historia.","¿Quién mandó la primera foto? A: la mujer del armario. B: él mismo.","Él duerme en casas ajenas; la última foto es de tu puerta",V,dict(dibujo="llaves",p={},lineas=["40 LLAVES","Y NINGUNA MÍA"],etiqueta="PARTE 3 · FINAL",foco=[540,900,1.1],brillo=1.5),
 dict(pregunta="¿Quién mandó la primera foto?",A="La mujer del armario",B="Él mismo",pie="Y cierra con llave",voz="¿A, o be?"),[
 l("a","N","La mujer de mi armario me tenía miedo a mí.",d("primer",dict(quien="mujer",expr="susto",mx=[[0,0],[1.5,-.4]]),(540,880,1.35),(540,920,1.0)),despues=.35),
 l("b","N","Le dije que podía enseñarle fotos de mi casa.",d("armario",dict(luz=1,abre=1,mira=-.6),(640,850,1.1),(700,820,1.4)),despues=.3),
 l("c","N","Abrí la galería del móvil.",mv((1.0,1.0),v="gal",hasta=0),despues=.5),
 l("d","N","Había cuarenta fotos. Todas eran de camas.",mv((1.0,1.0),v="gal",hasta=2300),despues=.45),
 l("e","N","Y en todas había alguien durmiendo.",[[0,ver(1,"Ayer")],[.6,ver(4,"18 de diciembre")],[1.2,ver(2,"2 de diciembre")],[1.8,ver(5,"6 de octubre")]],despues=.7,efectos=[["tecla",0],["tecla",.5],["tecla",1.1],["tecla",1.7]]),
 l("f","N","Me fijé en la hora de cada foto.",ver(0,"14 de septiembre",(1.0,1.06)),despues=.35),
 l("g","N","Las tres y diez. Las tres y diez. Las tres y diez.",[[0,ver(6,"30 de julio",(1.0,1.03))],[1.25,ver(3,"9 de junio",(1.03,1.06))],[2.5,ver(7,"3 de mayo",(1.06,1.1))]],sub="Las 3:10. Las 3:10. Las 3:10.",despues=.9,efectos=[["golpe",0],["golpe",1.25],["golpe",2.5]]),
 l("h","O","Señor, la policía está en la puerta. ¿Puede abrir?",d("puerta",dict(sombra=1,golpes=[.1,.37,.64]),(540,860,1.0),(620,820,1.4)),tel=True,despues=.4,efectos=[["golpes",0]]),
 l("i","N","Metí la mano en el bolsillo, para buscar mis llaves.",d("primer",dict(quien="chico",expr="normal",my=[[0,0],[1,1]]),(540,900,1.0),(540,1000,1.2)),despues=.35,efectos=[["llaves",2.2]]),
 l("j","N","Saqué cuarenta.",d("llaves",dict(n=[[0,3],[1.2,40]]),(540,830,1.7),(540,860,1.05)),despues=1.1,efectos=[["llaves",-.1],["llaves",.8],["golpe",-.05]]),
 l("k","N","Ninguna era de mi casa. Porque yo no tengo casa.",d("primer",dict(quien="chico",expr="fija",sonrisa=[[1.6,0],[2.9,.55]]),(540,900,1.0),(540,870,1.35)),despues=.8),
 l("l","N","En el móvil quedaba una carpeta sin abrir.",mv((1.0,1.03),v="car"),despues=.35),
 l("m","N","Se llamaba: mañana.",mv((1.03,1.08),v="car",on=True),despues=.9,efectos=[["tecla",.9]]),
 l("n","N","Dentro había una sola foto. Era tu puerta.",[[0,mv((1.0,1.25),v="ver",f=I+"tupuerta.png",h="3:10",d="Mañana")],[2.1,d("puerta",dict(cadena=0,sombra=1,pomo=[[.8,0],[1.8,1]]),(560,900,1.1),(700,880,1.6))]],despues=1.3,efectos=[["susto",1.9],["crujido",3.0]])])
# ---------------- TURNO DE NOCHE
V={"N":11,"M":9}
H("turno-de-noche-1","En la cámara seis hay alguien sentado. La sala está vacía | Parte 1","Vigilante de noche, seis cámaras y un edificio vacío. En la número seis hay alguien.","¿Te giras? A: sí. B: ni loco.","La cámara seis lo graba a él",V,dict(dibujo="control",p=dict(on=6,mano=1),cam=dict(n="CAM 6"),lineas=["ESE DE AHÍ","SOY YO"],etiqueta="PARTE 1",foco=[560,960,1.25],brillo=1.7),
 dict(pregunta="¿Te giras?",A="Sí, necesito verlo",B="Ni loco",pie="Mañana, la parte 2",voz="¿A, o be?"),[
 l("a","N","En la cámara seis hay alguien sentado. Y esa sala lleva un año vacía.",[[0,cam("control","CAM 6",{},(540,1000,1.5),(540,980,1.25),"SALA 6 · CERRADA")],[2.2,d("control",dict(on=6),(540,900,1.1),(840,680,1.8))]],despues=.4),
 l("b","N","Soy vigilante de noche. Seis cámaras, y un edificio entero para mí solo.",[[0,d("primer",dict(quien="guardia",mx=[[0,-.6],[1.4,.6]],calida=0))],[1.7,cam("pasillo","CAM 1",dict(var=0),t="PLANTA 1")],[2.6,cam("pasillo","CAM 3",dict(var=2),t="PLANTA 3")],[3.4,cam("pasillo","CAM 4",dict(var=3,parpadea=1),t="GARAJE")]],despues=.4,efectos=[["click",1.6],["click",2.5],["click",3.3]]),
 l("c","N","Llamé a mi compañero.",call("3:11",0),despues=1.0,efectos=[["tono",1.1]]),
 l("d","M","¿La seis? Esa cámara la quitamos hace un año.",[[0,call("3:11",2)],[1.0,d("primer",dict(quien="guardia",expr="susto",calida=0),(540,900,1.0),(540,870,1.2))]],tel=True,despues=.7,efectos=[["golpe",1.0]]),
 l("e","N","Volví a mirar. Estaba de espaldas, delante de unas pantallas.",cam("control","CAM 6",{},(540,960,1.05),(540,1000,1.4),"SALA 6 · CERRADA",(3,11,0)),despues=.6),
 l("f","N","Conté las pantallas. Seis. Como las mías.",[[0,cam("control","CAM 6",{},(250,440,2.2),(830,680,2.2),"SALA 6 · CERRADA",(3,11,5))],[1.9,d("control",dict(on=6),(540,650,1.2),(540,700,1.05))]],despues=.6),
 l("g","N","Levanté la mano, muy despacio.",d("control",dict(on=6,mano=[[.4,0],[1.8,1]]),(560,950,1.1),(640,850,1.35)),despues=.7),
 l("h","N","Y en la cámara seis, alguien levantó la mano.",cam("control","CAM 6",dict(on=6,mano=[[.6,0],[1.9,1]]),(560,980,1.15),(600,900,1.5),"SALA 6 · CERRADA",(3,11,12)),despues=.8,efectos=[["susto",.6]]),
 l("i","M","Oye, hazme caso. No te gires.",[[0,call("3:12",40)],[1.1,d("primer",dict(quien="guardia",expr="susto",mx=[[.2,0],[1.2,.9]],calida=0),(540,880,1.1),(540,860,1.35))]],tel=True,despues=.7,efectos=[["crujido",1.7]])])
H("turno-de-noche-2","La cámara me grababa por la espalda. Detrás solo hay pared | Parte 2","La cámara seis lo está grabando a él. Y su compañero sabe algo que no debería saber.","¿Confías en Marcos? A: sí, quiere ayudarle. B: no, es él.","El compañero lo ve desde una cámara siete",V,dict(dibujo="control",p=dict(on=6,otro=1),cam=dict(n="CAM 6"),lineas=["CUENTA","OTRA VEZ"],etiqueta="PARTE 2",foco=[620,1000,1.2],brillo=1.8),
 dict(pregunta="¿Te fías de Marcos?",A="Sí, quiere ayudarle",B="No, él sabe demasiado",pie="Mañana, el final",voz="¿A, o be?"),[
 l("a","N","La cámara seis me estaba grabando a mí. Por la espalda.",cam("control","CAM 6",dict(on=6),(540,1050,1.7),(540,960,1.05),"",(3,12,0)),despues=.45),
 l("b","N","Pero detrás de mí solo hay una pared.",d("primer",dict(quien="guardia",expr="susto",mx=[[0,0],[1.4,-.9]],calida=0)),despues=.5),
 l("c","M","No te gires. ¿Cuántas personas ves en la pantalla?",call("3:12",60),tel=True,despues=.4),
 l("d","N","Una. Estoy yo solo.",cam("control","CAM 6",dict(on=6),(540,980,1.15),(540,1000,1.3),"",(3,12,10)),despues=.6),
 l("e","M","Cuenta otra vez.",[[0,call("3:13",70)],[.95,{"negro":1}]],tel=True,despues=.8,efectos=[["click",.95]]),
 l("f","N","Ahora había dos.",cam("control","CAM 6",dict(on=6,otro=1),(540,960,1.0),(640,960,1.15),"",(3,12,20)),despues=.9,efectos=[["susto",.02]]),
 l("g","N","La segunda estaba de pie, justo detrás de mi silla.",cam("control","CAM 6",dict(on=6,otro=1),(640,960,1.15),(760,800,1.7),"",(3,12,22)),despues=.6,efectos=[["crujido",1.8]]),
 l("h","N","Y entonces pensé una cosa. Marcos estaba en su casa.",[[0,d("primer",dict(quien="guardia",expr="susto",mx=[[0,.7],[1.5,0]],calida=0),(540,900,1.05),(540,880,1.2))],[1.8,call("3:13",85)]],despues=.5),
 l("i","N","¿Cómo sabes que hay dos?",call("3:13",88,z=(1.08,1.15)),despues=1.1),
 l("j","M","Porque yo te veo por la siete.",[[0,call("3:13",91,z=(1.15,1.25))],[1.25,d("primer",dict(quien="otro",sonrisa=[[.2,0],[1.4,1]]),(540,900,1.0),(540,880,1.25))]],tel=True,despues=.9,efectos=[["golpe",1.25]])])
s7=dict(otro=0)
H("turno-de-noche-3","No existe ninguna cámara siete. Hasta que se encendió | Parte 3","En el edificio hay seis cámaras. Esa noche se enciende la siete. Final de la historia.","¿Quién lleva el uniforme? A: el vigilante. B: lo que estaba detrás de él.","La cámara siete enseña a Marcos con alguien detrás",V,dict(dibujo="salon",p=dict(otro=1),cam=dict(n="CAM 7"),lineas=["NO TE","GIRES"],etiqueta="PARTE 3 · FINAL",foco=[480,980,1.15],brillo=1.6),
 dict(pregunta="¿Quién lleva el uniforme?",A="El vigilante",B="Lo que estaba detrás de él",pie="Y tú, no te gires",voz="¿A, o be?"),[
 l("a","N","En mi edificio no hay ninguna cámara siete.",d("control",dict(on=0),(540,700,1.3),(540,860,1.0)),despues=.4),
 l("b","N","Se lo dije a Marcos. Y se quedó callado.",call("3:14",100),despues=.9),
 l("c","M","Claro que hay una. Mírala.",call("3:14",104,z=(1.06,1.14)),tel=True,despues=.5),
 l("d","N","Se encendió una pantalla que lleva años rota.",d("control",dict(on=7,siete=1,s7=s7),(540,800,1.0),(540,260,2.4)),despues=.5,efectos=[["click",.1],["golpe",.15]]),
 l("e","N","Era un salón. Había un hombre en un sofá, hablando por teléfono.",cam("salon","CAM 7",{},(540,960,1.0),(540,960,1.45),"",(3,14,0)),despues=.5),
 l("f","N","Era Marcos.",[[0,cam("salon","CAM 7",{},(560,960,1.7),(580,950,1.9),"",(3,14,6))]],despues=.7),
 l("g","M","¿Qué ves? ¿Por qué te callas?",d("primer",dict(quien="chico",expr="normal",mx=[[0,0],[.8,.6]]),(540,900,1.0),(540,880,1.12)),tel=True,despues=.7),
 l("h","N","Detrás de él había alguien, de pie. Con mi uniforme.",[[0,cam("salon","CAM 7",dict(otro=1),(540,960,1.0),(440,960,1.25),"",(3,15,0))],[1.75,cam("salon","CAM 7",dict(otro=1),(400,860,1.6),(330,820,2.1),"",(3,15,2))]],despues=.8,efectos=[["susto",.02]]),
 l("i","N","Busqué mi silla en la cámara seis. Estaba vacía.",[[0,d("primer",dict(quien="guardia",expr="susto",my=[[0,0],[.9,.8]],calida=0))],[1.0,cam("control","CAM 6",dict(guardia=0,on=6),(540,1000,1.1),(540,1100,1.5),"",(3,15,5))]],despues=.8,efectos=[["golpe",1.0]]),
 l("j","N","Marcos, escúchame. No te gires.",[[0,d("salon",dict(otro=1),(460,960,1.2),(520,950,1.6))],[1.4,d("primer",dict(quien="guardia",expr="fija",sonrisa=[[.2,0],[1.2,.9]]),(540,900,1.05),(540,870,1.35))]],despues=.6,efectos=[["golpe",1.4]])])
# ---------------- LA NOTA DE VOZ
def au(**k):return [dict({"de":"ot","audio":"4:00","h":"3:10"},**k)]
def ch(ms,ck):return mv((1.0,1.05),v="ch2",nombre="Mamá",ck=ck,ms=ms)
H("la-nota-de-voz","Mi madre me mandó un audio. Estaba sentada a mi lado","Un audio de su madre, que está sentada a su lado. Y alguien llama a la puerta con la misma voz.","¿A quién le haces caso? A: abro la puerta. B: me quedo con mi madre en el sofá.","La madre del sofá y la de la puerta tienen la misma voz",{"N":22,"M":24},dict(dibujo="primer",p=dict(quien="madre",expr="fija",sonrisa=.8),lineas=["¿ES MI","MADRE?"],etiqueta="HISTORIA COMPLETA",foco=[540,1010,1.0],brillo=1.3),
 dict(pregunta="¿A quién le haces caso?",A="Abro la puerta",B="Me quedo con mi madre en el sofá",pie="",voz="¿A, o be?"),[
 l("a","N","Mi madre me mandó un audio. Mi madre estaba sentada a mi lado.",[[0,ch(au(),"3:10")],[1.85,d("sofa",{},(480,1000,1.3),(560,1000,1.15))]],despues=.4,efectos=[["mensaje",.05]]),
 l("b","N","Ella no había tocado el móvil en toda la noche.",d("sofa",dict(mira_h=[[0,0],[1,1]],baja_h=[[0,.6],[1,0]]),(560,1000,1.15),(690,950,1.7)),despues=.5),
 l("c","N","Bajé el volumen. Y le di a escuchar.",ch(au(),"3:11"),despues=.5,efectos=[["tecla",1.8]]),
 l("d","M","Hija, soy yo. Estoy en el portal. No encuentro las llaves.",[[0,ch(au(suena=[0,0,.4]),"3:11")],[1.3,d("primer",dict(quien="hija",expr="susto",mx=0),(540,900,1.0),(540,880,1.1))],[2.8,ch(au(suena=[0,.4,.6]),"3:11")]],tel=True,despues=.45),
 l("e","M","Ahora subo. Si hay alguien contigo, no le digas nada.",[[0,ch(au(suena=[0,.6,.7]),"3:12")],[1.1,d("sofa",dict(expr_h="susto",baja_h=.2,gira=[[.8,0],[2.0,1]]),(540,1000,1.05),(640,960,1.4))]],tel=True,despues=.8,efectos=[["golpe",1.1]]),
 l("f","N","Me quedé mirando la pantalla. No me atreví a girarme.",[[0,d("sofa",dict(expr_h="susto",gira=1,expr_m="fija"),(340,960,1.9),(380,960,1.7))],[1.8,d("sofa",dict(expr_h="susto",gira=1,expr_m="fija",sonrisa=[[.2,0],[1.3,.8]],luz=[[0,1],[1.2,.3]]),(690,950,2.0),(690,900,2.6))]],despues=.8,efectos=[["crujido",2.4]]),
 l("g","N","Entonces, llamaron a la puerta.",d("puerta",dict(golpes=[1.75,2.02,2.29],sombra=[[1.3,0],[1.7,1]]),(540,900,1.0),(560,880,1.2)),antes=.1,despues=1.3,efectos=[["golpes",1.65]]),
 l("h","N","Y mi madre, muy despacio, me agarró la mano.",d("sofa",dict(expr_h="susto",gira=1,expr_m="fija",mano=[[.6,0],[2.2,1]]),(540,980,1.15),(480,1000,1.7)),despues=.6),
 l("i","M","No abras, hija. Esa no soy yo.",d("primer",dict(quien="madre",expr="fija",sonrisa=[[.8,0],[2.2,.75]],mx=-.2),(540,920,1.0),(540,880,1.3)),color=True,despues=.8,efectos=[["susto",0]]),
 l("j","M","Hija, ábreme. No estás sola ahí dentro.",d("puerta",dict(golpes=[.02,.29,.56],sombra=1,pomo=[[.8,0],[1.5,1],[2.2,0],[2.8,1]]),(560,880,1.1),(700,880,1.6)),tel=True,despues=.8,efectos=[["golpes",-.08]]),
 l("k","N","Las dos tenían la misma voz.",d("primer",dict(quien="hija",expr="susto",mx=[[0,-.9],[.9,.9]]),(540,900,1.0),(540,880,1.2)),despues=.5)])
for k,g in G.items():
    os.makedirs(f"/home/claude/canal/historias/{k}",exist_ok=True);json.dump(g,open(f"/home/claude/canal/historias/{k}/guion.json","w"),ensure_ascii=False,indent=1)
