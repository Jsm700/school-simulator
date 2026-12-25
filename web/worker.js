// uchko-web — десктоп версия на Учко (v1: уроци + „Опит на живо“ + „Песен“ + вход + изпит с Елена)
// Уроците, опитите и песните са публични (за да могат да се пращат линкове).
// Всичко, което струва пари (Елена, гласът) или пипа данни на дете (точки, прогрес), е само след вход.
// След вход: избор на дете (учи, вижда „🏆 Награди“) или „👪 Родител“ (точки, заявки, глоби на всички деца).
const PAGE = `<!doctype html><html lang="bg"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Учко</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Nunito:wght@400;600;700;800;900&family=Unbounded:wght@600;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#F6F2EA;--card:#fff;--ink:#1C2333;--muted:#6B7280;--line:#E7DFD0;--primary:#2563C9;--primaryDark:#173F8A;--accent:#E8743B;--energy:#F5B700;--ok:#167A43;--okBg:#E3F5EA;--half:#9A6B00;--halfBg:#FFF4D6;--subj:#2563C9}
*{box-sizing:border-box}html,body{margin:0;height:100%}
body{font-family:Nunito,system-ui,sans-serif;background:var(--bg);color:var(--ink);display:grid;grid-template-columns:320px 1fr;height:100vh;overflow:hidden}
button{font-family:Nunito,system-ui,sans-serif}
aside{background:var(--card);border-right:1px solid var(--line);display:flex;flex-direction:column;min-height:0}
.brand{padding:20px 20px 12px;display:flex;align-items:center;gap:10px}
.brand b{font:700 26px Unbounded,sans-serif;color:var(--primaryDark)}.brand span{font-size:12px;color:var(--muted);font-weight:700}
.who{margin-left:auto;border:2px solid var(--line);background:#fff;border-radius:999px;padding:5px 12px;font-weight:800;font-size:13px;cursor:pointer;color:var(--ink);white-space:nowrap}
.who.in{border-color:var(--primary);color:var(--primaryDark)}
.grades{display:flex;gap:8px;padding:0 20px 12px}
.grades button,.chip{border:2px solid var(--line);background:#fff;border-radius:999px;padding:7px 14px;font:800 14px Nunito,system-ui,sans-serif;cursor:pointer;color:var(--ink)}
.grades button.on{background:var(--primary);border-color:var(--primary);color:#fff}
.subjects{display:flex;flex-wrap:wrap;gap:6px;padding:0 20px 12px;border-bottom:1px solid var(--line)}
.chip{font-size:13px;padding:6px 12px}.chip.on{border-color:var(--subj);background:var(--subj);color:#fff}
.lessons{overflow:auto;padding:12px;flex:1;min-height:0}
.les{display:flex;gap:10px;align-items:flex-start;padding:10px;border-radius:14px;cursor:pointer;border:2px solid transparent}
.les:hover{background:var(--bg)}.les.on{border-color:var(--subj);background:#fff}
.les .n{min-width:34px;height:34px;border-radius:10px;display:flex;align-items:center;justify-content:center;background:var(--bg);font:700 12px Unbounded,sans-serif;color:var(--subj)}
.les.passed .n{background:var(--okBg);color:var(--ok)}
.les .t{font-weight:800;font-size:15px;line-height:1.25}.les .s{font-size:12px;color:var(--muted);margin-top:2px}
.les .tag{font-size:11px;font-weight:800;color:var(--accent);margin-top:3px}
main{display:flex;flex-direction:column;min-height:0;min-width:0}
.top{padding:18px 28px;border-bottom:1px solid var(--line);background:var(--card);display:flex;align-items:center;gap:16px}
.top .eb{font-size:12px;font-weight:900;letter-spacing:1px;color:var(--subj)}
.top h1{margin:2px 0 0;font:700 22px Unbounded,sans-serif}
.score{margin-left:auto;background:var(--okBg);color:var(--ok);font-weight:900;border-radius:999px;padding:8px 16px;display:none;cursor:pointer}.score:hover{filter:brightness(.95)}.score .x{margin-left:10px;opacity:.55;font-weight:700}
.body{flex:1;display:grid;grid-template-columns:minmax(300px,380px) 1fr;min-height:0}
.notes{overflow:auto;padding:22px 24px;border-right:1px solid var(--line)}
.notes h3{font:700 14px Unbounded,sans-serif;margin:18px 0 10px;color:var(--subj)}
.notes ul{margin:0;padding-left:18px}.notes li{margin:0 0 10px;line-height:1.45}
.fr{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;line-height:1.15;margin:0 3px;font-size:.92em}.fr>span:first-child{border-bottom:1.5px solid currentColor;padding:0 4px}.m{white-space:nowrap}
.term{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:10px 12px;margin-bottom:8px}
.term b{display:block;margin-bottom:2px}
iframe{border:0;width:100%;height:100%;background:var(--bg);display:block}
#live{display:flex;flex-direction:column;min-height:0;min-width:0}
.tabs{display:flex;flex-wrap:wrap;gap:8px;padding:10px 16px;border-bottom:1px solid var(--line);background:var(--card)}
.tabs button{border:2px solid var(--line);background:#fff;border-radius:999px;padding:7px 16px;font:800 14px Nunito,system-ui,sans-serif;cursor:pointer;color:var(--ink)}
.tabs button.on{background:var(--subj);border-color:var(--subj);color:#fff}
.tabs .share{margin-left:auto;border-style:dashed}.tabs button[hidden]{display:none}
.frame{flex:1;min-height:0;display:flex;flex-direction:column}
.vend{position:absolute;inset:0;background:rgba(14,24,42,.88);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:14px;padding:24px;text-align:center;color:#fff}
.vwrap{position:relative;flex:1;min-height:0;background:#0e182a}
.vbar{display:flex;align-items:center;flex-wrap:wrap;gap:8px;padding:8px 14px;background:#0e182a;border-top:1px solid rgba(255,255,255,.14);color:#fff}
.spd{display:flex;align-items:center;gap:6px}.spd[hidden]{display:none}.spd .sl{font-weight:800;font-size:14px;opacity:.8;margin-right:2px}
.vbar button{border:2px solid rgba(255,255,255,.35);background:transparent;color:#fff;border-radius:999px;min-height:40px;padding:6px 13px;font:800 14px Nunito,system-ui,sans-serif;cursor:pointer}
.vbar button.on{background:var(--primary);border-color:#fff}.vbar .tvb{margin-left:auto}.vbar .tvb[hidden]{display:none}.vnote{font-size:13px;opacity:.85}.vnote:empty{display:none}
@media (max-width:480px){.vbar{padding:8px 10px}.spd .sl{display:none}.vbar button{padding:6px 11px}}
.vend .vt{font:800 22px Nunito,system-ui,sans-serif}.vend .vs{font-size:15px;opacity:.85;margin-top:-6px}
.vend .btn2{border:2px solid rgba(255,255,255,.5);background:transparent;color:#fff;border-radius:14px;padding:10px 20px;font:800 15px Nunito,system-ui,sans-serif;cursor:pointer}
.empty{display:flex;align-items:center;justify-content:center;height:100%;color:var(--muted);font-size:18px;text-align:center;padding:40px;flex-direction:column;gap:16px}
.btn{border:0;background:var(--primary);color:#fff;border-radius:14px;padding:12px 22px;font:800 16px Nunito,system-ui,sans-serif;cursor:pointer}
.btn:disabled{opacity:.5;cursor:default}.btn.ghost{background:#fff;color:var(--ink);border:2px solid var(--line)}.btn.go{background:var(--ok)}
.ex{display:flex;flex-direction:column;min-height:0;flex:1}
.pills{display:flex;flex-wrap:wrap;gap:6px;padding:12px 20px;border-bottom:1px solid var(--line);background:#FBF8F2;align-items:center}
.pill{border-radius:999px;padding:5px 12px;font-weight:800;font-size:13px;border:2px solid var(--line);background:#fff;color:var(--muted)}
.pill.done{background:var(--okBg);border-color:#9BD8B4;color:var(--ok)}.pill.partial{background:var(--halfBg);border-color:#F0D58A;color:var(--half)}
.pills .fin{margin-left:auto;padding:8px 16px;font-size:14px}
.chat{flex:1;overflow:auto;padding:20px 28px;display:flex;flex-direction:column;gap:12px;min-height:0}
.msg{max-width:72%;padding:12px 16px;border-radius:18px;line-height:1.5;font-size:17px;white-space:pre-wrap}
.msg.ai{background:#fff;border:1px solid var(--line);align-self:flex-start;border-top-left-radius:6px}
.msg.ai b{display:block;font-size:12px;color:var(--ok);margin-bottom:2px}
.msg.me{background:var(--primary);color:#fff;align-self:flex-end;border-top-right-radius:6px}
.msg.err{background:#FDECEC;color:#9B1C1C;align-self:center}
.typing{align-self:flex-start;color:var(--muted);font-weight:800}
.hints{display:flex;flex-wrap:wrap;gap:6px;padding:8px 20px 0}
.hints button{border:1px solid var(--line);background:#fff;border-radius:999px;padding:5px 12px;font-weight:700;font-size:13px;cursor:pointer;color:var(--ink)}
.compose{display:flex;gap:10px;padding:12px 20px 16px;align-items:flex-end}
.compose textarea{flex:1;resize:none;border:2px solid var(--line);border-radius:16px;padding:12px 14px;font:600 17px Nunito,system-ui,sans-serif;min-height:52px;max-height:160px;outline:none}
.compose textarea:focus{border-color:var(--primary)}
.mic{width:52px;height:52px;border-radius:50%;border:2px solid var(--line);background:#fff;font-size:22px;cursor:pointer}
.mic.rec{background:#E5484D;border-color:#E5484D;animation:pulse 1.2s infinite}
@keyframes pulse{50%{box-shadow:0 0 0 8px rgba(229,72,77,.18)}}
.speaking{font-size:13px;font-weight:800;color:var(--ok);padding:0 20px;min-height:4px}
.result{margin:auto;text-align:center;padding:30px}.result .big{font:700 40px Unbounded,sans-serif;color:var(--ok)}
.ov{position:fixed;inset:0;background:rgba(28,35,51,.45);display:none;align-items:center;justify-content:center;z-index:9}
.ov.show{display:flex}
.card{background:#fff;border-radius:22px;padding:28px;width:min(420px,92vw);box-shadow:0 20px 60px rgba(0,0,0,.2)}
.card h2{font:700 20px Unbounded,sans-serif;margin:0 0 6px}.card p{color:var(--muted);margin:0 0 16px;line-height:1.45}
.card input{width:100%;border:2px solid var(--line);border-radius:12px;padding:12px;font:700 17px Nunito,system-ui,sans-serif;margin-bottom:10px;outline:none}
.card input:focus{border-color:var(--primary)}
.card .row{display:flex;gap:10px;justify-content:flex-end;margin-top:8px}
.card .err{color:#B42318;font-weight:700;min-height:20px;margin-bottom:6px}
.card.rep{width:min(560px,94vw);max-height:92vh;overflow:auto;padding:24px}.rep .rw{font-size:14px;color:var(--muted);font-weight:700;margin:0 0 12px}
.rk{display:flex;flex-wrap:wrap;gap:6px;margin:0 0 12px}.rk button{border:2px solid var(--line);background:#fff;border-radius:999px;min-height:40px;padding:6px 13px;font:800 14px Nunito,system-ui,sans-serif;cursor:pointer;color:var(--ink)}.rk button.on{background:var(--primary);border-color:var(--primary);color:#fff}
.rep label{display:block;font-weight:800;font-size:15px;margin:0 0 5px}.rep label small{color:var(--muted);font-weight:700}
.rep textarea{width:100%;border:2px solid var(--line);border-radius:12px;padding:10px 12px;font:600 16px/1.4 Nunito,system-ui,sans-serif;margin-bottom:12px;outline:none;resize:vertical;min-height:76px;color:var(--ink)}.rep textarea:focus{border-color:var(--primary)}
.card.rep input.rt{width:84px;display:inline-block;padding:7px 10px;margin:0 0 0 8px;font-size:16px}.rep .hp{position:absolute;left:-9999px;width:1px;height:1px;overflow:hidden}
.kids{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin:8px 0 12px}
.kid{border:2px solid var(--line);background:#fff;border-radius:16px;padding:16px;cursor:pointer;text-align:center;font-weight:800;font-size:17px}
.kid:hover{border-color:var(--primary)}.kid span{display:block;font-size:30px}.kid small{display:block;color:var(--muted);font-size:13px}
.link{background:none;border:0;color:var(--muted);font-weight:700;cursor:pointer;text-decoration:underline;padding:0}
.pts{margin:0 20px 12px;border:2px solid var(--line);background:#FFF8E1;border-radius:14px;padding:8px 12px;font:800 14px Nunito,system-ui,sans-serif;cursor:pointer;color:var(--ink);text-align:left}
.pts:hover{border-color:var(--energy)}
.dash{flex:1;overflow:auto;padding:24px 28px;min-height:0}
.dcard{background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px 22px;margin:0 auto 18px;max-width:860px}
.dh{display:flex;gap:12px;align-items:center;margin-bottom:12px}.dh .ki{font-size:36px}.dh h2{margin:0;font:700 20px Unbounded,sans-serif}
.dcard h3{font:700 14px Unbounded,sans-serif;margin:18px 0 8px;color:var(--primaryDark)}
.mut{color:var(--muted);font-size:14px;margin:4px 0}
.lvl{margin:6px 0 12px}.lvt{display:flex;justify-content:space-between;gap:10px;font-size:14px;margin-bottom:6px}.lvt span{color:var(--muted);font-weight:700}
.bar{height:12px;background:var(--bg);border-radius:999px;overflow:hidden}.bar i{display:block;height:100%;background:linear-gradient(90deg,var(--energy),var(--accent));border-radius:999px}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(130px,1fr));gap:10px}
.stat{background:var(--bg);border-radius:14px;padding:12px}.stat b{display:block;font:700 20px Unbounded,sans-serif}.stat span{font-size:13px;color:var(--muted);font-weight:700}
.rq,.lg,.it{display:flex;align-items:center;gap:10px;padding:8px 0;border-bottom:1px solid var(--line)}
.rq>span,.lg .tt,.it b{flex:1}.rq small,.it small{color:var(--muted);font-weight:700}
.lg .d{color:var(--muted);font-weight:700;min-width:48px;font-size:13px}.lg .pos{color:var(--ok)}.lg .neg{color:#B42318}
.btn.sm{padding:7px 14px;font-size:14px;border-radius:12px}
.concept{max-width:860px;margin:0 auto 18px;background:#EEF4FF;border:1px solid #C9DAF8;border-radius:20px;padding:16px 22px}.concept ul{margin:8px 0 0;padding-left:20px}.concept li{margin:0 0 6px;line-height:1.45}
.warn{background:var(--halfBg);color:var(--half);border-radius:12px;padding:10px 12px;font-weight:700;margin-top:10px}
.rowl{display:flex;align-items:center;gap:12px;margin-top:14px;flex-wrap:wrap}
@media (max-width:900px){body{grid-template-columns:1fr;overflow:auto;height:auto}.body{grid-template-columns:1fr}aside{max-height:none}.msg{max-width:90%}.body.lv #live{order:-1}}
.body.lvnow{grid-template-columns:1fr}.body.lvnow .notes{display:none}
</style></head><body>
<aside><div class="brand"><b>Учко</b><span>десктоп · проба</span><button class="who" id="who">🔑 Вход</button></div>
<button class="pts" id="pts" style="display:none"></button>
<div class="grades" id="grades"></div><div class="subjects" id="subjects"></div><div class="lessons" id="lessons"></div></aside>
<main><div class="top"><div><div class="eb" id="eb">ИЗБЕРИ УРОК</div><h1 id="title">Учко на голям екран</h1></div><div class="score" id="score"></div></div>
<div class="body" id="body"><div class="notes" id="notes"><div class="empty">Вляво избери клас, предмет и урок.</div></div><div id="live"><div class="empty">Тук ще се появи „Опит на живо“.</div></div></div><div class="dash" id="dash" style="display:none"></div></main>
<div class="ov" id="ov"><div class="card" id="card"></div></div>
<script>
const SUBJ={math:["📐","Математика","#D0461F"],bulgarian:["📖","Български език и литература","#B9531F"],physics:["⚡","Физика","#2563C9"],biology:["🧬","Биология","#4E8A1E"],chemistry:["⚗️","Химия","#7A3FB8"],geography:["🌍","География","#0E7C86"],history:["🏺","История","#A2452B"],english:["🇬🇧","Английски","#C2364E"],human_nature:["🌱","Човекът и природата","#4E8A1E"],human_society:["🏛️","Човекът и обществото","#A2452B"]};
let IDX={},grade=null,group=null,cur=null,ME={loggedIn:false},PASSED=new Set(),afterLogin=null;
const $=s=>document.querySelector(s);const FRX=/([(][^()]*[)]|[−-]?[0-9a-zA-Z]+)[/]([(][^()]*[)]|[0-9a-zA-Z]+)/g;const unp=t=>t[0]==="("&&t[t.length-1]===")"?t.slice(1,-1):t;const fx=h=>h.replace(FRX,(m,a,b)=>'<span class="fr"><span>'+unp(a)+'</span><span>'+unp(b)+'</span></span>');const mtxt=c=>String(c).split("$").map((x,i)=>i%2?'<span class="m">'+fx(esc(x))+'</span>':esc(x)).join("");const esc=s=>String(s).replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]));
async function api(path,body){const r=await fetch(path,body===undefined?{}:{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify(body)});let d={};try{d=await r.json()}catch(e){}if(!r.ok)throw new Error(d.error||("Грешка "+r.status));return d}
function subjOf(k){const r=k.split("_").slice(1).join("_");return Object.keys(SUBJ).find(s=>r.startsWith(s+"_"))||r}
function setColor(k){document.documentElement.style.setProperty("--subj",(SUBJ[subjOf(k)]||[0,0,"#2563C9"])[2])}

/* ---------- вход ---------- */
function kidIcon(c){return c.gender==="female"?"👧":"👦"}
function renderWho(){const b=$("#who");if(ME.child){b.textContent=kidIcon(ME.child)+" "+ME.child.name;b.classList.add("in")}else if(ME.parent){b.textContent="👪 Родител";b.classList.add("in")}else{b.textContent="🔑 Вход";b.classList.remove("in")}loadPts()}
async function loadMe(){try{ME=await api("/api/me")}catch(e){ME={loggedIn:false}}renderWho();await loadPassed()}
async function loadPassed(){PASSED=new Set();if(ME.child){try{(await api("/api/progress")).completed.forEach(k=>PASSED.add(k))}catch(e){}}markPassed()}
function markPassed(){document.querySelectorAll(".les").forEach(d=>d.classList.toggle("passed",PASSED.has(d.dataset.key)))}
function closeOv(){$("#ov").classList.remove("show");$("#card").classList.remove("rep")}
function showLogin(msg){$("#card").innerHTML='<h2>Вход в Учко</h2><p>'+(msg||"Със семейния код от приложението и паролата за сайта. Първия път паролата се задава тук.")+'</p>'+
 '<input id="lc" placeholder="Семеен код" autocomplete="username" style="text-transform:uppercase"><input id="lp" type="password" placeholder="Парола (поне 6 знака)" autocomplete="current-password">'+
 '<div class="err" id="le"></div><div class="row"><button class="btn ghost" id="lx">Затвори</button><button class="btn" id="lgo">Влез</button></div>';
 $("#ov").classList.add("show");$("#lc").focus();$("#lx").onclick=closeOv;
 const go=async()=>{const b=$("#lgo");b.disabled=true;$("#le").textContent="";
  try{const d=await api("/api/login",{code:$("#lc").value,password:$("#lp").value});ME=d;renderWho();
   showKids(d.created?"Паролата е зададена. Запомни я — с нея ще влизаш и на други компютри.":"")}
  catch(e){$("#le").textContent=e.message;b.disabled=false}};
 $("#lgo").onclick=go;$("#lp").onkeydown=e=>{if(e.key==="Enter")go()};$("#lc").onkeydown=e=>{if(e.key==="Enter")$("#lp").focus()}}
function showKids(note){const ks=ME.children||[];
 $("#card").innerHTML='<h2>Кой ще учи?</h2>'+(note?'<p>'+esc(note)+'</p>':'<p>Избери детето. Точките и минатите уроци се записват на него, както в приложението.</p>')+
 '<div class="kids">'+ks.map(c=>'<div class="kid" data-id="'+esc(c.id)+'"><span>'+kidIcon(c)+'</span>'+esc(c.name)+'<small>'+esc(c.grade)+'. клас</small></div>').join("")+'<div class="kid" data-id="__parent"><span>👪</span>Родител<small>точки и награди на децата</small></div></div>'+
 '<div class="err" id="ke"></div><div class="row" style="justify-content:space-between"><button class="link" id="lo">Изход</button><button class="btn ghost" id="kx">Затвори</button></div>';
 $("#ov").classList.add("show");$("#kx").onclick=closeOv;
 $("#lo").onclick=async()=>{try{await api("/api/logout",{})}catch(e){}ME={loggedIn:false};renderWho();stopExam(true);PASSED=new Set();markPassed();closeOv();hideDash();rerenderLive()};
 $(".kids").onclick=async e=>{const k=e.target.closest(".kid");if(!k)return;
  if(k.dataset.id==="__parent"){try{ME=await api("/api/parent-mode",{});stopExam(true);PASSED=new Set();markPassed();renderWho();closeOv();parentDash()}catch(x){$("#ke").textContent=x.message}return}
  try{const prev=ME.child&&ME.child.id;ME=await api("/api/child",{childId:k.dataset.id});renderWho();closeOv();
   if(prev&&prev!==ME.child.id)stopExam(true);await loadPassed();
   if(!cur&&ME.child.grade&&Object.keys(IDX).some(x=>x.startsWith(ME.child.grade+"_")))pickGrade(String(ME.child.grade));
   const f=afterLogin;afterLogin=null;if(f)f();else rerenderLive()}catch(e){$("#ke").textContent=e.message}}}
$("#who").onclick=()=>{if(ME.loggedIn)showKids();else showLogin()};
$("#ov").onclick=e=>{if(e.target.id==="ov"&&!$("#card").classList.contains("rep"))closeOv()};

/* ---------- сигнал за грешка ---------- */
// [вид, надпис, полета]; поле = [име, въпрос, пример, максимум знаци, задължително]
const RF_SHORT=[["wrong","Какво е сега и как трябва да е?","Например: казва „пчЕлите“, а трябва „пчелИте“",300,1]];
const RF_FACT=[["wrong","Кое не е вярно или точно?","Напиши го така, както е казано или написано в урока",600,1],["right","Как е правилно и защо?","Обясни с твои думи",600,1],["source","Откъде го знаеш?","Учебник и страница, книга, сайт",300,0]];
const RF_FREE=[["wrong","Обясни какво не е наред","Ако е задача, препиши и нея",600,1]];
const RKINDS=[["accent","Ударение или изговор",RF_SHORT],["spelling","Правопис, граматика, пунктуация",RF_SHORT],["fact","Грешен факт",RF_FACT],["interp","Неточно или едностранчиво обяснение",RF_FACT],["picture","Картината не съвпада с думите",RF_FREE],["other","Друго",RF_FREE]];
function mmss(t){t=Math.max(0,Math.floor(t||0));return Math.floor(t/60)+":"+String(t%60).padStart(2,"0")}
function reportButton(bar,vd){const b=document.createElement("button");b.type="button";b.className="repv";b.textContent="⚠ Чух/видях грешка";b.onclick=()=>reportForm(vd);bar.appendChild(b)}
function reportForm(vd){if(!LV)return;const lv=LV,view=lv.view,vals={};let kind=null,sent=false;const was=!!(vd&&!vd.paused&&!vd.ended);if(vd)vd.pause();
 const card=$("#card"),tab=(lv.views.find(x=>x[0]===view)||["",""])[1];card.classList.add("rep");
 card.innerHTML='<h2>Забеляза ли грешка?</h2><div class="rw">'+esc(lv.L.title)+' · '+esc(tab)+(vd?'<br>Къде във филмчето: <input class="rt" id="rt" inputmode="text" aria-label="Минута и секунда" value="'+mmss(vd.currentTime)+'">':'')+'</div>'+
  '<label>Какъв е проблемът?</label><div class="rk">'+RKINDS.map(k=>'<button type="button" data-k="'+k[0]+'" aria-pressed="false">'+k[1]+'</button>').join("")+'</div><div id="rf"></div>'+
  '<div class="hp" aria-hidden="true"><input id="rh" tabindex="-1" autocomplete="off"></div><div class="err" id="re" role="alert"></div>'+
  '<div class="row"><button class="btn ghost" id="rx">Затвори</button><button class="btn" id="rs" disabled>Изпрати</button></div>';
 $("#ov").classList.add("show");
 const close=()=>{closeOv();if(was&&LV===lv&&LV.view===view)vd.play().catch(()=>{})};
 const flds=()=>(RKINDS.find(k=>k[0]===kind)||[0,0,[]])[2];
 const keep=()=>card.querySelectorAll("#rf textarea").forEach(t=>vals[t.dataset.f]=t.value);
 card.querySelector(".rk").onclick=e=>{const b=e.target.closest("button");if(!b)return;keep();kind=b.dataset.k;$("#re").textContent="";$("#rs").disabled=false;
  card.querySelectorAll(".rk button").forEach(x=>{const on=x===b;x.classList.toggle("on",on);x.setAttribute("aria-pressed",on)});
  $("#rf").innerHTML=flds().map(f=>'<label for="rf_'+f[0]+'">'+f[1]+(f[4]?'':' <small>(ако знаеш)</small>')+'</label><textarea id="rf_'+f[0]+'" data-f="'+f[0]+'" maxlength="'+f[3]+'" placeholder="'+esc(f[2])+'"></textarea>').join("");
  card.querySelectorAll("#rf textarea").forEach(t=>t.value=(vals[t.dataset.f]||"").slice(0,t.maxLength));$("#rf textarea").focus()};
 $("#rx").onclick=close;
 $("#rs").onclick=async()=>{if(sent)return;keep();const miss=flds().find(f=>f[4]&&(vals[f[0]]||"").trim().length<3);
  if(miss){$("#re").textContent="Попълни: „"+miss[1]+"“";$("#rf_"+miss[0]).focus();return}
  const o={lessonKey:lv.key,view,kind,website:$("#rh").value};flds().forEach(f=>o[f[0]]=vals[f[0]]||"");if(vd)o.time=$("#rt").value;
  sent=true;$("#rs").disabled=true;$("#re").textContent="";
  try{await api("/api/report",o);card.innerHTML='<h2>Благодарим!</h2><p>Ще го проверим и ако има грешка, ще я оправим.</p><div class="row"><button class="btn" id="rx">Добре</button></div>';$("#rx").onclick=close;$("#rx").focus()}
  catch(x){sent=false;$("#rs").disabled=false;$("#re").textContent=x.message==="Failed to fetch"?"Няма връзка. Опитай пак.":x.message}}}

/* ---------- точки: дете и родител ---------- */
const RQ={pending:"⏳ чака родител",delivered:"✅ дадено",cancelled:"↩️ отказано"};
const CONCEPT='<div class="concept"><b>Как работят точките</b><ul>'+
 '<li>Точки се печелят за овладени теми в изпита. Урокът се брои за минат, когато всички теми са овладени. Серия от дни, връщане в същия ден и случаен джакпот носят бонус.</li>'+
 '<li>Опитът (всички спечелени точки) никога не намалява, затова нивото не пада.</li>'+
 '<li>500 точки = 1 жетон. Обменя ги самото дете.</li>'+
 '<li>С жетоните детето поисква награда от магазина на семейството. Наградата става чак когато родителят натисне „Дадено“; при „Откажи“ жетоните се връщат.</li>'+
 '<li>Просрочено домашно без нито един опит за проверка = глоба 20 точки (до 60 на седмица). Родителят може да я опрости.</li></ul></div>';
let PTSGEN=0;
function hideDash(){$("#dash").style.display="none";$("#body").style.display=""}
function openDash(eb,title,html){stopExam(false);$("#body").style.display="none";const d=$("#dash");d.style.display="block";d.innerHTML=html;d.onclick=null;
 $("#eb").textContent=eb;$("#title").textContent=title;$("#score").style.display="none";
 document.querySelectorAll(".les.on").forEach(x=>x.classList.remove("on"));cur=null;try{history.replaceState(null,"",location.pathname)}catch(e){}}
function fmtD(d){const m=String(d||"").match(/^([0-9]{4})-([0-9]{2})-([0-9]{2})/);return m?m[3]+"."+m[2]:String(d||"")}
function lvl(l){l=l||{};const pct=Math.round((l.progress||0)*100);
 return '<div class="lvl"><div class="lvt"><b>Ниво '+(l.level||1)+' · '+esc(l.name||"Новак")+'</b><span>'+(l.to?"още "+l.remaining+" т. до „"+esc(l.next_name)+"“":"най-високото ниво")+'</span></div><div class="bar"><i style="width:'+pct+'%"></i></div></div>'}
function stats(a){return '<div class="stats">'+a.map(x=>'<div class="stat"><b>'+esc(x[1])+'</b><span>'+esc(x[0])+'</span></div>').join("")+'</div>'}
function logList(log){if(!log||!log.length)return '<p class="mut">Още няма записи.</p>';
 return log.map(e=>'<div class="lg"><span class="d">'+esc(fmtD(e.date))+'</span><span class="tt">'+esc(e.lesson_title||e.lesson_key||"")+'</span><b class="'+(e.points<0?"neg":"pos")+'">'+(e.points>0?"+":"")+e.points+'</b></div>').join("")}
function penList(ps,cid){ps=(ps||[]).filter(p=>p.amount>0);if(!ps.length)return '<p class="mut">Няма глоби.</p>';
 return ps.map(p=>'<div class="rq"><span>'+esc(p.subject||"Домашно")+' <small>· срок '+esc(p.due_date||"")+' · −'+p.amount+' т.</small></span>'+
  (p.forgiven?'<small>опростена</small>':cid?'<button class="btn sm ghost" data-act="forgive" data-c="'+esc(cid)+'" data-id="'+esc(p.id)+'">Опрости</button>':'')+'</div>').join("")}
function goalLine(g){return g?'<div class="rq"><span>🎯 Касичка: '+esc(g.title)+' <small>· '+g.saved+' / '+g.cost+' 🪙'+(g.status==="claimed"?" · чака родител":"")+'</small></span></div>':""}
async function loadPts(){const b=$("#pts");if(!ME.child){b.style.display="none";return}const g=++PTSGEN;
 try{const d=await api("/api/wallet",{});if(g!==PTSGEN||!ME.child)return;const w=d.wallet;
  b.innerHTML="⭐ Ниво "+w.level.level+" · "+w.wallet+" т. · 🪙 "+w.tokens+' <span style="float:right">🏆 Награди</span>';b.style.display="block"}catch(e){b.style.display="none"}}
$("#pts").onclick=()=>kidDash();
async function kidDash(){if(!ME.child)return;const me=ME.child;openDash("🏆 НАГРАДИ",kidIcon(me)+" "+me.name,'<div class="empty">Зареждам…</div>');
 let d;try{d=await api("/api/wallet",{})}catch(e){$("#dash").innerHTML='<div class="empty">'+esc(e.message)+'</div>';return}
 if(ME.child!==me)return;const w=d.wallet,rw=d.rewards,pr=w.token_price||500;loadPts();
 $("#dash").innerHTML=
  '<section class="dcard">'+lvl(w.level)+stats([["точки",w.wallet],["🪙 жетона",w.tokens],["опит (всичко спечелено)",w.xp]])+
  '<div class="rowl"><button class="btn" data-x="exch"'+(w.can_exchange>0?"":" disabled")+'>Обмени '+pr+' точки → 1 🪙</button>'+
  (w.can_exchange>0?"":'<span class="mut">Още '+(pr-w.wallet%pr)+' точки до следващия жетон</span>')+'</div>'+
  (w.at_risk||[]).map(a=>'<div class="warn">⚠️ Домашно по '+esc(a.subject||"предмет")+' е със срок '+esc(a.when)+'. Без опит за проверка ще има глоба '+a.amount+' т.</div>').join("")+'</section>'+
  '<section class="dcard"><h3>🎁 Магазин</h3>'+((rw.rewards||[]).map(r=>'<div class="it"><b>'+esc(r.title)+'</b><small>'+r.cost+' 🪙</small><button class="btn sm" data-rw="'+esc(r.id)+'"'+(rw.tokens>=r.cost?"":" disabled")+'>Поискай</button></div>').join("")||'<p class="mut">Родителят още не е сложил награди.</p>')+
  goalLine(w.goal)+
  '<h3>Моите заявки</h3>'+((rw.requests||[]).slice(0,8).map(r=>'<div class="rq"><span>'+esc(r.title)+' <small>· '+r.cost+' 🪙</small></span><small>'+(RQ[r.status]||esc(r.status))+'</small></div>').join("")||'<p class="mut">Още няма заявки.</p>')+
  '<h3>Глоби</h3>'+penList(w.penalties)+
  '<h3>Последни точки</h3>'+logList(d.log)+'</section>';
 $("#dash").onclick=async e=>{const b=e.target.closest("button");if(!b||b.disabled)return;
  if(b.dataset.x==="exch"){if(!confirm("Да обменя ли "+pr+" точки за 1 жетон?"))return}
  else if(b.dataset.rw){const r=(rw.rewards||[]).find(x=>x.id===b.dataset.rw);if(!r||!confirm("Да поискам ли „"+r.title+"“ за "+r.cost+" 🪙? Жетоните се връщат, ако родителят откаже."))return}
  else return;
  b.disabled=true;try{if(b.dataset.x==="exch")await api("/api/exchange",{});else await api("/api/reward",{rewardId:b.dataset.rw});kidDash()}catch(x){alert(x.message);b.disabled=false}}}
function pCard(c){const w=c.wallet||{};const pend=(c.requests||[]).filter(r=>r.status==="pending");
 return '<section class="dcard"><div class="dh"><span class="ki">'+kidIcon(c)+'</span><div><h2>'+esc(c.name)+'</h2><span class="mut">'+esc(c.grade)+'. клас</span></div></div>'+lvl(w.level)+
  stats([["точки в портфейла",w.wallet||0],["🪙 жетона",w.tokens||0],["минати урока",c.passed||0],["минути днес",Math.round(c.minutes||0)+" / "+(c.goal||120)]])+
  '<h3>Чака одобрение</h3>'+(pend.length?pend.map(r=>'<div class="rq"><span>'+esc(r.title)+' <small>· '+r.cost+' 🪙</small></span><button class="btn sm go" data-act="deliver" data-c="'+esc(c.id)+'" data-id="'+esc(r.id)+'">Дадено</button><button class="btn sm ghost" data-act="cancel" data-c="'+esc(c.id)+'" data-id="'+esc(r.id)+'">Откажи</button></div>').join(""):'<p class="mut">Няма заявки.</p>')+
  goalLine(w.goal)+
  '<h3>Глоби</h3>'+penList(w.penalties,c.id)+
  '<h3>Последни точки</h3>'+logList(c.log)+'</section>'}
async function parentDash(){openDash("👪 РОДИТЕЛ","Родителски изглед",'<div class="empty">Зареждам…</div>');
 let d;try{d=await api("/api/parent/overview",{})}catch(e){$("#dash").innerHTML='<div class="empty">'+esc(e.message)+'</div>';return}
 if(!ME.parent)return;const ks=d.children||[];const shop=(ks[0]&&ks[0].rewards)||[];
 $("#dash").innerHTML=CONCEPT+(ks.length?ks.map(pCard).join(""):'<section class="dcard"><p class="mut">В семейството още няма деца.</p></section>')+
  (shop.length?'<section class="dcard"><h3>🎁 Магазинът на семейството</h3>'+shop.map(r=>'<div class="it"><b>'+esc(r.title)+'</b><small>'+r.cost+' 🪙</small></div>').join("")+'</section>':"");
 $("#dash").onclick=async e=>{const b=e.target.closest("[data-act]");if(!b||b.disabled)return;
  const q={deliver:"Наградата е дадена?",cancel:"Да откажа ли заявката? Жетоните се връщат на детето.",forgive:"Да опростя ли глобата? Точките се връщат."}[b.dataset.act];if(q&&!confirm(q))return;
  b.disabled=true;try{await api("/api/parent/act",{childId:b.dataset.c,act:b.dataset.act,id:b.dataset.id});parentDash()}catch(x){alert(x.message);b.disabled=false}}}

/* ---------- навигация ---------- */
async function init(){IDX=await (await fetch("/api/index")).json();
 const gs=[...new Set(Object.keys(IDX).map(k=>k.split("_")[0]))].sort((a,b)=>b-a);
 $("#grades").innerHTML=gs.map(g=>'<button data-g="'+g+'">'+g+'. клас</button>').join("");
 $("#grades").onclick=e=>{const g=e.target.dataset.g;if(g)pickGrade(g)};
 await loadMe();
 let saved=null;try{saved=localStorage.getItem("uchko_grade")}catch(e){}
 if(ME.child&&gs.includes(String(ME.child.grade)))saved=String(ME.child.grade);
 if(!route()){pickGrade(gs.includes(saved)?saved:gs[0]);if(ME.parent)parentDash()}}
function parseHash(){const h=decodeURIComponent(location.hash.slice(1));if(!h)return null;const i=h.lastIndexOf("/");return i>0?{key:h.slice(0,i),view:h.slice(i+1)}:{key:h,view:null}}
function route(){const r=parseHash();if(!r)return false;const gk=Object.keys(IDX).find(k=>(IDX[k].lessons||[]).some(l=>l.kvKey===r.key));if(!gk)return false;
 pickGrade(gk.split("_")[0],gk);pickGroup(gk,r.key,r.view);return true}
function setHash(key,v){try{history.replaceState(null,"","#"+encodeURIComponent(key)+(v?"/"+v:""))}catch(e){}}
window.addEventListener("hashchange",()=>{const r=parseHash();if(r&&r.key!==cur)route()});
function pickGrade(g,gk){grade=g;try{localStorage.setItem("uchko_grade",g)}catch(e){}
 document.querySelectorAll("#grades button").forEach(b=>b.classList.toggle("on",b.dataset.g===g));
 const ks=Object.keys(IDX).filter(k=>k.startsWith(g+"_"));
 $("#subjects").innerHTML=ks.map(k=>{const s=SUBJ[subjOf(k)]||["📘",k];const pub=(IDX[k].label||"").split("•").pop().trim();return '<button class="chip" data-k="'+k+'">'+s[0]+' '+esc(s[1])+(ks.filter(x=>subjOf(x)===subjOf(k)).length>1?' · '+esc(pub):'')+'</button>'}).join("");
 $("#subjects").onclick=e=>{const k=e.target.closest("button")?.dataset.k;if(k)pickGroup(k)};
 if(!gk)pickGroup(ks[0]);}
function pickGroup(k,key,view){group=k;setColor(k);
 document.querySelectorAll("#subjects .chip").forEach(b=>b.classList.toggle("on",b.dataset.k===k));
 $("#lessons").innerHTML=(IDX[k].lessons||[]).map((l,i)=>'<div class="les" data-key="'+esc(l.kvKey)+'"><div class="n">'+esc(String(l.id).length<=4?l.id:i+1)+'</div><div><div class="t">'+esc(l.title)+'</div><div class="s">'+esc(l.subtitle||"")+'</div>'+(l.hasLive?'<div class="tag">✨ оживен урок</div>':'')+(l.hasInteractive?'<div class="tag">🔬 опит на живо</div>':'')+(l.video?'<div class="tag">🎬 филмче</div>':'')+(l.hasSong?'<div class="tag">🎵 песен</div>':'')+(l.hasSteps?'<div class="tag">🪜 подробно решение</div>':'')+(l.pishtov?'<div class="tag">📄 пищов</div>':'')+'</div></div>').join("");
 markPassed();
 $("#lessons").onclick=e=>{const d=e.target.closest(".les");if(d)openLesson(d.dataset.key)};
 if(key){openLesson(key,view);const el=document.querySelector('.les[data-key="'+CSS.escape(key)+'"]');if(el)el.scrollIntoView({block:"center"})}}
let LV=null;
async function openLesson(key,want){stopExam(true);hideDash();cur=key;setHash(key,null);
 document.querySelectorAll(".les").forEach(d=>d.classList.toggle("on",d.dataset.key===key));
 $("#notes").innerHTML='<div class="empty">Зареждам…</div>';$("#score").style.display="none";
 const L=await (await fetch("/api/lesson/"+encodeURIComponent(key))).json();if(cur!==key)return;
 const s=SUBJ[subjOf(group)]||["📘",""];$("#eb").textContent=s[0]+" "+(s[1]||"").toUpperCase();$("#title").textContent=L.title;
 const v=L.vocabulary||{};
 $("#notes").innerHTML='<h3>Най-важното</h3><ul>'+(L.main_concepts||[]).map(c=>'<li>'+mtxt(c)+'</li>').join("")+'</ul>'+
  (Object.keys(v).length?'<h3>Речник</h3>'+Object.entries(v).map(([t,d])=>'<div class="term"><b>'+esc(t)+'</b>'+esc(d)+'</div>').join(""):"");
 const meta=(IDX[group].lessons||[]).find(l=>l.kvKey===key)||{};
 const views=[];if(meta.hasLive)views.push(["ozhivi","✨ Оживи урока"]);if(String(meta.video||"").indexOf("https://media.uchko.bg/")===0)views.push(["filmche","🎬 Филмче"]);if(meta.hasSteps)views.push(["podrobno","🪜 Подробно решение"]);if(String(meta.pishtov||"").indexOf("https://media.uchko.bg/")===0)views.push(["pishtov","📄 Пищов"]);if(L.hasInteractive)views.push(["opit","🔬 Опит на живо"]);if(L.olv)views.push(["pisalishte","✍️ Писалище"]);if(meta.hasSong)views.push(["pesen","🎵 Песен"]);if(!L.noElena)views.push(["elena","👩‍🏫 Изпит с Елена"]);
 LV={key,L,meta,views,view:null};$("#body").classList.toggle("lv",!!meta.hasLive);
 $("#live").innerHTML='<div class="tabs">'+views.map(v=>'<button data-v="'+v[0]+'">'+v[1]+'</button>').join("")+'<button class="share" id="share">🔗 Копирай линк</button><button id="repb" title="Кажи ни за грешка в урока">⚠ Има грешка</button></div><div class="frame"></div>';
 $(".tabs").onclick=e=>{const b=e.target.closest("button");if(!b)return;if(b.id==="share"){copyLink(b);return}if(b.id==="repb"){reportForm();return}if(b.dataset.v)show(b.dataset.v)};
 show(views.some(x=>x[0]===want)?want:views[0][0]);}
function show(v){if(!LV)return;if(LV.view==="elena"&&v!=="elena")stopExam(false);LV.view=v;setHash(LV.key,v);$("#body").classList.toggle("lvnow",v==="ozhivi");
 document.querySelectorAll(".tabs button").forEach(b=>b.classList.toggle("on",b.dataset.v===v));$("#repb").hidden=v==="filmche";
 if(v==="elena"){examTab();return}
 if(v==="filmche"){const fr=$(".frame");fr.style.position="relative";fr.innerHTML='<div class="vwrap"><video src="'+esc(LV.meta.video)+'" controls playsinline preload="metadata" style="width:100%;height:100%;background:#0e182a;display:block"></video></div><div class="vbar"></div>';
  const vd=fr.querySelector("video");if(window.matchMedia&&matchMedia("(pointer:coarse)").matches&&Math.min(screen.width,screen.height)<820){vd.addEventListener("play",()=>{if(document.fullscreenElement||vd.webkitDisplayingFullscreen||onTv(vd))return;try{if(vd.requestFullscreen){vd.requestFullscreen().then(()=>{try{if(screen.orientation&&screen.orientation.lock)screen.orientation.lock("landscape").catch(()=>{})}catch(e){}}).catch(()=>{})}else if(vd.webkitEnterFullscreen){vd.webkitEnterFullscreen()}}catch(e){}});vd.addEventListener("ended",()=>{try{if(document.fullscreenElement&&document.exitFullscreen)document.exitFullscreen().catch(()=>{});else if(vd.webkitDisplayingFullscreen&&vd.webkitExitFullscreen)vd.webkitExitFullscreen()}catch(e){}});document.addEventListener("fullscreenchange",()=>{try{if(!document.fullscreenElement&&screen.orientation&&screen.orientation.unlock)screen.orientation.unlock()}catch(e){}})}speedBar(fr.querySelector(".vbar"),vd);reportButton(fr.querySelector(".vbar"),vd);tvButton(fr.querySelector(".vbar"),vd);vd.addEventListener("ended",()=>{if(LV.view!=="filmche"||fr.querySelector(".vend"))return;
   const nx=["pisalishte","opit","elena","pesen"].find(k=>LV.views.some(x=>x[0]===k));const lab={pisalishte:"✍️ Към Писалището",opit:"🔬 Към опита на живо",elena:"👩‍🏫 Към изпита с Елена",pesen:"🎵 Към песента"};
   const o=document.createElement("div");o.className="vend";
   o.innerHTML='<div class="vt">Видя как става. Сега е твой ред!</div>'+(nx?'<button class="btn" data-go="'+nx+'">'+lab[nx]+'</button>':'')+
    (nx==="opit"&&String(group).indexOf("_math_")>0?'<div class="vs">Там, на първия екран, е и „🖨 Лист за печат“.</div>':'')+(LV.views.some(x=>x[0]==="podrobno")?'<button class="btn2" data-go="podrobno">🪜 Нещо не ми е ясно — подробно решение</button>':'')+(LV.views.some(x=>x[0]==="pishtov")?'<button class="btn2" data-go="pishtov">📄 Пищов за печат</button>':'')+'<button class="btn2" data-go="again">↻ Пусни пак</button>';
   o.onclick=e=>{const b=e.target.closest("button");if(!b)return;if(b.dataset.go==="again"){o.remove();vd.currentTime=0;vd.play()}else show(b.dataset.go)};fr.querySelector(".vwrap").appendChild(o)});return}
 if(v==="pishtov"){const b=esc(LV.meta.pishtov),fr=$(".frame");fr.style.position="";fr.innerHTML='<div style="height:100%;overflow:auto;background:#f3efe6;padding:14px;box-sizing:border-box;text-align:center"><div style="margin-bottom:12px;display:flex;gap:10px;justify-content:center;flex-wrap:wrap"><a class="btn" style="text-decoration:none" href="'+b+'-A4x2.pdf" target="_blank" rel="noopener">🖨 Печат — 2 на лист A4</a><a style="text-decoration:none;border:2px solid var(--primary);color:var(--primary);border-radius:14px;padding:10px 20px;font:800 15px Nunito,system-ui,sans-serif" href="'+b+'.pdf" target="_blank" rel="noopener">📄 Само един (A5)</a></div><img src="'+b+'.png" alt="Пищов" style="max-width:100%;width:520px;box-shadow:0 2px 12px rgba(0,0,0,.15);background:#fff"></div>';return}
 $(".frame").style.position="";
 $(".frame").innerHTML='<iframe src="/'+v+'/'+encodeURIComponent(LV.key)+'" title="'+esc(LV.views.find(x=>x[0]===v)[1])+'" allow="autoplay"></iframe>';if(v==="ozhivi")fitLive($(".frame iframe"))}
// на телефон оживеният урок се разгъва в цял ръст, за да няма скрол в скрола
function fitLive(f){f.onload=()=>{try{const d=f.contentDocument,fit=()=>{f.style.height=innerWidth<=900?d.body.offsetHeight+"px":""};new f.contentWindow.ResizeObserver(fit).observe(d.body);f.contentWindow.addEventListener("resize",fit);fit();if(innerWidth<=900)$("#live").scrollIntoView({block:"start"})}catch(e){}}}
// „На телевизора“: Google Cast (Chrome) или AirPlay (Safari). Бутонът се вижда само когато браузърът е намерил устройство.
function onTv(vd){return !!((vd.remote&&vd.remote.state&&vd.remote.state!=="disconnected")||vd.webkitCurrentPlaybackTargetIsWireless)}
// Скорост на филмчето: помни се на устройството. При кастване филма го върти телевизорът — ако той не спазва скоростта, бутоните се скриват.
const SPEEDS=[1,1.25,1.5,2];
function savedSpeed(){try{const r=parseFloat(localStorage.getItem("uchko_speed"));return SPEEDS.includes(r)?r:1}catch(e){return 1}}
function speedBar(bar,vd){const box=document.createElement("div");box.className="spd";box.setAttribute("role","group");box.setAttribute("aria-label","Скорост на филмчето");
 box.innerHTML='<span class="sl">Скорост</span>'+SPEEDS.map(r=>'<button type="button" data-r="'+r+'">'+String(r).replace(".",",")+'×</button>').join("");
 const note=document.createElement("span");note.className="vnote";bar.append(box,note);
 const mark=()=>box.querySelectorAll("button").forEach(b=>{const on=+b.dataset.r===vd.playbackRate;b.classList.toggle("on",on);b.setAttribute("aria-pressed",on)});
 const set=r=>{try{vd.defaultPlaybackRate=r;vd.playbackRate=r}catch(e){}mark()};
 box.onclick=e=>{const b=e.target.closest("button");if(!b)return;const r=+b.dataset.r;set(r);try{localStorage.setItem("uchko_speed",r)}catch(x){}probe()};
 vd.addEventListener("ratechange",()=>{mark();probe()});vd.addEventListener("loadedmetadata",()=>{if(vd.playbackRate!==vd.defaultPlaybackRate)set(vd.defaultPlaybackRate)});
 let tm=0;
 // мери колко филм минава за 6 секунди на телевизора; паузата, превъртането и зареждането отменят меренето
 function probe(){clearTimeout(tm);if(!onTv(vd)||vd.paused||vd.seeking||vd.playbackRate===1)return;
  const want=vd.playbackRate,c=vd.currentTime,t=performance.now();
  tm=setTimeout(()=>{if(!onTv(vd)||vd.paused||vd.ended)return;const got=(vd.currentTime-c)/((performance.now()-t)/1000);
   if(got>.8&&got<(1+want)/2){box.hidden=true;note.textContent="Телевизорът върти филма само на 1×"}},6000)}
 const back=()=>{clearTimeout(tm);if(!onTv(vd)){box.hidden=false;note.textContent="";set(savedSpeed())}};
 ["playing","seeked"].forEach(n=>vd.addEventListener(n,probe));["pause","waiting","seeking"].forEach(n=>vd.addEventListener(n,()=>clearTimeout(tm)));
 if(vd.remote&&vd.remote.addEventListener){vd.remote.addEventListener("connect",probe);vd.remote.addEventListener("disconnect",back)}
 vd.addEventListener("webkitcurrentplaybacktargetiswirelesschanged",()=>{onTv(vd)?probe():back()});
 set(savedSpeed())}
function tvButton(fr,vd){const R=vd.remote,ap=!R&&typeof vd.webkitShowPlaybackTargetPicker==="function";if(!(R&&R.prompt)&&!ap)return;
 const b=document.createElement("button");b.type="button";b.className="tvb";b.hidden=true;fr.appendChild(b);let av=false,tm=0;
 const draw=()=>{clearTimeout(tm);const on=onTv(vd);b.textContent=R&&R.state==="connecting"?"📺 Свързвам…":on?"📺 На телевизора ✓":"📺 На телевизора";b.classList.toggle("on",on);b.hidden=!(on||av)};
 const say=t=>{b.textContent=t;b.hidden=false;clearTimeout(tm);tm=setTimeout(draw,3500)};
 ["play","pause"].forEach(n=>vd.addEventListener(n,draw));
 if(ap){vd.addEventListener("webkitplaybacktargetavailabilitychanged",e=>{av=e.availability==="available";draw()});vd.addEventListener("webkitcurrentplaybacktargetiswirelesschanged",draw);b.onclick=()=>vd.webkitShowPlaybackTargetPicker();return}
 ["connecting","connect","disconnect"].forEach(n=>R.addEventListener(n,()=>{draw();if(n==="connect"&&document.fullscreenElement&&document.exitFullscreen)document.exitFullscreen().catch(()=>{})}));
 if(R.watchAvailability)R.watchAvailability(a=>{av=a;draw()}).catch(e=>{if(e&&e.name==="NotSupportedError"){av=true;draw()}});
 b.onclick=()=>R.prompt().catch(e=>{const n=e&&e.name;if(n==="NotFoundError")say("Не намирам телевизор в мрежата");else if(n!=="NotAllowedError"&&n!=="AbortError")say("Не успях да се свържа")})}
function rerenderLive(){if(LV&&LV.view==="elena")examTab()}
async function copyLink(b){const u=location.href;let ok=false;try{await navigator.clipboard.writeText(u);ok=true}catch(e){}
 if(!ok)prompt("Копирай линка:",u);else{const t=b.textContent;b.textContent="✓ Копирано";setTimeout(()=>b.textContent=t,1500)}}
window.addEventListener("message",e=>{const m=e.data||{};if(m.type==="open-steps"&&LV&&LV.views.some(x=>x[0]==="podrobno")){show("podrobno");return}if(m.type==="score"||m.type==="done"){const el=$("#score");if(!m.total){el.style.display="none";return}el.style.display="block";el.title="Нулирай резултата";el.innerHTML=(m.type==="done"?"✓ ":"")+m.right+" / "+m.total+'<span class="x">✕</span>'}});
$("#score").onclick=()=>{$("#score").style.display="none";const f=document.querySelector(".frame iframe");try{f&&f.contentWindow.postMessage({type:"reset"},"*")}catch(e){}};

/* ---------- изпит с Елена ---------- */
const SR=window.SpeechRecognition||window.webkitSpeechRecognition;
let EX=null,EXGEN=0;
function examTab(){const fr=$(".frame");
 if(!ME.child){fr.innerHTML='<div class="empty"><div style="font-size:48px">👩‍🏫</div><div>Елена изпитва само след вход, за да запише точките на правилното дете.</div><button class="btn" id="exlogin">🔑 Вход</button></div>';
  $("#exlogin").onclick=()=>{afterLogin=()=>{if(LV&&LV.view==="elena")examTab()};if(ME.loggedIn)showKids();else showLogin()};return}
 if(EX&&EX.key===LV.key&&!EX.finished){EX.gen=++EXGEN;renderExam();return}
 const t=(LV.meta.topics||[]).map(k=>({key:k,label:(LV.meta.topicLabels||{})[k]||k}));
 fr.innerHTML='<div class="empty"><div style="font-size:48px">👩‍🏫</div><div><b>'+esc(ME.child.name)+'</b>, Елена ще те изпита по „'+esc(LV.L.title)+'“.<br>Отговаряй с писане или с микрофона.</div>'+
  (t.length?'<div style="font-size:15px">Теми: '+t.map(x=>esc(x.label)).join(" · ")+'</div>':'')+'<button class="btn go" id="exgo">Започни изпита</button></div>';
 $("#exgo").onclick=()=>startExam(t)}
function startExam(topics){stopExam(true);
 EX={gen:++EXGEN,key:LV.key,title:LV.L.title,topics,msgs:[],shown:[],done:{},lang:LV.meta.lessonLanguage==="en"?"en":"bg",busy:false,audio:null,rec:null,started:Date.now(),finished:false,logged:false};
 renderExam();send(null,true)}
// drop=true: изпитът се изоставя (друг урок, друго дете, изход); иначе само спира звука/микрофона (смяна на таб)
function stopExam(drop){if(!EX)return;EXGEN++;stopAudio();stopRec();
 if(drop||EX.finished){const min=(Date.now()-EX.started)/60000;if(!EX.logged&&min>=0.15&&ME.child){EX.logged=true;api("/api/activity",{minutes:min}).catch(()=>{})}EX=null}}
function renderExam(){const fr=$(".frame");
 fr.innerHTML='<div class="ex"><div class="pills" id="pills"></div><div class="chat" id="chat"></div><div class="speaking" id="spk"></div><div class="hints" id="hints"></div>'+
  '<div class="compose"><textarea id="inp" rows="1" placeholder="Напиши отговора си… (Enter изпраща)"></textarea>'+(SR?'<button class="mic" id="mic" title="Говори">🎤</button>':'')+'<button class="btn" id="snd">Изпрати</button></div></div>';
 drawPills();drawChat();
 $("#hints").innerHTML=[["💡 Подсказка","Дай ми подсказка, моля."],["🔄 Повтори въпроса","Можеш ли да повториш въпроса?"],["🔇 Спри гласа",""]].concat(EX.topics.map(t=>["📚 "+t.label,"Задай ми въпрос за: "+t.label])).map(h=>'<button data-m="'+esc(h[1])+'">'+esc(h[0])+'</button>').join("");
 $("#hints").onclick=e=>{const b=e.target.closest("button");if(!b)return;if(!b.dataset.m){stopAudio();return}if(!EX.busy){stopRec();stopAudio();send(b.dataset.m)}};
 const inp=$("#inp");inp.oninput=()=>{inp.style.height="auto";inp.style.height=Math.min(inp.scrollHeight,160)+"px"};
 inp.onkeydown=e=>{if(e.key==="Enter"&&!e.shiftKey){e.preventDefault();submit()}};
 $("#snd").onclick=submit;if(SR)$("#mic").onclick=toggleRec;setBusy(EX.busy);inp.focus()}
function drawPills(){const p=$("#pills");if(!p)return;const n=EX.topics.filter(t=>EX.done[t.key]==="done").length;
 p.innerHTML=EX.topics.map(t=>{const s=EX.done[t.key];return '<span class="pill '+(s||"")+'">'+(s==="done"?"✓ ":s==="partial"?"½ ":"")+esc(t.label)+'</span>'}).join("")+
  '<button class="btn '+(EX.topics.length&&n===EX.topics.length?"go":"ghost")+' fin" id="fin">'+(EX.topics.length?"Приключих ("+n+"/"+EX.topics.length+")":"Приключих")+'</button>';
 $("#fin").onclick=finish}
function drawChat(){const c=$("#chat");if(!c)return;c.innerHTML=EX.shown.map(m=>'<div class="msg '+m.r+'">'+(m.r==="ai"?"<b>Елена</b>":"")+esc(m.t)+'</div>').join("")+(EX.busy?'<div class="typing">Елена мисли…</div>':'');c.scrollTop=c.scrollHeight}
function setBusy(b){EX.busy=b;const s=$("#snd");if(s)s.disabled=b;drawChat()}
function submit(){const inp=$("#inp");const t=(inp.value||"").trim();if(!t||EX.busy)return;stopRec();stopAudio();inp.value="";inp.style.height="auto";send(t)}
async function send(text,first){const ex=EX;
 const prev=ex.msgs;
 const toSend=first?[{role:"user",content:"Не ме поздравявай — поздравът вече е изговорен отделно. Задай директно първия си въпрос по днешния урок, без встъпителни думи."}]:prev.concat([{role:"user",content:text}]);
 if(!first)ex.shown.push({r:"me",t:text});
 setBusy(true);
 try{const mastered=Object.keys(ex.done).filter(k=>ex.done[k]==="done");
  const d=await api("/api/chat",{lessonKey:ex.key,messages:toSend,topics:ex.topics,mastered});
  if(d.expectedAnswerLang==="en"||d.expectedAnswerLang==="bg")ex.lang=d.expectedAnswerLang;
  ex.msgs=toSend.concat([{role:"assistant",content:d.text||""}]);
  const greet=first?"Здравей, скъп"+(ME.child&&ME.child.gender==="female"?"а":"")+" "+(ME.child?ME.child.name:"")+"!":"";
  ex.shown.push({r:"ai",t:(greet?greet+" ":"")+(d.text||"")});
  const ev=d.evaluation;if(ev&&ev.topic){const c=ex.done[ev.topic];let n=c;if(ev.verdict==="correct")n="done";else if(ev.verdict==="partial"&&c!=="done")n="partial";if(n)ex.done[ev.topic]=n}
  ex.busy=false;if(ex!==EX)return;setBusy(false);drawPills();
  const g=ex.gen;const clips=[];if(greet){try{const a=await api("/api/tts",{text:greet});if(a.audio)clips.push(a.audio)}catch(e){}}
  (d.audioChunks||[]).forEach(a=>clips.push(a));
  if(ex===EX&&g===EXGEN)await playAll(clips,g)}
 catch(e){ex.busy=false;if(!first)ex.shown.pop();if(ex!==EX)return;ex.shown.push({r:"err",t:"Грешка: "+e.message+" Опитай пак."});
  if(!first){const inp=$("#inp");if(inp&&!inp.value)inp.value=text}setBusy(false)}}
async function playAll(clips,g){const spk=$("#spk");for(const b64 of clips){if(g!==EXGEN)return;if(spk)spk.textContent="🔊 Елена говори…";
  await new Promise(res=>{const a=new Audio("data:audio/wav;base64,"+b64);if(EX)EX.audio=a;let done=false;const fin=()=>{if(!done){done=true;res()}};a.onended=fin;a.onerror=fin;a.onpause=fin;a.play().catch(fin)})}
 if(spk&&g===EXGEN)spk.textContent=""}
function stopAudio(){if(EX&&EX.audio){try{EX.audio.pause()}catch(e){}EX.audio=null}const s=$("#spk");if(s)s.textContent=""}
function toggleRec(){if(EX.rec){stopRec();return}stopAudio();
 const r=new SR();r.lang=EX.lang==="en"?"en-US":"bg-BG";r.continuous=true;r.interimResults=true;
 const inp=$("#inp");const base=inp.value?inp.value.trim()+" ":"";
 r.onresult=e=>{let fin="",tmp="";for(let i=0;i<e.results.length;i++){const t=e.results[i][0].transcript;if(e.results[i].isFinal)fin+=t+" ";else tmp+=t}inp.value=(base+fin+tmp).trim();inp.oninput()};
 r.onend=()=>{if(EX&&EX.rec===r){EX.rec=null;const m=$("#mic");if(m)m.classList.remove("rec")}};
 r.onerror=e=>{if(e.error==="not-allowed"||e.error==="service-not-allowed")alert("Браузърът не позволи микрофона. Разреши го от иконката до адреса и опитай пак.")};
 try{r.start();EX.rec=r;$("#mic").classList.add("rec")}catch(e){}}
function stopRec(){if(EX&&EX.rec){const r=EX.rec;EX.rec=null;try{r.stop()}catch(e){}}const m=$("#mic");if(m)m.classList.remove("rec")}
async function finish(){if(!EX||EX.busy)return;const total=EX.topics.length,covered=EX.topics.filter(t=>EX.done[t.key]==="done").length;
 if(!covered){if(!confirm("Още няма овладени теми, а точки има само за тях. Да изляза ли без точки?"))return;EX.finished=true;stopExam(true);examTab();return}
 const complete=covered===total;
 if(!confirm(complete?"Всички теми са овладени! Урокът ще се отбележи като минат.":"Овладени теми: "+covered+" от "+total+". Точки получаваш само за тях, а урокът се брои за минат, когато овладееш всички. Приключваш ли?"))return;
 stopAudio();stopRec();const ex=EX;
 try{const s=SUBJ[subjOf(group)]||["",""];const r=await api("/api/award",{lessonKey:ex.key,subject:s[1],lessonTitle:ex.title,topicsTotal:total,topicsCovered:covered});
  if(complete){PASSED.add(ex.key);markPassed()}loadPts();
  const extras=[];if(r.is_jackpot)extras.push("🎰 ДЖАКПОТ — двойни точки!");if(r.same_day_bonus>0)extras.push("🔁 +"+r.same_day_bonus+" за връщане пак днес");if(r.current_streak>1)extras.push("серия: "+r.current_streak+" дни");
  ex.finished=true;stopExam(true);
  $(".frame").innerHTML='<div class="result"><div style="font-size:48px">'+(complete?"🎉":"👍")+'</div><div class="big">+'+(r.points||0)+' точки</div><p>'+covered+" "+(covered===1?"овладяна тема":"овладени теми")+(extras.length?"<br>"+extras.join(" · "):"")+'</p><button class="btn ghost" id="again">Нов изпит</button></div>';
  $("#again").onclick=examTab}
 catch(e){alert("Точките не се записаха: "+e.message)}}
window.addEventListener("pagehide",()=>{if(EX&&!EX.logged&&ME.child){const min=(Date.now()-EX.started)/60000;if(min>=0.15){EX.logged=true;navigator.sendBeacon("/api/activity",new Blob([JSON.stringify({minutes:min})],{type:"application/json"}))}}});
init();
</script></body></html>`;

