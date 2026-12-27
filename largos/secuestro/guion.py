"""Largo «¿Sobrevivirías a un secuestro? 8 decisiones». Situación inventada con consejos de guías oficiales (ONU, Oregon State University, Fairfax County).
Campo opcional: elige=(n,A,B) muestra las dos opciones y una cuenta atrás; sol="A"|"B" marca la buena al empezar la frase."""
VOCES=dict(N=12,S=11,M=22,P=9)
C0=(960,540,1.0)
def z(x,y,k):return (x,y,k)
G=[
("h1","N","Son las once de la noche. Vuelves a casa. Y una furgoneta frena a tu lado.",.3,[(0,"callev",dict(furgo=[[2.6,0],[4.1,1]]),z(960,560,1.0),z(900,600,1.12))],[("frena",3.0)]),
("h2","N","En diez segundos, te han secuestrado.",.5,[(0,"callev",dict(furgo=1,abre=[[0,0],[.5,1]],manos=1,expr="susto"),z(900,620,1.15),z(1000,640,1.5)),(1.5,"negro",{},C0,C0)],[("golpe",1.4),("portazo",1.5)]),
("h3","N","A partir de ahora, vas a tomar ocho decisiones. A, o be. Cada acierto, un punto.",.35,[(0,"marcador",{},z(960,540,1.0),z(960,540,1.05))],[("tecla",2.6),("tecla",3.1)]),
("h4","N","A ver si sales vivo.",.5,[(0,"primer",dict(expr="susto"),z(960,540,1.05),z(960,520,1.3))],[("golpe",.9)]),
("t0","","",2.4,[(0,"titulo",{},C0,z(960,540,1.05))],[("susto",.1)]),
# 1
("a1","N","Estás en el suelo de la furgoneta. Son tres. Van armados.",.4,[(0,"dentro",dict(expr="susto"),z(960,560,1.0),z(900,600,1.15))],[("motor",0)]),
("a2","N","A, pelear con todas tus fuerzas. Be, obedecer.",3.6,[(0,"dentro",dict(expr="susto"),z(900,600,1.15),z(900,600,1.2))],[],dict(elige=(1,"Pelear","Obedecer"))),
("a3","N","Es la be. Los primeros minutos son los más peligrosos de todo el secuestro. Ellos también están nerviosos.",.35,[(0,"dentro",dict(expr="fija",otros=1),z(1000,540,1.1),z(1150,480,1.5))],[],dict(sol="B")),
("a4","N","Las guías de Naciones Unidas lo dicen claro. Contra gente armada, no te resistas. Respira.",.6,[(0,"primer",dict(expr="fija"),z(960,540,1.0),z(960,530,1.15))],[]),
# 2
("b1","N","Te tapan los ojos. La furgoneta arranca.",.4,[(0,"primer",dict(expr="fija",venda=[[.3,0],[1.0,1]]),z(960,540,1.05),z(960,520,1.25))],[("motor",1.3)]),
("b2","N","A, preguntar adónde te llevan. Be, callarte y fijarte en todo.",3.6,[(0,"primer",dict(venda=1),z(960,540,1.1),z(960,530,1.18))],[],dict(elige=(2,"Preguntar adónde vamos","Callarme y escuchar"))),
("b3","N","La be. Habla solo si te preguntan. Pero escucha.",.4,[(0,"dentro",dict(venda=1),z(900,620,1.2),z(880,620,1.35))],[],dict(sol="B")),
("b4","N","Tres curvas. Un tren, muy cerca. Y luego, una campana. Suena cuatro veces.",.8,[(0,"sonidos",dict(v=[[0,0],[.9,1],[1.6,1],[2.0,2],[3.7,2],[4.2,3]]),z(960,540,1.0),z(960,540,1.06))],[("tren",1.5),("campana",3.6),("campana",4.5),("campana",5.4),("campana",6.3)]),
("b5","N","Acuérdate de eso.",.8,[(0,"primer",dict(venda=1),z(960,520,1.25),z(960,520,1.45))],[]),
# 3
("c1","N","Te sientan en una mesa. Te vacían los bolsillos. Y uno te pregunta quién eres.",.35,[(0,"mesa",dict(cosas=[[1.8,0],[3.2,4]]),z(960,560,1.0),z(960,600,1.12))],[("click",2.0),("llaves",2.5)]),
("c2","S","¿Qué llevas ahí? Explícamelo todo.",.35,[(0,"mesa",dict(cosas=4,cerca=1),z(960,420,1.3),z(960,380,1.6))],[],dict(tel=1)),
("c3","N","A, inventarte otra vida. Be, contar la verdad, con calma.",3.6,[(0,"mesa",dict(cosas=4),z(960,600,1.1),z(960,600,1.16))],[],dict(elige=(3,"Inventarme otra vida","Decir la verdad con calma"))),
("c4","N","La be. Tienen tu cartera y tu móvil. Prepárate para explicar cada cosa que llevas encima. Una mentira tonta te puede salir cara.",.6,[(0,"mesa",dict(cosas=4),z(960,720,1.6),z(960,740,2.0)),(3.4,"primer",dict(expr="fija"),z(960,540,1.05),z(960,530,1.2))],[("golpe",7.0)],dict(sol="B")),
# 4
("d1","N","Te encierran en un cuarto. Un colchón, una bombilla, y la ventana tapada con tablas.",.4,[(0,"cuarto",{},z(960,540,1.0),z(900,560,1.1))],[("portazo",.2),("llaves",1.0)]),
("d2","N","Por la noche, te dejan un plato de comida. Tienes el estómago cerrado.",.35,[(0,"cuarto",dict(plato=1,noche=1),z(1100,640,1.3),z(1180,760,1.8))],[("crujido",.3)]),
("d3","N","A, comer aunque no quieras. Be, no tocarlo.",3.6,[(0,"cuarto",dict(plato=1,noche=1),z(960,560,1.05),z(960,560,1.1))],[],dict(elige=(4,"Comer sin ganas","No tocar la comida"))),
("d4","N","La a. El miedo quita el hambre y la sed, pero tu cuerpo lo necesita. Come y bebe. Puede que un día te toque correr.",.6,[(0,"cuarto",dict(plato=1,noche=1,come=1),z(900,600,1.4),z(860,600,1.6))],[],dict(sol="A")),
# 5
("e1","N","Pasan los días. Nadie te dice nada.",.4,[(0,"cuarto",dict(rayas=[[0,1],[2.4,9]]),z(700,420,1.3),z(560,360,2.0))],[("rasca",.4),("rasca",1.0),("rasca",1.6)]),
("e2","N","A, dormir todo lo que puedas. Be, inventarte un horario.",3.6,[(0,"cuarto",dict(rayas=9),z(960,560,1.05),z(960,560,1.1))],[],dict(elige=(5,"Dormir todo lo posible","Inventarme un horario"))),
("e3","N","La be. Haz ejercicio a la misma hora. Repasa una película en tu cabeza. Cuenta los días.",.35,[(0,"cuarto",dict(rayas=9,pose="flexion"),z(900,600,1.2),z(860,640,1.4))],[],dict(sol="B")),
("e4","N","La mente también se queda encerrada. Tienes que darle algo que hacer.",.4,[(0,"primer",dict(expr="normal"),z(960,540,1.05),z(960,530,1.2))],[]),
("e5","N","Y cada tarde, a lo lejos, la misma campana. Cuatro veces.",1.0,[(0,"cuarto",dict(rayas=9,oye=1),z(960,560,1.1),z(840,520,1.4))],[("campana",2.0),("campana",2.9),("campana",3.8),("campana",4.7)]),
# 6
("f1","N","Hay uno que siempre trae el agua. Hoy, no se va. Se queda mirándote.",.4,[(0,"cuarto",dict(rayas=9,visita=1,abierta=1),z(960,540,1.0),z(1150,480,1.35))],[("llaves",.2),("crujido",.8)]),
("f2","N","A, no hablar con él jamás. Be, hablarle de tu familia.",3.6,[(0,"cuarto",dict(rayas=9,visita=1,abierta=1),z(1000,540,1.1),z(1000,540,1.15))],[],dict(elige=(6,"No hablarle jamás","Hablarle de mi familia"))),
("f3","N","La be. Que deje de ver un paquete y vea a una persona. Habla de tu gente. De cosas sencillas. Sin discutir.",.35,[(0,"cuarto",dict(rayas=9,visita=1,abierta=1,habla=1),z(900,560,1.3),z(860,540,1.5))],[],dict(sol="B")),
("f4","N","Pero nunca le digas que lo reconocerías.",.7,[(0,"visitante",{},z(960,540,1.0),z(960,480,1.35))],[("golpe",1.6)]),
# 7
("g1","N","Noche doce. Oyes pasos que se alejan. Y ves que la puerta no ha cerrado bien.",.6,[(0,"cuarto",dict(rayas=12,noche=1,rendija=1,mirap=1),z(1100,540,1.1),z(1480,520,1.8))],[("pasos",1.6),("golpe",3.6)]),
("g2","N","A, salir corriendo ahora mismo. Be, quedarte donde estás.",4.0,[(0,"cuarto",dict(rayas=12,noche=1,rendija=1,mirap=1),z(1200,540,1.2),z(1250,540,1.3))],[],dict(elige=(7,"Salir corriendo","Quedarme donde estoy"))),
("g3","N","Esta duele. Es la be. Los expertos dicen que solo intentes escapar si estás casi seguro de lograrlo.",.35,[(0,"primer",dict(expr="fija",mx=.8),z(960,540,1.05),z(960,520,1.25))],[],dict(sol="B")),
("g4","N","No sabes qué hay al otro lado. Ni cuántos son.",.5,[(0,"rendija",{},z(960,540,1.0),z(960,540,1.35))],[]),
("g5","N","Y al otro lado, había alguien. Mirando la puerta.",.9,[(0,"rendija",dict(alguien=[[.8,0],[1.6,1]]),z(960,540,1.35),z(960,500,1.8))],[("susto",1.4)]),
# 8
("i1","N","Día catorce. Un golpe tremendo. Luces. Gritos.",.3,[(0,"rescate",dict(luz=[[.9,0],[1.3,1]]),z(960,540,1.0),z(960,540,1.12))],[("portazo",1.0),("golpes",1.5),("golpes",2.2)]),
("i2","P","¡Policía! ¡Todos quietos!",.3,[(0,"rescate",dict(luz=1,poli=1),z(1000,520,1.1),z(1100,500,1.3))],[],dict(tel=1)),
("i3","N","A, correr hacia ellos. Be, tirarte al suelo.",3.0,[(0,"rescate",dict(luz=1,poli=1),z(960,560,1.05),z(960,560,1.1))],[],dict(elige=(8,"Correr hacia ellos","Tirarme al suelo"))),
("i4","N","La be. En ese momento, nadie sabe quién eres. Al suelo. Las manos, vacías y a la vista. Y no te muevas hasta que te lo digan.",.6,[(0,"rescate",dict(luz=1,poli=1,suelo=1),z(860,640,1.25),z(760,700,1.6))],[],dict(sol="B")),
("i5","N","Se acabó. Estás vivo.",.9,[(0,"primer",dict(expr="normal"),z(960,540,1.0),z(960,530,1.15))],[]),
# final
("p1","N","¿Cuántas has acertado? Apúntalo en los comentarios.",.4,[(0,"marcador",dict(fin=1),z(960,540,1.0),z(960,540,1.06))],[]),
("p2","N","Pero queda una cosa.",.8,[(0,"negro",{},C0,C0)],[]),
("q1","N","Han pasado tres semanas. De los tres, falta uno por detener. El que te traía el agua.",.4,[(0,"tucasa",{},z(960,540,1.0),z(860,580,1.15)),(3.6,"visitante",{},z(960,540,1.1),z(960,500,1.3))],[("golpe",4.4)]),
("q1b","N","Y tú nunca has querido saber dónde te tuvieron.",.5,[(0,"tucasa",{},z(800,580,1.3),z(760,600,1.5))],[]),
("q2","N","Son las cuatro de la tarde. Pasa un tren.",.7,[(0,"tucasa",dict(dia=1,despierto=1),z(960,560,1.05),z(1050,520,1.2))],[("tren",1.6)]),
("q3","N","Y entonces, suena una campana.",.5,[(0,"tucasa",dict(dia=1,despierto=1,expr="fija"),z(800,600,1.4),z(760,600,1.7))],[]),
("q4","N","Una. Dos. Tres. Cuatro.",1.0,[(0,"primer",dict(expr="susto",dia=1),z(960,540,1.0),z(960,510,1.5))],[("campana",.05),("campana",.95),("campana",1.85),("campana",2.75)]),
("q5","N","Te asomas a la ventana. Hay tres curvas hasta la vía.",.5,[(0,"vista",{},z(960,540,1.0),z(1000,560,1.15))],[]),
("q6","N","Y en el edificio de enfrente, una sola bombilla encendida.",.7,[(0,"vista",dict(bombilla=[[1.2,0],[1.6,1]]),z(1000,560,1.15),z(1240,430,2.2))],[("click",1.4),("golpe",2.6)]),
("q7","N","Nunca te llevaron lejos.",2.2,[(0,"vista",dict(bombilla=1,alguien=[[1.3,0],[2.1,1]]),z(1240,430,2.2),z(1262,420,3.2))],[("susto",1.9)]),
]
FIN=dict(A="Llamar a la policía",B="Cerrar la persiana",voz="¿Qué prefieres? ¿A, o be?",tras=.2,seg=7,quien="tu")
TITULO="¿Sobrevivirías a un secuestro? 8 decisiones, A o B"
MUSICA=[("h1","pulso",61,1.0),("a1","pulso",62,.85),("c1","piano",63,.9),("d1","caja",64,.8),("f1","piano",65,.9),("g1","pulso",66,1.0),("p1","piano",67,.8),("q1","caja",68,1.0),("q4","pulso",69,1.0)]
CORTES=["a1","b1","c1","d1","e1","f1","g1","i1","p1","q1"]
LATIDOS=[("h1","h2"),("g1","g5"),("i1","i4"),("q3","q7")]
