"""Builds ../index.html and ../img from page.html + copy.json. Needs Pillow. Run: python3 src/build.py"""
import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import re, json, math
from PIL import Image
im=Image.open('assets/logishub-app.png').convert('RGBA'); im=im.crop((0,0,840,1752)); im.thumbnail((620,1400)); im.save('../img/logishub.webp',quality=88)
s=Image.open('assets/sysdx.png').convert('RGB'); s.crop((20,85,1905,1035)).resize((1400,706)).save('../img/sysdx.webp',quality=82)
qr=open('../print/portfolio-qr-mmh.svg').read()
LOGO=re.search(r'fill="url\(#g\)"[^>]*? d="([^"]+)"',qr).group(1)
LW,LH=607,182
def off(p,d):
    n=len(p);o=[]
    N=[]
    for i in range(n-1):
        dx,dy=p[i+1][0]-p[i][0],p[i+1][1]-p[i][1];l=math.hypot(dx,dy);N.append((-dy/l,dx/l))
    for i in range(n):
        if i==0:a=b=N[0]
        elif i==n-1:a=b=N[-1]
        else:a,b=N[i-1],N[i]
        mx,my=a[0]+b[0],a[1]+b[1];k=2/(mx*mx+my*my)
        o.append((p[i][0]+mx*k*d,p[i][1]+my*k*d))
    return 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x,y in o)
def line(p,d,w,c,extra=''): return f'<path d="{off(p,d)}" class="{c}" stroke-width="{w}" {extra}/>'
def bundle(p,s=1,flip=1):
    f=flip
    return ''.join([line(p,0,64*s,'b-deep'),line(p,-14*s*f,22*s,'b-blue'),line(p,-26*s*f,1.6,'b-edge'),line(p,9*s*f,1.6,'b-thin'),line(p,18*s*f,5*s,'b-mid'),line(p,31*s*f,1.4,'b-edge')])
def plate(cx,cy,w,h,c,k):
    def oct(w,h,c):
        x,y=cx-w/2,cy-h/2
        return f'M{x+c} {y}H{x+w-c}L{x+w} {y+c}V{y+h-c}L{x+w-c} {y+h}H{x+c}L{x} {y+h-c}V{y+c}Z'
    lw=w*k; sc=lw/LW
    return f'<path class="p-out" d="{oct(w+26,h+26,c+6)}"/><path class="p-in" d="{oct(w,h,c)}"/><path class="p-line" d="{oct(w-20,h-20,c-5)}"/><g class="nf"><g transform="translate({cx-lw/2:.1f} {cy-LH*sc/2:.1f}) scale({sc:.4f})"><path fill="#fff" fill-rule="evenodd" d="{LOGO}"/></g></g>'
def node(p,key,txt,tx,ty,anchor='middle'):
    e=p[-1]
    return f'<g class="node">{line(p,0,5,"b-blue")}{line(p,0,2.4,"pulse")}<circle cx="{e[0]}" cy="{e[1]}" r="9"/><text x="{tx}" y="{ty}" text-anchor="{anchor}" data-t="{key}">{txt}</text></g>'
D=[]
D.append(bundle([(800,-500),(800,40),(985,225),(985,330)]))
D.append(bundle([(2800,60),(1390,60),(1270,180),(1270,300)],.8,-1))
D.append(bundle([(910,270),(790,390),(790,560),(690,660),(690,1500)],.8))
D.append(bundle([(1300,370),(1380,450),(1380,560),(2000,1180)],.9,-1))
X=[(985,900),(1060,1035),(1140,1170),(1215,1305)]
for (a,b),(k,t) in zip(X,[('t_web','Websites'),('t_mob','Mobile apps'),('t_ai','AI assistants'),('t_dev','Devices')]):
    d=abs(b-a); y=520 if a in(1060,1140) else 500
    D.append(node([(a,400),(a,y),(b,y+d),(b,690)],k,t,b,728))