// ---------------- сървър ----------------
const BACKEND = "https://school-simulator-backend.onrender.com";
const COOKIE = "uchko_s";
const SESSION_DAYS = 30;
const enc = new TextEncoder();

const json = (o, status = 200, extra = {}) =>
  new Response(JSON.stringify(o), { status, headers: { "content-type": "application/json; charset=utf-8", ...extra } });
const fail = (msg, status = 400) => json({ error: msg }, status);

function b64url(bytes) {
  let s = "";
  for (const b of bytes) s += String.fromCharCode(b);
  return btoa(s).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
}
function unb64url(s) {
  s = s.replace(/-/g, "+").replace(/_/g, "/");
  const bin = atob(s + "===".slice((s.length + 3) % 4));
  return Uint8Array.from(bin, (c) => c.charCodeAt(0));
}
async function hmac(secret, data) {
  const key = await crypto.subtle.importKey("raw", enc.encode(secret), { name: "HMAC", hash: "SHA-256" }, false, ["sign"]);
  return b64url(new Uint8Array(await crypto.subtle.sign("HMAC", key, enc.encode(data))));
}
async function pbkdf2(password, salt) {
  const key = await crypto.subtle.importKey("raw", enc.encode(password), "PBKDF2", false, ["deriveBits"]);
  const bits = await crypto.subtle.deriveBits({ name: "PBKDF2", salt, iterations: 100000, hash: "SHA-256" }, key, 256);
  return b64url(new Uint8Array(bits));
}
function safeEq(a, b) {
  if (a.length !== b.length) return false;
  let r = 0;
  for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i);
  return r === 0;
}

