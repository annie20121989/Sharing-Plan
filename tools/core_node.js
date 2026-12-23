require('/home/user/sharing-plan/shared/split-core-v1.js'); const C=globalThis.SplitCore;
const st={members:{a:{n:'A',a:2,o:1},b:{n:'B',a:1,k:1,o:2},c:{n:'C',a:1,o:3}},
 cats:{g1:{name:'晚餐',s:'all'}}, items:{i1:{c:'g1',n:'烤肉',p:'a',f:'3000'},i2:{c:'g1',n:'飲料',p:'b',f:'500+100'},i3:{c:'g1',n:'待買',p:'',f:'999'}},
 nights:{n1:{name:'第一晚'}}, rooms:{r1:{g:'n1',n:'雙人房',f:'4000',m:['a','c'],s:'head'}}, pays:{p1:{t:'全額',f:'4000',p:'c'}}, meta:{kidF:0.5,done:{}}};
const r=C.summary(st,{cs:'$'}); console.log(JSON.stringify(r.rows.map(x=>[x.n,Math.round(x.owe),Math.round(x.paid),Math.round(x.bal)])), JSON.stringify(r.transfers.map(t=>[t.from,t.to,t.v,t.key])), JSON.stringify(r.tot));
const s=r.rows.reduce((a,x)=>a+x.bal,0); console.log('sum bal',Math.round(s));
