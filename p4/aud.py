from tl import T,X,END,OP
from sonido import *
empieza(END);s=lambda k:T[k][0];e=lambda k:T[k][1];LUZ=e("f")-.12
sub(.02,.8,55);creak(.5,1.6,.24);linea(s("b"),e("b"));linea(s("e"),e("e"));linea(s("i"),e("i"))
riser(LUZ,1.0,.14);click(LUZ);sub(LUZ+.05,.5)
sub(s("g")-.1,.35);riser(s("h")-.1,1.8,.24);sub(s("h")-.1,.95,68);sub(e("j")-.5,.5)
creak(s("k")+.6,1.9,.34);riser(s("l")-.05,2.2,.3);sub(s("l")-.05,1.0,70);riser(e("n")+.45,2.4,.3);sub(e("n")+.5,1.2,48)
latido(s("h"),e("n"))
termina(X,T,OP,corte=e("n")+.45)
