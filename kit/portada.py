"""portada(imagen, [líneas], etiqueta, salida, foco=(x,y,zoom), y=...)"""
from motor import *
def portada(f,lin,tag,out,foco=(540,960,1.05),y=1180,brillo=1.25,roja=-1):
    im=np.clip(view(I(f),0,*foco,0).astype(np.float32)*brillo,0,255);yy_=np.linspace(0,1,H)[:,None,None]
    im*=1-.82*np.clip((yy_-(y/H-.16))/.16,0,1);x=Image.fromarray(im.astype(np.uint8)[...,::-1]);d=ImageDraw.Draw(x);yy=y
    for i,l in enumerate(lin):
        z=230
        while d.textlength(l,font=font(z))>940:z-=4
        d.text((70,yy),l,font=font(z),fill=(255,59,48) if i==roja%len(lin) else (255,255,255),anchor="lt",stroke_width=4,stroke_fill=(0,0,0));yy+=int(z*1.16)
    f_=font(58);w=d.textlength(tag,font=f_);d.rounded_rectangle([70,y-120,70+w+56,y-30],24,fill=(255,59,48));d.text((98,y-75),tag,font=f_,fill=(15,5,5),anchor="lm");x.save(out,quality=93)
