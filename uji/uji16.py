import sys
from playwright.sync_api import sync_playwright
tema=sys.argv[1] if len(sys.argv)>1 else 'g-joglo'
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True).new_page(); err=[]; pg.on('pageerror',lambda e:err.append(str(e))); pg.on('console',lambda m: err.append('C:'+m.text) if m.type=='error' else None)
    pg.goto('http://localhost:8124/index.html#/demo/'+tema); pg.wait_for_timeout(600)
    pg.screenshot(path='/tmp/j1.png')
    pg.wait_for_selector('.jl-pilih:not([hidden])',timeout=8000); pg.wait_for_timeout(400); pg.screenshot(path='/tmp/j2.png')
    pg.tap('.jl-kp[data-v=w]'); pg.wait_for_timeout(200)
    pg.tap('.jl-mulai'); pg.wait_for_timeout(900); pg.screenshot(path='/tmp/j3.png')
    print('fase',pg.evaluate("()=>document.querySelector('.jl').dataset.fase"))
    # jalan dengan keyboard
    pg.keyboard.down('w'); pg.wait_for_timeout(1800); pg.keyboard.up('w'); pg.wait_for_timeout(300); pg.screenshot(path='/tmp/j4.png')
    pg.tap('.jl-nav [data-v=acara]'); pg.wait_for_timeout(5000); pg.screenshot(path='/tmp/j5.png')
    print('panel',pg.evaluate("()=>({h:!document.querySelector('.jl-panel').hidden,t:document.querySelector('.jl-panel h2').textContent,n:document.querySelectorAll('.jl-pb [data-b]').length})"))
    print('overflow',pg.evaluate("()=>document.documentElement.scrollWidth"))
    print('err',err[:6]); b.close()
