import asyncio,json,random
from playwright.async_api import async_playwright
from r3 import SETUP
GEN=r"""(seed)=>{ let x=seed; const R=()=>{x=(x*1103515245+12345)%2147483648; return x/2147483648}; const pick=a=>a[Math.floor(R()*a.length)];
 const id=p=>p+Math.floor(R()*1e6).toString(36);
 const M=[];const n=2+Math.floor(R()*7); for(let i=0;i<n;i++) M.push({id:'m'+i,n:'人'+i,a:1+Math.floor(R()*3),k:Math.floor(R()*3),b:Math.floor(R()*2),w:R()<.15?String(Math.floor(R()*4)):null,lw:R()<.15?String(Math.floor(R()*4)):null,o:i});
 const C=[];const nc=1+Math.floor(R()*4); for(let i=0;i<nc;i++){ const s=pick(['all','all','some','own']); C.push({id:'c'+i,name:'組'+i,s,sm:pick(['head','group','custom']),m:M.filter(()=>R()<.6).map(m=>m.id),xa:Object.fromEntries(M.map(m=>[m.id,String(Math.floor(R()*500))])),o:i}) }
 const P=()=>R()<.15?'':R()<.08?'__free':R()<.1?'__pool':pick(M).id;
 const I=[];for(let i=0;i<4+Math.floor(R()*15);i++) I.push({id:'i'+i,c:pick(C).id,n:'品'+i,p:P(),who:pick(M).id,f:R()<.1?'12*3+4':String(Math.floor(R()*3000)),cy:R()<.15?'TWD':R()<.1?'JPY':'',w:R()<.15?M.filter(()=>R()<.5).map(m=>m.id):undefined,o:i});
 const N=[];const nn=Math.floor(R()*3); for(let i=0;i<nn;i++) N.push({id:'g'+i,name:'晚'+i,d:'',o:i});
 const RM=[];N.forEach(g=>{ for(let j=0;j<1+Math.floor(R()*3);j++) RM.push({id:'r'+g.id+j,g:g.id,n:'房',f:String(Math.floor(R()*6000)),p:'',m:M.filter(()=>R()<.5).map(m=>m.id),s:pick(['head','head','eq','custom']),x:{},xa:Object.fromEntries(M.map(m=>[m.id,String(Math.floor(R()*2000))])),o:j}) });
 const PY=[];for(let i=0;i<Math.floor(R()*4);i++) PY.push({id:'p'+i,t:pick(['押金','尾款','全額','其他']),f:String(Math.floor(R()*5000)),p:P(),o:i});
 const kh=R()<.3?pick(M).id:''; const kc=kh?Object.fromEntries(M.filter(()=>R()<.7).map(m=>[m.id,String(Math.floor(R()*2000))])):{};
 const done={}; if(R()<.5){ for(let i=0;i<Math.floor(R()*3);i++){ done[pick(M).n+'>'+pick(M).n]=Math.floor(R()*1500) } }
 S.members=M;S.cats=C;S.items=I;S.nights=N;S.rooms=RM;S.pays=PY;S.kh=kh;S.kc=kc;S.done=done;S.kidF=pick([0.5,0.3,1]);S.babyF=pick([0,0.2]);S.ccy=pick(['','JPY','EUR']);S.rate=pick([0,0.21,35]);S.ccy2=pick(['','JPY']);S.rate2=pick([0,0.2]);
 TRC.k&&0; const c=compute(); const t=transfers(c.rows); const strip=JSON.parse(JSON.stringify(c,(k,v)=>k==='m'?v.id:v)); return JSON.stringify({c:strip,t}) }"""
async def run(port,seeds):
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page()
        await pg.route('**/script.google.com/**',lambda r:r.abort())
        await pg.goto(f'http://localhost:{port}/index.html'); await pg.wait_for_timeout(1000); await pg.evaluate(SETUP)
        base=await pg.evaluate("(()=>{const c=compute();return JSON.stringify({r:c.rows.map(r=>[r.m.n,r.food,r.lodge,r.pd,r.bal]),x:[c.planned,c.foodPool,c.lodgeTotal,c.unassigned,c.payNoPayer,c.notInRoom],t:transfers(c.rows)})})()")
        out=[base]
        for s in seeds: out.append(await pg.evaluate(GEN,s))
        await b.close(); return out
async def main():
    seeds=list(range(301,331))
    a,b=await asyncio.gather(run(8771,seeds),run(8766,seeds))
    bad=[i for i,(x,y) in enumerate(zip(a,b)) if x!=y]
    print('cases',len(a),'diff',len(bad),bad[:5])
    if bad: i=bad[0]; import difflib; print(a[i][:300]); print(b[i][:300])
asyncio.run(main())
