"""Foto contoh: lukisan pemandangan bernuansa Ngantang (waduk, gunung, sawah, kebun)."""
import math,random
from lukis import svg,mix,render,P,OUT
W,Hh=900,1200
def bukit(y,amp,seed,c,w=W,h=Hh,kasar=5,op=1):
    r=random.Random(seed); f=[(r.uniform(.6,1.6)*k,r.uniform(0,6.28),amp/(k**1.25)) for k in range(1,kasar+1)]
    p=[(x,y-sum(a*math.sin(x/w*3.2*k+q) for k,q,a in f)) for x in range(-20,w+41,10)]
    return f'<path d="M-20 {h+20}'+''.join(f'L{x} {yy:.1f}' for x,yy in p)+f'L{w+20} {h+20}Z" fill="{c}" opacity="{op}"/>',p
def gunung(cx,y,l,t,c1,c2,i):
    r=random.Random(cx); L=[(cx-l+ j*l/14, y-t*(j/14)**1.7+ r.uniform(-6,6)) for j in range(15)]; Rr=[(cx+j*l/14, y-t*((14-j)/14)**1.7+r.uniform(-6,6)) for j in range(1,15)]
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient><path d="M'+'L'.join(f'{a:.0f} {b:.0f}' for a,b in L+Rr)+f'Z" fill="url(#{i})"/>'
def langit(a,b,c,i='lg',h=Hh): return f'<linearGradient id="{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{a}"/><stop offset=".55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/></linearGradient>'
def cahaya(i,c,o=1): return f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset=".25" stop-color="{c}" stop-opacity="{o*.5}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
B='<filter id="b2"><feGaussianBlur stdDeviation="2"/></filter><filter id="b6" x="-20%" y="-60%" width="140%" height="220%"><feGaussianBlur stdDeviation="7"/></filter><filter id="b20" x="-30%" y="-100%" width="160%" height="300%"><feGaussianBlur stdDeviation="24"/></filter><filter id="awan" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".003 .012" numOctaves="5" seed="8"/><feColorMatrix type="matrix" values="0 0 0 0 1 0 0 0 0 .97 0 0 0 0 .92 3 0 0 0 -1.5"/></filter><filter id="rumput" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".05 .012" numOctaves="4" seed="5"/><feColorMatrix type="matrix" values="0 0 0 0 0 0 0 0 0 .05 0 0 0 0 0 2.6 0 0 0 -1.1"/><feComposite in2="SourceGraphic" operator="in"/></filter><filter id="bu" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".85" numOctaves="2" seed="2"/><feColorMatrix type="matrix" values="0 0 0 0 .5 0 0 0 0 .5 0 0 0 0 .5 0 0 0 .8 -.3"/></filter>'
VIN='<radialGradient id="vin" cx=".5" cy=".46" r=".78"><stop offset=".55" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#0a0a10" stop-opacity=".42"/></radialGradient>'
def akhir(w=W,h=Hh): return f'<rect width="{w}" height="{h}" filter="url(#bu)" opacity=".16"/><rect width="{w}" height="{h}" fill="url(#vin)"/>'
def awan(h,o=.6): return f'<rect width="{W}" height="{h}" filter="url(#awan)" opacity="{o}"/>'
def pohon(x,y,s,c,seed=1):
    r=random.Random(seed); o=f'<path d="M{x-5*s} {y}Q{x-1*s} {y-40*s} {x-9*s} {y-84*s}L{x+9*s} {y-84*s}Q{x+2*s} {y-38*s} {x+7*s} {y}Z" fill="{mix(c,"#2a1a10",.6)}"/>'
    for _ in range(46): a=r.uniform(0,6.28); q=r.uniform(0,1)**.6; o+=f'<ellipse cx="{x+math.cos(a)*q*62*s:.0f}" cy="{y-118*s+math.sin(a)*q*44*s:.0f}" rx="{r.uniform(13,25)*s:.0f}" ry="{r.uniform(9,17)*s:.0f}" fill="{mix(c,r.choice(["#f2d37a","#0d1f12","#0d1f12"]),r.uniform(0,.3))}"/>'
    return o
