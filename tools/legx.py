import asyncio
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':390,'height':900})
    errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.route('**/script.google.com/**',lambda r:r.abort())
    await pg.goto('http://localhost:8766/'); await pg.wait_for_timeout(1500)
    await pg.evaluate("""MODE='local'; S=blank(); S.title='跨天測試'; S.members=[{id:'m1',n:'00',a:1,k:0,b:0}];
      S.plans=[{id:'p1',d:'2026-12-19',t:'13:00',n:'吃飯',loc:'綠葉方舟',o:1},{id:'p2',d:'2026-12-19',t:'15:00',n:'住宿',loc:'寨卓然',o:2,tm:'car'},{id:'p3',d:'2026-12-20',t:'11:00',n:'手作',loc:'木匠兄妹手作',o:3,tm:'car',tmin:30}];
      $('#wrap').classList.remove('noev'); $('#evModal').classList.remove('on'); renderAll(); document.querySelector('[data-go=sec-plan]').click()""")
    await pg.wait_for_timeout(1200)
    print(await pg.evaluate("[...document.querySelectorAll('.pl-leg')].map(e=>e.textContent)"))
    await pg.evaluate("document.querySelector('#planMap').scrollIntoView()"); await pg.wait_for_timeout(800); el=await pg.query_selector('#planMap img, #planMap canvas')
    if el: await el.screenshot(path='/tmp/work/legx.png')
    print('canvas',bool(el),errs); await b.close()
asyncio.run(main())
