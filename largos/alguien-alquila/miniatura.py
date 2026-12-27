import sys;sys.path.insert(0,"/home/claude/canal/kit")
import cairocffi as C,numpy as np,cv2,dibujo_largo as D
from dibujo import P,L,INK,PIEL,ROJO,CAL,cara
W,H=1280,720;s=C.ImageSurface(C.FORMAT_RGB24,W,H);c=C.Context(s);l=L(c,1.0);c.set_source_rgb(.035,.05,.11);c.paint()
c.save();c.translate(505,28);c.scale(.565,.565);c.translate(-300,-150);c.rectangle(-900,-900,4000,4000)
D.habit(l,P(dict(ve=4,roja=1),_t=0));c.restore();l.caja(1062,130,172,238,(.86,.24,.22),0);l.txt(1147,322,'?',210,(1,1,1),centro=True)
l.luz(210,420,620,(.4,.65,1),.38)
x,y=250,400;l.pts([(-60,900),(-10,690),(150,640),(350,640),(510,690),(560,900)],16,INK,True,D.VERDE);l.pts([(x,540),(x,650)],92,INK);l.pts([(x,540),(x,650)],68,PIEL);cara(l,x,y,205,"adri","susto",(.95,.1));D.pelo(l,x,y,205,False,(.95,.1))
def t(tx,x,y,z,col):
    c.select_font_face("Montserrat",0,1);c.set_font_size(z);c.move_to(x,y);c.text_path(tx);c.set_source_rgb(0,0,0);c.set_line_width(z*.20);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(*col);c.fill();c.new_path()
t("VIVO SOLO.",500,588,112,(1,1,1));t("¿QUIÉN VIVE AHÍ?",500,684,72,(1,.80,.28))
a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4)[...,:3];cv2.imwrite("/home/claude/canal/largos/alguien-alquila/miniatura.jpg",cv2.convertScaleAbs(a,alpha=1.06),[1,93])