def kelapa(x,y,s,c,m=8):
    o=f'<path d="M{x} {y}Q{x+m*s} {y-70*s} {x+m*1.6*s} {y-140*s}" stroke="{c}" stroke-width="{5*s}" fill="none"/>'; X,Y=x+m*1.6*s,y-140*s
    for a in (-200,-165,-130,-95,-60,-25,10,30,190,160):
        ex,ey=P(a,58*s); o+=f'<path d="M{X:.0f} {Y:.0f}Q{X+ex*.6:.0f} {Y+ey*.9-20*s:.0f} {X+ex:.0f} {Y+ey*.5+22*s:.0f}Q{X+ex*.5:.0f} {Y+ey*.6-4*s:.0f} {X:.0f} {Y:.0f}Z" fill="{c}"/>'
    return o
def pasangan(x,y,s,pa='#3a2a26',pb='#d9a0a0',hj='#f1dfd2',rim='#ffe2ae',payung=None,kulit='#c98f68'):
    """sepasang orang dari belakang agak jauh; tinggi kira-kira 100*s"""
    g=f'<g transform="translate({x} {y}) scale({s})">'
    g+='<ellipse cx="4" cy="1" rx="34" ry="3.200" fill="#000" opacity=".28"/>'
    # pria: peci, beskap, kain
    g+=f'<path d="M-25 -40L-27 0H-8L-8 -40Z" fill="{mix(pa,"#8a5a36",.5)}"/><path d="M-24 -26l15 -5M-25 -15l17 -6M-26 -5l17 -6" stroke="#e8c48a" stroke-width="1" opacity=".5"/>'
    g+=f'<path d="M-28 -72C-28 -79 -23 -81 -19 -82H-13C-8 -81 -4 -79 -4 -72L-5 -38H-27Z" fill="{pa}"/><path d="M-27 -76C-32 -70 -32 -52 -30 -40L-26 -40L-25 -66Z" fill="{mix(pa,"#000000",.2)}"/><path d="M-4 -76C1 -66 3 -54 6 -44L2.500 -42C-2 -50 -6 -58 -7 -66Z" fill="{pa}"/>'
    g+=f'<path d="M-18.500 -84h5v4h-5Z" fill="{mix(kulit,"#3a1a10",.25)}"/><ellipse cx="-16" cy="-90" rx="5.400" ry="6.600" fill="{kulit}"/><path d="M-21.800 -91L-21 -98.500H-11L-10.200 -91Q-16 -93 -21.800 -91Z" fill="#191417"/>'
    # wanita: kerudung, kebaya, rok panjang
    g+=f'<path d="M12 -52C6 -30 1 -12 -1 0H35C33 -14 28 -32 24 -52Z" fill="{pb}"/><path d="M20 -50C20 -30 24 -12 28 0H35C33 -14 28 -32 24 -52Z" fill="{mix(pb,"#5a2030",.28)}"/><path d="M9 -68C8 -60 10 -55 12 -50H24C26 -55 28 -60 27 -68C25 -74 11 -74 9 -68Z" fill="{mix(pb,"#ffffff",.16)}"/>'
    g+=f'<path d="M10 -70C6 -62 5 -52 5.500 -44L9 -43C10 -52 12 -58 14 -62Z" fill="{mix(pb,"#ffffff",.1)}"/>'
    g+=f'<path d="M18 -90C12 -90 10.500 -84 11 -79C10 -74 8 -70 8.500 -64C13 -60 23 -60 27.500 -64C28 -70 26 -74 25 -79C25.500 -84 24 -90 18 -90Z" fill="{hj}"/><path d="M18 -90C24 -90 25.500 -84 25 -79C26 -74 28 -70 27.500 -64C25 -62 22 -61 20 -61C22 -70 22 -82 18 -90Z" fill="{mix(hj,"#6a4030",.22)}"/>'
    g+=f'<circle cx="5.600" cy="-43" r="2" fill="{kulit}"/>'
    g+=f'<path d="M-4.400 -73L-4.800 -44M24.500 -80C27 -72 28 -68 27.600 -64M25 -50C29 -32 33 -14 35 -1M-10.500 -93.500L-11 -98" stroke="{rim}" stroke-width="1.100" fill="none" opacity=".85" stroke-linecap="round"/>'
    if payung: g+=f'<path d="M2 -44V-112" stroke="#5a3a22" stroke-width="1.500"/><path d="M-34 -100C-28 -122 32 -122 38 -100C26 -104 14 -103 2 -100C-10 -103 -22 -104 -34 -100Z" fill="{payung}"/><path d="M2 -118C-6 -114 -10 -108 -11 -102.500M2 -118C10 -114 14 -108 15 -102.500" stroke="#fff" stroke-opacity=".55" stroke-width=".8" fill="none"/>'
    return g+'</g>'
