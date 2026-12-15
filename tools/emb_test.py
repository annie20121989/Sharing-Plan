import asyncio,json
from playwright.async_api import async_playwright
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); ctx=await b.new_context(viewport={'width':390,'height':820})
    async def h(route):
      r=await route.fetch(url='http://localhost:8790/',method='POST',post_data=route.request.post_data,headers={'content-type':'text/plain'}); await route.fulfill(response=r)
    await ctx.route('**/script.google.com/**',h)
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
    await pg.goto('http://localhost:8770/p.html'); await pg.wait_for_timeout(2500)
    F=pg.frame_locator('#f'); fr=pg.frames[1]
    print('embed cls',await fr.evaluate("document.documentElement.className"))
    print('hidden', await fr.evaluate("['.topbar .brand','#evBtn','#bInstall','#bOwn','#bClear'].map(q=>getComputedStyle(document.querySelector(q)).display)"))
    print('evModal on',await fr.evaluate("$('#evModal').classList.contains('on')"))
    await fr.fill('#evNew','首爾 5 天'); await fr.evaluate("$('#evNewS').value='2027-03-05';evAutoEnd()")
    await fr.click('#evCreate'); await pg.wait_for_timeout(2500)
    log=await pg.evaluate('LOG'); print('log',log)
    eid=[m for m in log if m['type']=='eid'][-1]['eid']
    hl=await pg.evaluate('history.length')
    await fr.evaluate("$('#bNick').click()"); await pg.wait_for_timeout(500)
    print('ov',[m for m in await pg.evaluate('LOG') if m['type']=='ov'][-1:], 'histlen same',hl==await pg.evaluate('history.length'))
    await pg.evaluate("LOG.length=0;send({type:'back'})"); await pg.wait_for_timeout(400)
    print('back1',await pg.evaluate('LOG'))
    await pg.evaluate("LOG.length=0;send({type:'back'})"); await pg.wait_for_timeout(400)
    print('back2',await pg.evaluate('LOG'))
    await pg.evaluate("send({type:'theme',v:'dark'})"); await pg.wait_for_timeout(300)
    print('dark',await fr.evaluate("document.documentElement.classList.contains('dark')"), 'saved',await fr.evaluate("localStorage.getItem('split-theme')"))
    await pg.screenshot(path='/tmp/work/emb1.png')
    await pg.goto('http://localhost:8770/p.html?r=1#'+eid); await pg.wait_for_timeout(3000); fr=pg.frames[1]
    print('reload eid',await fr.evaluate('EID')==eid, await fr.evaluate("$('#title').value"), [m['type'] for m in await pg.evaluate('LOG')])
    p2=await ctx.new_page(); await p2.goto('http://localhost:8770/Sharing-Plan/?embed=1&e='+eid); await p2.wait_for_timeout(2000)
    print('standalone embed?',await p2.evaluate("document.documentElement.className"))
    print('errs',errs)
    await b.close()
asyncio.run(main())