async function readSession(req, env) {
  const m = (req.headers.get("cookie") || "").match(new RegExp(COOKIE + "=([^;]+)"));
  if (!m) return null;
  const [body, sig] = m[1].split(".");
  if (!body || !sig || !safeEq(sig, await hmac(env.SESSION_SECRET, body))) return null;
  try {
    const s = JSON.parse(new TextDecoder().decode(unb64url(body)));
    return s.exp > Date.now() ? s : null;
  } catch (e) {
    return null;
  }
}
async function sessionCookie(s, env) {
  const body = b64url(enc.encode(JSON.stringify({ ...s, exp: Date.now() + SESSION_DAYS * 864e5 })));
  return `${COOKIE}=${body}.${await hmac(env.SESSION_SECRET, body)}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${SESSION_DAYS * 86400}`;
}
const clearCookie = `${COOKIE}=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0`;

async function backend(path, opts = {}) {
  const r = await fetch(BACKEND + path, {
    method: opts.method || "GET",
    headers: { "content-type": "application/json" },
    body: opts.body ? JSON.stringify(opts.body) : undefined,
  });
  let d = null;
  try { d = await r.json(); } catch (e) {}
  return { ok: r.ok, status: r.status, data: d };
}
const childView = (c) => ({ id: c.id, name: c.name, gender: c.gender, grade: String(c.grade || "") });

