import asyncio
from playwright.async_api import async_playwright
URL='http://localhost:8124/index.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        ctx=await b.new_context(viewport={'width':1280,'height':900}); pg=await ctx.new_page(); err=[]
        pg.on('pageerror',lambda e:err.append(str(e)))
        await pg.route('**/js/config.js',lambda r:r.fulfill(body="window.DNCK={GAS_URL:'http://localhost:8131/exec'}",content_type='application/javascript'))
        await pg.goto(URL+'#/pesan/rimba'); await pg.wait_for_selector('#fPesan'); await pg.fill('#fPesan [name=nama]','Joko'); await pg.fill('#fPesan [name=wa]','0813000111'); await pg.fill('#fPesan [name=nama_a]','Joko'); await pg.fill('#fPesan [name=nama_b]','Wati')
        await pg.click('#fPesan button[type=submit]'); await pg.wait_for_selector('#kd'); await pg.click('[data-a=langsungMasuk]'); await pg.wait_for_selector('.status-bar')
        await pg.click('[data-a=editor]'); await pg.wait_for_selector('#layar .u'); await pg.wait_for_timeout(600)
        await ctx.set_offline(True)
        await pg.evaluate("()=>{const d=Editor.doc();d.inti.a.panggil='Draf Uji';Editor.sentuh();}"); await pg.wait_for_timeout(1000)
        await ctx.set_offline(False); await pg.reload(); await pg.wait_for_selector('#layar .u',timeout=8000); await pg.wait_for_timeout(2500)
        txt=await pg.inner_text('#layar'); print('nama di editor:', 'Draf Uji' in txt, '| status:', await pg.inner_text('#simpan'))
        r=await pg.evaluate("async()=>{const x=await API.kirim('klienDok',{});return x.doc.inti.a.panggil}"); print('di server:',r)
        print(err); await b.close()
asyncio.run(main())
