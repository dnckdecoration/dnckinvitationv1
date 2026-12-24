import sys
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True); pg=ctx.new_page()
    err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://localhost:8124/index.html'); pg.wait_for_timeout(1200)
    pg.evaluate("()=>document.querySelector('[data-a=kat][data-k=game]').click()"); pg.wait_for_timeout(1500)
    pg.evaluate("()=>document.querySelector('#katalog').scrollIntoView()"); pg.wait_for_timeout(800)
    print('kartu',pg.evaluate("()=>document.querySelectorAll('#grid .kd').length"), 'chip',pg.evaluate("()=>[...document.querySelectorAll('#gayaBar button')].map(x=>x.textContent).join('|')"))
    pg.screenshot(path='/tmp/katalog.png')
    pg.goto('http://localhost:8124/index.html#/demo/g-joglo'); pg.wait_for_timeout(1800); pg.screenshot(path='/tmp/demo1.png')
    print('err',err); b.close()
