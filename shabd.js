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
// সূরা-পাতা: পুরো স্ক্রিনজোড়া বইয়ের পৃষ্ঠা, হাফিজি কুরআনের মতো কোণা ধরে ওল্টানো (ডানে টানলে পরের পাতা)
// বইয়ে তোলা আয়াতে (ph আছে) আয়াতাংশ একসাথে, আর মৌলিক শব্দের ঘরে শুধু বইয়ের দেওয়া শব্দ।
// বাকি সূরায় ওয়াকফ-চিহ্ন বা ৪ শব্দে আয়াতাংশ ভাগ হয়, প্রতিটি শব্দের অর্থ ও মৌলিক শব্দ থাকে।
const WQ=/[\u06D6-\u06DC]/;
function units(s,D){const U=[];
 D.forEach(([an,tr,ws,ph])=>{let gs=[];
  if(ph){let at=0;ph.forEach(([c,text])=>{const g=ws.slice(at,at+=c);gs.push({w:g,rows:g.filter(x=>x[5]),tr:text})})}
  else{let g=[];ws.forEach((w,n)=>{g.push(w);if(g.length>=4||WQ.test(w[0])||n===ws.length-1){gs.push({w:g,rows:g});g=[]}})}
  // ইউনিট = যেটুকু এক পাতায় ভাঙবে না
  const parts=[];if(ph)gs.forEach(g=>parts.push([g]));
  else{let p=[],n=0;gs.forEach(g=>{if(n&&n+g.w.length>12){parts.push(p);p=[];n=0}p.push(g);n+=g.w.length});parts.push(p)}
  // লম্বা অনুবাদ সরু ঘরে পাতা ছাড়িয়ে যায়: তাই আগে পুরো প্রস্থের সারিতে, টুকরো করে
  const long=!ph&&tr.length>220;
  if(long){const bits=tr.match(/[^,;।?!]+[,;।?!]*\s*/g)||[tr],out=[''];bits.forEach(x=>{if(out[out.length-1]&&out[out.length-1].length+x.length>300)out.push('');out[out.length-1]+=x});
   out.forEach((text,n)=>{const b=E('tbody'),d=n===out.length-1?transCell(s,an,text.trim()):E('td','tr',text.trim());d.colSpan=4;b.insertRow().append(d);U.push({a:an,el:b})})}
  parts.forEach((p,k)=>{const b=E('tbody');let first=true;const total=p.reduce((t,g)=>t+(g.rows.length||1),0);
   p.forEach(g=>{const rows=g.rows.length?g.rows:[null];rows.forEach((w,n)=>{const row=b.insertRow();
    if(!n&&(ph||first)){const text=ph?g.tr:k||long?'':tr,d=text?transCell(s,an,text):E('td','tr');d.rowSpan=ph?rows.length:total;row.append(d);first=false}
    if(!n){const d=E('td','ar',g.w.map(x=>x[0]).join(' '));d.rowSpan=rows.length;row.append(d)}
    if(w){const tmp=E('tr');wordCells(tmp,w);if(w[5])[...tmp.children].slice(1).forEach(x=>x.classList.add('bw'));row.append(...[...tmp.children].slice(1))}
    else row.append(E('td','mn'),E('td','rt'))})});
   U.push({a:an,el:b})})});
 return U}
function cut(W,H,mx,my,nx,ny,sg){const r=[[0,0],[W,0],[W,H],[0,H]],o=[];
 for(let i=0;i<4;i++){const a=r[i],b=r[(i+1)%4],da=((a[0]-mx)*nx+(a[1]-my)*ny)*sg,db=((b[0]-mx)*nx+(b[1]-my)*ny)*sg;
  if(da>=0)o.push(a);if(da*db<0){const t=da/(da-db);o.push([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t])}}
 return o.length<3?'polygon(0 0,0 0,0 0)':'polygon('+o.map(p=>p[0].toFixed(1)+'px '+p[1].toFixed(1)+'px').join(',')+')'}