D.append(plate(1100,320,430,190,40,.76))
desk=f'<svg class="art a-d" viewBox="0 0 1440 860" preserveAspectRatio="xMidYMid meet" role="img" aria-label="MMH logo on a circuit board, with lines leading to websites, mobile apps, AI assistants and devices">{"".join(D)}</svg>'
M=[]
M.append(bundle([(70,0),(70,20),(160,110),(160,160)],.62))
M.append(bundle([(1000,20),(360,20),(290,90),(290,160)],.5,-1))
M.append(bundle([(80,170),(30,220),(30,300),(-400,730)],.5))
for (a,b),(k,t) in zip([(130,62),(180,158),(232,254),(282,350)],[('t_web','Websites'),('t_mob','Mobile apps'),('t_ai','AI assistants'),('t_dev','Devices')]):
    d=abs(b-a); y=236 if a in (130,282) else 262
    M.append(node([(a,200),(a,y),(b,y+d),(b,352)],k+'s',t.split()[0],b,384))
M.append(plate(206,140,290,122,26,.76))
mob=f'<svg class="art a-m" viewBox="0 0 412 410" aria-hidden="true">{"".join(M)}</svg>'
# embedded drawing
E=[]
E.append(bundle([(-40,120),(60,120),(130,190),(250,190)],.7))
E.append(bundle([(-40,400),(90,400),(170,320),(250,320)],.7,-1))
E.append(''.join(line([(330+i*14,150),(330+i*14,120-i*4),(420+i*14,30-i*4),(420+i*14,-40)],0,3,'b-blue') for i in range(4)))
E.append(line([(400,250),(560,250)],-26,4,'b-blue')+line([(400,250),(560,250)],0,4,'b-blue')+line([(400,250),(560,250)],26,4,'b-blue')+line([(400,250),(560,250)],0,2.4,'pulse'))
pins=''.join(f'<path class="pin" d="M{262+i*22} 146v-16M{262+i*22} 354v16"/>' for i in range(7))
E.append(pins+'<path class="p-out" d="M250 146H400L416 162V354H234V162Z"/><circle cx="256" cy="170" r="5" fill="#00a3ff"/><text class="lab" x="325" y="256" text-anchor="middle" data-t="mcu">Controller</text>')
E.append('<rect class="p-out" x="560" y="96" width="400" height="300" rx="14"/><rect class="scr" x="580" y="116" width="360" height="260" rx="4"/><rect x="600" y="138" width="150" height="100" fill="#0b5fe0"/><rect x="766" y="138" width="154" height="46" fill="#123a78"/><rect x="766" y="192" width="154" height="46" fill="#123a78"/><path d="M620 210l28-30 24 18 34-40 24 20" fill="none" stroke="#fff" stroke-width="4"/><rect x="600" y="256" width="320" height="10" fill="#123a78"/><rect x="600" y="256" width="210" height="10" fill="#00a3ff"/><rect x="600" y="298" width="320" height="56" fill="#00a3ff"/><text class="btn" x="760" y="335" text-anchor="middle" data-t="touch">Touchscreen</text>')
emb=f'<svg class="art emb" viewBox="0 0 1000 480" role="img" aria-label="Drawing: a controller connected to other devices and a touchscreen">{"".join(E)}</svg>'
end=f'<svg class="art" viewBox="0 0 560 700" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">'+bundle([(330,-60),(330,120),(460,250),(460,470),(380,550),(380,800)],1.1)+bundle([(620,60),(560,120),(560,520),(620,580)],.7)+'</svg>'
logo=f'<svg viewBox="0 0 {LW} {LH}" aria-hidden="true"><path fill="currentColor" fill-rule="evenodd" d="{LOGO}"/></svg>'
h=open('page.html').read()
T=json.loads(open('copy.json').read())
h=h.replace('%%DESK%%',desk).replace('%%MOB%%',mob).replace('%%EMB%%',emb).replace('%%LOGO%%',logo).replace('%%END%%',end).replace('%%T%%',json.dumps(T,ensure_ascii=False))
open('../index.html','w').write(h)
keys=set(re.findall(r'data-t="([^"]+)"',h))
for l in T: print(l,'missing',keys-set(T[l]),'extra',set(T[l])-keys)
