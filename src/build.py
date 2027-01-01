# src 조각과 img/ 그림을 합쳐 index.html 한 파일로 만든다: python src/build.py
import base64,os,re
H=os.path.dirname(os.path.abspath(__file__));R=os.path.dirname(H)
rd=lambda f:open(os.path.join(H,f),encoding="utf8").read()
img={f[:-5]:"data:image/webp;base64,"+base64.b64encode(open(os.path.join(R,"img",f),"rb").read()).decode() for f in sorted(os.listdir(os.path.join(R,"img"))) if f.endswith(".webp")}
css=rd("style.css");root=":root{--bg:url("+img["bg"]+")}\n"
css=root+css.replace("url({{bg}})","var(--bg)")
js=rd("app.js").replace('"use strict";','"use strict";\n'+rd("art.js").replace("/*IMAGES*/",",".join(f'{k}:"{v}"' for k,v in img.items() if k!="bg")),1)
page=rd("page.html").replace("/*STYLE*/",css).replace("/*SCRIPT*/",js)
page=re.sub(r"\{\{(\w+)\}\}",lambda m:img[m[1]],page)
open(os.path.join(R,"index.html"),"w",encoding="utf8",newline="\n").write(page);print(len(page)//1024,"KB")