// ডেইলি রুকিয়ার mushaf.js-এর ভাঁজ: বাঁ কিনারার বিন্দু আঙুলের সাথে গেলে কাগজ যে রেখায় ভাঁজ হয়
function paint(t,x,y){const {W,H,y0}=t;
 x=Math.max(0,Math.min(2*W,x));
 y-=.055*(t.dir>0?x:2*W-x)*Math.min(1,(2*W-x)/W*(t.dir>0?1:0)+(t.dir>0?0:x/W));
 [0,H].forEach(cy=>{const dx=x-W,dy=y-cy,d=Math.hypot(dx,dy),m=Math.hypot(W,y0-cy);if(d>m){x=W+dx*m/d;y=cy+dy*m/d}});
 t.x=x;t.y=y;const vx=x,vy=y-y0,len=Math.hypot(vx,vy);
 if(len<1){t.up.style.clipPath='';t.flapw.hidden=t.shade.hidden=true;return}
 const nx=vx/len,ny=vy/len,mx=x/2,my=(y+y0)/2,k=mx*nx+my*ny;
 t.flapw.hidden=t.shade.hidden=false;
 t.up.style.clipPath=cut(W,H,mx,my,nx,ny,1);t.flap.style.clipPath=cut(W,H,mx,my,nx,ny,-1);
 t.flap.style.transform='matrix('+[1-2*nx*nx,-2*nx*ny,-2*nx*ny,1-2*ny*ny,2*k*nx,2*k*ny].join(',')+')';
 const ang=Math.atan2(nx,-ny)*180/Math.PI,L=Math.abs(W*nx)+Math.abs(H*ny),p=(mx-W/2)*nx+(my-H/2)*ny+L/2,w=Math.min(1,len/90),
  g=s=>`linear-gradient(${ang}deg,${s.map(q=>q[0]+' '+(p+q[1]).toFixed(1)+'px').join(',')})`;
 t.gl.style.background=g([['rgba(0,0,0,0)',-80],['rgba(0,0,0,.04)',-44],['rgba(0,0,0,.015)',-24],['rgba(0,0,0,.19)',0]]);
 t.shade.style.clipPath=t.flap.style.clipPath;t.shade.style.background=g([['rgba(0,0,0,0)',-48*w],['rgba(0,0,0,.28)',0]])}
