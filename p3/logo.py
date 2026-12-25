from PIL import Image,ImageDraw,ImageFont,ImageFilter
import subprocess,numpy as np
A="/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf"
def g(w,h,s):
    a=np.random.default_rng(1).normal(0,s,(h,w,1));return a
def glow(im,xy,t,f,c,r):
    l=Image.new("RGBA",im.size,(0,0,0,0));ImageDraw.Draw(l).text(xy,t,font=f,fill=c,anchor="mm");im.alpha_composite(l.filter(ImageFilter.GaussianBlur(r)));im.alpha_composite(l.filter(ImageFilter.GaussianBlur(r/3)));im.alpha_composite(l)
W=1000;im=Image.new("RGBA",(W,W),(6,9,13,255));d=ImageDraw.Draw(im)
l=Image.new("RGBA",(W,W),(0,0,0,0));q=ImageDraw.Draw(l);[q.rectangle([0,60+i*118,W,60+i*118+58],fill=(38,58,78,255)) for i in range(9)];im.alpha_composite(l.filter(ImageFilter.GaussianBlur(5)));im.alpha_composite(Image.new("RGBA",(W,W),(4,6,9,150)))
f=ImageFont.truetype(A,335);w3=d.textlength("3",font=f);w10=d.textlength("10",font=f);wc=d.textlength(":",font=f);x=(W-w3-w10-wc)/2
glow(im,(x+w3/2,500),"3",f,(240,246,250,255),34);glow(im,(x+w3+wc/2,480),":",f,(255,42,36,255),46);glow(im,(x+w3+wc+w10/2,500),"10",f,(240,246,250,255),34)
im.convert("RGB").save("../entrega/Foto_de_perfil_Las_Tres_y_Diez.png")
b=Image.open("foto.png").convert("RGB");s=2560/1080;b=b.resize((2560,int(1920*s)),Image.LANCZOS);y=520;b=b.crop((0,y,2560,y+1440)).filter(ImageFilter.GaussianBlur(3));b=Image.blend(b,Image.new("RGB",b.size,(3,5,8)),.52).convert("RGBA")
f=ImageFont.truetype(A,150);glow(b,(1280,665),"LAS TRES Y DIEZ",f,(242,246,250,255),26);f2=ImageFont.truetype(A,56);glow(b,(1280,800),"Cada noche llega un mensaje.",f2,(255,80,70,255),16);b.convert("RGB").save("../entrega/Banner_Las_Tres_y_Diez.jpg",quality=93)
o=Image.new("RGB",(1300,500));o.paste(im.convert("RGB").resize((420,420)),(0,0));o.paste(im.convert("RGB").resize((48,48)),(440,20));o.paste(b.convert("RGB").resize((840,472)),(460,20));o.save("tt.png")
