"""Bahan untuk tema Layar Lebar, Halaman Muka, dan Studio Pagi. Semua digambar sendiri."""
import math,random
from lukis import svg,mix,render,P,OUT,BAY,melati,grad
from foto import B,VIN,langit,cahaya,akhir,pasangan,bukit,awan,bungaliar,W,Hh
K='#d39a72';KG='#a86c4a'
def pria(jas='#1d1d20',jas2='#0e0e10',kem='#f7f4ee',peci='#17151a',dasi='#111111',bunga=True):
    s=f'<linearGradient id="jb" x1="0" x2="1"><stop offset="0" stop-color="{mix(jas,"#ffffff",.12)}"/><stop offset="1" stop-color="{jas2}"/></linearGradient>'
    s+=f'<path d="M110 1300C100 860 170 740 318 700L400 760L482 700C630 740 700 860 690 1300Z" fill="url(#jb)"/><path d="M318 700C340 780 372 860 396 1010H444C436 860 462 780 482 700L450 676H350Z" fill="{kem}"/><path d="M318 700C318 800 350 920 400 1040L372 1080C290 960 262 820 296 706Z" fill="{mix(jas,"#ffffff",.07)}"/><path d="M482 700C482 800 450 920 400 1040L428 1080C510 960 538 820 504 706Z" fill="{jas2}"/><path d="M400 1040V1300" stroke="#000" stroke-opacity=".5" stroke-width="3"/><circle cx="412" cy="1090" r="8" fill="#000"/>'
    s+=f'<path d="M346 560H454V676C454 716 400 742 400 742C400 742 346 716 346 676Z" fill="{KG}"/><path d="M290 430C284 560 338 640 400 640C462 640 516 560 510 430C506 350 294 350 290 430Z" fill="{K}"/><path d="M470 372C504 420 512 520 468 590C440 630 410 640 400 640C462 640 516 560 510 430C508 400 494 384 470 372Z" fill="{KG}" opacity=".5"/><ellipse cx="286" cy="478" rx="17" ry="32" fill="{K}"/><ellipse cx="514" cy="478" rx="17" ry="32" fill="{KG}"/>'
    s+=f'<path d="M400 742L352 716V772ZM400 742L448 716V772Z" fill="{dasi}"/><circle cx="400" cy="744" r="11" fill="{mix(dasi,"#ffffff",.18)}"/>'
    s+=f'<path d="M280 424C276 340 290 270 308 258C360 238 440 238 492 258C510 270 524 340 520 424C460 392 340 392 280 424Z" fill="{peci}"/><path d="M308 258C360 238 440 238 492 258C440 274 360 274 308 258Z" fill="{mix(peci,"#ffffff",.16)}"/>'
    if bunga: s+=''.join(f'<ellipse transform="translate(246 830) rotate({a})" cx="17" rx="19" ry="10" fill="#fffdf2"/>' for a in range(0,360,60))+'<circle cx="246" cy="830" r="7" fill="#d9b24a"/><path d="M246 842q-8 26 -2 46" stroke="#6a7a4a" stroke-width="5" fill="none"/>'
    return s