async function surah(m,M,s,a){const S=M.surahs[s-1],D=await SU(s);
 await Promise.all(['16px "Hind Siliguri"','18px "Amiri Quran"'].map((f,i)=>document.fonts.load(f,i?'بِسْمِ':'আল্লাহ').catch(()=>{})));
 const v=E('div','',null,{id:'sqv'}),st=E('div','sqst');v.append(st);m.textContent='';m.append(v);
 let U=[],P=[],i=0,W=0,H=0,k=1,PW=520,T=null,raf=0;
 const cols=()=>{const t=E('table','sq'),g=E('colgroup');[26,20,22,32].forEach(w=>{const c=E('col');c.style.width=w+'%';g.append(c)});t.append(g);return t};
 const btn=(c,x,label,fn)=>{const b=E('button',c,x,{type:'button','aria-label':label});b.onclick=fn;return b};
 const jump=()=>{const box=v.querySelector('.sqgo');box.hidden=!box.hidden;if(!box.hidden)box.querySelector('input').focus()};
 function sheet(n){const sh=E('div','sqpg'),in_=E('div','sqin');in_.style.cssText=`width:${PW}px;height:${H/k}px;transform:scale(${k})`;
  const hd=E('div','sqhd');hd.append(btn('','‹','সূরা তালিকায় ফিরুন',()=>{location.hash='#/shabd'}),E('b','',`${bd(s)}। সূরা ${S.bn}`),btn('',big?'অ−':'অ+',big?'লেখা ছোট করুন':'লেখা বড় করুন',()=>{big=!big;layout(U[P[i][0]].a)}));
  const body=E('div','sqbd'),t=cols();P[n].forEach(j=>t.append(U[j].el.cloneNode(true)));body.append(t);
  const ft=E('div','sqft');ft.append(btn('',`${bd(n+1)} / ${bd(P.length)}`,'আয়াত নম্বরে যান',jump));
  in_.append(hd,body,ft);sh.append(in_);return sh}
 function mark(){const an=U[P[i][0]].a;history.replaceState(null,'',`#/shabd/${s}/${an}`)}
 function show(){st.textContent='';T=null;const p=sheet(i);p.classList.add('cur');st.append(p);mark()}
 function layout(at){cancelAnimationFrame(raf);W=st.clientWidth;H=st.clientHeight;if(!W)return;PW=big?420:520;k=Math.min(1.3,W/PW);PW=W/k;
  // মাপার জন্য লুকানো পাতায় সব ইউনিট বসিয়ে উচ্চতা নেওয়া
  const probe=E('div','sqin probe'),t=cols();probe.style.width=PW+'px';U.forEach(u=>t.append(u.el));probe.append(t);v.append(probe);
  const max=H/k-88;P=[[]];let h=0;U.forEach((u,j)=>{const x=u.el.offsetHeight;if(P[P.length-1].length&&h+x>max){P.push([]);h=0}P[P.length-1].push(j);h+=x});probe.remove();
  i=at>=999?P.length-1:Math.max(0,P.findIndex(p=>p.some(j=>U[j].a===at)));show()}
 function begin(dir,y0){const n=i+dir;if(n<0||n>=P.length)return false;
  const cur=st.querySelector('.cur'),nw=sheet(n),up=dir>0?cur:nw,under=dir>0?nw:cur;under.style.zIndex=1;up.style.zIndex=3;st.append(nw);
  const shade=E('div','sqshade'),flapw=E('div','sqflapw'),flap=E('div','sqflap'),gl=E('div','sqgl');flap.append(gl);flapw.append(flap);st.append(shade,flapw);
  T={dir,n,cur,nw,up,shade,flapw,flap,gl,W:st.clientWidth,H:st.clientHeight,y0:Math.max(0,Math.min(st.clientHeight,y0)),x:0,y:y0};
  paint(T,dir>0?0:2*T.W,T.y0);return true}
 function end(ok){const t=T;if(!t)return;T=null;cancelAnimationFrame(raf);t.shade.remove();t.flapw.remove();t.up.style.clipPath='';t.cur.style.zIndex=t.nw.style.zIndex='';
  if(ok){t.cur.remove();t.nw.classList.add('cur');i=t.n;mark()}else t.nw.remove()}
 function settle(ok,ms){const t=T;if(!t)return;t.ok=ok;const tx=(t.dir>0)===ok?2*t.W:0,x0=t.x,y0=t.y,ty=t.y0,lift=ms?-t.H*.08:0,D=matchMedia('(prefers-reduced-motion:reduce)').matches?0:ms||Math.max(180,420*Math.abs(tx-x0)/(2*t.W));
  if(!D)return end(ok);let t0=0;const step=now=>{if(T!==t)return;t0=t0||now;const q=Math.min(1,(now-t0)/D),e=ms?q*q*(3-2*q):1-Math.pow(1-q,3);paint(t,x0+(tx-x0)*e,y0+(ty-y0)*e+lift*Math.sin(Math.PI*e));if(q<1)raf=requestAnimationFrame(step);else end(ok)};raf=requestAnimationFrame(step)}
 // প্রথম/শেষ পাতা পেরোলে আগের/পরের সূরা
 const beyond=d=>{if(d>0&&s<114)location.hash=`#/shabd/${s+1}`;if(d<0&&s>1)location.hash=`#/shabd/${s-1}/999`};
 const turn=d=>{if(T)end(T.ok);if(!begin(d,st.clientHeight*.8))return beyond(d);settle(true,620)};
 let p=null,dragged=false;
 st.addEventListener('pointerdown',e=>{dragged=false;if(!e.isPrimary||e.button>0)return;if(T)end(T.ok);p={id:e.pointerId,x:e.clientX,y:e.clientY,top:st.getBoundingClientRect().top,dir:0,v:0,lx:e.clientX,lt:e.timeStamp}});
 st.addEventListener('pointermove',e=>{if(!p||e.pointerId!==p.id)return;let dx=e.clientX-p.x;const dy=e.clientY-p.y;
  if(!p.dir){if(Math.abs(dx)<8||Math.abs(dx)<Math.abs(dy))return;dragged=true;const d=dx>0?1:-1;if(!begin(d,p.y-p.top)){p=null;return beyond(d)}p.dir=d;p.x=e.clientX;dx=0;try{st.setPointerCapture(p.id)}catch(_){}}
  if(!T){p=null;return}if(e.timeStamp>p.lt){p.v=(e.clientX-p.lx)/(e.timeStamp-p.lt);p.lx=e.clientX;p.lt=e.timeStamp}
  paint(T,(p.dir>0?0:2*T.W)+2*dx,T.y0+dy*.45)});
 const up=e=>{if(!p||e.pointerId!==p.id)return;const q=p;p=null;if(!q.dir||!T)return;const done=q.dir>0?T.x/(2*T.W):1-T.x/(2*T.W),vel=e.timeStamp-q.lt<90?q.v*q.dir:0;settle(e.type!=='pointercancel'&&(vel>.35||(vel>-.35&&done>.3)))};
 st.addEventListener('pointerup',up);st.addEventListener('pointercancel',up);
 st.onclick=e=>{if(dragged)return;const d=e.target.closest('td');if(!d||e.target.closest('a,button'))return;const x=(d.querySelector('[data-c]')||d).textContent.trim();if(x)copy(x)};
 const go=E('div','sqgo'),inp=E('input','',null,{inputmode:'numeric',placeholder:`আয়াত ১–${bd(S.ay)}`,'aria-label':'আয়াত নম্বর'});go.hidden=true;
 const jumpTo=()=>{const n=+dig(inp.value);const x=P.findIndex(y=>y.some(j=>U[j].a===n));if(x<0)return toast('এই নম্বরের আয়াত নেই');i=x;go.hidden=true;inp.value='';show()};
 inp.onkeydown=e=>{if(e.key==='Enter')jumpTo()};go.append(inp,btn('btn','যান','আয়াতে যান',jumpTo));v.append(go);
 const key_=e=>{if(!v.isConnected)return removeEventListener('keydown',key_);if(e.target===inp)return;if(e.key==='ArrowLeft')turn(1);if(e.key==='ArrowRight')turn(-1)};addEventListener('keydown',key_);
 let rw=0;const rs=()=>{if(!v.isConnected)return removeEventListener('resize',rs);clearTimeout(rw);rw=setTimeout(()=>{if(P[i]&&(st.clientWidth!==W||st.clientHeight!==H))layout(U[P[i][0]].a)},150)};addEventListener('resize',rs);
 U=units(s,D);layout(a||1);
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
