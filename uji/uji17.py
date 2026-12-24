import sys
from playwright.sync_api import sync_playwright
tema=sys.argv[1] if len(sys.argv)>1 else 'g-taman-senja'
ok=[]; 
def cek(n,c): ok.append((n,bool(c))); print(('OK   ' if c else 'GAGAL'),n)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_context(viewport={'width':390,'height':844},is_mobile=True,has_touch=True).new_page(); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://localhost:8124/index.html#/demo/'+tema); pg.wait_for_selector('.jl-pilih:not([hidden])',timeout=8000)
    cek('kartu pilih karakter tampil',pg.is_visible('.jl-pilih'))
    cek('sapaan/tombol mulai ada',pg.is_visible('.jl-mulai'))
    cek('Lewati permainan ada',pg.locator('.jl-pilih .jl-lw').count()==1)
    pg.fill('.jl-nm input','Budi Santoso'); pg.tap('.jl-kp[data-v=h]'); pg.tap('.jl-sw[data-jl=baju] >> nth=3')
    pg.tap('.jl-mulai'); pg.wait_for_timeout(600)
    cek('fase main',pg.evaluate("()=>document.querySelector('.jl').dataset.fase")=='main')
    cek('nama pemain tampil',pg.evaluate("()=>document.querySelector('.jl-me .jl-ny').textContent")=='Budi Santoso')
    cek('ada 6 papan di nav',pg.locator('.jl-nav button').count()==6)
    cek('ada npc',pg.locator('.jl-np').count()>=3)
    # joystick
    box=pg.locator('.jl-joy').bounding_box(); cx,cy=box['x']+box['width']/2,box['y']+box['height']/2
    y0=pg.evaluate("()=>document.querySelector('.jl-me').style.transform")
    pg.mouse.move(cx,cy); pg.mouse.down(); pg.mouse.move(cx,cy-40,steps=3); pg.wait_for_timeout(1500); pg.mouse.up()
    y1=pg.evaluate("()=>document.querySelector('.jl-me').style.transform")
    cek('joystick menggerakkan pemain',y0!=y1)
    # ketuk jalan
    pg.tap('.jl-vp',position={'x':300,'y':300}); pg.wait_for_timeout(1800)
    cek('ketuk jalan memindahkan pemain',pg.evaluate("()=>document.querySelector('.jl-me').style.transform")!=y1)
    # buka semua papan lewat nav
    for k in ['mempelai','acara','galeri','photobox','ucapan','hadiah']:
        pg.tap('.jl-nav [data-v=%s]'%k); pg.wait_for_selector('.jl-panel:not([hidden])',timeout=12000)
        n=pg.evaluate("()=>document.querySelectorAll('.jl-pb [data-b]').length"); h=pg.evaluate("()=>document.querySelector('.jl-panel h2').textContent")
        cek('papan %s terbuka (%s, %d bagian)'%(k,h,n), n>0 or k=='photobox')
        cek('  tanpa overflow x di panel',pg.evaluate("()=>document.querySelector('.jl-pb').scrollWidth<=document.querySelector('.jl-pb').clientWidth+1"))
        if k=='ucapan':
            pg.fill('.jl-pb form [name=nama]','Tester'); pg.fill('.jl-pb form [name=ucapan]','Selamat ya'); 
            pg.tap('.jl-pb [data-u=kirim]'); pg.wait_for_timeout(300)
            cek('form ucapan di dalam panel berjalan',pg.evaluate("()=>[...document.querySelectorAll('.jl-pb .uc div')].some(d=>d.textContent.includes('Tester'))"))
        if k=='photobox': pg.screenshot(path='/tmp/pb.png')
        pg.tap('.jl-esc'); pg.wait_for_timeout(300)
        cek('  panel tertutup & bagian kembali ke gulir',pg.evaluate("()=>document.querySelector('.jl-panel').hidden && document.querySelectorAll('#demo .gul [data-b]').length>=1"))
    n_all=pg.evaluate("()=>document.querySelectorAll('#demo .gul [data-b]').length"); cek('semua bagian kembali (%d)'%n_all,n_all>=8)
    pg.keyboard.press('Escape')
    # zoom
    pg.tap('[data-jl=zoom]'); pg.wait_for_timeout(500); cek('zoom aktif',pg.evaluate("()=>document.querySelector('[data-jl=zoom]').getAttribute('aria-pressed')")=='true'); pg.screenshot(path='/tmp/zoom.png'); pg.tap('[data-jl=zoom]')
    # enter dekat papan
    pg.tap('.jl-nav [data-v=acara]'); pg.wait_for_selector('.jl-panel:not([hidden])',timeout=12000); pg.tap('.jl-esc'); pg.wait_for_timeout(300)
    cek('di dekat papan acara tombol Enter siap',pg.evaluate("()=>document.querySelector('.jl-ent').classList.contains('siap')"))
    pg.tap('.jl-ent',force=True); pg.wait_for_timeout(300); cek('Enter membuka papan',not pg.evaluate("()=>document.querySelector('.jl-panel').hidden")); pg.keyboard.press('Escape'); pg.wait_for_timeout(300)
    cek('Escape menutup',pg.evaluate("()=>document.querySelector('.jl-panel').hidden"))
    # lewati permainan
    pg.tap('[data-jl=menu]'); pg.tap('.jl-menu [data-jl=ringkas]'); pg.wait_for_timeout(600)
    cek('lewati dari dunia: undangan gulir biasa + HUD tampil',pg.evaluate("()=>!document.querySelector('.jl') && !!document.querySelector('#demo .dn-hud') && !document.querySelector('#demo .gul').inert && document.querySelector('#demo .gul').scrollHeight>2000"))
    cek('overflow',pg.evaluate("()=>document.documentElement.scrollWidth")==390)
    print('err',err); cek('tanpa error halaman',not err)
    b.close()
bad=[n for n,c in ok if not c]; print('\nGAGAL:',bad if bad else 'tidak ada')