def bungaliar(y0,y1,n,C,seed=3,w=W,u=1):
    r=random.Random(seed); o=''
    for _ in range(n):
        t=r.random()**.7; y=y0+(y1-y0)*t; x=r.uniform(-10,w+10); s=(3+15*t*t)*u; c=r.choice(C)
        o+=f'<path d="M{x:.0f} {y:.0f}q{r.uniform(-6,6):.0f} {s*2:.0f} 0 {s*4:.0f}" stroke="#4c6a35" stroke-width="{.6+1.6*t:.1f}" fill="none"/>'+''.join(f'<ellipse transform="translate({x:.0f} {y:.0f}) rotate({a+r.uniform(0,30):.0f})" cx="{s*.55:.1f}" rx="{s*.6:.1f}" ry="{s*.34:.1f}" fill="{mix(c,"#ffffff",r.uniform(0,.35))}"/>' for a in range(0,360,60))+f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{s*.24:.1f}" fill="#f7c948"/>'
    return o
def danau():
    s=f'<rect width="{W}" height="{Hh}" fill="url(#lg)"/>'+awan(520,.55)+'<circle cx="610" cy="420" r="420" fill="url(#mt)"/><circle cx="610" cy="430" r="46" fill="#fff6dc" filter="url(#b2)"/>'
    g=gunung(250,640,420,330,'#8796ac','#e0c3b4','g1')+gunung(760,640,330,210,'#a3a9b8','#ecd0bb','g2')
    a,_=bukit(610,24,3,'#8d9689'); b,_=bukit(640,18,9,'#5d6f5c'); s+=g+f'<ellipse cx="420" cy="600" rx="620" ry="34" fill="#fff0dc" opacity=".75" filter="url(#b20)"/>'+a+b
    s+='<rect y="652" width="900" height="560" fill="url(#air)"/><g clip-path="url(#ca)"><g transform="translate(0 1304) scale(1 -1)" opacity=".34" filter="url(#b6)">'+g+b+'</g>'
    r=random.Random(4); s+=''.join(f'<ellipse cx="{610+r.gauss(0,40+(y-652)*.28):.0f}" cy="{y}" rx="{r.uniform(14,74)*(1+(y-652)/500):.0f}" ry="{1.2+(y-652)/240:.1f}" fill="#fff0c9" opacity="{r.uniform(.25,.8):.2f}"/>' for y in range(660,1100,7))+'</g>'
    s+='<path d="M232 1230L388 868H566L760 1230Z" fill="#6d4e39"/>'+''.join(f'<path d="M{388-156*t*t-156*t*(1-t)*.0:.0f} {868+362*t*t:.0f}H{566+194*t*t:.0f}" stroke="#3f2a1e" stroke-width="{1.5+4*t:.1f}" opacity=".7"/>' for t in [i/13 for i in range(14)])
    for x,y,h in [(384,872,40),(570,872,40),(340,976,62),(636,1000,66)]: s+=f'<rect x="{x-5}" y="{y-h}" width="{h*.2:.0f}" height="{h+20}" fill="#4a3325"/><rect x="{x-5}" y="{y-h}" width="{h*.2:.0f}" height="5" fill="#f3cf9a"/>'
    s+=pasangan(474,934,2.75)
    for x,h,m in [(20,260,40),(60,330,24),(96,210,50),(850,300,-40),(880,240,-30),(812,190,-46),(-6,300,60)]: s+=f'<path d="M{x} 1210Q{x+m*.2} {1210-h*.6} {x+m} {1210-h}" stroke="#3b4a2e" stroke-width="5" fill="none"/><ellipse transform="translate({x+m} {1210-h}) rotate({m*.5})" rx="8" ry="30" fill="#8a6a3e"/>'
    return svg(W,Hh,s+akhir(),B+VIN+langit('#7c93b5','#f2c7a3','#fbe6c4')+cahaya('mt','#fff0c4',.95)+'<linearGradient id="air" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ecc9a6"/><stop offset=".4" stop-color="#a4a0a0"/><stop offset="1" stop-color="#4b5a6c"/></linearGradient><clipPath id="ca"><rect y="652" width="900" height="560"/></clipPath>')
