// মৌলিক শব্দার্থের কুরআন: অনুবাদ · আরবি · অর্থ · মৌলিক শব্দ
(()=>{
const bd=n=>String(n).replace(/\d/g,d=>'০১২৩৪৫৬৭৮৯'[d]),dig=s=>s.replace(/[০-৯]/g,d=>'০১২৩৪৫৬৭৮৯'.indexOf(d));
const E=(t,c,x,a)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;for(const k in a||{})e.setAttribute(k,a[k]);return e};
const C={};const J=u=>C[u]||(C[u]=fetch(u).then(r=>{if(!r.ok)throw Error(u);return r.json()}).catch(e=>{delete C[u];throw e}));
const SU=s=>J('data/shabd/'+String(s).padStart(3,'0')+'.json'),LM=()=>J('data/shabd/lemmas.json');
const bare=s=>s.replace(/[\u064B-\u065F\u06D6-\u06ED\u0640\u08D3-\u08FF]/g,'').replace(/[ٱأإآ]/g,'ا').replace(/ى/g,'ي').replace(/ة/g,'ه');
const forms=s=>{const b=bare(s);return [b.replace(/\u0670/g,''),b.replace(/و\u0670|ي\u0670|\u0670/g,'ا')]};
const key=(l,r)=>r||l;
const link=k=>'#/shabd/r/'+encodeURIComponent(k);
function toast(x){let e=document.getElementById('sqt');if(!e){e=E('div','',null,{id:'sqt',role:'status'});document.body.append(e)}e.textContent=x;e.hidden=false;clearTimeout(e.t);e.t=setTimeout(()=>e.hidden=true,1500)}
async function copy(x){try{await navigator.clipboard.writeText(x)}catch(_){const a=E('textarea');a.value=x;document.body.append(a);a.select();const ok=document.execCommand('copy');a.remove();if(!ok)return toast('কপি হলো না')}toast('কপি হয়েছে')}
// বইয়ের মতো সারণি: যেকোনো ঘর ছুঁলে সেই ঘরের লেখা কপি হয়
function table(){const t=E('table','sq'),g=E('colgroup');[200,115,120,190].forEach(w=>{const c=E('col');c.style.width=w+'px';g.append(c)});t.append(g);
 t.onclick=e=>{const d=e.target.closest('td');if(!d||e.target.closest('a')||String(getSelection()))return;copy((d.querySelector('[data-c]')||d).textContent.trim())};return t}
function transCell(s,a,text){const d=E('td','tr'),p=E('p'),x=E('span','',text,{'data-c':''});p.append(x,' ',E('a','ref',`(${bd(s)}-${bd(a)})`,{href:`#/ayah/${s}/${a}`}));d.append(p);return d}
function wordCells(row,[ar,bn,l,r,x,bw]){if(bw)row.className='bw';row.append(E('td','ar',ar),E('td','mn',bn||'—'));
 const c=E('td','rt');c.append(E('span','',x?l+' '+x:l||ar,{'data-c':''}),' ',E('a','all',r?[...r].join(' '):'⋯',{href:link(key(l||ar,r)),'aria-label':'কুরআনে আর কোথায় আছে'}));row.append(c)}
let big=false;
function fit(){document.querySelectorAll('.sheet').forEach(s=>{const w=s.parentElement.clientWidth;s.style.zoom=big?1:Math.min(1.2,w/660)})}
addEventListener('resize',fit);
function sheet(t,no){const w=E('div','shw'),s=E('div','sheet');s.append(t);if(no)s.append(E('div','pno',bd(no)));w.append(s);return w}
function zoomBtn(){const b=E('button','btn o zm',big?'পুরো পাতা':'বড় লেখা',{type:'button'});b.onclick=()=>{big=!big;b.textContent=big?'পুরো পাতা':'বড় লেখা';fit()};return b}
async function home(m,M){const w=E('div'),sf=E('div','sf'),q=E('input','',null,{type:'search',placeholder:'যেকোনো শব্দ খুঁজুন: আরবি, ধাতু বা বাংলা অর্থ','aria-label':'শব্দ খুঁজুন'});sf.append(q);
 const out=E('div','list two');w.append(sf,out);m.textContent='';m.append(w);
 const surahs=()=>{out.textContent='';M.surahs.forEach(s=>{const a=E('a','card li',null,{href:'#/shabd/'+s.n}),t=E('div','t');t.append(E('b','',s.bn),E('small','',bd(s.ay)+' আয়াত'));a.append(E('span','no',bd(s.n)),t,E('span','ar',s.ar.replace('سورة ','')));out.append(a)})};
 let n=0;q.oninput=async()=>{const v=q.value.trim(),id=++n;sessionStorage.sq=v;if(!v)return surahs();
  const L=await LM();if(id!==n)return;const arab=/[\u0600-\u06FF]/.test(v),nv=arab?forms(v):[v.normalize()];
  const hit=[];for(const x of L){const [l,r,bn,f]=x;let sc=0;
   const list=arab?[l,r,...f]:bn;for(const s of list){const c=arab?forms(s):[s.normalize()];if(c.some(y=>nv.includes(y))){sc=2;break}if(c.some(y=>nv.some(z=>y.includes(z))))sc=1}
   if(sc)hit.push([sc,x])}
  hit.sort((a,b)=>b[0]-a[0]||b[1][4].length-a[1][4].length);out.textContent='';
  if(!hit.length){out.append(E('p','em','এই শব্দ পাওয়া যায়নি। অন্য রূপ বা ধাতুর অক্ষর লিখে দেখুন।'));return}
  hit.slice(0,60).forEach(([,[l,r,bn,,p]])=>{const a=E('a','card li',null,{href:link(key(l,r))}),t=E('div','t');t.append(E('b','',bn.slice(0,3).join(', ')),E('small','',bd(p.length)+' জায়গায়'));a.append(t,E('span','ar',l));out.append(a)});
  if(hit.length>60)out.append(E('p','em',`আরও ${bd(hit.length-60)}টি ফল আছে। শব্দটি পুরো লিখুন।`))};
 q.value=sessionStorage.sq||'';q.value?q.oninput():surahs();return {title:'মৌলিক শব্দার্থের কুরআন'}}
async function surah(m,M,s,a){const S=M.surahs[s-1],D=await SU(s);
 // পাতা ভাগ: প্রতি পাতায় প্রায় ১৫০ শব্দ, আয়াত ভাঙে না
 const P=[[]];let c=0;D.forEach(x=>{if(c>=150){P.push([]);c=0}P[P.length-1].push(x);c+=x[2].length});
 let i=Math.max(0,P.findIndex(p=>p.some(x=>x[0]==a)));
 const draw=()=>{m.textContent='';const p=P[i],bar=E('div','pager');
  const btn=(d,x)=>{const b=E('button','btn o',x,{type:'button'});b.disabled=!P[i+d];b.onclick=()=>{i+=d;draw();scrollTo(0,0)};return b};
  const mid=E('div','mid');mid.append(E('b','',`সূরা ${S.bn}`),E('small','',`আয়াত ${bd(p[0][0])}–${bd(p[p.length-1][0])} / ${bd(S.ay)}`));
  const go=E('input','',null,{inputmode:'numeric',placeholder:'আয়াত','aria-label':'আয়াত নম্বরে যান'});
  go.onchange=()=>{const n=+dig(go.value),k=P.findIndex(y=>y.some(x=>x[0]==n));if(k<0)return;i=k;draw();document.getElementById('sq'+n).scrollIntoView()};
  bar.append(btn(-1,'আগের'),mid,go,btn(1,'পরের'));// প্রতি পাতায় প্রায় ২২টি শব্দ, আয়াত ভাঙে না
  const sheets=[[]];let n0=0;p.forEach(x=>{if(n0&&n0+x[2].length>22){sheets.push([]);n0=0}sheets[sheets.length-1].push(x);n0+=x[2].length});
  m.append(bar);sheets.forEach((sh,k)=>{const t=table();if(i===0&&k===0)t.createCaption().textContent=`${bd(s)}। সূরা ${S.bn}`;
  sh.forEach(([an,tr,ws,ph])=>{const b=t.createTBody();b.id='sq'+an;let next=0,left=ph?[...ph]:[[ws.length,tr]];ws.forEach((w,n)=>{const row=b.insertRow();if(n===next){const [c,text]=left.shift(),d=transCell(s,an,text);d.rowSpan=c;next+=c;if(ws.slice(n,n+c).some(z=>z[5]))d.classList.add('bw');row.append(d)}wordCells(row,w)})});
  m.append(sheet(t,k+1))});
  const end=E('div','an');end.append(btn(-1,'আগের অংশ'),zoomBtn(),btn(1,'পরের অংশ'));m.append(end);fit()};
 draw();if(a)setTimeout(()=>document.getElementById('sq'+a)?.scrollIntoView());
 return {title:`${S.bn} · শব্দার্থ`,back:'#/shabd'}}
async function occur(m,M,k){const L=await LM(),hit=L.filter(x=>key(x[0],x[1])===k);
 if(!hit.length){m.textContent='শব্দটি পাওয়া যায়নি।';return {title:'মৌলিক শব্দ',back:'#/shabd'}}
 const refs=hit.flatMap(x=>x[4]).sort((a,b)=>a-b),root=hit[0][1];m.textContent='';
 const h=E('section','card sqh');h.append(E('div','ar',root?[...root].join(' '):k),E('p','',`কুরআনে ${bd(refs.length)} জায়গায়`+(root?` · ${bd(hit.length)}টি মৌলিক রূপ`:'')));
 const t=table(),b=t.createTBody(),more=E('button','btn','আরও দেখুন',{type:'button'});let at=0;
 const add=async()=>{more.disabled=true;for(const r of refs.slice(at,at+=30)){const s=Math.floor(r/1e6),a=Math.floor(r/1e3)%1e3,x=(await SU(s)).find(y=>y[0]===a),row=b.insertRow();
   const d=transCell(s,a,x[1]);d.querySelector('.ref').textContent=`(${M.surahs[s-1].bn} ${bd(s)}-${bd(a)})`;if(x[2][r%1000][5])d.classList.add('bw');row.append(d);wordCells(row,x[2][r%1000])}
  more.disabled=false;more.hidden=at>=refs.length};
 more.onclick=add;const f=E('div','an');f.append(more);m.append(h,zoomBtn(),sheet(t),f);await add();fit();return {title:'মৌলিক শব্দ',back:'#/shabd'}}
window.SHABD=(m,M,x,y)=>x==='r'?occur(m,M,decodeURIComponent(y||'')):+x>=1&&+x<=114?surah(m,M,+x,+y||0):home(m,M);
})();
