import asyncio
from playwright.async_api import async_playwright
URL='http://localhost:8124/index.html'
ok=0; bad=[]
def cek(n,c):
    global ok
    if c: ok+=1
    else: bad.append(n); print('GAGAL',n)
async def masukAdmin(pg):
    await pg.goto(URL+'#/admin/masuk'); await pg.wait_for_selector('#fAdm'); await pg.fill('#fAdm [name=user]','admin'); await pg.fill('#fAdm [name=sandi]','admin1234'); await pg.click('#fAdm button'); await pg.wait_for_selector('.kpi')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':390,'height':844}, accept_downloads=True, is_mobile=True, has_touch=True)
        pg=await ctx.new_page(); err=[]
        pg.on('pageerror',lambda e:err.append('PAGEERR '+str(e)))
        pg.on('dialog',lambda d: asyncio.ensure_future(d.accept()))
        await pg.goto(URL); await pg.wait_for_timeout(1200)
        ov=await pg.evaluate('()=>document.documentElement.scrollWidth>innerWidth+1'); cek('home tanpa overflow',not ov)
        await pg.screenshot(path='m-home.png')
        await pg.click('.hamb'); await pg.wait_for_timeout(250); await pg.screenshot(path='m-menu.png'); await pg.click('.hamb')
        await pg.click('a[data-a=pesan][data-k=mawaremas]'); await pg.wait_for_selector('#fPesan'); await pg.screenshot(path='m-pesan.png')
        await pg.fill('#fPesan [name=nama]','Dewi'); await pg.fill('#fPesan [name=wa]','08111222333'); await pg.fill('#fPesan [name=nama_a]','Rafi'); await pg.fill('#fPesan [name=nama_b]','Dewi')
        await pg.click('#fPesan button[type=submit]'); await pg.wait_for_selector('#kd'); kode=await pg.inner_text('#kd'); pin=await pg.inner_text('#pn')
        await pg.click('.mdl .xt') if await pg.locator('.mdl .xt').count() else None
        # login manual via #/masuk
        await pg.goto(URL+'#/masuk'); await pg.wait_for_selector('#fMasuk'); await pg.fill('#fMasuk [name=kode]',kode.lower()); await pg.fill('#fMasuk [name=pin]','000000'); await pg.click('#fMasuk button'); await pg.wait_for_selector('#eMasuk:not([hidden])'); cek('pin salah ditolak',True)
        await pg.fill('#fMasuk [name=pin]',pin); await pg.click('#fMasuk button'); await pg.wait_for_selector('.status-bar'); await pg.screenshot(path='m-klien.png'); cek('nav bawah',await pg.locator('.nav-bawah').is_visible())
        ov=await pg.evaluate('()=>document.documentElement.scrollWidth>innerWidth+1'); cek('klien tanpa overflow',not ov)
        # editor mobile
        await pg.click('[data-a=editor]'); await pg.wait_for_selector('#layar .u'); await pg.wait_for_timeout(500); await pg.screenshot(path='m-editor.png')
        await pg.evaluate("()=>{const d=Editor.doc();d.inti.a.panggil='Rafi Edit';Editor.sentuh();}"); await pg.wait_for_timeout(1600)
        await pg.click('#logo'); await pg.wait_for_selector('.status-bar')
        await pg.click('.nav-bawah [data-a=keluar]')
        # admin aktifkan
        await masukAdmin(pg); await pg.screenshot(path='m-admin.png'); ov=await pg.evaluate('()=>document.documentElement.scrollWidth>innerWidth+1'); cek('admin tanpa overflow',not ov)
        await pg.click('.nav-bawah [data-k=pesanan]'); await pg.wait_for_selector('#tbPes table'); await pg.fill('#cari',kode); await pg.wait_for_timeout(400)
        await pg.click('[data-a=setuju]'); await pg.wait_for_timeout(500)
        await pg.click('[data-a=resetPin]'); await pg.wait_for_selector('.pin'); pin2=await pg.inner_text('.mdl .pin'); cek('pin baru 6',len(pin2)==6); await pg.click('.mdl .xt')
        await pg.screenshot(path='m-admin-pes.png')
        # tema master: matikan satu tema
        await pg.click('.nav-bawah [data-k=tema]'); await pg.wait_for_selector('.tema-master'); await pg.click('[data-t=aktif][data-k=kabut]'); await pg.fill('[data-t=label][data-k=rimba]','BARU'); await pg.fill('[data-t=harga][data-k=rimba]','79000'); await pg.click('[data-a=simpanTema]'); await pg.wait_for_selector('text=Pengaturan tema tersimpan')
        await pg.click('.nav-bawah [data-k=atur]'); await pg.wait_for_selector('#fAtur'); await pg.fill('#fAtur [name=promo]','Promo uji'); await pg.click('#fAtur button[type=submit]'); await pg.wait_for_selector('text=Pengaturan tersimpan')
        await pg.click('.nav-bawah [data-a=keluar]'); await pg.wait_for_selector('#v-home:not([hidden])'); await pg.wait_for_timeout(500)
        cek('promo baru', 'Promo uji' in await pg.inner_text('#v-home'))
        cek('tema kabut hilang', await pg.locator('a[data-a=demo][data-k=kabut]').count()==0)
        cek('label baru', 'BARU' in await pg.inner_text('#grid'))
        # tamu: buka dengan nama, RSVP
        slug='rafi-dewi'
        await pg.goto(URL+'#/u/'+slug); await pg.wait_for_selector('#tamuIsi .u'); await pg.wait_for_timeout(600); cek('nama diedit tampil','Rafi Edit' in await pg.inner_text('#tamuIsi') or 'RAFI EDIT' in (await pg.inner_text('#tamuIsi')).upper())
        await pg.screenshot(path='m-tamu.png')
        await pg.evaluate("()=>{const b=document.querySelector('#tamuIsi [data-u=buka]');b&&b.click()}"); await pg.wait_for_timeout(1500)
        await pg.evaluate("()=>{const f=document.querySelector('#tamuIsi form');f&&f.scrollIntoView()}"); await pg.wait_for_timeout(400)
        has=await pg.locator('#tamuIsi form [name=nama]').count(); cek('form rsvp ada',has==1)
        if has:
            await pg.fill('#tamuIsi form [name=nama]','Tamu Uji'); await pg.fill('#tamuIsi form [name=ucapan]','Selamat ya!')
            await pg.evaluate("()=>{const b=document.querySelector('#tamuIsi [data-u=hadir]');b&&b.click()}"); await pg.evaluate("()=>{const b=document.querySelector('#tamuIsi [data-u=kirim]');b&&b.click()}"); await pg.wait_for_timeout(800)
        # klien lihat RSVP
        await pg.goto(URL+'#/masuk'); await pg.wait_for_selector('#fMasuk'); await pg.fill('#fMasuk [name=kode]',kode); await pg.fill('#fMasuk [name=pin]',pin2); await pg.click('#fMasuk button'); await pg.wait_for_selector('.status-bar')
        await pg.click('.nav-bawah [data-k=rsvp]'); await pg.wait_for_selector('.rsvp-ringkas'); await pg.wait_for_timeout(300); t=await pg.inner_text('#isiTab'); cek('rsvp tercatat','Tamu Uji' in t); await pg.screenshot(path='m-rsvp.png')
        print('errors',err[:6]); print('lulus',ok,'gagal',bad)
        await b.close()
asyncio.run(main())