def sawah():
    s=f'<rect width="{W}" height="{Hh}" fill="url(#lg)"/>'+awan(460,.8)+gunung(600,560,460,300,'#7f9bb0','#cfe0cf','g1')
    s+='<ellipse cx="450" cy="520" rx="620" ry="40" fill="#fff" opacity=".7" filter="url(#b20)"/>'
    for i,(y,c) in enumerate([(560,'#7fa083'),(600,'#5f8a5b')]): s+=bukit(y,16,20+i,c)[0]
    s+=kelapa(96,640,1.5,'#3c5a3c',10)+kelapa(160,650,1.15,'#4a6a48',-6)+kelapa(800,640,1.3,'#3f5f40',-9)
    C=['#86b052','#a4c65c','#79a447','#9dc255','#6d9a40','#8ab84e','#5f8c38']
    for i in range(7):
        y=650+i*i*9+i*38; p,pt=bukit(y,10+i*5,40+i,C[i]); s+=p+'<g opacity=".4" filter="url(#rumput)">'+p+'</g>'
        s+='<path d="M'+'L'.join(f'{x} {yy:.0f}' for x,yy in pt)+f'" stroke="{"#f0eebd" if i%2 else "#48662c"}" stroke-width="{2+i*.9:.1f}" fill="none" opacity=".7"/>'
    r=random.Random(9)
    s+=pasangan(430,960,2.5,'#4a3a30','#e6b04a','#fbf3e2','#fffbe0',payung='#d6453d')
    for _ in range(230): x=r.uniform(-10,910); y=r.uniform(1030,1230); h=r.uniform(50,130)*(y-900)/300; m=r.uniform(-26,26); s+=f'<path d="M{x:.0f} {y:.0f}Q{x+m*.2:.0f} {y-h*.7:.0f} {x+m:.0f} {y-h:.0f}" stroke="{r.choice(["#4f7a2e","#6f9c3c","#8fb84a","#3d6526"])}" stroke-width="{r.uniform(2,5):.1f}" fill="none" stroke-linecap="round"/>'
    return svg(W,Hh,s+akhir(),B+VIN+langit('#6fa5c9','#bfdcdf','#f4efd6'))
def kebun():
    s=f'<rect width="{W}" height="{Hh}" fill="url(#lg)"/>'+awan(420,.6)+'<circle cx="250" cy="330" r="430" fill="url(#mt)"/>'+gunung(680,560,400,250,'#9a8fae','#f0cdbc','g1')
    s+=bukit(560,20,5,'#9c9a86')[0]+bukit(590,14,7,'#7d8f62')[0]+pohon(740,640,2.1,'#6f8a45',3)+pohon(90,630,1.5,'#7f9450',5)
    p=bukit(640,14,11,'#93a856')[0]; s+=p+'<g opacity=".35" filter="url(#rumput)">'+p+'</g>'
    C=['#e8557c','#f3a0b4','#ffffff','#f7b84b','#c65a9a']; s+=bungaliar(650,880,420,C,3)+pasangan(400,905,2.45,'#2f3d4a','#fbf1e6','#f2c8c0','#fff0c9')+bungaliar(880,1180,190,C,8)
    s+='<g filter="url(#b6)">'+bungaliar(1120,1230,16,['#e8557c','#f7b84b','#ffffff'],12,W,3.4)+'</g>'
    return svg(W,Hh,s+akhir(),B+VIN+langit('#a9b7d6','#f6d4c2','#fdeccb')+cahaya('mt','#fff3cf',.9))
