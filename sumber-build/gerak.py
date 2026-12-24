import cv2,numpy as np,math,random,subprocess,wave
D='/home/claude/kerja/situs/aset/'; im=cv2.imread(D+'f-lampion.jpg'); H,W=im.shape[:2]; r=random.Random(3); w,h,N,F=540,720,144,24
pr=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','bgr24','-s',f'{w}x{h}','-r',str(F),'-i','-','-an','-c:v','libx264','-profile:v','main','-pix_fmt','yuv420p','-crf','27','-preset','slow','-movflags','+faststart',D+'v-lampion.mp4'],stdin=subprocess.PIPE)
def sp(n):
    y,x=np.mgrid[-n:n+1,-n:n+1]; return np.clip(np.exp(-(x*x+y*y)/(n*n*.16))*255,0,255).astype(np.uint8)
S=[cv2.merge([(sp(n)*.45).astype(np.uint8),(sp(n)*.8).astype(np.uint8),sp(n)]) for n in (5,8,12,18)]
K=[(r.uniform(0,w),r.uniform(0,h),r.randint(0,3),r.uniform(0,6.28),r.choice([1,2,3]),r.uniform(10,46),r.choice([0,1,1])) for _ in range(70)]
for f in range(N):
    t=f/N*2*math.pi; z=1.06+.035*math.sin(t); s=w/W*z
    M=np.float32([[s,0,w/2-W/2*s+7*math.sin(t)],[0,s,h/2-H/2*s*1.0+6*math.cos(t)]]); g=cv2.warpAffine(im,M,(w,h),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
    L=np.zeros_like(g)
    for x,y,k,q,u,a,d in K:
        X=int(x+a*math.sin(t*u+q)); Y=int((y-d*h*f/N)%h+6*math.cos(t*u+q)); b=S[k]; n=b.shape[0]//2; o=.35+.65*abs(math.sin(t*u+q))
        x0,x1,y0,y1=max(0,X-n),min(w,X+n+1),max(0,Y-n),min(h,Y+n+1)
        if x1>x0 and y1>y0: L[y0:y1,x0:x1]=cv2.add(L[y0:y1,x0:x1],cv2.convertScaleAbs(b[y0-Y+n:y1-Y+n,x0-X+n:x1-X+n],alpha=o))
    pr.stdin.write(cv2.add(g,L).tobytes())
pr.stdin.close(); pr.wait()
# nada pendek untuk contoh pesan suara: petikan senar, melodi sendiri
sr=32000; out=np.zeros(sr*13)
def petik(f,t,g=.5,d=2.4):
    n=int(sr*d); p=int(sr/f); b=np.random.default_rng(int(f)).uniform(-1,1,p); b=np.convolve(b,np.ones(4)/4,'same'); o=np.empty(n)
    for i in range(0,n,p): m=min(p,n-i); o[i:i+m]=b[:m]; b=.4975*(b+np.roll(b,1))
    i=int(t*sr); m=min(n,len(out)-i); out[i:i+m]+=o[:m]*g*np.linspace(1,0,n)[:m]**.5
nt={'D3':146.8,'G3':196,'A3':220,'B3':246.9,'C4':261.6,'D4':293.7,'E4':329.6,'Fs4':370,'G4':392,'A4':440,'B4':493.9,'D5':587.3}
for i,(b,m) in enumerate([('G3',['B4','D5','A4','G4']),('D3',['Fs4','A4','G4','Fs4']),('C4',['E4','G4','D5','B4']),('G3',['G4','B4','D5','G4'])]):
    petik(nt[b],i*2.6,.5,3); petik(nt[b]*1.5,i*2.6+.33,.22)
    for j,x in enumerate(m): petik(nt[x],i*2.6+.05+j*.62,.42)
out/=abs(out).max()*1.15; wv=wave.open('p.wav','wb'); wv.setnchannels(1); wv.setsampwidth(2); wv.setframerate(sr); wv.writeframes((out*32767).astype('<i2').tobytes()); wv.close()
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','p.wav','-af','aecho=0.8:0.6:60|110:0.25|0.15,afade=t=out:st=11:d=2','-b:a','72k',D+'a-pesan.mp3'])