def wanita(hj='#faf7f2',hj2='#d8d0c6',gaun='#f5f1ea',gaun2='#cfc7bc',mahkota=True):
    k=mix(K,'#ffd9c0',.35)
    s=f'<linearGradient id="kw" x1="0" x2="1"><stop offset="0" stop-color="{gaun}"/><stop offset="1" stop-color="{gaun2}"/></linearGradient><linearGradient id="hw" x1="0" x2="1"><stop offset="0" stop-color="{hj}"/><stop offset=".55" stop-color="{mix(hj,hj2,.3)}"/><stop offset="1" stop-color="{hj2}"/></linearGradient>'
    s+='<path d="M90 1300C90 880 180 770 320 740H480C620 770 710 880 710 1300Z" fill="url(#kw)"/><path d="M400 250C250 250 236 400 248 520C252 600 180 700 176 830C260 930 540 930 624 830C620 700 548 600 552 520C564 400 550 250 400 250Z" fill="url(#hw)"/>'
    s+=f'<path d="M302 450C298 570 344 640 400 640C456 640 502 570 498 450C494 360 306 360 302 450Z" fill="{k}"/><path d="M462 384C494 440 498 540 456 600C436 628 416 640 400 640C456 640 502 570 498 450C496 420 482 396 462 384Z" fill="{KG}" opacity=".35"/><path d="M300 440C310 350 490 350 500 440C520 380 490 300 400 300C310 300 280 380 300 440Z" fill="{mix(hj,hj2,.22)}"/><path d="M400 640C340 650 280 700 250 800C330 850 470 850 566 786C520 705 470 650 400 640Z" fill="{hj}" opacity=".7"/><path d="M552 520C560 620 612 720 624 830C560 890 500 900 440 904C520 800 520 640 500 560Z" fill="{mix(hj2,"#5a4a40",.25)}" opacity=".35"/>'
    s+=f'<path d="M250 800C330 850 470 850 566 786M220 760C230 700 262 620 268 540M590 800C584 720 550 640 540 560" stroke="{mix(hj2,"#5a4a40",.3)}" stroke-opacity=".4" stroke-width="4" fill="none"/>'
    if mahkota:
        for i,a in enumerate([-140,-122,-106,-90,-74,-58,-40]):
            X,Y=P(a,164); s+=''.join(f'<ellipse transform="translate({400+X:.0f} {446+Y:.0f}) rotate({q+i*13})" cx="13" rx="15" ry="8" fill="#ffffff"/>' for q in range(0,360,72))+f'<circle cx="{400+X:.0f}" cy="{446+Y:.0f}" r="5.500" fill="#d9c08a"/>'
    return s
def buket(x,y,s,C=('#ffffff','#f3ece0','#efe2d4')):
    r=random.Random(5); o=f'<g transform="translate({x} {y}) scale({s})">'
    for a in range(-160,-10,13): X,Y=P(a+r.uniform(-5,5),r.uniform(120,175)); o+=f'<path d="M0 60Q{X*.5:.0f} {Y*.3:.0f} {X:.0f} {Y:.0f}" stroke="#7d8a62" stroke-width="4" fill="none"/><ellipse transform="translate({X:.0f} {Y:.0f}) rotate({a})" rx="30" ry="10" fill="{mix("#8a9a6c","#c9cfae",r.random()*.6)}"/>'
    for _ in range(17):
        a=r.uniform(-178,-2);q=r.uniform(10,122);X,Y=P(a,q);R=r.uniform(25,38);c=r.choice(C)
        o+=f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="{R:.0f}" fill="{mix(c,"#9a8672",.22)}"/>'+''.join(f'<ellipse transform="translate({X:.0f} {Y:.0f}) rotate({b+q})" cx="{R*.36:.0f}" rx="{R*.5:.0f}" ry="{R*.36:.0f}" fill="{mix(c,"#b39c86",t)}"/>' for b,t in zip(range(0,360,51),[.02,.1,.04,.14,.06,.1,.02,.12]))+f'<circle cx="{X:.0f}" cy="{Y:.0f}" r="{R*.22:.0f}" fill="{mix(c,"#a98a5f",.4)}"/>'
    return o+'<path d="M-40 40Q0 66 40 40L26 190Q0 200 -26 190Z" fill="#efe8dc"/><path d="M-36 66Q0 88 36 66L34 84Q0 106 -34 84Z" fill="#c9b8a2"/></g>'
def studio(w=900,h=1200):
    s=f'<rect width="{w}" height="{h}" fill="url(#lg)"/><rect width="{w}" height="{h}" fill="url(#mt2)"/>'
    for i in range(9): x=-40+i*46; s+=f'<path d="M{x} -10C{x+30} 240 {x-40} 520 {x+20+i*6} {900-i*62}" stroke="#ffffff" stroke-opacity="{.34-.02*i:.2f}" stroke-width="{34-i}" fill="none" filter="url(#b6)"/><path d="M{x+20} -10C{x+50} 240 {x-18} 520 {x+42+i*6} {880-i*62}" stroke="#77736d" stroke-opacity=".28" stroke-width="10" fill="none" filter="url(#b6)"/>'
    s+=f'<path d="M520 -20L980 -20V900L760 1220H300Z" fill="#fff" opacity=".2" filter="url(#b20)"/>'
    s+=f'<g transform="translate(286 96) scale(.94)">{pria()}</g><g transform="translate(-70 290) scale(.92)">{wanita()}</g>'+buket(330,1130,1.18)
    return svg(w,h,s+akhir(w,h),B+VIN+langit('#b8b4ae','#cdc9c3','#a39f99',h=h)+'<radialGradient id="mt2" cx=".7" cy=".3" r=".7"><stop offset="0" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>')