async function allowedKeys(env) {
  const idx = await env.LESSONS.get("index", "json");
  const keys = new Set();
  for (const g of Object.values(idx || {})) for (const l of g.lessons || []) keys.add(l.kvKey);
  return { idx, keys };
}

async function elena(env, payload) {
  const r = await env.ELENA.fetch("https://elena/", {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify(payload),
  });
  return new Response(r.body, { status: r.status, headers: { "content-type": "application/json; charset=utf-8" } });
}

/* ---------- Писалище: проверка на отговор на литературен въпрос ---------- */
const OLV_MODEL = "claude-sonnet-5-5";
const OLV_RULES = `Ти си учителка по български език и литература, която помага на ученик (7. клас) да напише САМ отговор на литературен въпрос (ОЛВ).
ЖЕЛЕЗНО ПРАВИЛО: никога не пишеш изречения, които ученикът може да препише в отговора си — нито теза, нито аргумент, нито извод, нито "например можеш да напишеш…". Насочваш само с въпроси и посочваш мястото в текста. Поправките на правописа (дума → правилна дума) са позволени.
Говориш на "ти", кратко (до 2 изречения), топло, но честно — не хвалиш слабо написано. Пишеш на книжовен български.
Аргумент = факт от текста + тълкуване ("това показва, че…"). Преразказ без тълкуване не е аргумент. Теза = пряк отговор на въпроса в 1–2 изречения. Извод = обобщение на главната мисъл и позицията на автора, без да повтаря тезата дума по дума.
Проверявай фактите спрямо дадения откъс И ключовите факти (и двете са верни; фактите от други глави, посочени там, също са верни). Ако ученикът твърди нещо, което го няма или противоречи на текста, посочи го във fact_errors (цитирай неговите думи и кажи накратко какво да провери — без да даваш готовото изречение). Цитатите от творбата ученикът може да пише по стария правопис.
В "spelling" слагай само истински грешки: една дума → правилната дума, без коментари; ако няма грешки – празен списък.
Отговаряш САМО с валиден JSON, без друг текст.`;

