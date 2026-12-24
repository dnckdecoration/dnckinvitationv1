from playwright.sync_api import sync_playwright
import re
T=['g-'+x for x in 'joglo taman-senja sunda-lentera gunung-asmara pantai-jingga kota-neon istana-dongeng hutan-kunang angkasa-cinta negeri-pagoda sakura-janji gurun-emas negeri-salju lavender-hill joglo-malam taman-rembulan pantai-bulan kastil-rembulan pagoda-rembulan sakura-malam gurun-bintang taman-zamrud mawar-marun lavender-malam pantai-mutiara kastil-monokrom gunung-tinta kota-monokrom pagoda-emas joglo-hijau'.split()]
print(len(T),'tema')
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); bad=[]; err=[]
    for t in T:
        pg=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True).new_page(); pg.on('pageerror',lambda e:err.append(t+str(e)))
        pg.goto('http://localhost:8124/index.html#/demo/'+t)
        try: pg.wait_for_selector('.jl-pilih:not([hidden])',timeout=9000)
        except Exception: bad.append(t+' tidak muncul'); pg.context.close(); continue
        ov=pg.evaluate("()=>document.documentElement.scrollWidth"); small=pg.evaluate("()=>[...document.querySelectorAll('.jl-pilih button, .jl-pilih input')].filter(e=>{const r=e.getBoundingClientRect();return r.height<43.5||r.width<35}).length")
        pg.tap('.jl-mulai'); pg.wait_for_timeout(300)
        small2=pg.evaluate("()=>[...document.querySelectorAll('.jl-ui button')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.height<43.5||r.width<43.5)}).map(e=>e.className||e.textContent)")
        if ov!=390 or small or small2: bad.append((t,ov,small,small2))
        pg.context.close()
    b.close()
print('bermasalah:',bad or 'tidak ada'); print('err',err)
