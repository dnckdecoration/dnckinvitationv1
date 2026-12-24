from PIL import Image
D='/home/claude/kerja/situs/aset/'
c=Image.new('RGB',(1600,1060),'#cfc9c0')
for i,n in enumerate(['studio','jalan','jendela','pria2','wanita2']):
    im=Image.open(D+f'f-{n}.jpg'); im.thumbnail((318,600)); c.paste(im,(i*320,0))
for n,x,y,w in [('s-kain',0,450,620),('s-pampas',640,450,420),('l-tirai',1080,450,500),('s-batas',0,700,400),('l-batas',0,800,400)]:
    im=Image.open(D+n+'.webp').convert('RGBA'); im.thumbnail((w,600)); c.paste(im,(x,y),im)
c.save('lembar3.jpg',quality=85)
