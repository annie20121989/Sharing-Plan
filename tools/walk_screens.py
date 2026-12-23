import asyncio
from playwright.async_api import async_playwright
from r3 import SETUP
N=[0]
async def shot(pg,name):
    N[0]+=1; await pg.wait_for_timeout(450); await pg.screenshot(path=f'/tmp/work/walk2/{N[0]:02d}_{name}.png')
async def main():
  async with async_playwright() as p:
    b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    ctx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True)
    await ctx.route('**/script.google.com/**',lambda r:r.abort())
    pg=await ctx.new_page(); errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)[:200]))
    await pg.goto('http://localhost:8766/index.html'); await pg.wait_for_timeout(1000); await pg.evaluate(SETUP)
    st=[("mem_new","setTab('mem');newMember()"),("mem_new_adv","document.querySelector('[data-mwd]').open=true"),
        ("group_new","closeSheet();setTab('food');document.querySelector('#addCat').click()"),
        ("item_edit","closeSheet();openSheet('item',S.items[0].id)"),
        ("sum","closeSheet();setTab('sum');scrollTo(0,0)"),("sum2","scrollTo(0,700)"),("sum3","scrollTo(0,1400)"),
        ("member_detail","openMember(S.members[0].id)"),
        ("ov","document.querySelectorAll('.modal.on,.ovl.on').forEach(m=>m.classList.remove('on'));setTab('ov');scrollTo(0,0)"),("ov2","scrollTo(0,800)"),
        ("food","setTab('food');scrollTo(0,0)"),("lodge","setTab('lodge');scrollTo(0,0)"),("plan_new","setTab('plan');newPlan()")]
    for n,js in st:
        try: await pg.evaluate(js)
        except Exception as e: print('ERR',n,str(e)[:120])
        await shot(pg,n)
    print('errs',errs); await b.close()
asyncio.run(main())
