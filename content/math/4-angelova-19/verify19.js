// node verify19.js — проверява хиляди генерирани задачи
const G=require('./gen19.js');let bad=0;const fail=m=>{bad++;if(bad<10)console.log('FAIL',m);};
function mmOf(text){let m=/(\d+) см(?: (\d+) мм)?/.exec(text);if(m)return +m[1]*10+(+m[2]||0);m=/(\d+) мм/.exec(text);return +m[1];}
for(const lv of [1,2])for(let k=0;k<20000;k++){
 const c=G.genConcept(lv);if(new Set(c.opts).size!==3||c.ans!==c.opts[0])fail(['concept',c.q,c.opts]);
 const p=G.genCompass(lv);if(p.mm<10||p.mm>60||mmOf(p.text.split('радиус ')[1])!==p.mm)fail(['compass',p]);
 const q=G.genPoints(lv);if(q.pts.length!==6||!q.pts.some(x=>x.on)||mmOf(q.r.text)!==q.ans)fail(['points',q.pts.length]);
 const s=G.genSegment(lv);
 const nums=[...s.text.matchAll(/(\d+ см(?: \d+ мм)?|\d+ мм)/g)].map(m=>mmOf(m[1]));
 let exp=s.kind==='chain'?(s.n+1)*nums[0]:s.kind==='touch'?2*s.n*nums[0]:s.kind==='tri'?2*nums[0]+nums[1]:nums[0]-nums[1];
 if(exp!==s.ans||s.ans<=0||!s.why.endsWith('= '+s.ans+' мм.'))fail(['seg',s.text,s.ans,exp]);
 if(lv===1&&s.kind==='conc')fail('conc on lv1');
 const y=G.genPyramid(lv);if(!y)fail('pyr null');else{const r=y.rows;for(let i=1;i<r.length;i++)for(let j=0;j<r[i].length;j++)if(r[i][j]!==r[i-1][j]+r[i-1][j+1])fail('pyr sum');
  if(r[3][0]>1000)fail('pyr big');if(!G.solvable(r,y.hid).all)fail('pyr unsolv');
  if(lv===1&&Object.keys(y.hid).some(c=>c[0]==='0'))fail('pyr lv1 base hidden');}
}
console.log('bad',bad);
