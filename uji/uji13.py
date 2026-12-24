from playwright.sync_api import sync_playwright
from PIL import Image
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    pg=b.new_context(viewport={'width':390,'height':760},is_mobile=True,has_touch=True).new_page(); err=[]; pg.on('pageerror',lambda e:err.append(str(e)))
    pg.goto('http://localhost:8124/index.html'); pg.wait_for_timeout(1000)
    ids=pg.evaluate("()=>GAME.DAFTAR"); print(len(ids))
    ims=[]
    for i,k in enumerate(ids):
        pg.goto('http://localhost:8124/index.html#/demo/'+k); pg.wait_for_timeout(700); pg.screenshot(path='/tmp/t.png'); ims.append(Image.open('/tmp/t.png').resize((195,380)))
    W=6;o=Image.new('RGB',(195*W,380*5))
    for i,im in enumerate(ims):o.paste(im,((i%W)*195,(i//W)*380))
    o.save('/tmp/semua.png'); print('err',err); b.close()