def senja():
    s=f'<rect width="{W}" height="{Hh}" fill="url(#lg)"/>'+awan(600,.35)+'<circle cx="450" cy="640" r="520" fill="url(#mt)"/><circle cx="450" cy="640" r="88" fill="#fff1c2" filter="url(#b2)"/>'
    s+=gunung(180,760,380,200,'#b5657a','#e08a78','g1')+gunung(780,760,360,240,'#a75a74','#e08a78','g2')+bukit(770,18,5,'#7a3b57')[0]+bukit(830,16,15,'#4c2742')[0]
    s+='<g>'+pohon(770,860,4.3,'#4a2238',3)+'</g>'+bukit(890,10,25,'#2c1730')[0]
    s+=pasangan(380,905,3.1,'#1d1220','#5a2a4a','#8a4a5e','#ffcf8a',kulit='#6d3a3c')
    r=random.Random(5); s+=''.join(f'<path d="M{x:.0f} 1210q{r.uniform(-12,12):.0f} -60 {r.uniform(-30,30):.0f} {-r.uniform(90,220):.0f}" stroke="#1a0d1f" stroke-width="4" fill="none"/>' for x in [r.uniform(0,900) for _ in range(90)])
    s+=''.join(f'<circle cx="{r.uniform(20,880):.0f}" cy="{r.uniform(760,1150):.0f}" r="{r.uniform(2,5):.1f}" fill="#ffe9a0" opacity="{r.uniform(.4,.95):.2f}"/>' for _ in range(46))
    return svg(W,Hh,s+akhir(),B+VIN+langit('#3d3560','#d8687a','#ffc27a')+cahaya('mt','#ffd98a',.95))
def lampion():
    s=f'<rect width="{W}" height="{Hh}" fill="url(#lg)"/>'; r=random.Random(6)
    s+=''.join(f'<circle cx="{r.uniform(0,900):.0f}" cy="{r.uniform(0,600):.0f}" r="{r.uniform(.8,2.4):.1f}" fill="#fff" opacity="{r.uniform(.3,.9):.2f}"/>' for _ in range(120))
    s+=gunung(300,800,460,260,'#1c3850','#2a4a58','g1')+bukit(790,16,4,'#12303a')[0]+'<circle cx="450" cy="880" r="470" fill="url(#mt)"/>'
    for y,n,d in [(120,9,90),(250,8,70),(350,7,50)]:
        s+=f'<path d="M-10 {y}Q450 {y+d*1.9} 910 {y}" stroke="#0a1a20" stroke-width="3" fill="none"/>'
        for i in range(n): x=40+i*(820/(n-1)); t=(x+10)/920; yy=y+d*1.9*2*t*(1-t); u=.7+y/700; c=r.choice(['#ffb84a','#ff9a4a','#ffd27a']); s+=f'<circle cx="{x:.0f}" cy="{yy+34*u:.0f}" r="{82*u:.0f}" fill="url(#mt)" opacity=".75"/><ellipse cx="{x:.0f}" cy="{yy+34*u:.0f}" rx="{25*u:.0f}" ry="{29*u:.0f}" fill="{c}"/><ellipse cx="{x:.0f}" cy="{yy+34*u:.0f}" rx="{10*u:.0f}" ry="{29*u:.0f}" fill="#fff0c0" opacity=".55"/><rect x="{x-9*u:.0f}" y="{yy+2*u:.0f}" width="{18*u:.0f}" height="{6*u:.0f}" fill="#5a2a1a"/><rect x="{x-9*u:.0f}" y="{yy+60*u:.0f}" width="{18*u:.0f}" height="{6*u:.0f}" fill="#5a2a1a"/>'
    s+=bukit(930,8,6,'#1b2f28')[0]+'<ellipse cx="450" cy="1010" rx="380" ry="70" fill="#ffc46a" opacity=".3" filter="url(#b20)"/>'+pasangan(440,1010,3.4,'#22262e','#f0d9c4','#fff6ea','#ffd48a')
    s+=''.join(f'<g opacity=".95">{bungaliar(1080,1190,50,["#fff6e0","#ffd9a0","#f3a0b4"],4)}</g>' for _ in [0])
    return svg(W,Hh,s+akhir(),B+VIN+langit('#071522','#12344a','#2c5a5e')+cahaya('mt','#ffbe62',.62))