function olvContext(L, olv) {
  return `ТВОРБА: ${olv.work || ""}\nЛИТЕРАТУРЕН ВЪПРОС: ${olv.question}\nСХЕМА (опори на учителя):\n${olv.steps.map((s, i) => `${i + 1}. ${s.title}: ${s.opora}`).join("\n")}\n\nКЛЮЧОВИ ФАКТИ ЗА ПРОВЕРКА (за теб, не ги давай готови):\n${olv.key || ""}\n\nТЕКСТ НА ТВОРБАТА (откъс):\n${olv.source || ""}`;
}

async function claudeJson(env, system, user, maxTokens) {
  const r = await fetch("https://api.anthropic.com/v1/messages", {
    method: "POST",
    headers: { "x-api-key": env.ANTHROPIC_API_KEY, "anthropic-version": "2023-06-01", "content-type": "application/json" },
    body: JSON.stringify({ model: OLV_MODEL, max_tokens: maxTokens, thinking: { type: "between_tools" }, system, messages: [{ role: "user", content: user }] }),
  });
  if (!r.ok) throw new Error("AI не отговаря (" + r.status + ")");
  const d = await r.json();
  const t = (d.content || []).map((c) => c.text || "").join("");
  const m = t.match(/\{[\s\S]*\}/);
  if (!m) throw new Error("AI върна неразбираем отговор");
  return JSON.parse(m[0]);
}

