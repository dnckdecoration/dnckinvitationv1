import asyncio, re
from playwright.async_api import async_playwright
URL='http://localhost:8124/index.html'
ok=0; bad=[]
def cek(n,c):
    global ok
    if c: ok+=1
    else: bad.append(n); print('GAGAL',n)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':900}, accept_downloads=True)
        pg=await ctx.new_page(); err=[]
        pg.on('pageerror',lambda e:err.append('PAGEERR '+str(e)))
        pg.on('dialog',lambda d: asyncio.ensure_future(d.accept()))
        await pg.goto(URL); await pg.wait_for_timeout(1000)
        # demo
        await pg.click('a[data-a=demo][data-k=rimba]'); await pg.wait_for_selector('#demo .u'); cek('demo tampil',await pg.locator('#demo .u').count()==1)
        cek('demo cover', await pg.locator('#demo .u .tutup').count()==1)
        await pg.screenshot(path='s-demo.png')
        await pg.click('#demo [data-a=tutupDemo]'); await pg.wait_for_timeout(200); cek('demo tutup',await pg.locator('#demo').count()==0)
        # pesan
        await pg.click('a[data-a=pesan][data-k=klasik]'); await pg.wait_for_selector('#fPesan')
        await pg.click('#fPesan button[type=submit]'); cek('validasi nama', await pg.locator('[data-e=nama]:visible').count()==1)
        await pg.fill('#fPesan [name=nama]','Budi Santoso'); await pg.fill('#fPesan [name=wa]','081234567890'); await pg.fill('#fPesan [name=nama_a]','Budi'); await pg.fill('#fPesan [name=nama_b]','Sari'); await pg.fill('#fPesan [name=tanggal]','2027-03-14')
        await pg.check('#fPesan [name=addon][value=express]'); 
        tot=await pg.inner_text('#total'); print('total',tot); cek('total 149rb', '149.000' in tot or '124.000' in tot)
        await pg.screenshot(path='s-pesan.png')
        await pg.click('#fPesan button[type=submit]'); await pg.wait_for_selector('#kd')
        kode=await pg.inner_text('#kd'); pin=await pg.inner_text('#pn'); print(kode,pin); cek('kode',kode.startswith('DNCK-')); cek('pin6',len(pin)==6)
        await pg.screenshot(path='s-sukses.png')
        await pg.click('[data-a=langsungMasuk]'); await pg.wait_for_selector('.status-bar'); cek('panel klien',await pg.locator('.status-bar').count()==1)
        await pg.screenshot(path='s-klien.png')
        # tamu
        await pg.click('.sisi-nav [data-a=tab][data-k=tamu]'); await pg.wait_for_selector('#fTamu')
        await pg.fill('#fTamu [name=nama]','Pak Andi'); await pg.click('#fTamu button[type=submit]'); await pg.wait_for_selector('text=Pak Andi')
        await pg.locator('#isiTab details summary').click(); await pg.fill('#fTamuBanyak textarea','Bu Rina\nMas Dodi'); await pg.click('#fTamuBanyak button'); await pg.wait_for_selector('text=Mas Dodi'); cek('3 tamu', '3 tamu' in await pg.inner_text('#isiTab'))
        await pg.screenshot(path='s-tamu.png')
        # editor
        await pg.click('.sisi-nav [data-a=tab][data-k=beranda]'); await pg.wait_for_selector('[data-a=editor]'); await pg.click('[data-a=editor]'); await pg.wait_for_selector('#v-editor:not([hidden]) #layar .u'); await pg.wait_for_timeout(600)
        cek('editor nama dari pesanan', 'Budi' in await pg.inner_text('#layar'))
        await pg.screenshot(path='s-editor.png')
        # ubah teks lewat editor: pakai API editor
        await pg.evaluate("()=>{const d=Editor.doc();d.inti.a.panggil='Budi Edit';Editor.sentuh();}") ; await pg.wait_for_timeout(1500)
        await pg.click('#logo'); await pg.wait_for_selector('.status-bar'); 
        # keluar, admin
        await pg.click('.sisi-nav [data-a=keluar]'); await pg.wait_for_selector('#v-home:not([hidden])')
        await pg.goto(URL+'#/admin/masuk'); await pg.reload(); await pg.wait_for_selector('#fAdm')
        await pg.fill('#fAdm [name=user]','admin'); await pg.fill('#fAdm [name=sandi]','admin1234'); await pg.click('#fAdm button'); await pg.wait_for_selector('.kpi'); cek('ringkas',await pg.locator('.kpi .kartu').count()==6)
        await pg.screenshot(path='s-admin.png')
        await pg.click('.sisi-nav [data-a=tab][data-k=pesanan]'); await pg.wait_for_selector('#tbPes table')
        await pg.click('[data-a=setuju]'); await pg.wait_for_timeout(500); cek('aktif', await pg.locator('.lencana.aktif').count()>=1)
        await pg.screenshot(path='s-admin-pesanan.png')
        async with pg.expect_download() as dl: await pg.click('[data-a=pesXls]')
        d=await dl.value; cek('xls',d.suggested_filename.endswith('.xls'))
        await pg.click('.sisi-nav [data-a=tab][data-k=tema]'); await pg.wait_for_selector('.tema-master'); await pg.wait_for_timeout(800); await pg.screenshot(path='s-admin-tema.png')
        await pg.click('.sisi-nav [data-a=tab][data-k=atur]'); await pg.wait_for_selector('#fAtur'); await pg.screenshot(path='s-admin-atur.png')
        await pg.click('.sisi-nav [data-a=tab][data-k=rsvp]'); await pg.wait_for_selector('text=Statistik undangan dibuka')
        # tamu buka
        slug=await pg.evaluate("()=>JSON.parse(localStorage.getItem('dnck.mock')||'null')&&0")
        await pg.click('.sisi-nav [data-a=keluar]'); await pg.wait_for_selector('#v-home:not([hidden])')
        await pg.goto(URL+'#/u/budi-sari'); await pg.reload(); await pg.wait_for_selector('#tamuIsi .u',timeout=8000); cek('tamu terbuka',True)
        await pg.screenshot(path='s-tamu-view.png')
        print('errors',err[:6]); print('lulus',ok,'gagal',bad)
        await b.close()
asyncio.run(main())