def cincin():
    s=f'<rect width="{W}" height="{Hh}" fill="url(#lg)"/>'; r=random.Random(2)
    s+=''.join(f'<circle cx="{r.uniform(0,900):.0f}" cy="{r.uniform(0,620):.0f}" r="{r.uniform(20,74):.0f}" fill="{r.choice(["#fff3d6","#f7c9b4","#ffe0a8","#cfe0c4"])}" opacity="{r.uniform(.18,.5):.2f}" filter="url(#b6)"/>' for _ in range(36))
    s+='<path d="M0 760Q220 700 450 742T900 712V1200H0Z" fill="#e9d8c6"/><path d="M0 830Q260 770 520 836T900 800M0 950Q300 890 560 960T900 930M0 1090Q260 1040 520 1100T900 1060" stroke="#c9ac94" stroke-width="22" fill="none" opacity=".45" filter="url(#b6)"/>'
    s+='<ellipse cx="450" cy="900" rx="250" ry="40" fill="#6a4630" opacity=".4" filter="url(#b6)"/>'
    def ring(cx,cy,rx,ry,rot,w): return f'<g transform="translate({cx} {cy}) rotate({rot})"><ellipse rx="{rx}" ry="{ry}" stroke="#8a5a1c" stroke-width="{w}" fill="none"/><ellipse rx="{rx}" ry="{ry}" stroke="url(#emas)" stroke-width="{w-5}" fill="none"/><path d="M{-rx*.86} {-ry*.5}A{rx} {ry} 0 0 1 {rx*.2} {-ry*.98}" stroke="#fffbe8" stroke-width="{w*.22}" fill="none" stroke-linecap="round"/></g>'
    s+=ring(380,790,118,112,-8,30)+ring(548,812,104,98,12,24)
    s+='<g transform="translate(590 706)"><path d="M-34 0L-18 -24H18L34 0L0 38Z" fill="#eaf6ff"/><path d="M-34 0H34M-18 -24L-10 0L0 38L10 0L18 -24" stroke="#9dbccc" stroke-width="2" fill="none"/><path d="M-18 -24L0 -24L-10 0Z" fill="#fff"/></g>'
    s+=bungaliar(985,1180,70,['#e58a8a','#f6d2c4','#ffffff','#e9b36a'],7,W,2.2)
    return svg(W,Hh,s+akhir(),B+VIN+langit('#b98a72','#e8c3a2','#f7e6cc')+'<linearGradient id="emas" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ffe9a8"/><stop offset=".45" stop-color="#d79d35"/><stop offset=".7" stop-color="#ffdf8c"/><stop offset="1" stop-color="#a86c1c"/></linearGradient>')
