"""Vídeo largo «Alguien alquila una habitación en mi piso. Vivo solo».
Cada línea: (id, voz, texto, pausa después, [(segundo, escena, parámetros, (x,y,zoom) inicio, (x,y,zoom) fin)], [(efecto, segundo)], opciones)
Voces: N Adrián (9), S la compañera (24), C casero (11), P policía (22)."""
VOCES=dict(N=9,S=24,C=11,P=22)
C0=(960,540,1.0)
def z(x,y,k):return (x,y,k)
ms=lambda n:dict(ms=CHAT[:n])
CHAT=[(1,"Hola. ¿La habitación sigue libre?"),(0,"Sí. ¿Haces ruido al andar?"),(1,"No. ¿Qué tal es el chico?"),(0,"Muy bueno. Se duerme a las doce. Habla en sueños."),(0,"Nunca cuenta los yogures."),(1,"¿Y le parece bien que venga alguien?"),(0,"No lo sabe."),(0,"Tampoco sabe que yo vivo aquí."),(1,"¿Cuánto tiempo llevas?"),(0,"Tres años y un mes."),(1,"¿Y por qué te vas?"),(0,"Porque esta mañana ha medido el pasillo."),(0,"Adrián."),(0,"Llevas la camiseta al revés.")]
G=[
# --- gancho
("h1","N","Encontré mi propio piso en una página de alquileres.",.25,[(0,"web",dict(foto=1),z(700,560,1.25),z(760,560,1.12))],[("click",.05)]),
("h2","N","Las fotos eran de mi casa. Con mis cosas dentro.",.3,[(0,"web",dict(foto=2),z(640,560,1.35),z(640,560,1.5)),(1.9,"primer",dict(quien="adri",expr="susto",pantalla=1),z(960,560,1.0),z(960,540,1.12))],[("click",0)]),
("h3","N","Pero no se alquilaba mi casa. Se alquilaba una habitación.",.3,[(0,"web",dict(foto=1),z(1400,520,1.35),z(1400,500,1.55))],[]),
("h4","N","Una habitación que mi piso no tiene.",.9,[(0,"plano",dict(ve=4,roja=[[.6,0],[1.1,1]]),z(960,540,.95),z(1300,540,1.4))],[("golpe",1.0)]),
("t0","","",2.6,[(0,"titulo",{},C0,z(960,540,1.05))],[("susto",0.1)]),
# --- normalidad
("a1","N","Me llamo Adrián. Vivo solo, en un tercero sin ascensor, desde hace tres años.",.35,[(0,"fachada",{},z(960,620,1.0),z(1010,470,1.35)),(3.0,"salon",dict(adri=1),z(960,540,1.0),z(960,560,1.08))],[]),
("a2","N","Un salón, una cocina, un baño y mi cuarto. Nada más.",.35,[(0,"plano",dict(ve=[[0.2,0],[3.0,4]]),z(960,540,1.0),z(960,540,1.06))],[("tecla",.4),("tecla",1.2),("tecla",1.9),("tecla",2.6)]),
("a3","N","Y una planta. No la riego nunca. No sé cómo sigue viva.",.5,[(0,"maceta",dict(vida=1),z(960,560,1.05),z(960,500,1.25))],[]),
("a4","N","Me pasaban cosas raras, pero de las normales. Los yogures me duraban poco. La luz me salía cara.",.3,[(0,"cocina",dict(nevera=1,yog=2,adri=1),z(1000,540,1.0),z(1330,520,1.4)),(5.0,"cocina",dict(nevera=1,yog=1),z(1420,470,1.9),z(1420,470,2.0))],[("crujido",.9)]),
("a5","N","Pero nunca hice caso.",.7,[(0,"salon",dict(adri=1,espejo=1),z(960,540,1.15),z(760,540,1.3))],[]),
# --- el anuncio
("b1","N","Aquella noche no podía dormir. Eran las tres y diez.",.35,[(0,"dormitorio",dict(adri="sentado"),z(960,560,1.0),z(900,600,1.12)),(2.4,"reloj",{},z(960,540,1.0),z(960,540,1.15))],[("tecla",2.5),("tecla",3.2)]),
("b2","N","Estaba mirando pisos más baratos. Y en la segunda página, vi mi sofá.",.45,[(0,"salon",dict(adri=1,luz=.35,portatil=1),z(960,560,1.15),z(960,560,1.3)),(2.3,"web",dict(lista=1),z(960,540,1.0),z(620,640,1.6))],[("click",1.9),("golpe",4.6)]),
("b3","N","Pensé que sería uno parecido. Hasta que vi la manta. Y la mancha de café de la manta.",.45,[(0,"web",dict(foto=1),z(660,560,1.2),z(660,620,1.5)),(3.4,"web",dict(foto=1,mancha=1),z(760,640,2.3),z(760,640,2.9))],[("click",0)]),
("b4","N","Abrí la siguiente foto. Era mi cocina. Y en el fregadero estaba mi taza.",.4,[(0,"web",dict(foto=2),z(660,560,1.2),z(560,560,1.6)),(3.0,"web",dict(foto=2),z(500,560,2.4),z(500,560,2.9))],[("click",.1)]),
("b5","N","La había dejado allí esa misma mañana.",.7,[(0,"primer",dict(quien="adri",expr="susto",pantalla=1),z(960,560,1.05),z(960,530,1.3))],[]),
("b6","N","Alguien había hecho esa foto ese mismo día.",.8,[(0,"cocina",dict(luz=.25,sombra=[[0.3,0],[2.2,1]]),z(960,540,1.05),z(760,540,1.25))],[("golpe",1.7),("camara",.4)]),
("c1","N","Entonces leí el texto.",.3,[(0,"web",dict(foto=1),z(960,540,1.1),z(1400,560,1.5))],[]),
("c2","S","Se alquila habitación interior. Trescientos euros. Ideal para una persona silenciosa.",.4,[(0,"web",dict(foto=1,texto=1),z(1400,560,1.6),z(1400,600,1.75))],[],dict(nosub=1)),
("c3","S","Se comparte piso con un chico. No molesta.",.5,[(0,"web",dict(foto=1,texto=2),z(1400,640,1.75),z(1400,660,1.95))],[],dict(nosub=1)),
("c4","N","El chico era yo.",.9,[(0,"primer",dict(quien="adri",expr="fija",pantalla=1),z(960,540,1.2),z(960,520,1.45))],[("golpe",.8)]),
("c5","N","Abajo del todo, había un plano.",.25,[(0,"web",dict(foto=1,texto=2,baja=[[0,0],[1.4,1]]),z(960,540,1.05),z(960,560,1.1))],[]),
("c6","N","Mi salón. Mi cocina. Mi baño. Mi cuarto.",.45,[(0,"plano",dict(ve=[[0,0],[.1,1],[.9,1],[1.0,2],[1.7,2],[1.8,3],[2.5,3],[2.6,4]]),z(960,540,1.0),z(960,540,1.06))],[("tecla",.1),("tecla",1.0),("tecla",1.8),("tecla",2.6)]),
("c7","N","Y al fondo del pasillo, detrás de mi estantería, había otra. Pintada de rojo.",1.0,[(0,"plano",dict(ve=4,roja=[[2.6,0],[3.4,1]],flecha=1),z(960,540,1.05),z(1380,540,1.55))],[("golpe",3.2)]),
# --- casero y medidas
("d1","N","No dormí. A las nueve llamé al casero.",.3,[(0,"salon",dict(adri=1,dia=1,expr="fija"),z(960,540,1.1),z(960,520,1.25))],[]),
("d2","N","Oiga, ¿cuántas habitaciones tiene mi piso?",.3,[(0,"llamada",dict(habla="adri"),C0,z(940,540,1.03))],[("tono",-.1)]),
("d3","C","Dos, hombre. La tuya, y la pequeña del fondo.",.35,[(0,"llamada",dict(habla="casero"),z(980,540,1.0),z(1020,540,1.06))],[],dict(tel=1)),
("d4","C","Pensaba que la usabas de trastero.",.5,[(0,"llamada",dict(habla="casero",expr="susto"),z(1020,540,1.06),z(1040,540,1.1))],[],dict(tel=1)),
("d5","N","Yo no había visto esa habitación en mi vida.",.7,[(0,"pared",dict(ax=700,espalda=1,dia=1),z(960,540,1.0),z(1010,560,1.15))],[]),
("e1","N","Busqué un metro. Primero medí por fuera, en el descansillo. Nueve metros.",.35,[(0,"rellano",dict(cinta=[[.8,0],[3.6,1]]),z(960,560,1.0),z(960,560,1.05)),(3.5,"plano",dict(ve=4,med=1),z(960,540,1.0),z(960,560,1.04))],[("cinta",1.2)]),
("e2","N","Luego medí por dentro. Seis y medio.",.4,[(0,"plano",dict(ve=4,med=[[0,1],[1.6,2]]),z(960,560,1.04),z(960,560,1.08))],[("cinta",.3)]),
("e3","N","Me faltaban dos metros y medio de casa.",.8,[(0,"plano",dict(ve=4,med=[[0,2],[.9,3]],roja=[[.6,0],[1.4,.55]]),z(1000,560,1.1),z(1400,540,1.6))],[("golpe",1.4)]),
("e4","N","Fui a la pared del fondo. Di dos golpes. Sonaba a hueco.",.4,[(0,"pared",dict(ax=880,brazo=1,golpes=[1.75,2.05],reves=1,mx=.6),z(960,540,1.0),z(900,520,1.4))],[("hueco",1.75),("hueco",2.05)]),
("e5","N","Di dos golpes más.",1.5,[(0,"pared",dict(ax=880,brazo=1,golpes=[1.0,1.3],reves=1,mx=.6,expr="fija"),z(900,520,1.4),z(900,500,1.55))],[("hueco",1.0),("hueco",1.3)]),
("e6","N","Y desde el otro lado, me devolvieron uno.",.9,[(0,"primer",dict(quien="adri",expr="susto",my=.1,mx=[[0,0],[.5,.9]],reves=1),z(960,540,1.15),z(960,520,1.45))],[("hueco2",-.55),("golpe",2.3)]),
("f1","N","Salí corriendo y llamé a la policía. Movieron la estantería. Golpearon la pared.",.7,[(0,"rellano",dict(corre=1),z(960,560,1.05),z(860,560,1.15)),(2.2,"pared",dict(est=-330,poli=1,ax=330,reves=1,expr="fija"),z(960,540,1.0),z(960,540,1.1))],[("golpes",4.6)]),
("f2","N","No contestó nadie.",.5,[(0,"pared",dict(est=-330,poli=1,ax=330,reves=1,expr="fija"),z(960,540,1.1),z(1000,540,1.2))],[]),
("f3","P","Aquí no hay ninguna puerta. Intente descansar.",.5,[(0,"primer",dict(quien="guardia",expr="normal"),z(960,540,1.05),z(960,530,1.15))],[]),
("f4","N","Se fueron. Y me quedé solo. O eso quería creer.",.8,[(0,"pared",dict(est=-330,ax=560,espalda=1,oscuro=.28,aliento=1),z(960,540,1.0),z(1120,540,1.25))],[("crujido",.1),("click",1.0)]),
# --- la foto siete
("g1","N","Volví a abrir el anuncio. Había una foto que no había visto. La número siete.",.35,[(0,"web",dict(foto=1,texto=2,hora="22:40"),z(760,560,1.05),z(660,620,1.2)),(2.6,"web",dict(foto=6,cuenta=7,hora="22:40",carga=[[0,0],[1.8,0],[2.6,1]]),z(660,560,1.2),z(660,560,1.35))],[("click",2.6)]),
("g2","N","Era yo. Peinándome. Mirando directamente a la cámara.",.7,[(0,"mirada",dict(peine=1,papel=1),z(960,540,1.0),z(960,520,1.25))],[("golpe",.2),("camara",.05)]),
("g3","N","Pero yo no había mirado a ninguna cámara.",.6,[(0,"primer",dict(quien="adri",expr="susto",pantalla=1,reves=1),z(960,540,1.1),z(960,520,1.3))],[]),
("g4","N","Yo me estaba mirando en el espejo del pasillo.",1.1,[(0,"pared",dict(est=-330,ax=560,espalda=1,oscuro=.30,aliento=1),z(1100,540,1.1),z(1300,520,1.75))],[("susto",2.6)]),
("i1","N","Ese espejo ya estaba en la pared cuando alquilé el piso.",.4,[(0,"pared",dict(est=-330,oscuro=.30,aliento=1),z(1300,540,1.3),z(1300,520,1.7))],[]),
("i2","N","Me senté en la otra punta del pasillo, sin perderlo de vista. Y escribí al anuncio, haciéndome pasar por otro.",.5,[(0,"tunel",{},z(960,540,1.0),z(960,520,1.18))],[("tecla",4.4),("tecla",4.6),("tecla",4.9),("tecla",5.05)]),
# --- la conversación
("j1","N","Hola. ¿La habitación sigue libre?",.9,[(0,"chat",ms(1),C0,C0)],[("tecla",0),("tecla",.4),("tecla",.9)],dict(nosub=1)),
("j2","S","Sí. ¿Haces ruido al andar?",.6,[(0,"chat",ms(2),C0,z(1000,540,1.03))],[("mensaje",-.1)],dict(nosub=1)),
("j3","N","No. ¿Qué tal es el chico?",.8,[(0,"chat",ms(3),z(1000,540,1.03),z(1000,540,1.03))],[("tecla",0),("tecla",.5)],dict(nosub=1)),
("j4","S","Muy bueno. Se duerme a las doce. Habla en sueños.",.45,[(0,"chat",ms(4),z(1000,540,1.03),z(1010,540,1.05))],[("mensaje",-.1)],dict(nosub=1)),
("j4b","S","Nunca cuenta los yogures.",.9,[(0,"chat",ms(5),z(1010,540,1.05),z(1010,540,1.06))],[("mensaje",-.1)],dict(nosub=1)),
("j5","N","¿Y le parece bien que venga alguien?",1.3,[(0,"chat",dict(ms=CHAT[:6],escribe=[[1.9,0],[2.0,1]]),z(1010,540,1.06),z(1020,540,1.08))],[("tecla",0),("tecla",.4)],dict(nosub=1)),
("j6","S","No lo sabe.",1.5,[(0,"chat",dict(ms=CHAT[:7],escribe=[[1.2,0],[1.3,1]]),z(1020,540,1.08),z(1040,560,1.12))],[("mensaje",-.1)],dict(nosub=1)),
("j7","S","Tampoco sabe que yo vivo aquí.",1.2,[(0,"chat",dict(ms=CHAT[:8]),z(1040,560,1.12),z(1200,640,1.4))],[("mensaje",-.1),("golpe",1.8)],dict(nosub=1)),
("k1","N","Me temblaban los dedos. Le pregunté cuánto tiempo llevaba.",.6,[(0,"primer",dict(quien="adri",expr="susto",pantalla=1,reves=1),z(960,540,1.1),z(960,530,1.25))],[("tecla",2.0),("tecla",2.3)]),
("k2","S","Tres años y un mes.",.6,[(0,"chat",dict(ms=CHAT[:10]),z(1000,540,1.04),z(1040,560,1.1))],[("mensaje",-.1)],dict(nosub=1)),
("k3","N","Yo llevaba tres años. Ella estaba allí antes que yo.",.8,[(0,"primer",dict(quien="adri",expr="fija",pantalla=1,reves=1),z(960,540,1.2),z(960,520,1.35))],[("golpe",2.6)]),
("k4","N","¿Y por qué te vas?",1.1,[(0,"chat",dict(ms=CHAT[:11],escribe=[[.9,0],[1.0,1]]),z(1040,560,1.06),z(1040,560,1.08))],[("tecla",0),("tecla",.4)],dict(nosub=1)),
("k5","S","Porque esta mañana ha medido el pasillo.",1.1,[(0,"chat",dict(ms=CHAT[:12]),z(1040,560,1.08),z(1200,640,1.35))],[("mensaje",-.1),("golpe",2.0)],dict(nosub=1)),
("k6","N","Dejé de escribir. Ella no.",1.2,[(0,"chat",dict(ms=CHAT[:12],escribe=1,quieto=1),z(1200,700,1.5),z(1200,760,1.7))],[]),
("k7","S","Adrián. Llevas la camiseta al revés.",1.1,[(0,"chat",dict(ms=CHAT[:13]),z(1200,640,1.35),z(1200,640,1.38)),(.95,"chat",dict(ms=CHAT[:14]),z(1200,640,1.38),z(1200,660,1.5))],[("mensaje",-.1),("mensaje",.9)],dict(nosub=1)),
("k8","N","Miré hacia abajo. Era verdad.",1.2,[(0,"primer",dict(quien="adri",expr="fija",pantalla=1,reves=1,my=[[0,0],[.5,1.2]]),z(960,560,1.1),z(960,860,2.1))],[("susto",1.9)]),
# --- el espejo
("l1","N","Levanté la vista hacia el espejo. En el cristal había vaho.",.45,[(0,"tunel",dict(vaho=1),z(960,520,1.2),z(1010,430,2.2)),(2.6,"cristal",dict(vaho=1),z(960,540,1.0),z(960,520,1.15))],[]),
("l2","N","Lo limpié con la mano. No se iba.",.8,[(0,"cristal",dict(vaho=1,mano=[[.3,0],[1.0,1],[1.6,0],[2.2,1]]),z(960,530,1.1),z(960,520,1.25))],[("frota",.4),("frota",1.0)]),
("l3","N","Estaba por dentro.",1.5,[(0,"mirada",dict(vaho=1,mano=1,expr="susto"),z(960,540,1.05),z(960,520,1.3))],[("susto",1.7),("respira",.2)]),
("m1","N","Tiré del marco. No pesaba. Era una puerta.",.8,[(0,"pared",dict(est=-330,ax=1010,brazo=1,oscuro=.30,abre=[[.9,0],[3.0,1]],reves=1,mx=.8,expr="fija"),z(1150,540,1.25),z(1260,540,1.5))],[("click",.8),("crujido",1.2)]),
("m2","N","Detrás había una habitación pequeña. Una cama hecha. Una lámpara encendida. Y una silla, mirando hacia mi pasillo.",.8,[(0,"oculta",{},z(960,540,1.0),z(700,600,1.25)),(3.6,"oculta",{},z(560,520,1.5),z(640,520,1.5)),(5.3,"oculta",{},z(1300,600,1.2),z(1420,620,1.7))],[("golpe",7.2)]),
("m3","N","No había nadie. La ventana del patio estaba abierta. Y el té todavía echaba humo.",.8,[(0,"oculta",{},z(700,480,1.35),z(560,400,1.7)),(3.5,"oculta",{},z(1000,640,2.0),z(1000,620,2.5))],[("viento",0)]),
("n1","N","Sobre la cama había una libreta. Tres años de mi vida, con la letra muy pequeña.",.5,[(0,"libreta",dict(cerrada=1),z(960,540,1.0),z(960,540,1.15)),(2.2,"libreta",dict(pag=0,u=1),z(960,540,1.0),z(960,560,1.2))],[("papel",2.1)]),
("n2","S","Día doce. Se ha dejado las llaves dentro. Le he abierto yo. Cree que no cerró bien.",.5,[(0,"libreta",dict(pag=1,u=[[0,0],[5.2,1]]),z(960,540,1.05),z(960,560,1.2))],[("papel",-.2)],dict(nosub=1)),
("n3","S","Día cuatrocientos. Hoy ha llorado. Le he dejado el último yogur.",.7,[(0,"libreta",dict(pag=2,u=[[0,0],[4.2,1]]),z(960,540,1.05),z(960,560,1.2))],[("papel",-.2)],dict(nosub=1)),
("n4","S","Día mil noventa. Ha encontrado el anuncio. Qué pena. Era buen compañero.",.6,[(0,"libreta",dict(pag=3,u=[[0,0],[4.8,1]]),z(960,540,1.05),z(960,560,1.2))],[("papel",-.2)],dict(nosub=1)),
("n5","N","Y en la última página, una sola línea.",.5,[(0,"libreta",dict(pag=4,u=0),z(960,540,1.05),z(960,540,1.2))],[("papel",0)]),
("n6","S","La planta se riega los jueves.",1.3,[(0,"libreta",dict(pag=4,u=[[0,0],[1.9,1]]),z(960,540,1.2),z(960,540,1.5))],[],dict(nosub=1)),
# --- después
("o1","N","Cambié la cerradura. Tapié la habitación, ladrillo a ladrillo. El anuncio desapareció.",.4,[(0,"ladrillos",dict(n=[[1.4,1],[4.2,8]]),z(960,560,1.0),z(960,540,1.1))],[("llaves",.3),("ladrillo",1.9),("ladrillo",2.6),("ladrillo",3.3),("ladrillo",4.0)]),
("o2","N","Y la planta empezó a secarse.",.4,[(0,"maceta",dict(vida=[[0,1],[2.4,.25]],dia=1),z(960,520,1.1),z(960,540,1.2))],[]),
("o3","N","No la regué. Verla morir me tranquilizaba. Quería decir que estaba solo.",.6,[(0,"salon",dict(adri=1,dia=1,vida=.12),z(960,540,1.0),z(1330,560,1.5))],[]),
("o4","N","Pasaron tres semanas.",1.0,[(0,"fachada",dict(tarde=1),z(960,560,1.0),z(960,520,1.1))],[]),
("p1","N","Esta noche me he despertado a las tres y diez. He ido a por agua. Y he pasado junto a la planta.",.6,[(0,"reloj",{},z(960,540,1.0),z(960,540,1.1)),(2.4,"cocina",dict(luz=.35,adri=1,taza=1),z(960,540,1.0),z(900,540,1.1)),(4.2,"salon",dict(luz=.25,pie=1,vida=.25,hoja=1),z(1100,540,1.0),z(1450,600,1.4))],[("tecla",.2),("pasos",4.2)]),
("p2","N","Tenía una hoja nueva.",1.0,[(0,"maceta",dict(vida=.2,hoja=[[.2,0],[1.4,1]]),z(960,540,1.1),z(1010,470,1.5))],[]),
("p3","N","He tocado la tierra.",1.1,[(0,"maceta",dict(vida=.2,hoja=1,mano=[[0,0],[1.1,1]]),z(960,620,1.4),z(960,700,1.7))],[]),
("p4","N","Estaba mojada.",1.6,[(0,"primer",dict(quien="adri",expr="susto"),z(960,540,1.15),z(960,520,1.5))],[("gota",-.7),("susto",1.4)]),
("q1","N","He buscado el anuncio. Había vuelto. El mismo piso. El mismo chico.",.5,[(0,"web",dict(foto=1,texto=2),z(960,540,1.0),z(1250,600,1.35))],[("click",.1)]),
("q2","N","Pero en el plano, la habitación roja ya no estaba al fondo del pasillo.",.6,[(0,"plano",dict(ve=4,tapiada=1),z(960,540,1.0),z(1380,540,1.5))],[]),
("q3","N","Estaba encima de mi cama.",1.0,[(0,"plano",dict(ve=4,tapiada=1,techo=[[.2,0],[1.1,1]]),z(1250,480,1.3),z(1085,330,1.9))],[("golpe",1.0)]),
("q4","N","Y debajo, ponía: alquilada.",2.6,[(0,"web",dict(foto=1,texto=2,estado=[[1.0,0],[1.05,1]]),z(1300,420,1.4),z(1400,330,2.0)),(2.3,"dormitorio",dict(adri="mira",trampa=[[1.0,0],[2.2,1]]),z(960,600,1.1),z(960,350,1.3))],[("golpe",1.2),("crujido",3.2)]),
]
FIN=dict(A="Mirar en el techo",B="Irme sin mirar",voz="¿Qué prefieres? ¿A, o be?",tras=.2,seg=7)
TITULO="Alguien alquila una habitación en mi piso. Vivo solo"
MUSICA=[("h1","pulso",31,1.0),("a1","piano",32,.8),("b1","pulso",33,.85),("d1","piano",34,.9),("g1","pulso",35,1.0),("j1","pulso",36,.8),("l1","caja",37,.9),("n1","caja",38,1.0),("o1","piano",39,.9),("p1","pulso",40,1.0)]
CORTES=["a1","b1","d1","g1","o1","p1"]
