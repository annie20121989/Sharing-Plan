import asyncio,json,base64
from playwright.async_api import async_playwright
from r3 import SETUP
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); ctx=await b.new_context(viewport={'width':390,'height':844})
    await ctx.route('**/script.google.com/**',lambda r:r.abort()); await ctx.route('**/Travel-Plan/**',lambda r:r.fulfill(status=200,body='travel'))
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8766/index.html'); await pg.wait_for_timeout(1200); await pg.evaluate(SETUP)
    await pg.evaluate("CAPS=['photos','pocket','tix'];S.pocket=[{id:'pk1',n:'中央咖啡館',loc:'',ty:'food',r:'',by:'',v:[],o:1,at:1}];S.tix=[{id:'tk1',n:'火車票',d:'',code:'',r:'',by:'',at:1}];setTab('plan');renderAll()")
    print('before linked',await pg.evaluate("[LINKED(),getComputedStyle($('#addPlan')).display,!!document.querySelector('#travelLink .trl')]"))
    await pg.evaluate("S.tr={t:'trip1',at:1};renderAll()")
    print('linked',await pg.evaluate("[LINKED(),getComputedStyle($('#addPlan')).display,!!document.querySelector('#travelLink .trl'),document.querySelectorAll('#plans [data-plid]').length,!!document.querySelector('#pocket [data-pkid]'),!!document.querySelector('#tixBox [data-tkid]'),$('#tinfo').innerHTML.length]"))
    eid=await pg.evaluate('EID')
    async with pg.expect_navigation(): await pg.evaluate("document.querySelector('#plans [data-plid]').click()")
    print('nav',pg.url)
    await pg.goto('http://localhost:8766/index.html'); await pg.wait_for_timeout(1000); await pg.evaluate(SETUP)
    await pg.evaluate("S.tr={t:'trip1'};let n=0;window.trEdit=()=>n++;window.__n=()=>n;openSheet('plan',S.plans[0].id);openSheet('item',S.items[0].id)")
    print('sheet redirect',await pg.evaluate("[__n(), $('#fsheet')&&$('#fsheet').classList.contains('on'), FS&&FS.k]"))
    # theme fallback
    p2=await ctx.new_page(); await p2.goto('http://localhost:8766/index.html'); await p2.evaluate("localStorage.removeItem('split-theme');localStorage.setItem('travel-helper-theme','dark')"); await p2.reload(); await p2.wait_for_timeout(800)
    print('theme',await p2.evaluate("document.documentElement.classList.contains('dark')"))
    # move via travel link format
    pay=base64.urlsafe_b64encode(json.dumps({'u':'travelUid123','k':['eX1'],'m':{},'n':'阿明'}).encode()).decode().rstrip('=')
    c3=await b.new_context(); p3=await c3.new_page(); await c3.route('**/script.google.com/**',lambda r:r.abort())
    await p3.goto('http://localhost:8766/index.html'); await p3.wait_for_timeout(800)
    print('import',await p3.evaluate(f"moveImport('https://x/Travel-Plan/#tmv=abc&move={pay}')"), await p3.evaluate("[localStorage.getItem('split-uid'),localStorage.getItem('split-gas-v3-known')]"))
    print('errs',errs); await b.close()
asyncio.run(main())