def potret(pria):
    w,h=800,1000; r=random.Random(3 if pria else 8); L=('#5d7a5a','#a9ba84','#e9dcae') if pria else ('#c98a7a','#f0c5ae','#fbe7cc')
    s=f'<rect width="{w}" height="{h}" fill="url(#lg)"/>'+''.join(f'<circle cx="{r.uniform(0,w):.0f}" cy="{r.uniform(0,h*.8):.0f}" r="{r.uniform(24,90):.0f}" fill="{r.choice(["#fff8dc",L[1],L[2],"#ffffff"])}" opacity="{r.uniform(.12,.42):.2f}" filter="url(#b6)"/>' for _ in range(46))
    s+=f'<circle cx="{620 if pria else 190}" cy="240" r="420" fill="url(#mt)"/>'; k='#d39a72'; kg='#a86c4a'
    if pria:
        s+='<path d="M120 1010C124 800 190 730 318 700L400 760L482 700C610 730 676 800 680 1010Z" fill="url(#bk)"/><path d="M318 700C340 780 372 860 400 1010H440C436 860 462 780 482 700L450 676H350Z" fill="#f7f1e6"/><path d="M318 700C326 790 356 900 392 1010H340C300 900 286 790 300 706Z" fill="#23302a"/><path d="M482 700C474 790 444 900 410 1010H462C500 900 514 790 500 706Z" fill="#1b2621"/>'
        s+=''.join(f'<circle cx="402" cy="{y}" r="8" fill="#e0b356"/>' for y in (800,870,940))
        s+=f'<path d="M346 560H454V676C454 716 400 742 400 742C400 742 346 716 346 676Z" fill="{kg}"/><path d="M290 430C284 560 338 640 400 640C462 640 516 560 510 430C506 350 294 350 290 430Z" fill="{k}"/><path d="M470 372C504 420 512 520 468 590C440 630 410 640 400 640C462 640 516 560 510 430C508 400 494 384 470 372Z" fill="{kg}" opacity=".55"/><ellipse cx="286" cy="478" rx="17" ry="32" fill="{k}"/><ellipse cx="514" cy="478" rx="17" ry="32" fill="{kg}"/>'
        s+='<path d="M280 424C276 340 290 270 308 258C360 238 440 238 492 258C510 270 524 340 520 424C460 392 340 392 280 424Z" fill="#17151a"/><path d="M308 258C360 238 440 238 492 258C440 274 360 274 308 258Z" fill="#34303a"/><path d="M280 424C340 392 460 392 520 424L519 408C460 378 340 378 281 408Z" fill="#c9a24a"/>'
        s+='<path d="M236 780q40 -14 62 14q-40 22 -62 -14Z" fill="#4c7a48"/>'+bungaliar(800,800,0,['#fff'])+''.join(f'<ellipse transform="translate(250 800) rotate({a})" cx="20" rx="22" ry="11" fill="#fffdf2"/>' for a in range(0,360,60))+'<circle cx="250" cy="800" r="8" fill="#e8b64a"/>'
    else:
        s+='<path d="M110 1010C120 850 190 770 320 740H480C610 770 680 850 690 1010Z" fill="url(#kb)"/><path d="M400 250C250 250 236 400 248 520C252 600 190 690 196 800C270 900 530 900 604 800C610 690 548 600 552 520C564 400 550 250 400 250Z" fill="url(#hj)"/>'
        s+=f'<path d="M302 450C298 570 344 640 400 640C456 640 502 570 498 450C494 360 306 360 302 450Z" fill="{mix(k,"#ffd9c0",.3)}"/><path d="M462 384C494 440 498 540 456 600C436 628 416 640 400 640C456 640 502 570 498 450C496 420 482 396 462 384Z" fill="{kg}" opacity=".4"/>'
        s+='<path d="M400 640C340 650 290 690 262 780C340 830 470 830 560 770C520 700 470 650 400 640Z" fill="#fff3ea" opacity=".55"/><path d="M300 440C310 350 490 350 500 440C520 380 490 300 400 300C310 300 280 380 300 440Z" fill="#f3ddd0"/><path d="M552 520C560 620 600 700 604 800C560 850 500 870 440 874C520 780 520 640 500 560Z" fill="#b98476" opacity=".3"/>'
        for i,(a,rr,c) in enumerate([(-152,160,'#fffdf2'),(-130,166,'#f0a9a0'),(-110,170,'#fffdf2'),(-90,172,'#f6c9a0'),(-70,170,'#fffdf2'),(-50,166,'#f0a9a0'),(-28,160,'#fffdf2')]):
            X,Y=P(a,rr); X+=400;Y+=440; s+=''.join(f'<ellipse transform="translate({X:.0f} {Y:.0f}) rotate({q+i*17})" cx="19" rx="21" ry="12" fill="{mix(c,"#c06a5a",.12 if q%120 else 0)}"/>' for q in range(0,360,60))+f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="8" fill="#e8b64a"/>'
        s+=''.join(f'<circle cx="{x}" cy="{y}" r="7" fill="#fff" opacity=".85"/>' for x,y in [(330,800),(365,815),(400,820),(435,815),(470,800)])
    D=langit(*L,h=h)+cahaya('mt','#fff6d8',.8)+'<linearGradient id="bk" x1="0" x2="1"><stop offset="0" stop-color="#4a5f50"/><stop offset="1" stop-color="#26332c"/></linearGradient><linearGradient id="kb" x1="0" x2="1"><stop offset="0" stop-color="#fbeee4"/><stop offset="1" stop-color="#dcb3a4"/></linearGradient><linearGradient id="hj" x1="0" x2="1"><stop offset="0" stop-color="#fff5ee"/><stop offset=".6" stop-color="#f2d8ca"/><stop offset="1" stop-color="#d9ae9e"/></linearGradient>'
    return svg(w,h,s+akhir(w,h),B+VIN+D)
