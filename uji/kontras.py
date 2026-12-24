import subprocess,time,json
from playwright.sync_api import sync_playwright
srv=subprocess.Popen(['python3','-m','http.server','8124','-d','/home/claude/kerja/app'],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); time.sleep(1)
try:
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=b.new_page(); pg.on('pageerror',lambda e:print('ERR',e))
    pg.goto('http://localhost:8124/index.html'); pg.wait_for_timeout(800)
    r=pg.evaluate("""()=>{const o=[];const K=TEMA2K=Object.keys(TEMA);for(const k of K){const t=TEMA[k];t.palet.forEach((p,pi)=>['terang','gelap','aksen','cerah'].forEach(v=>{const a=p[v];const [l,tk,jd,ak,kr,tp,tb,tt]=a;const c=(x,y,m,n)=>{if(!/^#/.test(x)||!/^#/.test(y))return;const z=kontras(x,y);if(z<m)o.push(k+'/'+p.nama+'/'+v+' '+n+' '+z.toFixed(2))};c(tk,l,4.5,'teks');c(jd,l,3,'judul');c(ak,l,4.5,'aksen');c(tt,tb,4.5,'tombol')}))}return [K.length,o]}""")
    print(r[0],'tema'); print('\n'.join(r[1]) or 'kontras OK')
    b.close()
finally: srv.kill()
