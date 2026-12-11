// node verify44.js — проверява хиляди генерирани задачи
const G=require('./gen44.js');let bad=0;const fail=m=>{bad++;if(bad<10)console.log('FAIL',JSON.stringify(m));};
// пресмята лявата страна на текстово уравнение при x
function lhs(eq,x){let s=eq.split(' = ')[0].replace(/−/g,'-').replace(/x²/g,'(x*x)').replace(/(\d)x/g,'$1*x').replace(/(\d|\))\(/g,'$1*(').replace(/x\(/g,'x*(').replace(/\)x/g,')*x');
 return Function('x','return '+s)(x);}
for(const lv of [1,2])for(let i=0;i<20000;i++){
 const s=G.genSplit(lv);if(new Set(s.opts).size!==3||s.opts[0]!==s.ans)fail(['split',s]);
 const h=G.genHalf(lv);h.roots.forEach(r=>{if(Math.abs(lhs(h.eq,r))>1e-9)fail(['half',h.eq,r]);});if(Math.abs(h.roots[0]-h.roots[1])<1e-9)fail(['half same',h.eq]);
 h.rootsText.forEach((t,k)=>{if(!G.same(t,h.roots[k]))fail(['rootText',t,h.roots[k]]);});
 const c=G.genCatch(lv);if(!c||!(c.bad===1||c.bad===2))fail(['catch',c]);
 const k=G.genCheck(lv);if((Math.abs(lhs(k.eq,k.x))<1e-9)!==k.ok)fail(['check',k.eq,k.x,k.ok]);
 const o=G.genSolo(lv);o.roots.forEach(r=>{if(Math.abs(lhs(o.eq,r))>1e-6)fail(['solo',o.eq,r]);});
 o.rootsText.forEach((t,q)=>{if(!G.same(t,o.roots[q]))fail(['soloText',t]);});
}
console.log('bad',bad);
for(const f of ['genSplit','genCatch','genCheck','genSolo'])console.log(JSON.stringify(G[f](2)));