async function handleOlv(body, env) {
  const { keys } = await allowedKeys(env);
  if (!keys.has(body.lessonKey)) return fail("Няма такъв урок.", 404);
  const L = await env.LESSONS.get(body.lessonKey, "json");
  const olv = L && L.olv;
  if (!olv || !Array.isArray(olv.steps)) return fail("Този урок няма Писалище.", 404);
  if (!env.ANTHROPIC_API_KEY) return fail("Писалището не е настроено.", 500);
  const ctx = olvContext(L, olv);
  const clip = (s, n) => String(s || "").slice(0, n);
  const before = (Array.isArray(body.before) ? body.before : []).slice(0, 5).map((b) => `${clip(b.title, 40)}: ${clip(b.text, 1500)}`).join("\n");
  const mode = body.mode;
  if (mode === "step" || mode === "hint") {
    const i = parseInt(body.step, 10);
    const st = olv.steps[i];
    if (!st) return fail("Няма такава стъпка.");
    const text = clip(body.text, 2500);
    if (mode === "step") {
      if (text.trim().length < 10) return fail("Напиши поне едно изречение.");
      const out = await claudeJson(env, OLV_RULES,
        `${ctx}\n\nВЕЧЕ НАПИСАНО ОТ УЧЕНИКА (предишни стъпки):\n${before || "(нищо)"}\n\nПРОВЕРИ СТЪПКА ${i + 1} „${st.title}“ (${st.opora}).\nКритерий за тази стъпка: ${st.check || ""}\nТЕКСТ НА УЧЕНИКА:\n"""${text}"""\n\nВърни JSON: {"status":"ok"|"almost"|"no","feedback":"до 2 изречения: какво е добре и какво липсва — с въпрос, без готово изречение","fact_errors":[{"quote":"думи на ученика","why":"какво да провери"}],"spelling":[{"wrong":"дума","right":"дума"}]}`,
        1200);
      return json({ status: ["ok", "almost", "no"].includes(out.status) ? out.status : "almost", feedback: clip(out.feedback, 500), fact_errors: (out.fact_errors || []).slice(0, 4), spelling: (out.spelling || []).slice(0, 10) });
    }
    const level = Math.max(1, Math.min(3, parseInt(body.level, 10) || 1));
    const lv = { 1: "ниво 1: един насочващ въпрос към същината на стъпката", 2: "ниво 2: насочи към конкретна сцена/детайл в текста, който да използва (назови мястото, без да пишеш изречението вместо него)", 3: "ниво 3: покажи само УСТРОЙСТВОТО на такава стъпка с пример на СЪВСЕМ ДРУГА тема (напр. за спорт, природа или училище) – примерът НЕ бива да е за забравен/унизен/ранен герой, загуба на слава, война или служба, за да не може да се препише. После кажи с една дума какво да потърси в тази творба" }[level];
    const out = await claudeJson(env, OLV_RULES,
      `${ctx}\n\nВЕЧЕ НАПИСАНО ОТ УЧЕНИКА:\n${before || "(нищо)"}\n\nСТЪПКА ${i + 1} „${st.title}“ (${st.opora}). Текущ текст на ученика за тази стъпка: """${text || "(празно)"}"""\nДай подсказка, ${lv}. До 2 изречения.\nВърни JSON: {"hint":"..."}`,
      800);
    return json({ hint: clip(out.hint, 500) });
  }
  if (mode === "mirror") {
    const parts = (Array.isArray(body.parts) ? body.parts : []).slice(0, 6).map((p) => `[${clip(p.title, 40)}]\n${clip(p.text, 2500)}`).join("\n\n");
    if (!parts.trim()) return fail("Няма текст.");
    const out = await claudeJson(env, OLV_RULES,
      `${ctx}\n\nЦЕЛИЯТ ОТГОВОР НА УЧЕНИКА (по части):\n${parts}\n\nРаздели отговора на изречения (точно с думите на ученика, по ред) и определи вида на всяко: "teza" | "argument" (факт + тълкуване) | "prerazkaz" (факт/събитие без тълкуване) | "izvod" | "drugo". Ако фактът е в едно изречение, а тълкуването му – в следващото, маркирай и двете като "argument". Оцени: teza 0–2, argumenti 0–3, izvod 0–2, ezik 0–3 (език, правопис, пунктуация). Обобщи в 2 изречения какво е най-силното и кое първо да поправи (без готов текст).\nВърни JSON: {"sentences":[{"text":"...","type":"...","note":"до 8 думи по желание"}],"scores":{"teza":0,"argumenti":0,"izvod":0,"ezik":0},"spelling":[{"wrong":"...","right":"..."}],"summary":"..."}`,
      3500);
    return json({ sentences: (out.sentences || []).slice(0, 40), scores: out.scores || {}, spelling: (out.spelling || []).slice(0, 15), summary: clip(out.summary, 600) });
  }
  return fail("Непознат режим.");
}

