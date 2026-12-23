// node check_podrobno.js <podrobno.html> <x за всяка задача, напр. 0 1500 5>: смята всяка {сметка} в страницата.
// Във всяка верига a = b = c всички части трябва да са равни (или > / <); [a|b] е дробна черта; x се замества с отговора.
const fs=require("fs"),[,,f,...xs]=process.argv,h=fs.readFileSync(f,"utf8");
const src=h.slice(h.indexOf("const Z=["),h.indexOf("const N="));const Z=Function(src+";return Z")();
const ev=(s,x)=>{s=s.replace(/<[^>]*>/g,"").replace(/\[([^|\]]*)\|([^\]]*)\]/g,"(($1)/($2))").replace(/−/g,"-").replace(/·/g,"*").replace(/(\d),(\d)/g,"$1.$2").replace(/([\d.]+)\s*%/g,"($1*0.01)").replace(/([\d)])\s*(?=x|\()/g,"$1*").replace(/x/g,"("+x+")");
  if(!/^[\d\s.()+\-*\/]+$/.test(s))throw Error("не се чете: "+s);return Function("return "+s)()};
let n=0,bad=0,seen=0;Z.forEach((z,k)=>{z.S.forEach((s,i)=>{for(const t of [...s.m,s.w,s.was||""])for(const [,c] of t.matchAll(/\{([^}]*)\}/g)){seen++;const plain=c.replace(/<[^>]*>/g,"");const p=plain.split(/\s*(=|>|<)\s*/);
  try{const v=p.filter((_,j)=>j%2===0).map(a=>ev(a,xs[k]));for(let j=1;j<v.length;j++){n++;const o=p[2*j-1],ok=o==="="?Math.abs(v[j]-v[j-1])<1e-9:o===">"?v[j-1]>v[j]:v[j-1]<v[j];if(!ok){bad++;console.log("ГРЕШНО",k+1,i+1,plain,v)}}}catch(e){bad++;console.log("?",k+1,i+1,plain,e.message)}}
  if(!s.q||!s.t||!s.w)console.log("липсва част",k+1,i+1)});
  // числа извън {…} в обясненията, за преглед на ръка
  z.S.forEach((s,i)=>{for(const t of [...s.m,s.w]){const r=t.replace(/\{[^}]*\}/g,"").replace(/<[^>]*>/g,"");for(const m of r.match(/[^.<>]*\d\s*[=·+−:]\s*\d[^.<>]*/g)||[])console.log("извън скоби",k+1,i+1,m.trim())}})});
console.log("задачи",Z.length,"стъпки",Z.map(z=>z.S.length).join("+"),"| сметки",seen,"равенства",n,"грешни",bad);process.exit(bad?1:0);