def jalan():
    r=random.Random(11); s=f'<rect width="{W}" height="{Hh}" fill="url(#lg)"/>'
    for i in range(15): x=r.uniform(-30,860); b=r.uniform(90,170); t=r.uniform(220,520); s+=f'<rect x="{x:.0f}" y="{720-t:.0f}" width="{b:.0f}" height="{t:.0f}" fill="{mix("#16242a","#2c434a",r.random())}"/>'+''.join(f'<rect x="{x+10+c*22:.0f}" y="{730-t+k*30:.0f}" width="11" height="15" fill="#ffd08a" opacity="{r.uniform(.25,.9):.2f}"/>' for c in range(int(b//24)) for k in range(int(t//34)) if r.random()<.36)
    bk=''.join(f'<circle cx="{r.uniform(0,900):.0f}" cy="{r.gauss(640,90):.0f}" r="{r.uniform(12,50):.0f}" fill="{r.choice(["#ff9a5a","#ffd08a","#ff6a4a","#9fd6d6","#fff0cf"])}" opacity="{r.uniform(.22,.62):.2f}"/>' for _ in range(52))
    s+=f'<rect y="700" width="900" height="500" fill="url(#jl)"/><g filter="url(#b2)">{bk}</g><g clip-path="url(#cj)"><g transform="translate(0 1500) scale(1 -1)" filter="url(#b6)" opacity=".55">{bk}</g>'+''.join(f'<ellipse cx="{r.uniform(0,900):.0f}" cy="{r.uniform(770,1190):.0f}" rx="{r.uniform(20,110):.0f}" ry="{r.uniform(1,3.5):.1f}" fill="{r.choice(["#ffc08a","#ffe6bd","#8fc6c6"])}" opacity="{r.uniform(.1,.5):.2f}"/>' for _ in range(120))+'</g>'
    s+=f'<g opacity=".3" filter="url(#b6)" transform="translate(0 2080) scale(1 -1)">{pasangan(450,1040,4.1,"#14181b","#e9dccb","#fff6ea")}</g>'+pasangan(450,1040,4.1,'#14181b','#e9dccb','#fff6ea','#ffb27a',payung='#26343a')
    s+='<g stroke="#dfeeee" stroke-linecap="round">'+''.join(f'<path d="M{(x:=r.uniform(-20,920)):.0f} {(y:=r.uniform(-20,1180)):.0f}l{-r.uniform(4,9):.0f} {r.uniform(26,60):.0f}" stroke-opacity="{r.uniform(.08,.3):.2f}" stroke-width="{r.uniform(.8,1.8):.1f}"/>' for _ in range(230))+'</g>'
    return svg(W,Hh,s+akhir(),B+VIN+langit('#0b1519','#24424a','#6d5a4c')+'<linearGradient id="jl" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4c4540"/><stop offset=".3" stop-color="#1d2a2f"/><stop offset="1" stop-color="#0b1215"/></linearGradient><clipPath id="cj"><rect y="740" width="900" height="460"/></clipPath>')
def jendela():
    s=f'<rect width="{W}" height="{Hh}" fill="#3a2c24"/><rect width="{W}" height="{Hh}" fill="url(#dd)"/>'
    s+='<g><path d="M250 930V330C250 130 650 130 650 330V930Z" fill="url(#jn)"/><g clip-path="url(#cw)">'+bukit(720,20,3,'#b9b58c')[0]+bukit(800,16,9,'#8d9a68')[0]+'<circle cx="540" cy="420" r="320" fill="url(#mt)"/></g><path d="M250 930V330C250 130 650 130 650 330V930Z" fill="none" stroke="#f1e6d4" stroke-width="20"/><path d="M450 180V930M250 420H650M250 660H650" stroke="#f1e6d4" stroke-width="11"/></g>'
    for sd in (0,1):
        for i in range(7): x=(60+i*30) if not sd else 840-i*30; s+=f'<path d="M{x} 60C{x+(8 if sd else -8)} 400 {x+(-14 if sd else 14)} 760 {x} 1080" stroke="{mix("#e9ddcb","#a58f78",i%2*.6)}" stroke-width="32" fill="none" opacity=".92"/>'
    s+='<rect x="20" y="42" width="860" height="20" rx="10" fill="#7a5a3a"/><rect y="1010" width="900" height="200" fill="#4b382c"/><path d="M270 1010H630L820 1200H80Z" fill="#ffe8bf" opacity=".42" filter="url(#b6)"/><path d="M250 930L650 930L840 1200H60Z" fill="#fff1d2" opacity=".14"/>'
    s+=pasangan(452,1072,5.6,'#231c1a','#f7ecdf','#fffaf2','#ffedc4')
    return svg(W,Hh,s+akhir(),B+VIN+cahaya('mt','#fff6d8',.95)+'<radialGradient id="dd" cx=".5" cy=".45" r=".75"><stop offset="0" stop-color="#9c7a5c"/><stop offset="1" stop-color="#2a1f1a"/></radialGradient><linearGradient id="jn" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#cfe0e0"/><stop offset="1" stop-color="#fff0cd"/></linearGradient><clipPath id="cw"><path d="M250 930V330C250 130 650 130 650 330V930Z"/></clipPath>')
def satu(p):
    w,h=800,1000; s=f'<rect width="{w}" height="{h}" fill="url(#lg)"/><path d="M{300 if p else 0} -20H{900 if p else 420}L{620 if p else 720} 1020H{-40 if p else 160}Z" fill="#fff" opacity=".24" filter="url(#b20)"/>'+f'<ellipse cx="{470 if p else 560}" cy="560" rx="230" ry="400" fill="#4a4641" opacity=".22" filter="url(#b20)"/>'
    s+=f'<g transform="translate(0 40)">{pria() if p else wanita()}</g>'+('' if p else buket(400,980,1.05)); return svg(w,h,s+akhir(w,h),B+VIN+langit('#a9a59f','#c6c2bb','#97938d',h=h))
# ---------- hiasan ----------
def kain():
    """kain putih tergantung di atas"""
    W2=900; s=''
    for lp,(dy,o,sw) in enumerate([(0,.55,0),(26,.8,1)]):
        for k,(x0,x1,d) in enumerate([(-60,330,190),(250,660,230),(580,970,180)]):
            for i in range(11):
                t=i/10; y=dy; dd=d*(.28+.72*t); a=mix('#ffffff','#b9b2a8',.12+.5*abs(math.sin(t*9+k))); s+=f'<path d="M{x0+8*i} {y-30}C{x0+60+6*i} {y+dd} {x1-60-6*i} {y+dd} {x1-8*i} {y-30}" stroke="{a}" stroke-width="{d/9:.0f}" stroke-opacity="{o}" fill="none"/>'
    for x in (286,618): s+=''.join(f'<path d="M{x+i*7-14} -10C{x+i*9-22} 90 {x+i*12-30} 180 {x+i*13-34} {250+14*math.sin(i*2)}" stroke="{mix("#ffffff","#b5aea4",.1+.45*(i%2))}" stroke-width="12" fill="none" stroke-linecap="round"/>' for i in range(6))
    return svg(W2,290,f'<g filter="url(#bk)">{s}</g>','<filter id="bk" x="-5%" y="-5%" width="110%" height="120%"><feGaussianBlur stdDeviation="1.200" result="b"/><feDropShadow in="b" dx="0" dy="6" stdDeviation="7" flood-color="#4a443c" flood-opacity=".3"/></filter>')
def pampas():
    r=random.Random(8); s=''
    for x,y,a,L,c in [(20,470,-84,400,'#d9c6ab'),(60,480,-70,420,'#cbb391'),(110,490,-56,360,'#e4d5bf'),(0,480,-100,300,'#c4ab88'),(150,490,-40,290,'#d3bd9c'),(190,490,-24,230,'#dccbb2')]:
        b=(a+90)*.35; pts=[]; X,Y,k=x,y,a
        for i in range(30): pts.append((X,Y,k)); dx,dy=P(k,L/30); X+=dx;Y+=dy;k+=b/30
        s+='<path d="M'+'L'.join(f'{p[0]:.0f} {p[1]:.0f}' for p in pts)+f'" stroke="{mix(c,"#6b5a42",.4)}" stroke-width="2.600" fill="none"/>'
        for i in range(12,30):
            X,Y,k=pts[i]; w=1-abs((i-19)/13)**2
            for _ in range(26): sd=r.choice([-1,1]); q=k+sd*r.uniform(12,58); l=r.uniform(26,64)*max(.25,w); dx,dy=P(q,l); s+=f'<path d="M{X:.0f} {Y:.0f}q{dx*.4:.0f} {dy*.6:.0f} {dx:.0f} {dy+5:.0f}" stroke="{mix(c,r.choice(["#ffffff","#8d7557"]),r.uniform(0,.45))}" stroke-opacity=".7" stroke-width="{r.uniform(.9,1.9):.1f}" fill="none"/>'
    for x,y in [(70,400),(128,430),(40,440),(178,452),(96,458)]: s+=''.join(f'<ellipse transform="translate({x} {y}) rotate({a+x})" cx="13" rx="16" ry="9" fill="{mix("#fdfaf4","#c9bba6",.1 if a%120 else .28)}"/>' for a in range(0,360,60))+f'<circle cx="{x}" cy="{y}" r="5.500" fill="#b9975c"/>'
    return svg(440,500,f'<g fill="none">{s}</g>')
def batas_studio():
    s='<path d="M60 40H250M350 40H540" stroke="#a89c8c" stroke-width="1.600"/>'+''.join(f'<ellipse transform="translate(300 40) rotate({a})" cx="13" rx="15" ry="6" fill="{"#fdfaf4" if a%90 else "#d8cbb8"}" stroke="#a89c8c" stroke-width="1"/>' for a in range(0,360,45))+'<circle cx="300" cy="40" r="5" fill="#b9975c"/>'
    return svg(600,80,s)
def beludru():
    """tirai bioskop di atas"""
    W2=900;s='';n=18
    for i in range(n):
        x=i*W2/n; w=W2/n; i1=f'bl{i}'; y=118+26*math.sin((i%6)/5*math.pi); s+=f'<linearGradient id="{i1}" x1="0" x2="1"><stop offset="0" stop-color="#3d0a10"/><stop offset=".45" stop-color="#a42a33"/><stop offset=".6" stop-color="#8a1f28"/><stop offset="1" stop-color="#34080d"/></linearGradient><path d="M{x-1:.0f} -5H{x+w+1:.0f}V{y:.0f}Q{x+w/2:.0f} {y+16:.0f} {x-1:.0f} {y:.0f}Z" fill="url(#{i1})"/>'+''.join(f'<path d="M{x+3+j*6:.0f} {y+3:.0f}v{18+3*(j%2)}" stroke="{"#d9b877" if j%2 else "#a98545"}" stroke-width="3.200"/>' for j in range(int(w//6)))+f'<path d="M{x:.0f} {y:.0f}Q{x+w/2:.0f} {y+14:.0f} {x+w:.0f} {y:.0f}" stroke="#e8cf96" stroke-width="6" fill="none"/>'
    for sd in (0,1):
        for i in range(5):
            x=(i*17) if not sd else W2-(i+1)*17; i1=f'bs{sd}{i}'; s+=f'<linearGradient id="{i1}" x1="0" x2="1"><stop offset="0" stop-color="#34080d"/><stop offset=".5" stop-color="#9c2730"/><stop offset="1" stop-color="#3a0a10"/></linearGradient><path d="M{x} -5h17V{380-i*34}q-8.500 10 -17 0Z" fill="url(#{i1})"/>'
    return svg(W2,400,f'<g filter="url(#bay)">{s}</g>',BAY)
def batas_layar():
    s='<path d="M90 30H262M338 30H510" stroke="#c9b48c" stroke-width="1.600"/><g fill="none" stroke="#c9b48c" stroke-width="2.200"><circle cx="300" cy="30" r="22"/><circle cx="300" cy="30" r="4" fill="#c9b48c"/>'+''.join(f'<circle cx="{300+P(a,12)[0]:.1f}" cy="{30+P(a,12)[1]:.1f}" r="3.800"/>' for a in range(0,360,72))+'</g>'
    return svg(600,60,s)
if __name__=='__main__':
    render([('f-studio.jpg',studio(),900,1200,.9,78),('f-jalan.jpg',jalan(),900,1200,.9,74),('f-jendela.jpg',jendela(),900,1200,.9,74),('f-pria2.jpg',satu(1),800,1000,.8,76),('f-wanita2.jpg',satu(0),800,1000,.8,76),('s-kain.webp',kain(),900,290,1,80),('s-pampas.webp',pampas(),440,500,1.1,78),('s-batas.webp',batas_studio(),600,80,1.3,82),('l-tirai.webp',beludru(),900,400,1,82),('l-batas.webp',batas_layar(),600,60,1.3,82)])
