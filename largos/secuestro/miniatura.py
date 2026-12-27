import sys;sys.path.insert(0,"/home/claude/canal/kit")
import cairocffi as C,numpy as np,cv2,dibujo_largo2 as X
from dibujo_largo2 import *
W_,H_=1280,720;s=C.ImageSurface(C.FORMAT_RGB24,W_,H_);c=C.Context(s);l=L(c,1.0);c.set_source_rgb(.05,.07,.14);c.paint();l.luz(900,60,900,CAL,.6)
for x,y,r in((830,190,96),(1010,150,112),(1190,200,96)):
    l.pts([(x-r*1.35,760),(x-r*.9,y+r*.8),(x+r*.9,y+r*.8),(x+r*1.35,760)],0,INK,True,(0,0,.01),curva=False);cara(l,x,y,r,"otro","normal",(-.9,.3))
x,y=300,370;l.pts([(-40,900),(20,690),(180,620),(420,620),(580,690),(640,900)],16,INK,True,MO);l.pts([(x,520),(x,640)],100,INK);l.pts([(x,520),(x,640)],76,PIEL);cara(l,x,y,225,"tu","susto",(.9,-.2))
def t(tx,x,y,z,col):
    c.select_font_face("Montserrat",0,1);c.set_font_size(z);c.move_to(x,y);c.text_path(tx);c.set_source_rgb(0,0,0);c.set_line_width(z*.20);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke_preserve();c.set_source_rgb(*col);c.fill();c.new_path()
t("¿SALES VIVO?",560,476,88,(1,1,1))
for k,(q,tx,col) in enumerate((("A","PELEAR",ROJO),("B","OBEDECER",(1,.80,.28)))):
    x0=560+k*310;w=296;l.red(x0,515,w,104,34,(.07,.09,.17),9,col);l.circ(x0+54,567,36,col,0);l.txt(x0+54,585,q,50,INK,centro=True);c.select_font_face("Montserrat",0,1);c.set_font_size(36);l.txt(x0+100,580,tx,36 if k==0 else 31,(1,1,1))
a=np.frombuffer(s.get_data(),np.uint8).reshape(H_,W_,4)[...,:3];cv2.imwrite("/home/claude/canal/largos/secuestro/miniatura.jpg",cv2.convertScaleAbs(a,alpha=1.12),[1,93])
