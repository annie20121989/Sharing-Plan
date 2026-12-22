import asyncio,json,urllib.parse
from playwright.async_api import async_playwright
U='http://localhost:8766/'
async def mk(b):
    ctx=await b.new_context(viewport={'width':390,'height':820})
    async def h(route):
      r=await route.fetch(url='http://localhost:8790/',method='POST',post_data=route.request.post_data,headers={'content-type':'text/plain'}); await route.fulfill(response=r)
    await ctx.route('**/script.google.com/**',h); return ctx
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); errs=[]
    A=await mk(b); pg=await A.new_page(); pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto(U); await pg.wait_for_timeout(2000)
    await pg.fill('#evNew','PWA 測試'); await pg.click('#evCreate'); await pg.wait_for_timeout(2500)
    eid=await pg.evaluate('EID'); uid=await pg.evaluate('UID'); await pg.wait_for_timeout(800)
    href=await pg.evaluate("document.querySelector('link[rel=manifest]').href")
    man=json.loads(urllib.parse.unquote(href.split(',',1)[1])); print('start_url has move',('#move=' in man['start_url']), man['scope'], len(href))
    cks=await A.cookies(); print('cookie',[c['name'] for c in cks], [c['path'] for c in cks])
    # B: fresh storage, cookie copied (iOS 17.2+ behaviour)
    B=await mk(b); await B.add_cookies([{k:c[k] for k in ('name','value','domain','path','secure','sameSite','expires')} for c in cks])
    pb=await B.new_page(); pb.on('pageerror',lambda e:errs.append(str(e))); await pb.goto(U); await pb.wait_for_timeout(3000)
    print('cookie import uid',await pb.evaluate('UID')==uid,'eid',await pb.evaluate('EID')==eid,'known',await pb.evaluate('KNOWN'))
    # C: fresh, no cookie, open start_url (manifest path)
    C=await mk(b); pc=await C.new_page(); pc.on('pageerror',lambda e:errs.append(str(e))); await pc.goto(man['start_url']); await pc.wait_for_timeout(3000)
    print('start_url import uid',await pc.evaluate('UID')==uid,'eid',await pc.evaluate('EID')==eid,'hash',await pc.evaluate('location.hash'))
    # reopen start_url again: no toast duplication / still ok
    await pc.goto(man['start_url']); await pc.wait_for_timeout(2500); print('again eid',await pc.evaluate('EID')==eid)
    # D: fresh, nothing → evPwa card hidden in browser
    D=await mk(b); pd=await D.new_page(); await pd.goto(U); await pd.wait_for_timeout(2000)
    print('pwa card (browser) display',await pd.evaluate("$('#evPwa').style.display"))
    await pd.evaluate("IS_PWA_T=1"); 
    print('errs',errs); await b.close()
asyncio.run(main())
