import sys;sys.path.insert(0,"/home/claude/canal/kit")
from voces import graba
N,O,M=12,22,24
graba([("a","Hay una mujer en mi armario. Y dice que esta casa es suya.",N),
("b","Señor, no cuelgue. ¿Está seguro de que esa es su casa?",O),
("c","Claro que sí. Es mi cama. Es mi armario.",N),
("d","En la pared tengo tres fotos mías.",N),
("e","Pues encienda la luz, y mírelas.",O),
("f","Y encendí la luz.",N),
("g","En las tres fotos salía la misma mujer.",N),
("h","Y en ninguna estaba yo.",N),
("i","Señor, ¿cuánto tiempo lleva viviendo ahí?",O),
("j","Abrí la boca para contestar. Y no lo sabía.",N),
("k","Entonces, se abrió el armario.",N),
("l","Era ella. La mujer de las fotos.",N),
("m","Por favor, no me haga daño.",M),
("n","Coja lo que quiera. Como la otra vez.",M)],"/home/claude/canal/p4/vo_12")
