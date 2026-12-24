import asyncio
from playwright.async_api import async_playwright
URL='http://localhost:8124/index.html'
sandi=open('/tmp/sandi.txt').read().strip()
ok=0; bad=[]
def cek(n,c):
    global ok
    if c: ok+=1
    else: bad.append(n); print('GAGAL',n)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':900})
        pg=await ctx.new_page(); err=[]
        pg.on('pageerror',lambda e:err.append('PAGEERR '+str(e)))
        pg.on('dialog',lambda d: asyncio.ensure_future(d.accept()))
        await pg.route('**/js/config.js',lambda r:r.fulfill(body="window.DNCK={GAS_URL:'http://localhost:8131/exec'}",content_type='application/javascript'))
        t0=asyncio.get_event_loop().time()
        await pg.goto(URL); await pg.wait_for_selector('.kd'); await pg.wait_for_timeout(800)
        cek('mode GAS (tanpa badge demo)', await pg.locator('.mode').count()==0)
        await pg.click('a[data-a=pesan][data-k=rimba]'); await pg.wait_for_selector('#fPesan')
        await pg.fill('#fPesan [name=nama]','Tono'); await pg.fill('#fPesan [name=wa]','0812999888'); await pg.fill('#fPesan [name=nama_a]','Tono'); await pg.fill('#fPesan [name=nama_b]','Tini')
        await pg.click('#fPesan button[type=submit]'); await pg.wait_for_selector('#kd'); kode=await pg.inner_text('#kd'); pin=await pg.inner_text('#pn'); cek('pesan via GAS',kode.startswith('DNCK-'))
        await pg.click('[data-a=langsungMasuk]'); await pg.wait_for_selector('.status-bar')
        # navigasi antar tab instan (cache)
        t=asyncio.get_event_loop().time(); await pg.click('.sisi-nav [data-k=tamu]'); await pg.wait_for_selector('#fTamu'); await pg.click('.sisi-nav [data-k=rsvp]'); await pg.wait_for_selector('.rsvp-ringkas'); await pg.click('.sisi-nav [data-k=beranda]'); await pg.wait_for_selector('.status-bar'); print('3 tab',round(asyncio.get_event_loop().time()-t,2),'s')
        await pg.click('[data-a=editor]'); await pg.wait_for_selector('#layar .u'); await pg.wait_for_timeout(500)
        # unggah foto kecil
        r=await pg.evaluate("""async()=>{const png=Uint8Array.from(atob('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mP8z8BQDwAEhQGAhKmMIQAAAABJRU5ErkJggg=='),c=>c.charCodeAt(0));const b=new Blob([png],{type:'image/png'});try{const x=await API.unggah(b,'foto','k.png');return x}catch(e){return 'ERR '+e.message}}""")
        print('unggah',r); cek('unggah berkas',isinstance(r,dict) and r.get('u'))
        # simpan saat luring lalu pulih
        await ctx.set_offline(True)
        await pg.evaluate("()=>{const d=Editor.doc();d.inti.a.panggil='Tono Luring';Editor.sentuh();}"); await pg.wait_for_timeout(3500)
        st=await pg.inner_text('#simpan'); print('status luring:',st); cek('status tunda', 'sinyal' in st or 'Menyimpan' in st)
        await ctx.set_offline(False); await pg.wait_for_timeout(7000); st=await pg.inner_text('#simpan'); print('status pulih:',st); cek('tersimpan setelah online','Tersimpan di server' in st)
        await pg.click('#logo'); await pg.wait_for_selector('.status-bar'); await pg.click('.sisi-nav [data-a=keluar]')
        # admin
        await pg.goto(URL+'#/admin/masuk'); await pg.wait_for_selector('#fAdm'); await pg.fill('#fAdm [name=user]','admin'); await pg.fill('#fAdm [name=sandi]',sandi); await pg.click('#fAdm button'); await pg.wait_for_selector('.kpi'); cek('admin masuk GAS',True)
        await pg.click('.sisi-nav [data-k=pesanan]'); await pg.wait_for_selector('#tbPes table'); await pg.click('[data-a=setuju]'); await pg.wait_for_selector('.lencana.aktif'); cek('aktif GAS',True)
        await pg.click('[data-a=adminEdit]'); await pg.wait_for_selector('#layar .u'); await pg.wait_for_timeout(500); cek('admin edit isi klien','Tono' in await pg.inner_text('#layar')); await pg.click('#logo'); await pg.wait_for_selector('#tbPes')
        await pg.click('.sisi-nav [data-k=ringkas]'); await pg.wait_for_selector('.kpi'); await pg.wait_for_timeout(300); kt=await pg.inner_text('.kpi'); print('kpi:',kt.replace(chr(10),' ')[:160]); cek('pendapatan tercatat','Rp99.000' in kt); await pg.screenshot(path='s-admin-gas.png')
        await pg.click('.sisi-nav [data-a=keluar]')
        await pg.goto(URL+'#/u/tono-tini'); await pg.wait_for_selector('#tamuIsi .u'); cek('tamu GAS','TONO' in (await pg.inner_text('#tamuIsi')).upper())
        # sesi kedaluwarsa: token rusak
        await pg.goto(URL+'#/masuk'); await pg.wait_for_selector('#fMasuk'); await pg.fill('#fMasuk [name=kode]',kode); await pg.fill('#fMasuk [name=pin]',pin); await pg.click('#fMasuk button'); await pg.wait_for_selector('.status-bar')
        await pg.evaluate("()=>{API.sesi.token='salah.token'}"); await pg.click('.sisi-nav [data-k=rsvp]'); await pg.wait_for_selector('#fMasuk',timeout=6000); cek('sesi habis kembali ke masuk',True)
        print('errors',err[:6]); print('lulus',ok,'gagal',bad)
        await b.close()
asyncio.run(main())
