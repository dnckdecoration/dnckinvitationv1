from playwright.sync_api import sync_playwright
OPEN="()=>{document.body.dataset.tampil='editor';document.getElementById('v-home').hidden=true;document.getElementById('v-editor').hidden=false;Editor.buka({tema:'g-joglo'});}"
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_context(viewport={'width':1100,'height':800}).new_page(); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://localhost:8124/index.html'); pg.wait_for_timeout(900); pg.evaluate(OPEN); pg.wait_for_timeout(900)
    ok=lambda n,c:print(('OK  ' if c else 'GAGAL ')+n)
    pg.click('#tab button:has-text("Dunia")'); pg.wait_for_timeout(300); pg.click('#panel .pil button:has-text("Permainan")'); pg.wait_for_timeout(300)
    ok('opsi mode tampil',pg.evaluate("()=>!!document.querySelector('button[data-v=\"mode=ringkas\"]')"))
    pg.fill('input[data-i=dnPapan][data-v=acara]','Hari H'); pg.wait_for_timeout(300)
    ok('nama papan tersimpan',pg.evaluate("()=>Editor.doc().dunia.papan.acara")=='Hari H')
    pg.click('button[data-a=dnNpc]'); pg.wait_for_timeout(300); ok('npc dimatikan',pg.evaluate("()=>Editor.doc().dunia.npc")==False)
    pg.click('button[data-a=dnPb]'); pg.wait_for_timeout(300); ok('photobox dimatikan',pg.evaluate("()=>Editor.doc().dunia.photobox")==False)
    pg.click('#tab button:has-text("Bagian")'); pg.wait_for_timeout(200)
    pg.evaluate("()=>document.querySelector('[data-a=lihat]').click()"); pg.wait_for_selector('#kotak .jl-pilih:not([hidden])',timeout=9000)
    pg.click('#kotak .jl-mulai'); pg.wait_for_timeout(600)
    ok('papan diganti nama & photobox hilang & tanpa npc',pg.evaluate("()=>{const n=[...document.querySelectorAll('#kotak .jl-nav button')].map(b=>b.getAttribute('aria-label'));return n.includes('Hari H')&&!n.includes('Photobox')&&document.querySelectorAll('#kotak .jl-np').length==0}"))
    pg.screenshot(path='/tmp/ed2.png')
    print('err',err); b.close()