const PISAL = "<!doctype html><html lang=\"bg\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">\n<title>Писалище</title>\n<style>\n:root{--ink:#1d2433;--muted:#6b7280;--line:#e6dfd2;--paper:#faf6ef;--card:#fff;--acc:#B9531F;--ok:#1f7a3a;--mid:#b7791f;--bad:#c0392b;--blue:#2563C9}\n*{box-sizing:border-box}body{margin:0;background:var(--paper);color:var(--ink);font:16px/1.5 \"Nunito\",\"Segoe UI\",system-ui,sans-serif}\n.wrap{max-width:900px;margin:0 auto;padding:18px 16px 60px}\n.q{background:var(--card);border-left:6px solid var(--acc);border-radius:12px;padding:14px 18px;box-shadow:0 2px 6px rgba(0,0,0,.05)}\n.q .lab{font-size:12px;font-weight:800;letter-spacing:.06em;color:var(--acc)}\n.q .txt{font-weight:800;font-size:18px;margin-top:4px}\n.how{color:var(--muted);font-size:14px;margin:10px 2px 0}\n.step{background:var(--card);border-radius:12px;padding:14px 16px;margin-top:14px;box-shadow:0 2px 6px rgba(0,0,0,.05);border:2px solid transparent}\n.step.ok{border-color:#bfe3c9}.step.almost{border-color:#f0d9a8}.step.no{border-color:#f2c4bf}\n.step h3{margin:0;font-size:17px;display:flex;align-items:center;gap:8px}\n.chip{font-size:12px;font-weight:800;padding:2px 8px;border-radius:99px;background:#eee;color:var(--muted)}\n.chip.ok{background:#e3f3e7;color:var(--ok)}.chip.almost{background:#fbf0d9;color:var(--mid)}.chip.no{background:#fbe3e0;color:var(--bad)}\n.opora{color:var(--muted);font-size:14px;margin:6px 0 8px}\ntextarea{width:100%;min-height:90px;border:1px solid var(--line);border-radius:10px;padding:10px 12px;font:inherit;resize:vertical;background:#fffdf9}\ntextarea:focus{outline:2px solid #f3c9b3;border-color:#f3c9b3}\n.row{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px;align-items:center}\nbutton{font:inherit;font-weight:800;border:0;border-radius:10px;padding:8px 14px;cursor:pointer}\n.b1{background:var(--acc);color:#fff}.b2{background:#f1ebe1;color:var(--ink)}.b3{background:var(--blue);color:#fff}\nbutton:disabled{opacity:.5;cursor:default}\n.cnt{color:var(--muted);font-size:13px;margin-left:auto}\n.fb{margin-top:10px;padding:10px 12px;border-radius:10px;background:#f6f3ee;font-size:15px}\n.fb .h{font-weight:800}.fb ul{margin:6px 0 0 18px;padding:0}.fb li{margin:2px 0}\n.hint{margin-top:8px;padding:8px 12px;border-radius:10px;background:#eef4ff;font-size:15px}\n.mirror{background:var(--card);border-radius:12px;padding:16px;margin-top:18px;box-shadow:0 2px 6px rgba(0,0,0,.05)}\n.mirror .s{padding:1px 3px;border-radius:4px}\n.t-teza{background:#dbe8ff}.t-argument{background:#d9f0de}.t-prerazkaz{background:#fbeac2}.t-izvod{background:#e9ddf7}.t-drugo{background:#eee}\n.leg{display:flex;gap:10px;flex-wrap:wrap;font-size:13px;margin:8px 0}.leg span{padding:1px 8px;border-radius:6px}\n.sc{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:8px;margin-top:10px}\n.sc div{background:#f6f3ee;border-radius:10px;padding:8px 10px;font-size:14px}.sc b{font-size:20px}\n.sp{color:var(--bad);text-decoration:line-through}.spr{color:var(--ok);font-weight:800}\n.wait{color:var(--muted);font-style:italic}\n.err{color:var(--bad);font-weight:700}\n</style></head><body><div class=\"wrap\">\n<div class=\"q\"><div class=\"lab\">ЛИТЕРАТУРЕН ВЪПРОС</div><div class=\"txt\" id=\"qt\"></div></div>\n<div class=\"how\">Пишеш ти, стъпка по стъпка. Учко проверява всяка стъпка и подсказва с въпроси — няма да напише отговора вместо теб.</div>\n<div id=\"steps\"></div>\n<div class=\"row\" style=\"margin-top:16px\"><button class=\"b3\" id=\"mirrorBtn\">🪞 Огледало на целия отговор</button><button class=\"b2\" id=\"clearBtn\">Изчисти всичко</button></div>\n<div id=\"mirror\"></div>\n</div>\n<script id=\"olv\" type=\"application/json\">__OLV__</script>\n<script>\nconst KEY=__KEY__;const O=JSON.parse(document.getElementById(\"olv\").textContent);\nconst $=s=>document.querySelector(s);const esc=s=>String(s==null?\"\":s).replace(/[&<>\"]/g,c=>({\"&\":\"&amp;\",\"<\":\"&lt;\",\">\":\"&gt;\",'\"':\"&quot;\"}[c]));\nconst LS=\"pisal-\"+KEY;let S={};try{S=JSON.parse(localStorage.getItem(LS)||\"{}\")}catch(e){}\nfunction save(){try{localStorage.setItem(LS,JSON.stringify(S))}catch(e){}}\n$(\"#qt\").textContent=O.question;\nconst ST=O.steps;S.txt=S.txt||{};S.st=S.st||{};S.lvl=S.lvl||{};\n$(\"#steps\").innerHTML=ST.map((s,i)=>'<div class=\"step\" id=\"st'+i+'\"><h3>'+(i+1)+'. '+esc(s.title)+' <span class=\"chip\" id=\"ch'+i+'\">не е проверено</span></h3><div class=\"opora\">'+esc(s.opora)+'</div>'+\n '<textarea id=\"ta'+i+'\" placeholder=\"Пиши тук…\"></textarea><div class=\"row\"><button class=\"b1\" data-a=\"check\" data-i=\"'+i+'\">Провери</button><button class=\"b2\" data-a=\"hint\" data-i=\"'+i+'\">💡 Подсказка</button><span class=\"cnt\" id=\"cn'+i+'\"></span></div><div id=\"fb'+i+'\"></div><div id=\"hn'+i+'\"></div></div>').join(\"\");\nST.forEach((s,i)=>{const ta=$(\"#ta\"+i);ta.value=S.txt[i]||\"\";upd(i);ta.addEventListener(\"input\",()=>{S.txt[i]=ta.value;save();upd(i)});if(S.st[i])chip(i,S.st[i].status,S.st[i])});\nfunction sentences(t){return (t.match(/[^.!?…]+[.!?…]+|[^.!?…]+$/g)||[]).filter(x=>x.trim().length>2).length}\nfunction upd(i){const t=$(\"#ta\"+i).value.trim();$(\"#cn\"+i).textContent=t?sentences(t)+\" изр. · \"+t.split(/\\s+/).length+\" думи\":\"\"}\nconst LAB={ok:\"✓ добре\",almost:\"½ почти\",no:\"✗ поправи\"};\nfunction chip(i,st,d){const c=$(\"#ch\"+i);c.className=\"chip \"+(st||\"\");c.textContent=LAB[st]||\"не е проверено\";$(\"#st\"+i).className=\"step \"+(st||\"\");if(d)$(\"#fb\"+i).innerHTML=fbHtml(d)}\nfunction fbHtml(d){let h='<div class=\"fb\"><div class=\"h\">'+esc(d.feedback||\"\")+'</div>';\n const fe=d.fact_errors||[];if(fe.length)h+='<div style=\"margin-top:6px\"><b>Провери в текста:</b><ul>'+fe.map(x=>'<li>„'+esc(x.quote)+'“ — '+esc(x.why)+'</li>').join(\"\")+'</ul></div>';\n const sp=d.spelling||[];if(sp.length)h+='<div style=\"margin-top:6px\"><b>Правопис:</b> '+sp.map(x=>'<span class=\"sp\">'+esc(x.wrong)+'</span> → <span class=\"spr\">'+esc(x.right)+'</span>').join(\", \")+'</div>';\n return h+'</div>'}\nasync function api(body){const r=await fetch(\"/api/olv\",{method:\"POST\",headers:{\"content-type\":\"application/json\"},body:JSON.stringify(Object.assign({lessonKey:KEY},body))});\n const d=await r.json().catch(()=>({}));if(!r.ok)throw new Error(d.error||d.detail||(\"Грешка \"+r.status));return d}\nfunction others(i){return ST.map((s,j)=>j<i?{title:s.title,text:(S.txt[j]||\"\").trim()}:null).filter(x=>x&&x.text)}\n$(\"#steps\").onclick=async e=>{const b=e.target.closest(\"button\");if(!b)return;const i=+b.dataset.i;const t=$(\"#ta\"+i).value.trim();\n if(b.dataset.a===\"check\"){if(t.length<10){$(\"#fb\"+i).innerHTML='<div class=\"fb\">Първо напиши нещо — поне едно цяло изречение.</div>';return}\n  b.disabled=true;$(\"#fb\"+i).innerHTML='<div class=\"fb wait\">Учко чете…</div>';\n  try{const d=await api({mode:\"step\",step:i,text:t,before:others(i)});S.st[i]=d;save();chip(i,d.status,d)}catch(err){$(\"#fb\"+i).innerHTML='<div class=\"fb err\">'+esc(err.message)+'</div>'}b.disabled=false}\n if(b.dataset.a===\"hint\"){const lv=Math.min(3,(S.lvl[i]||0)+1);b.disabled=true;$(\"#hn\"+i).innerHTML='<div class=\"hint wait\">Мисля за подсказка…</div>';\n  try{const d=await api({mode:\"hint\",step:i,text:t,level:lv,before:others(i)});S.lvl[i]=lv;save();$(\"#hn\"+i).innerHTML='<div class=\"hint\"><b>Подсказка '+lv+'/3:</b> '+esc(d.hint)+'</div>'}catch(err){$(\"#hn\"+i).innerHTML='<div class=\"hint err\">'+esc(err.message)+'</div>'}b.disabled=false}};\nconst TL={teza:\"теза\",argument:\"аргумент\",prerazkaz:\"преразказ\",izvod:\"извод\",drugo:\"друго\"};\n$(\"#mirrorBtn\").onclick=async()=>{const parts=ST.map((s,j)=>({title:s.title,text:(S.txt[j]||\"\").trim()})).filter(x=>x.text);\n if(!parts.length){$(\"#mirror\").innerHTML='<div class=\"mirror\">Още няма какво да покажа — напиши поне една стъпка.</div>';return}\n const b=$(\"#mirrorBtn\");b.disabled=true;$(\"#mirror\").innerHTML='<div class=\"mirror wait\">Учко чете целия отговор…</div>';\n try{const d=await api({mode:\"mirror\",parts});\n  let h='<div class=\"mirror\"><h3 style=\"margin:0\">🪞 Огледало</h3><div class=\"leg\">'+Object.entries(TL).map(([k,v])=>'<span class=\"t-'+k+'\">'+v+'</span>').join(\"\")+'</div><div>'+\n   (d.sentences||[]).map(s=>'<span class=\"s t-'+esc(TL[s.type]?s.type:\"drugo\")+'\" title=\"'+esc(TL[s.type]||\"\")+(s.note?': '+esc(s.note):\"\")+'\">'+esc(s.text)+'</span>').join(\" \")+'</div>';\n  const sc=d.scores||{};h+='<div class=\"sc\">'+[[\"teza\",\"Теза\",2],[\"argumenti\",\"Аргументи\",3],[\"izvod\",\"Извод\",2],[\"ezik\",\"Език и правопис\",3]].map(([k,l,m])=>'<div>'+l+'<br><b>'+(sc[k]==null?\"–\":sc[k])+'</b> / '+m+'</div>').join(\"\")+'</div>';\n  const sp=d.spelling||[];if(sp.length)h+='<div style=\"margin-top:10px\"><b>Правопис:</b> '+sp.map(x=>'<span class=\"sp\">'+esc(x.wrong)+'</span> → <span class=\"spr\">'+esc(x.right)+'</span>').join(\", \")+'</div>';\n  h+='<div class=\"fb\" style=\"margin-top:10px\">'+esc(d.summary||\"\")+'</div></div>';$(\"#mirror\").innerHTML=h}catch(err){$(\"#mirror\").innerHTML='<div class=\"mirror err\">'+esc(err.message)+'</div>'}b.disabled=false};\n$(\"#clearBtn\").onclick=()=>{if(!confirm(\"Да изтрия ли всичко написано?\"))return;S={txt:{},st:{},lvl:{}};save();location.reload()};\n</script></body></html>\n";

/* ---------- сигнали за грешки ----------
   KV: report-<дата>-<случайно> → { id, at, status: "new"|"fixed"|"rejected", lessonKey, title, group, view, video, sec, kind, wrong, right, source }.
   Без име, семеен код и адрес. За лимита се пази само хеш на адреса, 1 час. Сайтът не показва сигналите никъде. */
const REPORT_FIELDS = {
  accent: { wrong: 300 }, spelling: { wrong: 300 },
  fact: { wrong: 600, right: 600, source: 300 }, interp: { wrong: 600, right: 600, source: 300 },
  picture: { wrong: 600 }, other: { wrong: 600 },
};
const REPORTS_PER_HOUR = 5, REPORTS_PER_DAY = 200;
async function handleReport(body, req, env) {
  if (body.website) return json({ ok: true }); // скритото поле го попълват само ботове
  const spec = Object.hasOwn(REPORT_FIELDS, String(body.kind)) ? REPORT_FIELDS[body.kind] : null;
  if (!spec) return fail("Избери какъв е проблемът.");
  const f = {};
  for (const [k, max] of Object.entries(spec)) f[k] = String(body[k] || "").trim().slice(0, max);
  if (f.wrong.length < 3 || ("right" in f && f.right.length < 3)) return fail("Обясни каква е грешката.");
  const { idx } = await allowedKeys(env);
  let group = null, les = null;
  for (const [g, v] of Object.entries(idx || {})) { const l = (v.lessons || []).find((x) => x.kvKey === body.lessonKey); if (l) { group = g; les = l; break; } }
  if (!les) return fail("Няма такъв урок.", 404);
  const now = new Date().toISOString();
  const ipKey = "reportlim-" + (await hmac(env.SESSION_SECRET, "report|" + (req.headers.get("cf-connecting-ip") || ""))).slice(0, 24);
  const dayKey = "reportlim-day-" + now.slice(0, 10);
  const [n, d] = (await Promise.all([env.LESSONS.get(ipKey), env.LESSONS.get(dayKey)])).map((x) => parseInt(x || "0", 10));
  if (n >= REPORTS_PER_HOUR) return fail("Изпрати вече няколко сигнала. Опитай пак след час.", 429);
  if (d >= REPORTS_PER_DAY) return fail("Днес получихме много сигнали. Опитай пак утре.", 429);
  const view = ["ozhivi", "filmche", "podrobno", "pishtov", "opit", "pisalishte", "pesen", "elena"].includes(body.view) ? body.view : "";
  const t = view === "filmche" && String(body.time || "").trim().match(/^([0-9]{1,2})[:.,]([0-9]{1,2})$/);
  const id = "report-" + now.replace(/[^0-9]/g, "").slice(0, 14) + "-" + b64url(crypto.getRandomValues(new Uint8Array(6)));
  await env.LESSONS.put(id, JSON.stringify({ id, at: now, status: "new", lessonKey: les.kvKey, title: les.title, group, view, video: view === "filmche" ? les.video || "" : "", sec: t ? +t[1] * 60 + +t[2] : null, kind: body.kind, ...f }));
  await Promise.all([env.LESSONS.put(ipKey, String(n + 1), { expirationTtl: 3600 }), env.LESSONS.put(dayKey, String(d + 1), { expirationTtl: 172800 })]).catch(() => {});
  return json({ ok: true });
}

async function handleApi(p, req, env) {
  if (p === "/api/report" && (req.method !== "POST" || +(req.headers.get("content-length") || 0) > 20000)) return fail("Невалидна заявка.", 400);
  const body = req.method === "POST" ? await req.json().catch(() => ({})) : {};
  if (p === "/api/report") return handleReport(body || {}, req, env);
  const s = await readSession(req, env);

  if (p === "/api/login") {
    const code = String(body.code || "").trim().toUpperCase();
    const pw = String(body.password || "");
    if (!code || !pw) return fail("Попълни семейния код и паролата.");
    const failKey = "webauth-fail-" + code;
    const fails = parseInt((await env.LESSONS.get(failKey)) || "0", 10);
    if (fails >= 10) return fail("Твърде много грешни опити. Опитай пак след 15 минути.", 429);
    const fam = await backend("/families/join", { method: "POST", body: { code } });
    if (!fam.ok) {
      if (fam.status !== 404) return fail("Сървърът не отговаря. Опитай пак след минута.", 502);
      await env.LESSONS.put(failKey, String(fails + 1), { expirationTtl: 900 });
      return fail("Няма семейство с този код.", 401);
    }
    const authKey = "webauth-" + code;
    const rec = await env.LESSONS.get(authKey, "json");
    let created = false;
    if (!rec) {
      if (pw.length < 6) return fail("Първи вход: избери парола с поне 6 знака.");
      const salt = crypto.getRandomValues(new Uint8Array(16));
      await env.LESSONS.put(authKey, JSON.stringify({ salt: b64url(salt), hash: await pbkdf2(pw, salt), family_id: fam.data.family_id, created_at: new Date().toISOString() }));
      created = true;
    } else if (!safeEq(await pbkdf2(pw, unb64url(rec.salt)), rec.hash)) {
      await env.LESSONS.put(failKey, String(fails + 1), { expirationTtl: 900 });
      return fail("Грешна парола.", 401);
    }
    return json(
      { loggedIn: true, created, child: null, children: (fam.data.children || []).map(childView) },
      200,
      { "set-cookie": await sessionCookie({ fid: fam.data.family_id, code }, env) }
    );
  }
  if (p === "/api/logout") return json({ loggedIn: false }, 200, { "set-cookie": clearCookie });

  if (!s) return p === "/api/me" ? json({ loggedIn: false }) : fail("Трябва вход.", 401);

  if (p === "/api/me") {
    const r = await backend(`/families/${s.fid}/children`);
    return json({ loggedIn: true, parent: !!s.parent && !s.child, child: s.child || null, children: r.ok ? r.data.map(childView) : [] });
  }
  if (p === "/api/child") {
    const r = await backend(`/families/${s.fid}/children`);
    if (!r.ok) return fail("Сървърът не отговаря. Опитай пак след минута.", 502);
    const c = r.data.find((x) => x.id === body.childId);
    if (!c) return fail("Няма такова дете в семейството.", 404);
    const child = childView(c);
    return json({ loggedIn: true, child, children: r.data.map(childView) }, 200, {
      "set-cookie": await sessionCookie({ fid: s.fid, code: s.code, child }, env),
    });
  }

  if (p === "/api/parent-mode") {
    const r = await backend(`/families/${s.fid}/children`);
    if (!r.ok) return fail("Сървърът не отговаря. Опитай пак след минута.", 502);
    return json({ loggedIn: true, parent: true, child: null, children: r.data.map(childView) }, 200, {
      "set-cookie": await sessionCookie({ fid: s.fid, code: s.code, parent: true }, env),
    });
  }
  if (p.startsWith("/api/parent/")) {
    if (!s.parent || s.child) return fail("Само за родител.", 403);
    const r = await backend(`/families/${s.fid}/children`);
    if (!r.ok) return fail("Сървърът не отговаря. Опитай пак след минута.", 502);
    if (p === "/api/parent/overview") {
      const children = await Promise.all(r.data.map(async (k) => {
        const [w, pr, act, pts, rw] = await Promise.all([
          backend(`/children/${k.id}/wallet`),
          backend(`/children/${k.id}/progress`),
          backend(`/children/${k.id}/activity/today`),
          backend(`/children/${k.id}/points`),
          backend(`/children/${k.id}/rewards`),
        ]);
        return {
          ...childView(k),
          wallet: (w.ok && w.data) || {},
          passed: ((pr.ok && pr.data && pr.data.completed_kv_keys) || []).length,
          minutes: (act.ok && act.data && act.data.total_minutes) || 0,
          goal: (act.ok && act.data && act.data.goal_minutes) || 120,
          log: ((pts.ok && pts.data && pts.data.log) || []).slice(0, 12),
          requests: (rw.ok && rw.data && rw.data.requests) || [],
          rewards: (rw.ok && rw.data && rw.data.rewards) || [],
        };
      }));
      return json({ children });
    }
    if (p === "/api/parent/act") {
      const k = r.data.find((x) => x.id === body.childId);
      if (!k) return fail("Няма такова дете в семейството.", 404);
      const id = encodeURIComponent(String(body.id || ""));
      let path;
      if (body.act === "deliver" || body.act === "cancel") path = `/children/${k.id}/rewards/requests/${id}/${body.act}`;
      else if (body.act === "forgive") path = `/children/${k.id}/penalties/${id}/forgive`;
      else return fail("Непознато действие.");
      const x = await backend(path, { method: "POST" });
      return x.ok ? json({ ok: true }) : fail((x.data && x.data.detail) || "Сървърът не отговаря.", x.status >= 500 ? 502 : 400);
    }
    return fail("Not found", 404);
  }

  const c = s.child;
  if (!c) return fail("Избери кое дете учи.", 401);

  if (p === "/api/olv") return handleOlv(body, env);

  if (p === "/api/wallet") {
    const [w, rw, pts] = await Promise.all([
      backend(`/children/${c.id}/wallet`),
      backend(`/children/${c.id}/rewards`),
      backend(`/children/${c.id}/points`),
    ]);
    if (!w.ok) return fail("Сървърът за точки не отговаря.", 502);
    return json({
      wallet: w.data,
      rewards: (rw.ok && rw.data) || { rewards: [], requests: [], tokens: 0 },
      log: ((pts.ok && pts.data && pts.data.log) || []).slice(0, 10),
    });
  }
  if (p === "/api/exchange" || p === "/api/reward") {
    const x = p === "/api/exchange"
      ? await backend(`/children/${c.id}/tokens/exchange`, { method: "POST", body: { count: 1 } })
      : await backend(`/children/${c.id}/rewards/request`, { method: "POST", body: { reward_id: String(body.rewardId || "") } });
    return x.ok ? json({ ok: true }) : fail((x.data && x.data.detail) || "Сървърът не отговаря.", x.status >= 500 ? 502 : 400);
  }

  if (p === "/api/progress") {
    const r = await backend(`/children/${c.id}/progress`);
    return json({ completed: (r.ok && r.data && r.data.completed_kv_keys) || [] });
  }
  if (p === "/api/chat") {
    const { keys } = await allowedKeys(env);
    if (!keys.has(body.lessonKey)) return fail("Няма такъв урок.", 404);
    const messages = (Array.isArray(body.messages) ? body.messages : []).slice(-60).map((m) => ({
      role: m.role === "assistant" ? "assistant" : "user",
      content: String(m.content || "").slice(0, 4000),
    }));
    if (!messages.length) return fail("Празен разговор.");
    const topics = (Array.isArray(body.topics) ? body.topics : []).slice(0, 20).map((t) => ({ key: String(t.key || ""), label: String(t.label || "") }));
    return elena(env, {
      action: "chat",
      messages,
      lessonContent: "",
      lessonKey: body.lessonKey,
      studentName: c.name,
      studentGender: c.gender,
      studentGrade: c.grade,
      topics,
      mastered: Array.isArray(body.mastered) ? body.mastered.slice(0, 20).map(String) : [],
    });
  }
  if (p === "/api/tts") return elena(env, { action: "tts", text: String(body.text || "").slice(0, 300) });
  if (p === "/api/award") {
    const { keys } = await allowedKeys(env);
    if (!keys.has(body.lessonKey)) return fail("Няма такъв урок.", 404);
    const total = Math.max(0, Math.min(20, parseInt(body.topicsTotal, 10) || 0));
    const covered = Math.max(0, Math.min(total, parseInt(body.topicsCovered, 10) || 0));
    if (total > 0 && covered === total) await backend(`/children/${c.id}/progress/${encodeURIComponent(body.lessonKey)}`, { method: "POST" });
    const r = await backend(`/children/${c.id}/points/award`, {
      method: "POST",
      body: { lesson_key: body.lessonKey, subject: String(body.subject || ""), lesson_title: String(body.lessonTitle || ""), topics_total: total, topics_covered: covered },
    });
    return r.ok ? json(r.data) : fail("Сървърът за точки не отговаря.", 502);
  }
  if (p === "/api/activity") {
    const minutes = Math.min(180, Math.max(0, Number(body.minutes) || 0));
    if (minutes > 0) await backend(`/children/${c.id}/activity`, { method: "POST", body: { minutes } });
    return json({ ok: true });
  }
  return fail("Not found", 404);
}

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    const p = url.pathname;
    const html = (b) => new Response(b, { headers: { "content-type": "text/html; charset=utf-8" } });
    if (p === "/" || p === "/index.html") return html(PAGE);
    if (p === "/api/index") {
      const { idx } = await allowedKeys(env);
      return Response.json(idx || {}, { headers: { "cache-control": "max-age=60" } });
    }
    const m = p.match(/^\/(api\/lesson|ozhivi|opit|pesen|pisalishte|podrobno)\/(.+)$/);
    if (m) {
      const key = decodeURIComponent(m[2]);
      const { keys } = await allowedKeys(env);
      if (!keys.has(key)) return new Response("Няма такъв урок", { status: 404 });
      if (m[1] === "ozhivi") {
        const lv = await env.LESSONS.get("live-" + key);
        return lv ? html(lv) : new Response("Няма оживен урок", { status: 404 });
      }
      if (m[1] === "podrobno") {
        const st = await env.LESSONS.get("steps-" + key);
        return st ? html(st) : new Response("Няма подробно решение", { status: 404 });
      }
      if (m[1] === "pesen") {
        const song = await env.LESSONS.get("song-" + key);
        return song ? html(song) : new Response("Няма песен", { status: 404 });
      }
      const L = await env.LESSONS.get(key, "json");
      if (!L) return new Response("Няма такъв урок", { status: 404 });
      if (m[1] === "pisalishte") {
        if (!L.olv) return new Response("Няма Писалище", { status: 404 });
        const o = { question: L.olv.question, steps: (L.olv.steps || []).map((x) => ({ title: x.title, opora: x.opora })) };
        return html(PISAL.replace("__OLV__", JSON.stringify(o).replace(/</g, "\\u003c")).replace("__KEY__", JSON.stringify(key)));
      }
      if (m[1] === "opit") {
        const h = L.interactive && L.interactive.html;
        return h ? html(h) : new Response("Няма опит", { status: 404 });
      }
      const { interactive, reviveScenes, olv, ...rest } = L;
      return Response.json({ ...rest, olv: olv ? { question: olv.question } : undefined, hasInteractive: !!(interactive && interactive.html) });
    }
    if (p.startsWith("/api/")) {
      try {
        return await handleApi(p, req, env);
      } catch (e) {
        return fail("Вътрешна грешка: " + (e.message || e), 500);
      }
    }
    return new Response("Not found", { status: 404 });
  },
};
