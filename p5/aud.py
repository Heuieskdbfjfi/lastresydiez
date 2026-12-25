from tl import T,X,END,OP
from sonido import *
empieza(END);s=lambda k:T[k][0];e=lambda k:T[k][1]
sub(.02,.8,55);sub(s("b")-.1,.3);tick(s("c")-.1);riser(s("d")+.05,.9,.1);sub(s("d"),.4)
for k in range(6):tick(s("e")-.15+k*(s("f")-s("e"))/6,.14)
d=(e("g")-s("g"))/3
for k in range(3):sub(s("g")-.1+k*d,.6+.15*k,58+8*k,1.2)
golpes(s("h")-.95,.6);golpes(e("h")+.02,.4);linea(s("h"),e("h"))
llaves(s("i")+.9,.06);llaves(s("j")-.15,.17);llaves(s("j")+.9,.12);riser(s("j")-.1,1.6,.22);sub(s("j")-.1,1.0,68)
riser(s("m")-.05,1.6,.16);sub(s("m")-.05,.6);tick(e("m")+.2,.2);riser(s("n")+1.4,2.0,.3);sub(e("m")+.5,.7)
sub(e("n")+.05,1.0,66);sub(e("n")+.7,1.2,48);creak(e("n")+1.5,1.1,.32)
latido(s("d"),e("n")+.6,.12,.42)
termina(X,T,OP,corte=e("n")+.7)
