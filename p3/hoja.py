from PIL import Image
import sys,os
F=sys.argv[2:];o=Image.new('RGB',(5*360,(len(F)+4)//5*640))
for i,f in enumerate(F):
    if os.path.exists(f):x=Image.open(f).convert('RGB');x.thumbnail((360,640));o.paste(x,(i%5*360,i//5*640))
o.save(sys.argv[1])
