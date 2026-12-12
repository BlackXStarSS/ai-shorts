// ShinobiMaster | Trading Academy - every page reads the channel's own public video record, so the site updates itself.
const REG = "https://raw.githubusercontent.com/BlackXStarSS/ai-shorts/main/content/registry.json";
function el(tag, cls, text){const e=document.createElement(tag); if(cls) e.className=cls; if(text!=null) e.textContent=text; return e;}
function ytUrl(e){return e.kind==="long" ? "https://www.youtube.com/watch?v="+e.youtube_id : "https://www.youtube.com/shorts/"+e.youtube_id;}
function thumb(id){return "https://i.ytimg.com/vi/"+encodeURIComponent(id)+"/hqdefault.jpg";}
function clean(t){return String(t||"").replace(/\s*#shorts\s*$/i,"");}
function when(d){try{return new Date(d).toLocaleDateString(undefined,{month:"short",day:"numeric",year:"numeric"});}catch(_){return "";}}
function param(k){return new URLSearchParams(location.search).get(k);}
let _reg;
async function registry(){
  if(_reg!==undefined) return _reg;
  try{const r=await fetch(REG,{cache:"no-store"}); if(!r.ok) throw 0; const j=await r.json(); _reg=Array.isArray(j)?j:[];}
  catch(_){_reg=null;}
  return _reg;
}
let _idx; async function index(){ if(!_idx) _idx=await fetch("data/lessons.json").then(r=>r.json()); return _idx; }
function posted(reg){return (reg||[]).filter(e=>e && e.youtube_id);}
function lessonVideos(reg){const ids={}; for(const e of posted(reg)){ if(e.kind==="long" && e.lesson && !ids[e.lesson]) ids[e.lesson]=e.youtube_id; } return ids;}
function shortVideos(reg){const ids={}; for(const e of posted(reg)){ if(e.kind!=="long" && e.setup && !ids[e.setup]) ids[e.setup]=e.youtube_id; } return ids;}
function embed(id, vertical){
  const w=el("div","video"+(vertical?" tall":"")); const f=document.createElement("iframe");
  f.src="https://www.youtube-nocookie.com/embed/"+encodeURIComponent(id); f.loading="lazy"; f.title="Video";
  f.allow="accelerometer; encrypted-media; gyroscope; picture-in-picture; fullscreen"; f.allowFullscreen=true;
  w.appendChild(f); return w;
}
function videoCard(e, extra){
  const a=el("a","card"); a.href=ytUrl(e); a.target="_blank"; a.rel="noopener";
  const img=el("img"); img.loading="lazy"; img.alt=""; img.src=thumb(e.youtube_id); a.appendChild(img);
  const b=el("div","b"); b.appendChild(el("div","t",clean(e.title)));
  const m=el("div","m"); if(extra) m.appendChild(extra); m.appendChild(document.createTextNode(" "+when(e.date))); b.appendChild(m);
  a.appendChild(b); return a;
}
function kindLabel(e){
  const s=String(e.setup||"");
  if(e.kind==="long") return ["Lesson","gold"]; if(s.startsWith("tr_")) return ["Real trade","win"];
  if(s.startsWith("ps_")) return ["Psychology",""]; if(s.startsWith("cp_")) return ["Candlestick",""];
  if(s.startsWith("sp_")) return ["Strategy",""]; if(s.startsWith("two_candle")) return ["Breakout Method","gold"];
  if(e.format==="quiz") return ["Quiz",""]; return ["Setup",""];
}
/* ---------- home ---------- */
async function initHome(){
  const box=document.getElementById("latest"); if(!box) return;
  const reg=await registry(); const list=posted(reg).slice().reverse();
  const seen=new Set(); const out=[];
  for(const e of list){const k=e.kind==="long"?"L:"+e.lesson:e.youtube_id; if(seen.has(k)) continue; seen.add(k); out.push(e); if(out.length>=8) break;}
  box.textContent=""; if(!reg){box.appendChild(el("p","empty","Videos couldn't load right now - see them on YouTube."));return;}
  for(const e of out){const [t,c]=kindLabel(e); box.appendChild(videoCard(e, el("span","pill "+c,t)));}
  const n=document.getElementById("n-posted"); if(n) n.textContent=posted(reg).length;
  const lv=document.getElementById("levels"); if(lv){
    const idx=await index(); lv.textContent="";
    for(const L of idx.levels){
      const a=el("a","card level"); a.href="course.html#"+encodeURIComponent(L.name);
      const b=el("div","b"); b.appendChild(el("div","t",L.name)); b.appendChild(el("div","m",L.desc));
      const n=idx.lessons.filter(l=>L.groups.includes(l.playlist)).length; b.appendChild(el("span","pill gold",n+" lessons"));
      a.appendChild(b); lv.appendChild(a);
    }
  }
}
/* ---------- course map ---------- */
async function initCourse(){
  const root=document.getElementById("course"); if(!root) return;
  const [idx,reg]=await Promise.all([index(), registry()]);
  const ids=lessonVideos(reg);
  const done=idx.lessons.filter(l=>ids[l.id]).length;
  document.getElementById("progress").textContent=idx.lessons.length+" lessons, all written out in full. "+done+" also have their video on YouTube so far - one new video every day.";
  const q=document.getElementById("q");
  function draw(){
    const term=(q.value||"").trim().toLowerCase(); root.textContent="";
    for(const L of idx.levels){
      const lvBox=el("div","levelbox"); lvBox.id=L.name;
      const hh=el("h2",null,L.name); lvBox.appendChild(hh); lvBox.appendChild(el("p","sub",L.desc));
      let any=false;
      for(const g of L.groups){
        const all=idx.lessons.filter(l=>l.playlist===g);
        const ls=all.filter(l=>!term || (l.code+" "+l.title+" "+l.summary+" "+(l.obj||[]).join(" ")).toLowerCase().includes(term));
        if(!ls.length) continue; any=true;
        const have=all.filter(l=>ids[l.id]).length;
        const d=el("details","group"); if(term || g===idx.groups[0]) d.open=true;
        const s=el("summary"); s.appendChild(el("span",null,g));
        const bar=el("span","bar"); const i=el("i"); i.style.width=Math.round(100*have/all.length)+"%"; bar.appendChild(i);
        const c=el("span","c"); c.appendChild(document.createTextNode(all.length+" lessons  ")); c.appendChild(bar); s.appendChild(c); d.appendChild(s);
        for(const l of ls){
          const row=el("a","lesson"); row.href="lesson.html?id="+encodeURIComponent(l.id);
          row.appendChild(el("div","code",l.code));
          const txt=el("div"); txt.appendChild(el("div","lt",l.title));
          txt.appendChild(el("div","ls",(l.minutes?("~"+l.minutes+" min · "):"")+l.summary)); row.appendChild(txt);
          row.appendChild(el("span","go", ids[l.id] ? "\u25B6 Read + watch" : "Read lesson"));
          d.appendChild(row);
        }
        lvBox.appendChild(d);
      }
      if(any) root.appendChild(lvBox);
    }
    if(!root.children.length) root.appendChild(el("p","empty","No lesson matches that search."));
  }
  q.addEventListener("input",draw); draw();
  if(location.hash){const t=document.getElementById(decodeURIComponent(location.hash.slice(1))); if(t) t.scrollIntoView();}
}
/* ---------- one lesson ---------- */
function quizBlock(qs){
  const box=el("div","quiz");
  qs.forEach((q,qi)=>{
    const card=el("div","qcard"); card.appendChild(el("div","qq",(qi+1)+". "+q.q));
    const opts=el("div","opts"); const exp=el("p","qexp",q.e||""); exp.hidden=true;
    q.o.forEach((o,oi)=>{
      const b=el("button","opt",String.fromCharCode(65+oi)+". "+o); b.type="button";
      b.addEventListener("click",()=>{
        opts.querySelectorAll("button").forEach((x,xi)=>{x.disabled=true; if(xi===q.a) x.classList.add("right");});
        if(oi!==q.a) b.classList.add("wrong"); exp.hidden=false;
      });
      opts.appendChild(b);
    });
    card.appendChild(opts); card.appendChild(exp); box.appendChild(card);
  });
  return box;
}
async function initLesson(){
  const root=document.getElementById("lesson"); if(!root) return;
  const id=param("id"); const idx=await index();
  const meta=idx.lessons.find(l=>l.id===id);
  if(!meta){root.textContent=""; root.appendChild(el("p","empty","Lesson not found. ")).appendChild(Object.assign(el("a",null,"Go to the course map"),{href:"course.html"})); return;}
  const [course,reg]=await Promise.all([fetch("data/course/"+idx.slugs[meta.playlist]+".json").then(r=>r.json()), registry()]);
  const l=course.find(x=>x.id===id); const vid=lessonVideos(reg)[id];
  document.title=l.code+" "+l.title+" - ShinobiMaster | Trading Academy";
  root.textContent="";
  const crumbs=el("p","crumbs"); const a1=el("a",null,"Course"); a1.href="course.html"; crumbs.appendChild(a1);
  crumbs.appendChild(document.createTextNode(" / "+meta.playlist)); root.appendChild(crumbs);
  const head=el("section","hero lessonhead");
  head.appendChild(el("span","pill gold",l.code+(l.minutes?" · ~"+l.minutes+" min":"")));
  head.appendChild(el("h1",null,l.title)); head.appendChild(el("p","lead",l.summary)); root.appendChild(head);
  if(vid) root.appendChild(embed(vid,false));
  else root.appendChild(el("p","note","The video for this lesson isn't on YouTube yet - one new lesson posts every day at 3 PM Eastern. The full lesson is written out below."));
  if(l.obj && l.obj.length){
    const sec=el("section","obj"); sec.appendChild(el("h2",null,"What you'll learn"));
    const ul=el("ul","ticks"); l.obj.forEach(o=>ul.appendChild(el("li",null,o))); sec.appendChild(ul); root.appendChild(sec);
  }
  const toc=el("nav","toc"); toc.appendChild(el("div","toct","In this lesson"));
  const body=el("div","lessonbody");
  let n=0;
  for(const c of l.ch){
    if(c.t==="What you'll learn" || c.t==="Intro" && !c.p) continue;
    n++; const sec=el("section","chap"); sec.id="c"+n;
    sec.appendChild(el("h2",null,c.h && c.h!==c.t ? c.t+": "+c.h : c.t));
    const ta=el("a",null,c.t); ta.href="#c"+n; toc.appendChild(ta);
    if(c.quiz){ sec.appendChild(el("p","sub","Pick an answer to see if you're right.")); sec.appendChild(quizBlock(c.quiz)); body.appendChild(sec); continue; }
    if(c.keys && c.keys.length){const k=el("div","keys"); c.keys.forEach(x=>k.appendChild(el("div","key",x))); sec.appendChild(k);}
    if(c.flow){const f=el("div","flow"); c.flow.forEach((nd,i)=>{const b=el("div","node"); b.appendChild(el("b",null,(i+1)+". "+nd[0])); if(nd[1]) b.appendChild(el("span",null,nd[1])); f.appendChild(b);}); sec.appendChild(f);}
    if(c.table && c.table.rows){const t=el("table","tbl"); const tr=el("tr"); (c.table.cols||[]).forEach(h=>tr.appendChild(el("th",null,h))); t.appendChild(tr);
      c.table.rows.forEach(r=>{const row=el("tr"); r.forEach((v,i)=>row.appendChild(el(i?"td":"th",null,v))); t.appendChild(row);}); const w=el("div","tblwrap"); w.appendChild(t); sec.appendChild(w);}
    if(c.risk){const r=el("div","riskbox"); c.risk.forEach(x=>r.appendChild(el("div",null,x))); sec.appendChild(r);}
    (c.p||[]).forEach(p=>sec.appendChild(el("p",null,p)));
    if(c.chart) sec.appendChild(el("p","chartnote",vid?"\u25B6 This part is shown on a chart in the video above.":"\u25B6 This part is shown on a chart in the video (coming soon)."));
    body.appendChild(sec);
  }
  if(l.src && l.src.length){
    const sec=el("section","chap"); sec.appendChild(el("h2",null,"Sources"));
    if(l.checked) sec.appendChild(el("p","sub","Facts checked on "+l.checked+". Rules and contract details change - always check your broker and the exchange."));
    const ul=el("ul"); l.src.forEach(s=>{const li=el("li"); if(s[1]){const a=el("a",null,s[0]); a.href=s[1]; a.target="_blank"; a.rel="noopener"; li.appendChild(a);} else li.textContent=s[0]; ul.appendChild(li);}); sec.appendChild(ul); body.appendChild(sec);
  }
  const wrap=el("div","lessonwrap"); wrap.appendChild(toc); wrap.appendChild(body); root.appendChild(wrap);
  const flat=idx.lessons; const i=flat.findIndex(x=>x.id===id);
  const nav=el("div","pager");
  if(i>0){const p=el("a","btn line","\u2190 "+flat[i-1].code+" "+flat[i-1].title); p.href="lesson.html?id="+encodeURIComponent(flat[i-1].id); nav.appendChild(p);}
  if(i<flat.length-1){const p=el("a","btn gold",flat[i+1].code+" "+flat[i+1].title+" \u2192"); p.href="lesson.html?id="+encodeURIComponent(flat[i+1].id); nav.appendChild(p);}
  root.appendChild(nav);
}
/* ---------- library ---------- */
async function initLibrary(){
  const root=document.getElementById("library"); if(!root) return;
  const [lib,reg]=await Promise.all([fetch("data/library.json").then(r=>r.json()), registry()]);
  const sv=shortVideos(reg);
  const tabs=document.querySelectorAll(".tabs button"); const q=document.getElementById("lq");
  let tab=param("tab")||"candles";
  function watch(id){ if(!sv[id]) return el("span","soon","Short coming soon");
    const a=el("a","go","\u25B6 Watch the Short"); a.href="https://www.youtube.com/shorts/"+sv[id]; a.target="_blank"; a.rel="noopener"; return a; }
  function item(title, sub, lines, id, extraTop){
    const d=el("details","item"); const s=el("summary"); s.appendChild(el("span","it",title)); if(sub) s.appendChild(el("span","pill",sub)); d.appendChild(s);
    const b=el("div","ib"); if(extraTop) b.appendChild(extraTop); lines.forEach(t=>b.appendChild(el("p",null,t))); if(id) b.appendChild(watch(id)); d.appendChild(b); return d;
  }
  function draw(){
    tabs.forEach(b=>b.classList.toggle("on",b.dataset.tab===tab));
    const term=(q.value||"").trim().toLowerCase(); root.textContent=""; const has=x=>!term||x.toLowerCase().includes(term);
    if(tab==="candles"){
      let g0=null;
      for(const c of lib.candles){ const txt=c.name+" "+c.role+" "+c.p.join(" "); if(!has(txt)) continue;
        if(c.g!==g0){root.appendChild(el("h2",null,c.g)); g0=c.g;}
        root.appendChild(item(c.name, c.kind+" · "+c.role, [c.hook].concat(c.p), c.id)); }
    } else if(tab==="strategies"){
      for(const s of lib.strategies){ const txt=s.v.map(v=>v.name+" "+v.p.join(" ")).join(" ")+" "+s.role; if(!has(txt)) continue;
        const d=el("details","item"); const sm=el("summary"); sm.appendChild(el("span","it",s.v[0].name+" / "+s.v[1].name)); sm.appendChild(el("span","pill",s.role)); d.appendChild(sm);
        const b=el("div","ib");
        for(const v of s.v){ b.appendChild(el("h3",null,v.side+": "+v.name)); const ol=el("ol"); v.p.forEach(t=>ol.appendChild(el("li",null,t))); b.appendChild(ol); b.appendChild(watch(v.id)); }
        d.appendChild(b); root.appendChild(d); }
    } else {
      for(const p of lib.psych){ const txt=p.name+" "+p.hook+" "+p.b.map(x=>x.join(" ")).join(" ")+" "+p.o; if(!has(txt)) continue;
        const keys=el("div","keys"); p.b.forEach(x=>keys.appendChild(el("div","key",x[1])));
        root.appendChild(item(p.name, p.kind==="RISK RULES"?"Risk rule":"Psychology", [p.hook].concat(p.b.map(x=>x[0])).concat(["Takeaway: "+p.o]), p.id, keys)); }
    }
    if(!root.children.length) root.appendChild(el("p","empty","Nothing matches that search."));
  }
  tabs.forEach(b=>b.addEventListener("click",()=>{tab=b.dataset.tab; history.replaceState(null,"","?tab="+tab); draw();}));
  q.addEventListener("input",draw); draw();
}
/* ---------- real trades ---------- */
async function initTrades(){
  const box=document.getElementById("trades"); if(!box) return;
  const reg=await registry(); box.textContent="";
  if(!reg){box.appendChild(el("p","empty","Trades couldn't load right now - see them on YouTube."));return;}
  const tr=posted(reg).filter(e=>String(e.setup||"").startsWith("tr_")).reverse();
  let w=0,l=0,sum=0;
  for(const e of tr){
    const r=(typeof e.trade_r==="number")?e.trade_r:(()=>{const m=/\(([+-]?\d+(\.\d+)?)R\)/.exec(e.title||""); return m?parseFloat(m[1]):null;})();
    if(r!=null){sum+=r; if(r>0.05) w++; else if(r<-0.05) l++;}
    const p=el("span","pill "+(r==null?"":(r>0.05?"win":(r<-0.05?"loss":""))), r==null?"Trade":((r>0?"+":"")+r.toFixed(1)+"R"));
    box.appendChild(videoCard(e,p));
  }
  document.getElementById("t-n").textContent=tr.length; document.getElementById("t-w").textContent=w;
  document.getElementById("t-l").textContent=l; document.getElementById("t-r").textContent=(sum>0?"+":"")+sum.toFixed(1)+"R";
  if(!tr.length) box.appendChild(el("p","empty","No trades posted yet."));
}
/* ---------- candlestick encyclopedia ---------- */
const SVGNS="http://www.w3.org/2000/svg";
function sv(tag, attrs, parent){const e=document.createElementNS(SVGNS,tag); for(const k in attrs) e.setAttribute(k,attrs[k]); if(parent) parent.appendChild(e); return e;}
function contextCandles(p){
  const c0=p.c[0], o=c0[0], pts=[], n=5;
  const down=["down","down_support","range_low","above_level"].includes(p.ctx);
  const up=["up","up_resistance","range_high","under_level"].includes(p.ctx);
  let prev = down ? o+n*0.9 : up ? o-n*0.9 : o+0.4;
  for(let i=0;i<n;i++){
    let close;
    if(p.ctx==="range"||p.ctx==="range_low"||p.ctx==="range_high"){
      const base=p.ctx==="range_low"?o+1.2:p.ctx==="range_high"?o-1.2:o;
      close = i===n-1 ? o : base + (i%2? 0.9:-0.9);
      if(p.ctx!=="range" && i<n-2) close = base+(i%2?0.8:-0.8);
    } else if(down) close = i===n-1 ? o : prev-0.9+((i===2)?0.45:0);
    else if(up) close = i===n-1 ? o : prev+0.9-((i===2)?0.45:0);
    else close = o;
    const op=prev, hi=Math.max(op,close)+0.18, lo=Math.min(op,close)-0.18;
    pts.push([op,hi,lo,close]); prev=close;
  }
  return pts;
}
function drawPattern(p, big){
  const ctx=contextCandles(p), all=ctx.concat(p.c);
  const hs=all.map(c=>c[1]), ls=all.map(c=>c[2]);
  let top=Math.max(...hs), bot=Math.min(...ls); if(p.lvl!=null){top=Math.max(top,p.lvl); bot=Math.min(bot,p.lvl);}
  const pad=(top-bot)*0.12+0.3; top+=pad; bot-=pad;
  const W=big?520:300, H=big?300:190, cw=W/(all.length+2.2), y=v=>(top-v)/(top-bot)*H;
  const svg=sv("svg",{viewBox:"0 0 "+W+" "+H,class:"cpic",role:"img","aria-label":p.name+" candlestick pattern"});
  for(let g=1;g<5;g++) sv("line",{x1:0,x2:W,y1:g*H/5,y2:g*H/5,stroke:"#1a2130","stroke-width":1},svg);
  const x0=ctx.length*cw+cw*0.55, x1=(all.length)*cw+cw*0.45;
  sv("rect",{x:x0,y:y(Math.max(...p.c.map(c=>c[1])))-8,width:x1-x0,height:y(Math.min(...p.c.map(c=>c[2])))-y(Math.max(...p.c.map(c=>c[1])))+16,rx:8,fill:"rgba(255,212,0,.07)",stroke:"#ffd400","stroke-width":2},svg);
  if(p.lvl!=null || ["down_support","up_resistance","range_low","range_high"].includes(p.ctx)){
    let lv=p.lvl; if(lv==null) lv = (p.ctx==="down_support"||p.ctx==="range_low") ? Math.min(...p.c.map(c=>c[2])) : Math.max(...p.c.map(c=>c[1]));
    sv("line",{x1:0,x2:W,y1:y(lv),y2:y(lv),stroke:"#f5a623","stroke-width":2,"stroke-dasharray":"7 5"},svg);
    const t=sv("text",{x:4,y:y(lv)-5,fill:"#f5a623","font-size":11,"font-weight":800},svg);
    t.textContent=(["down_support","range_low","above_level"].includes(p.ctx)?"SUPPORT":"RESISTANCE");
  }
  const confLines=[];
  if(p.kind==="neutral"){confLines.push(Math.max(...p.c.map(c=>c[1]))); confLines.push(Math.min(...p.c.map(c=>c[2])));}
  else if(p.conf==="none"){}
  else if(Array.isArray(p.conf)){const c=p.c[p.conf[1]]; confLines.push(p.conf[0]==="high"?c[1]:c[2]);}
  else confLines.push(p.kind==="bull"?Math.max(...p.c.map(c=>c[1])):Math.min(...p.c.map(c=>c[2])));
  for(const v of confLines){
    sv("line",{x1:x0,x2:W,y1:y(v),y2:y(v),stroke:"#4fc3f7","stroke-width":1.6,"stroke-dasharray":"4 4"},svg);
    const t=sv("text",{x:W-4,y:y(v)-4,fill:"#4fc3f7","font-size":10,"font-weight":800,"text-anchor":"end"},svg); t.textContent="CONFIRM";
  }
  all.forEach((c,i)=>{
    const isP=i>=ctx.length, cx=(i+1)*cw, col=c[3]>=c[0]?"#26a69a":"#ef5350", op=isP?1:0.45;
    sv("line",{x1:cx,x2:cx,y1:y(c[1]),y2:y(c[2]),stroke:col,"stroke-width":isP?2.4:1.6,opacity:op},svg);
    const by=y(Math.max(c[0],c[3])), bh=Math.max(y(Math.min(c[0],c[3]))-by,2);
    sv("rect",{x:cx-cw*0.32,y:by,width:cw*0.64,height:bh,fill:col,opacity:op,rx:1.5},svg);
  });
  p.marks.forEach((m,k)=>{
    const c=p.c[m.i], cx=(ctx.length+m.i+1)*cw;
    const v={high:c[1],low:c[2],top:Math.max(c[0],c[3]),bottom:Math.min(c[0],c[3]),body:(c[0]+c[3])/2,open:c[0],close:c[3]}[m.part]??c[1];
    const dy={high:-13,top:-13,low:13,bottom:13}[m.part]||0, dx=({body:1,open:1,close:1}[m.part]? cw*0.6:0);
    sv("circle",{cx:cx+dx,cy:y(v)+dy,r:9,fill:"#ffd400",stroke:"#000","stroke-width":1.5},svg);
    const t=sv("text",{x:cx+dx,y:y(v)+dy+4,"text-anchor":"middle","font-size":11,"font-weight":900,fill:"#000"},svg); t.textContent=String(k+1);
  });
  return svg;
}
const KIND={bull:["Bullish","win"],bear:["Bearish","loss"],neutral:["Neutral",""]};
async function initCandles(){
  const root=document.getElementById("cgrid"); if(!root) return;
  const [cs,reg]=await Promise.all([fetch("data/candles.json").then(r=>r.json()), registry()]);
  const sv_=shortVideos(reg); let filt="all";
  const q=document.getElementById("cq"), btns=document.querySelectorAll(".cfilter button");
  document.getElementById("c-count").textContent=cs.length;
  function card(p){
    const a=el("article","ccard"); a.id=p.id;
    a.appendChild(drawPattern(p,false));
    const b=el("div","cb");
    const tl=el("div","ctitle"); tl.appendChild(el("span","cnum","#"+(cs.indexOf(p)+1))); tl.appendChild(el("span",null,p.name)); b.appendChild(tl);
    const pills=el("div","pills"); const [kt,kc]=KIND[p.kind]; pills.appendChild(el("span","pill "+kc,kt));
    pills.appendChild(el("span","pill",p.role)); pills.appendChild(el("span","pill",p.c.length+(p.c.length>1?" candles":" candle"))); b.appendChild(pills);
    if(p.marks.length){const ml=el("ol","marks"); p.marks.forEach(m=>ml.appendChild(el("li",null,m.t))); b.appendChild(ml);}
    b.appendChild(el("p","chook",p.hook));
    const d=el("details","cmore"); d.appendChild(el("summary",null,"Full explanation"));
    const rows=[["What it looks like",p.look],["What it tells you",p.means],["Where it forms",p.where],["Type",p.roleTxt],
                ["How to confirm it",p.confirm+" "+p.confTxt],["Where the stop goes",p.stopTxt+(p.kind!=="neutral"?" Target: "+p.rr+" times the risk.":"")],
                ["In the example",p.next]];
    for(const [h,t] of rows){ if(!t) continue; const s=el("div","crow"); s.appendChild(el("h4",null,h)); s.appendChild(el("p",null,t)); d.appendChild(s); }
    if(sv_[p.id]){const w=el("a","go","\u25B6 Watch the Short"); w.href="https://www.youtube.com/shorts/"+sv_[p.id]; w.target="_blank"; w.rel="noopener"; d.appendChild(w);}
    else d.appendChild(el("span","soon","Short coming soon - one pattern posts every day at 9 AM"));
    b.appendChild(d); a.appendChild(b); return a;
  }
  function draw(){
    btns.forEach(x=>x.classList.toggle("on",x.dataset.k===filt));
    const term=(q.value||"").trim().toLowerCase(); root.textContent=""; let g0=null, grid=null, n=0;
    for(const p of cs){
      if(filt!=="all" && p.kind!==filt) continue;
      if(term && !(p.name+" "+p.role+" "+p.look+" "+p.means).toLowerCase().includes(term)) continue;
      if(p.g!==g0){root.appendChild(el("h2",null,p.g)); grid=el("div","cards"); root.appendChild(grid); g0=p.g;}
      grid.appendChild(card(p)); n++;
    }
    document.getElementById("c-shown").textContent=n;
    if(!n) root.appendChild(el("p","empty","No pattern matches that search."));
  }
  btns.forEach(x=>x.addEventListener("click",()=>{filt=x.dataset.k; draw();}));
  q.addEventListener("input",draw); draw();
  if(location.hash){const t=document.getElementById(location.hash.slice(1)); if(t){t.querySelector("details").open=true; t.scrollIntoView();}}
}

/* ---------- charts & trends ---------- */
async function initCharts(){
  const root=document.getElementById("charts"); if(!root) return;
  const [cd,reg]=await Promise.all([fetch("data/charts.json").then(r=>r.json()), registry()]);
  const sv_=shortVideos(reg);
  function watch(id){ if(!sv_[id]) return el("span","soon","Short coming soon");
    const a=el("a","go","\u25B6 Watch the Short"); a.href="https://www.youtube.com/shorts/"+sv_[id]; a.target="_blank"; a.rel="noopener"; return a; }
  function pic(src,alt){const f=el("figure","cimg"); const i=el("img"); i.src="assets/charts/"+src; i.alt=alt; i.loading="lazy"; f.appendChild(i); return f;}
  function section(id,title,sub){const s=el("section","csec"); s.id=id; s.appendChild(el("h2",null,title)); if(sub) s.appendChild(el("p","sub",sub)); root.appendChild(s); return s;}
  const q=document.getElementById("chq");
  function draw(){
    const term=(q.value||"").trim().toLowerCase(); const has=t=>!term||t.toLowerCase().includes(term); root.textContent="";
    const b=section("basics","1. Chart & trend basics","Start here: how to read a chart and tell which way the market is going.");
    const bg=el("div","clist"); let n=0;
    cd.basics.forEach((x,i)=>{ if(!has(x.t+" "+x.p.join(" "))) return; n++;
      const a=el("article","chart"); a.appendChild(pic(x.img,x.t)); const t=el("div","ctext"); t.appendChild(el("h3",null,x.t));
      x.p.forEach(p=>t.appendChild(el("p",null,p))); a.appendChild(t); bg.appendChild(a); });
    b.appendChild(bg);
    const s=section("setups","2. Price-action setups ("+cd.setups.length+")","The setups from the daily 12 PM and 6 PM Shorts, step by step. Pictures show the BUY version - a SELL is the mirror image.");
    const sg=el("div","clist");
    cd.setups.forEach(x=>{ if(!has(x.name+" "+x.full+" "+x.steps.map(z=>z.join(" ")).join(" "))) return; n++;
      const a=el("article","chart"); a.appendChild(pic(x.img,x.name)); const t=el("div","ctext"); t.appendChild(el("h3",null,x.name));
      const ol=el("ol","steps"); x.steps.forEach(z=>{const li=el("li"); if(z[0]) li.appendChild(el("b",null,z[0]+": ")); li.appendChild(document.createTextNode(z[1])); ol.appendChild(li);}); t.appendChild(ol);
      if(x.mistake){const m=el("p","mistake"); m.appendChild(el("b",null,"Common mistake: ")); m.appendChild(document.createTextNode(x.mistake)); t.appendChild(m);}
      t.appendChild(watch(x.id)); a.appendChild(t); sg.appendChild(a); });
    s.appendChild(sg);
    const st=section("strategies","3. Chart pattern strategies ("+cd.strategies.length+")","Classic chart patterns as full trade plans - BUY on the left, SELL on the right: entry, stop and measured-move target.");
    const tg=el("div","clist");
    cd.strategies.forEach(x=>{ const txt=x.v.map(v=>v.name+" "+v.steps.map(z=>z.join(" ")).join(" ")).join(" ")+" "+x.role; if(!has(txt)) return; n++;
      const a=el("article","chart wide"); a.appendChild(el("h3",null,x.v[0].name+" / "+x.v[1].name)); a.appendChild(el("span","pill",x.role));
      if(x.img) a.appendChild(pic(x.img,x.v[0].name+" and "+x.v[1].name));
      const two=el("div","two");
      x.v.forEach(v=>{const c=el("div","ctext"); c.appendChild(el("h4",null,v.side+": "+v.name)); const ol=el("ol","steps");
        v.steps.forEach(z=>{const li=el("li"); if(z[0]) li.appendChild(el("b",null,z[0]+": ")); li.appendChild(document.createTextNode(z[1])); ol.appendChild(li);}); c.appendChild(ol); c.appendChild(watch(v.id)); two.appendChild(c);});
      a.appendChild(two); tg.appendChild(a); });
    st.appendChild(tg);
    root.querySelectorAll && 0;
    document.getElementById("ch-shown").textContent=n;
  }
  q.addEventListener("input",draw); draw();
  if(location.hash){const t=document.getElementById(location.hash.slice(1)); if(t) t.scrollIntoView();}
}

document.addEventListener("DOMContentLoaded",()=>{initCharts();initCandles();initHome();initCourse();initLesson();initLibrary();initTrades();
  const y=document.getElementById("yr"); if(y) y.textContent=new Date().getFullYear();});
