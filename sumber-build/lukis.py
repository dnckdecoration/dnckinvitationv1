"""Menggambar semua bahan tema DNCK: hiasan cat air, ronce melati, bunga kertas, kertas, dan foto contoh."""
import math, random, io, sys
from playwright.sync_api import sync_playwright
from PIL import Image
OUT='/home/claude/kerja/situs/aset/'
R=random.Random(7)
def P(a,r): a=math.radians(a); return r*math.cos(a), r*math.sin(a)
def mix(a,b,t):
    a=[int(a[i:i+2],16) for i in (1,3,5)]; b=[int(b[i:i+2],16) for i in (1,3,5)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*t) for x,y in zip(a,b))
_id=[0]
def uid(): _id[0]+=1; return 'g%d'%_id[0]
def grad(c1,c2,o1=1,o2=1,x2=1,y2=0):
    i=uid(); return i,f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}" stop-opacity="{o1}"/><stop offset="1" stop-color="{c2}" stop-opacity="{o2}"/></linearGradient>'
# ---------- cat air ----------
def daun(x,y,a,L,w,c,o=.86,urat=True,bulat=False):
    c2=mix(c,'#f3efd8',R.uniform(.12,.5)); g,d=grad(mix(c,'#1b2a18',R.uniform(0,.25)),c2,o,o*.8)
    k=.5 if not bulat else .46
    p=f'M0 0C{L*.18} {-w*1.05} {L*(k+.2)} {-w*1.0} {L} 0C{L*(k+.2)} {w*.95} {L*.2} {w*1.0} 0 0Z'
    s=f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})">{d}<path d="{p}" fill="url(#{g})"/><path d="{p}" fill="none" stroke="{mix(c,"#14200f",.35)}" stroke-opacity=".35" stroke-width="1.1"/>'
    if urat: s+=f'<path d="M2 0Q{L*.5} {w*.08} {L*.93} 0" fill="none" stroke="{mix(c,"#fffbe6",.6)}" stroke-opacity=".6" stroke-width="1.2"/>'
    return s+'</g>'
def lengkung(x,y,a,L,b,n=14):
    """titik-titik tangkai yang melengkung"""
    r=[];k=a
    for i in range(n+1):
        r.append((x,y,k)); dx,dy=P(k,L/n); x+=dx;y+=dy;k+=b/n
    return r
def garis(t,c,w0,w1=.8,o=.95):
    s=''
    for i in range(len(t)-1):
        w=w0+(w1-w0)*i/(len(t)-1); s+=f'<path d="M{t[i][0]:.1f} {t[i][1]:.1f}L{t[i+1][0]:.1f} {t[i+1][1]:.1f}" stroke="{c}" stroke-opacity="{o}" stroke-width="{w:.2f}" stroke-linecap="round"/>'
    return s
def ranting_daun(x,y,a,L,b,c,ld,wd,n=9,tk='#7b6a48',bulat=False,sudut=48,ujung=True):
    t=lengkung(x,y,a,L,b,n*2); s=garis(t,tk,2.6,.9); d=''
    for i in range(2,len(t)-1):
        f=1-.45*i/len(t); X,Y,K=t[i]
        sd=1 if i%2 else -1
        d+=daun(X,Y,K+sd*(sudut+R.uniform(-9,9)),ld*f*R.uniform(.85,1.12),wd*f,mix(c,R.choice(['#8aa06a','#5d7a5a','#b7b98a']),R.uniform(0,.35)),bulat=bulat)
    if ujung: X,Y,K=t[-1]; d+=daun(X,Y,K,ld*.6,wd*.55,c,bulat=bulat)
    return s+d
def dahan(x,y,a,L,b,w,c,kd=3):
    t=lengkung(x,y,a,L,b,12); s=garis(t,c,w,w*.35)
    if kd:
        for i in (4,6,8,10):
            X,Y,K=t[i]; s+=dahan(X,Y,K+R.choice([-1,1])*R.uniform(24,46),L*R.uniform(.3,.5),R.uniform(-30,30),w*.5,mix(c,'#d9a27c',.2),kd-2 if kd>2 else 0)
    return s
def beri(x,y,a,L,c,n=6):
    s=''
    for i in range(n):
        k=a+(i-n/2)*13+R.uniform(-5,5); l=L*R.uniform(.65,1.1); X,Y=P(k,l); s+=f'<path d="M{x:.1f} {y:.1f}Q{x+X*.5+4:.1f} {y+Y*.5:.1f} {x+X:.1f} {y+Y:.1f}" stroke="#8a5a3c" stroke-width="1.3" fill="none"/><circle cx="{x+X:.1f}" cy="{y+Y:.1f}" r="{R.uniform(4.2,6.4):.1f}" fill="{mix(c,"#5a1220",R.uniform(0,.4))}"/><circle cx="{x+X-1.6:.1f}" cy="{y+Y-1.8:.1f}" r="1.5" fill="#fff" opacity=".65"/>'
    return s
def bungaair(x,y,r,c,n=6,ct='#c99a3c',rot=0):
    s=''
    for lap,(rr,o) in enumerate([(1,.8),(.72,.85)]):
        for i in range(n):
            a=rot+lap*180/n+i*360/n+R.uniform(-6,6); L=r*rr*R.uniform(.92,1.08); w=L*.42; g,d=grad(mix(c,'#6d2a2a',.28 if lap else .1),mix(c,'#fff6ee',.62),o,o*.75)
            s+=f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})">{d}<path d="M0 0C{L*.2} {-w*1.2} {L*.95} {-w*1.15} {L} {-w*.12}C{L*1.03} {w*.2} {L*.9} {w*1.2} 0 0Z" fill="url(#{g})" stroke="{mix(c,"#5a2020",.4)}" stroke-opacity=".28"/><path d="M{L*.15} 0Q{L*.5} {w*.15} {L*.85} 0" stroke="{mix(c,"#5a2020",.35)}" stroke-opacity=".3" fill="none"/></g>'
    for i in range(16): X,Y=P(i*22.5+R.uniform(-8,8),r*R.uniform(.08,.22)); s+=f'<circle cx="{x+X:.1f}" cy="{y+Y:.1f}" r="{r*.035:.1f}" fill="{mix(ct,"#5b3a12",R.uniform(0,.5))}"/>'
    return s
CAT='<filter id="cat" x="-5%" y="-5%" width="110%" height="110%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".02" numOctaves="3" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="7" xChannelSelector="R" yChannelSelector="G" result="d"/><feTurbulence type="fractalNoise" baseFrequency=".03 .045" numOctaves="4" seed="9" result="p"/><feColorMatrix in="p" type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1.9 0 0 .02" result="pa"/><feComposite in="d" in2="pa" operator="in" result="e"/><feMerge><feMergeNode in="e"/></feMerge></filter>'
def svg(w,h,isi,defs='',latar=''):
    return f'<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" width="{w}" height="{h}" viewBox="0 0 {w} {h}"><defs>{defs}</defs>{latar}{isi}</svg>'
H=['#5f7549','#3f5a3c','#7f9160','#2f4a36','#93a077']
def pojok_atas():
    s=dahan(-20,60,-12,300,34,5,'#9c6a45',3)+dahan(40,-20,78,330,-26,5,'#a9734c',3)
    s+=ranting_daun(0,20,24,330,-34,H[0],62,17,9)+ranting_daun(10,0,66,360,26,H[1],56,15,10)
    s+=ranting_daun(-10,120,40,240,-50,H[4],40,20,7,bulat=True)+ranting_daun(110,-10,44,240,40,H[2],44,21,7,bulat=True)
    s+=beri(150,56,10,74,'#b03a3a')+beri(60,190,70,66,'#b03a3a',5)
    s+=bungaair(88,82,74,'#d98a72',6,rot=12)+bungaair(188,36,46,'#e7b48c',5)+bungaair(40,178,50,'#e9c3a6',6)
    s+=daun(120,120,48,78,20,H[3])+daun(60,120,92,66,17,H[1])+daun(150,84,14,66,17,H[3])
    return svg(480,480,f'<g filter="url(#cat)" fill="none">{s}</g>',CAT)
def pojok_bawah():
    s=dahan(-10,440,-58,360,30,7,'#9c6a45',3)+dahan(30,470,-84,400,-16,6,'#b07a52',3)
    s+=ranting_daun(-10,420,-70,330,36,H[3],58,17,10)+ranting_daun(40,490,-40,320,-40,H[1],56,16,9)
    s+=ranting_daun(90,490,-78,250,30,'#6f8f86',40,21,8,bulat=True)+ranting_daun(-10,350,-30,220,-40,H[2],40,19,7,bulat=True)
    s+=beri(70,310,-70,76,'#b03a3a',6)
    s+=bungaair(66,410,66,'#cf7f69',6)+bungaair(154,446,48,'#e7b48c',5,rot=20)
    s+=daun(90,380,-46,82,21,H[3])+daun(130,420,-20,74,19,H[1])
    return svg(480,480,f'<g filter="url(#cat)" fill="none">{s}</g>',CAT)
def karangan():
    s='';cx=cy=260;r=222
    def busur(a0,a1,c,ld,wd,n,bl=False):
        o='';
        for i in range(n):
            t=a0+(a1-a0)*i/(n-1); X,Y=P(t,r+R.uniform(-3,3)); arah=t+(90 if a1>a0 else -90)
            for sd in (-1,1): o+=daun(cx+X,cy+Y,arah+sd*R.uniform(32,52),ld*(1-.5*i/n)*R.uniform(.85,1.1),wd*(1-.4*i/n),mix(c,R.choice(H),R.uniform(0,.5)),bulat=bl)
        return o
    s+=f'<circle cx="{cx}" cy="{cy}" r="{r}" stroke="#9c7a4e" stroke-width="2.2" stroke-opacity=".75"/>'
    s+=busur(128,212,H[0],54,15,9)+busur(120,60,H[1],50,14,7)+busur(-52,20,H[4],50,18,8,True)+busur(-58,-104,H[2],44,13,5)
    X,Y=P(126,r);s+=bungaair(cx+X,cy+Y,50,'#d98a72')+bungaair(cx+X+56,cy+Y+24,33,'#e7b48c',5)+bungaair(cx+X-44,cy+Y-36,32,'#e9c3a6',5)
    X,Y=P(-55,r);s+=bungaair(cx+X,cy+Y,36,'#e7b48c',5)+bungaair(cx+X+32,cy+Y+26,24,'#d98a72',5)
    return svg(520,520,f'<g filter="url(#cat)" fill="none">{s}</g>',CAT)
def pembatas_daun():
    s=ranting_daun(300,60,180,230,-14,H[0],34,10,9)+ranting_daun(300,60,0,230,14,H[1],34,10,9)+bungaair(300,58,34,'#d98a72')+bungaair(340,66,20,'#e7b48c',5)+bungaair(262,66,20,'#e9c3a6',5)
    return svg(600,120,f'<g filter="url(#cat)" fill="none">{s}</g>',CAT)
# ---------- ronce melati ----------
def kuncup(x,y,a,L,w=None):
    w=w or L*.36; g,d=grad('#fffef2','#dfe3bf'); g2,d2=grad('#7fa05a','#d8dfae')
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})">{d}{d2}<path d="M0 0C{L*.2} {-w*.9} {L*.7} {-w} {L} 0C{L*.7} {w} {L*.2} {w*.9} 0 0Z" fill="url(#{g})"/><path d="M{L*.12} {w*.2}Q{L*.5} {w*.75} {L*.94} {w*.1}Q{L*.55} {w*.3} {L*.12} {w*.2}Z" fill="#b9bf8d" opacity=".55"/><path d="M{-L*.14} 0C{-L*.05} {-w*.45} {L*.16} {-w*.5} {L*.26} 0C{L*.16} {w*.5} {-L*.05} {w*.45} {-L*.14} 0Z" fill="url(#{g2})"/></g>'
def melati(x,y,r,rot=0):
    s=''
    for lap,(rr,n) in enumerate([(1,7),(.7,6)]):
        for i in range(n):
            a=rot+i*360/n+lap*26; L=r*rr; w=L*.36; g,d=grad('#cfd3a6','#fffef4') if not lap else grad('#e0e2b8','#ffffff')
            s+=f'<g transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})">{d}<path d="M0 0C{L*.25} {-w*1.1} {L*.8} {-w} {L} 0C{L*.8} {w} {L*.25} {w*1.1} 0 0Z" fill="url(#{g})" stroke="#a9ad80" stroke-opacity=".4" stroke-width=".8"/><path d="M{L*.2} 0L{L*.8} 0" stroke="#b4b98a" stroke-opacity=".5"/></g>'
    return s+f'<circle cx="{x}" cy="{y}" r="{r*.14}" fill="#d9b24a"/><circle cx="{x-r*.03}" cy="{y-r*.03}" r="{r*.06}" fill="#8b6a1e"/>'
BAY='<filter id="bay" x="-20%" y="-10%" width="140%" height="130%"><feDropShadow dx="0" dy="5" stdDeviation="4" flood-color="#04120c" flood-opacity=".42"/></filter>'
def untai(x,y,n,L=26,ujung=True,tipe=0):
    """satu untai ronce: kuncup tersusun menyirip ke bawah"""
    s=f'<path d="M{x} {y}V{y+n*L*.5}" stroke="#7e8d58" stroke-width="1.5"/>'; Y=y
    for i in range(n):
        for sd in (-1,1): s+=kuncup(x,Y,90+sd*38,L)
        Y+=L*.5
    if ujung:
        s+=melati(x,Y+L*.5,L*.78,R.uniform(0,40)); Y+=L*1.1
        for a in (64,90,116): s+=kuncup(x+(a-90)*.18,Y,a,L*.95)
    return s
def tirai():
    s=''; W=900; n=15
    for i in range(n):
        t=i/(n-1); x=20+t*(W-40); k=abs(t-.5)*2; m=int(3+15*k**1.7+(i%2)*2); s+=untai(x,14,m,25)
    s+=''.join(kuncup(6+i*18,14+ (3 if i%2 else 0),0 if i%2 else 12,24) for i in range(50))
    return svg(W,400,f'<g filter="url(#bay)" fill="none">{s}</g>',BAY)
def rangkai():
    """melati berdaun untuk sudut bawah"""
    s=''
    def d(x,y,a,L,w,c): 
        g,q=grad(mix(c,'#0a1f14',.35),mix(c,'#9fc08a',.35)); return f'<g transform="translate({x} {y}) rotate({a})">{q}<path d="M0 0C{L*.2} {-w} {L*.7} {-w} {L} 0C{L*.7} {w} {L*.2} {w} 0 0Z" fill="url(#{g})"/><path d="M2 0H{L*.95}" stroke="#b9d3a0" stroke-opacity=".45" stroke-width="1.4"/>'+''.join(f'<path d="M{L*f} 0L{L*(f+.14)} {sg*w*.55}" stroke="#b9d3a0" stroke-opacity=".28"/>' for f in (.2,.36,.52,.68) for sg in(-1,1))+'</g>'
    G=['#2f6a44','#3d7b4f','#22563a','#5a9260']
    for x,y,a,L in [(40,400,-80,190),(70,420,-58,210),(110,440,-34,200),(150,470,-14,200),(20,360,-102,150),(220,480,-30,150),(60,330,-64,150),(180,430,-52,160),(260,490,-12,150),(30,450,-40,170)]: s+=d(x,y,a,L,L*.2,R.choice(G))
    for x,y,r in [(88,372,56),(172,432,60),(60,470,52),(262,470,42),(120,292,38),(230,392,34)]: s+=melati(x,y,r,R.uniform(0,50))
    for x,y,a in [(150,330,-62),(176,344,-40),(296,420,-24),(320,448,-6),(62,236,-96),(88,232,-72),(202,322,-50),(340,474,4)]: s+=kuncup(x,y,a,40)
    return svg(440,500,f'<g filter="url(#bay)" fill="none">{s}</g>',BAY)
def pembatas_melati():
    s=''.join(kuncup(300+sd*(34+i*19),50+ (4 if i%2 else -4)+i*i*.12,(0 if sd>0 else 180)+(14 if i%2 else -14)*sd,25) for sd in(-1,1) for i in range(12))+melati(300,50,36)+melati(252,54,22,20)+melati(348,54,22,10)
    return svg(600,110,f'<g filter="url(#bay)" fill="none">{s}</g>',BAY)
# ---------- bunga kertas ----------
KER='<filter id="ker" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="3" stdDeviation="2.2" flood-color="#3a0a1c" flood-opacity=".34"/></filter>'
def lap(s): return f'<g filter="url(#ker)">{s}</g>'
def kertasbunga(x,y,r,c,n=8,ct='#ffb52e',rot=0):
    s=''
    for rr,m,cc in [(1,0,c),(.74,180/n,mix(c,'#ffffff',.22)),(.46,0,mix(c,'#5a0a2a',.22))]:
        s+=lap(''.join(f'<path transform="translate({x} {y}) rotate({rot+m+i*360/n}) scale({r*rr/100})" d="M0 0C10 -34 64 -46 92 -22C104 -10 104 10 92 22C64 46 10 34 0 0Z" fill="{cc if i%2 else mix(cc,"#000000",.05)}"/>' for i in range(n)))
    return s+lap(f'<circle cx="{x}" cy="{y}" r="{r*.19}" fill="{ct}"/>')+''.join(f'<circle cx="{x+P(i*45,r*.1)[0]:.1f}" cy="{y+P(i*45,r*.1)[1]:.1f}" r="{r*.022}" fill="#8a3b12"/>' for i in range(8))
def kertasdaun(x,y,a,L,c):
    w=L*.3; return lap(f'<g transform="translate({x} {y}) rotate({a})"><path d="M0 0C{L*.25} {-w} {L*.7} {-w} {L} 0L0 0Z" fill="{c}"/><path d="M0 0C{L*.25} {w} {L*.7} {w} {L} 0L0 0Z" fill="{mix(c,"#00332f",.24)}"/></g>')
def kertas_atas():
    T='#0e8c8c';s=''
    for x,y,a,L in [(150,70,10,190),(120,110,40,200),(70,150,74,200),(40,170,100,150),(200,40,-4,160),(96,120,58,170)]: s+=kertasdaun(x,y,a,L,R.choice([T,'#17a398','#0b6e72']))
    s+=kertasbunga(196,58,66,'#ffb52e',9,'#e5326e')+kertasbunga(52,190,60,'#ff7a3d',8)+kertasbunga(92,84,104,'#e5326e',9)
    s+=kertasbunga(268,40,32,'#ffffff',7)+kertasbunga(34,284,34,'#ffffff',7)+kertasbunga(150,168,34,'#7b4fc9',7)
    return svg(460,460,s,KER)
def kertas_bawah():
    s=''
    for x,y,a,L in [(120,420,-30,230),(90,380,-62,230),(50,360,-88,190),(170,440,-8,200),(140,400,-46,190)]: s+=kertasdaun(x,y,a,L,R.choice(['#0e8c8c','#17a398','#0b6e72']))
    s+=kertasbunga(60,300,58,'#7b4fc9',8)+kertasbunga(196,424,70,'#e5326e',9)+kertasbunga(86,396,104,'#ffb52e',9,'#e5326e')
    s+=kertasbunga(280,438,38,'#ffffff',7)+kertasbunga(140,300,30,'#ff7a3d',7)
    return svg(460,460,s,KER)
def janur():
    """umbul-umbul kertas segitiga berlubang"""
    W=900;s=f'<path d="M0 12Q{W/2} 70 {W} 12" stroke="#fff" stroke-width="3" fill="none"/>';C=['#e5326e','#ffb52e','#0e8c8c','#7b4fc9','#ff7a3d']
    for i in range(11):
        x=8+i*81;t=(x+37)/W;y=12+58*2*t*(1-t)*1.0
        c=C[i%5];s+=lap(f'<path d="M{x} {y}h74v62l-18.500 18l-18.500 -18l-18.500 18l-18.500 -18Z" fill="{c}"/>')
        cx=x+37;cy=y+32
        s+=''.join(f'<ellipse transform="translate({cx} {cy}) rotate({a})" cx="11" rx="8" ry="4" fill="#fff" opacity=".92"/>' for a in range(0,360,60))+f'<circle cx="{cx}" cy="{cy}" r="3.500" fill="#fff"/>'+''.join(f'<circle cx="{x+10+j*13.5}" cy="{y+8}" r="2.600" fill="#fff" opacity=".9"/>' for j in range(5))
    return svg(W,170,s,KER)
def pembatas_kertas():
    s=kertasdaun(300,60,180,120,'#0e8c8c')+kertasdaun(300,60,0,120,'#0e8c8c')+kertasdaun(300,60,200,90,'#17a398')+kertasdaun(300,60,-20,90,'#17a398')+kertasbunga(218,62,26,'#ffb52e',7,'#e5326e')+kertasbunga(382,62,26,'#7b4fc9',7)+kertasbunga(300,58,44,'#e5326e',8)
    return svg(600,124,s,KER)
# ---------- kertas dan sapuan ----------
def wash(w,h,dasar,sapu,seed,kuat=.55,serat='.9'):
    f=f'<filter id="w" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".0028 .0034" numOctaves="5" seed="{seed}"/><feColorMatrix type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 3.4 0 0 0 -1.45"/><feComposite in="SourceGraphic" operator="in"/></filter><filter id="s" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="{serat}" numOctaves="2" seed="3"/><feColorMatrix type="matrix" values="0 0 0 0 .3 0 0 0 0 .25 0 0 0 0 .18 0 0 0 .9 -.42"/></filter>'
    f+=f'<filter id="w2" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".0062 .005" numOctaves="4" seed="{seed+5}"/><feColorMatrix type="matrix" values="0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 4 0 0 -1.95"/><feComposite in="SourceGraphic" operator="in"/></filter>'
    return svg(w,h,f'<rect width="{w}" height="{h}" fill="{dasar}"/><rect width="{w}" height="{h}" fill="{sapu[0]}" filter="url(#w)" opacity="{kuat}"/><rect width="{w}" height="{h}" fill="{sapu[1]}" filter="url(#w2)" opacity="{kuat*.8}"/><rect width="{w}" height="{h}" filter="url(#s)" opacity=".22"/>',f)
def render(daftar):
    with sync_playwright() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); 
        for nama,s,w,h,sk,kw in daftar:
            pg=b.new_page(viewport={'width':w,'height':h},device_scale_factor=sk)
            pg.set_content('<style>*{margin:0}svg{display:block}</style>'+s); d=pg.screenshot(omit_background=True); pg.close()
            im=Image.open(io.BytesIO(d)); 
            if nama.endswith('.jpg'): im.convert('RGB').save(OUT+nama,quality=kw,progressive=True)
            else: im.save(OUT+nama,quality=kw,method=6,alpha_quality=85)
            import os; print(nama,im.size,os.path.getsize(OUT+nama)//1024,'KB')
        b.close()
if __name__=='__main__':
    render([('p-atas.webp',pojok_atas(),480,480,1.25,80),('p-bawah.webp',pojok_bawah(),480,480,1.25,80),('p-karangan.webp',karangan(),520,520,1.4,82),('p-batas.webp',pembatas_daun(),600,120,1.4,82),
    ('m-tirai.webp',tirai(),900,400,1,82),('m-sudut.webp',rangkai(),440,500,1.1,82),('m-batas.webp',pembatas_melati(),600,110,1.3,82),
    ('k-atas.webp',kertas_atas(),460,460,1.2,82),('k-bawah.webp',kertas_bawah(),460,460,1.2,82),('k-umbul.webp',janur(),900,170,1,82),('k-batas.webp',pembatas_kertas(),600,124,1.3,82),
    ('p-kertas.jpg',wash(700,1200,'#faf5ec',('#e6d6c4','#f1ddcf'),12,.8),700,1200,1,66),('p-lumut.jpg',wash(700,1200,'#454f2c',('#363f21','#5b6538'),21,.75),700,1200,1,62),('p-tanah.jpg',wash(700,1200,'#8a5238',('#743f29','#a36a4a'),31,.7),700,1200,1,62),
    ('m-malam.jpg',wash(700,1200,'#12291f',('#0b1c15','#1c3d2e'),41,.8),700,1200,1,62),('m-gading.jpg',wash(700,1200,'#f4f1e2',('#e4e2c8','#fbf9ee'),51,.7),700,1200,1,64)])
