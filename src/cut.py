# art/winter/의 원본 그림을 잘라 img/에 작은 webp로 저장한다: python src/cut.py
import os,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as nd
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));A=os.path.join(R,"art","winter");O=os.path.join(R,"img")
def cells(name,cols,rows,lo=70):
    im=Image.open(f"{A}/{name}.png").convert("RGBA");a=np.array(im);al=a[...,3].astype(float)
    al=np.clip((al-lo)/(245-lo),0,1)*255;a[...,3]=al.astype("uint8");h,w=al.shape
    lab,n=nd.label(al>20);idx=range(1,n+1);size=nd.sum(al>20,lab,idx);cm=nd.center_of_mass(al>20,lab,idx)
    own=np.zeros(n+1,int)-1
    for i,(s,c) in enumerate(zip(size,cm),1):
        if s>=40:own[i]=min(rows-1,int(c[0]*rows/h))*cols+min(cols-1,int(c[1]*cols/w))
    for k in range(cols*rows):
        m=own[lab]==k;b=a.copy();b[~m]=0;im2=Image.fromarray(b);box=im2.getbbox()
        if (box[2]-box[0])>w/cols*1.05 or (box[3]-box[1])>h/rows*1.05:print("big?",name,k,box)
        yield im2.crop(box)
def put(im,name,W,H,pad=4):
    s=min((W-2*pad)/im.width,(H-2*pad)/im.height);im=im.resize((round(im.width*s),round(im.height*s)),Image.LANCZOS)
    c=Image.new("RGBA",(W,H));c.paste(im,((W-im.width)//2,H-pad-im.height));c.save(f"{O}/{name}.webp",quality=84,method=4);return c
out=[];i=0
for s in range(1,5):
    for im in cells(f"sheet{s}",3,2):out.append(put(im,f"p{i}",300,390));i+=1
for j,im in enumerate(cells("stages",3,2,190)):out.append(put(im,f"s{j}",300,390))
for j,im in enumerate(cells("deco",5,2)):out.append(put(im,f"d{j}",260,260))
for j,im in enumerate(cells("deco2",3,2)):out.append(put(im,f"d{10+j}",260,260))
Image.open(f"{A}/bg.png").convert("RGB").resize((1400,788),Image.LANCZOS).save(f"{O}/bg.webp",quality=80,method=4)
sh=Image.new("RGB",(10*150,5*200),"#bfe3c4")
for n,c in enumerate(out):t=c.copy();t.thumbnail((146,190));sh.paste(t,(n%10*150+2,n//10*200+5),t)
import sys
if len(sys.argv)>1:sh.save(sys.argv[1])
print(len(out),sum(os.path.getsize(f"{O}/{f}") for f in os.listdir(O))//1024,"KB")