def keluarga():
    s=f'<rect width="{W}" height="{Hh}" fill="url(#lg)"/>'+awan(460,.6)+gunung(450,620,520,330,'#8fa3a8','#dfe3cf','g1')+bukit(620,18,8,'#86a077')[0]
    s+='<path d="M150 820V610L300 500H620L760 610V820Z" fill="#b98a5c"/><path d="M110 625L300 470H620L800 625Z" fill="#8a3f2c"/><path d="M300 470H620L640 487H280Z" fill="#c0684a"/><path d="M205 820V650H700V820Z" fill="#f3e4c8"/><path d="M390 820V670H520V820Z" fill="#6d452c"/><path d="M455 670V820" stroke="#4a2c1a" stroke-width="3"/><path d="M250 690h90v70h-90ZM570 690h90v70h-90Z" fill="#7fa3a5" stroke="#6d452c" stroke-width="8"/>'+''.join(f'<rect x="{x}" y="640" width="14" height="184" fill="#6d452c"/>' for x in (190,370,526,700))
    s+=bukit(826,6,3,'#8fae58')[0]+pohon(70,850,2.6,'#5f8445',3)+pohon(860,840,2.3,'#6f9450',6)
    s+=pasangan(290,1010,2.2,'#5a4636','#8aa39a','#e9efe4')+pasangan(620,1010,2.2,'#3f4a5a','#c98a9a','#f6dfe2')+pasangan(456,1030,2.4,'#2c2a30','#fff3e4','#ffffff')+bungaliar(1060,1190,60,['#e8557c','#ffffff','#f7b84b'],5)
    return svg(W,Hh,s+akhir(),B+VIN+langit('#8dbad0','#dfe9dc','#f9efd2'))
D=[('f-danau.jpg',danau()),('f-sawah.jpg',sawah()),('f-kebun.jpg',kebun()),('f-senja.jpg',senja()),('f-lampion.jpg',lampion()),('f-cincin.jpg',cincin()),('f-rumah.jpg',keluarga())]
if __name__=='__main__':
    render([(n,s,900,1200,.9,74) for n,s in D]+[('f-pria.jpg',potret(True),800,1000,.8,74),('f-wanita.jpg',potret(False),800,1000,.8,74)])
    import lukis
    render([('p-bawah.webp',lukis.pojok_bawah(),480,480,1.25,80),('p-karangan.webp',lukis.karangan(),520,520,1.4,82)])
