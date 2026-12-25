// ডেইলি শিক্ষা — অ্যাপ (হোম, সূরা, পারা, পাঠ, আয়াত-পাতা)
(()=>{
const $=id=>document.getElementById(id),m=$('m');
const bd=n=>String(n).replace(/\d/g,d=>'০১২৩৪৫৬৭৮৯'[d]),ard=n=>String(n).replace(/\d/g,d=>'٠١٢٣٤٥٦٧٨٩'[d]);
const dig=s=>s.replace(/[০-৯]/g,d=>'০১২৩৪৫৬৭৮৯'.indexOf(d));
const E=(t,c,x,a)=>{const e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;if(a)for(const k in a)e.setAttribute(k,a[k]);return e};
const A=(href,c,kids)=>{const a=E('a',c,null,{href});(kids||[]).forEach(k=>a.append(k));return a};
const ls={get(k,d){try{const v=localStorage.getItem(k);return v==null?d:JSON.parse(v)}catch(e){return d}},set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}};
const J=u=>fetch(u).then(r=>r.ok?r.json():null).catch(()=>null);
const cache={};const memo=(k,f)=>cache[k]||(cache[k]=f());
const META=()=>memo('meta',()=>J('data/meta.json'));
const IDX=()=>memo('idx',()=>J('data/index.json'));
const VERBS=()=>memo('verbs',()=>J('data/verbs.json').then(x=>x||{}));
const PRON=()=>memo('pron',()=>J('data/pron.json').then(x=>x||{}));
const PAGE=p=>memo('p'+p,()=>J('data/pages/'+String(p).padStart(3,'0')+'.json'));
const HS=s=>memo('h'+s,()=>J('data/hadith/'+String(s).padStart(3,'0')+'.json').then(x=>x||{}));
const BK={bukhari:'সহীহ বুখারী',muslim:'সহীহ মুসলিম',abudawud:'সুনান আবু দাউদ',tirmidhi:"জামে' তিরমিযী",nasai:'সুনান নাসাঈ',ibnmajah:'সুনান ইবনু মাজাহ'};
const GR={Sahih:'সহীহ',Hasan:'হাসান',Daif:"দ'ঈফ",'Hasan Sahih':'হাসান সহীহ','Sahih Lighairihi':'সহীহ লিগাইরিহী',Maudu:'মাওযূ'};
const ic=d=>`<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">${d}</svg>`;
const NAV=[['#/','হোম',ic('<path d="M3 11l9-8 9 8v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/>')],
 ['#/surah','সূরা',ic('<path d="M4 5a2 2 0 0 1 2-2h13v16H6a2 2 0 0 0-2 2z"/><path d="M4 19V5"/>')],
 ['#/juz','পারা',ic('<rect x="3" y="3" width="7" height="7" rx="1.5"/><rect x="14" y="3" width="7" height="7" rx="1.5"/><rect x="3" y="14" width="7" height="7" rx="1.5"/><rect x="14" y="14" width="7" height="7" rx="1.5"/>')],
 ['#/page','মুসহাফ (পৃষ্ঠা)',ic('<path d="M2 4h6a4 4 0 0 1 4 4v13a3 3 0 0 0-3-3H2z"/><path d="M22 4h-6a4 4 0 0 0-4 4v13a3 3 0 0 1 3-3h7z"/>')],
 ['#/shabd','মৌলিক শব্দার্থের কুরআন',ic('<rect x="3" y="4" width="18" height="16" rx="2"/><path d="M3 10h18M9 4v16M15 4v16"/>')],
 ['#/saved','সংরক্ষিত',ic('<path d="M6 3h12v18l-6-4-6 4z"/>')],
 ['#/about','সম্পর্কে ও উৎস',ic('<circle cx="12" cy="12" r="9"/><path d="M12 8v.01M11 12h1v5h1"/>')]];
const nav=$('nav');NAV.forEach(([h,t,i])=>{const a=A(h,'',[]);a.innerHTML=i;a.append(E('span','',t));a.dataset.h=h;nav.append(a)});
// ---------- থিম ----------
const TH=['auto','light','dark'],THN={auto:'স্বয়ংক্রিয়',light:'দিন',dark:'রাত'};
function theme(t){if(t==='auto')document.documentElement.removeAttribute('data-theme');else document.documentElement.setAttribute('data-theme',t);$('thv').textContent=THN[t];ls.set('th',t)}
theme(ls.get('th','auto'));$('th').onclick=()=>theme(TH[(TH.indexOf(ls.get('th','auto'))+1)%3]);
// ---------- মেনু ----------
const nv=o=>{document.body.classList.toggle('nav',o);$('mb').setAttribute('aria-label',o?'মেনু বন্ধ করুন':'মেনু খুলুন')};
$('mb').onclick=()=>nv(!document.body.classList.contains('nav'));$('scrim').onclick=()=>nv(false);
addEventListener('keydown',e=>{if(e.key==='Escape'){nv(false);closeTip()}});
// ---------- সহায়ক ----------
const nz=s=>(s||'').replace(/[’ʿʾʼ`]/g,"'").normalize('NFKD').replace(/[\u0300-\u036f]/g,'').toLowerCase();
const pron=(en,P)=>{const t=nz(en).match(/[a-z']+/g);if(!t)return '';return t.map(x=>P[x.replace(/^'+|'+$/g,'')]).filter(Boolean).join(' ')};
const surahName=(M,s)=>M.surahs[s-1].bn;
const pageOf=async(s,a)=>{const I=await IDX();const r=I.find(x=>(x.from[0]<s||(x.from[0]==s&&x.from[1]<=a))&&(x.to[0]>s||(x.to[0]==s&&x.to[1]>=a)));return r?r.page:1};
const ayText=(a)=>a.words.map(w=>w.ar).join(' ')+' ﴿'+ard(a.a)+'﴾';
const stripNo=s=>(s||'').replace(/^[০-৯\d]+\s*[.।]\s*/,'');
async function loadAyah(s,a){const p=await pageOf(s,a);let parts=[];
 for(const q of [p-1,p,p+1]){if(q<1||q>604)continue;const d=await PAGE(q);if(!d)continue;d.ayahs.filter(x=>x.s==s&&x.a==a).forEach(x=>parts.push({q,x}))}
 if(!parts.length)return null;const base=parts[0].x,seen=new Set(),words=[];
 parts.sort((u,v)=>u.q-v.q).forEach(({x})=>x.words.forEach(w=>{const k=w.i+'|'+w.ar;if(!seen.has(k)){seen.add(k);words.push(w)}}));
 const pick=k=>(parts.map(z=>z.x[k]).find(v=>v&&(!Array.isArray(v)||v.length))||(Array.isArray(base[k])?[]:''));
 return {s,a,page:p,words,trBn:pick('trBn'),trEn:pick('trEn'),rel:parts.flatMap(z=>z.x.rel||[]),irab:base.irab}}
const saved=()=>ls.get('saved',[]);
const isSaved=k=>saved().includes(k);
function toggleSaved(k){const L=saved(),i=L.indexOf(k);if(i<0)L.unshift(k);else L.splice(i,1);ls.set('saved',L);return i<0}
// ---------- পাতা: হোম ----------
async function home(){const M=await META();const last=ls.get('last',null);
 const w=E('div');
 const h=E('section','card hero');h.append(E('span','ar','﷽'),E('h2','','আসসালামু আলাইকুম'));
 if(last){const nm=last.s?`সূরা ${surahName(M,last.s)}`:'';h.append(E('div','big','পড়া চালিয়ে যান'),E('p','',(last.t==='ayah'?`${nm} · আয়াত ${bd(last.a)}`:`মুসহাফ পৃষ্ঠা ${bd(last.p)}`)));const b=A(last.t==='ayah'?`#/ayah/${last.s}/${last.a}`:`#/page/${last.p}`,'btn',[document.createTextNode('চালিয়ে যান')]);b.style.marginTop='14px';h.append(b)}
 else{h.append(E('div','big','শব্দে শব্দে কুরআন শিখুন'),E('p','','প্রতিটি শব্দের অর্থ, বাংলা উচ্চারণ ও ব্যাকরণসহ'));const b=A('#/page/1','btn',[document.createTextNode('সূরা ফাতিহা থেকে শুরু')]);b.style.marginTop='14px';h.append(b)}
 w.append(h);
 w.append(E('h2','sec','আজকের আয়াত'));const ad=E('section','card ayd');ad.textContent='লোড হচ্ছে…';w.append(ad);
 (async()=>{const day=Math.floor(Date.now()/864e5);let n=day%6236,s=1;for(const x of M.surahs){if(n<x.ay){s=x.n;break}n-=x.ay}
  const a=await loadAyah(s,n+1);ad.textContent='';if(!a){ad.append(E('p','em','আয়াত লোড হয়নি'));return}
  ad.append(E('div','ar',ayText(a)),E('p','tr',stripNo(a.trBn)),(()=>{const r=E('div','ref');r.append(E('span','',`সূরা ${surahName(M,s)} · ${bd(s)}:${bd(a.a)}`));r.append(A(`#/ayah/${s}/${a.a}`,'btn o',[document.createTextNode('শব্দার্থ দেখুন')]));return r})())})();
 w.append(E('h2','sec','ব্রাউজ করুন'));const g=E('div','grid g4');
 [['#/surah','سورة','সূরা','১১৪টি সূরা'],['#/juz','جزء','পারা','৩০টি পারা'],['#/page','صفحة','মুসহাফ','৬০৪ পৃষ্ঠা'],['#/saved','علامة','সংরক্ষিত',bd(saved().length)+'টি আয়াত']].forEach(([h2,ar,t,s2])=>{const a=A(h2,'card tile',[E('span','ar',ar),E('b','',t),E('small','',s2)]);g.append(a)});w.append(g);
 w.append(E('h2','sec','সরাসরি যান'));const j=E('section','card jump');
 const mk=(lbl,ph,mode,fn)=>{const d=E('div');d.append(E('label','',lbl));const r=E('div','row'),i=E('input','',null,{placeholder:ph,inputmode:mode,'aria-label':lbl,enterkeyhint:'go'}),b=E('button','btn','যান');b.onclick=()=>fn(dig(i.value.trim()));i.onkeydown=e=>{if(e.key==='Enter')fn(dig(i.value.trim()))};r.append(i,b);d.append(r);j.append(d)};
 mk('সূরা:আয়াত','২:২৫৫','text',v=>{const [s,a]=v.split(/[:：]/).map(Number);if(s>=1&&s<=114&&a>=1&&a<=M.surahs[s-1].ay)location.hash=`#/ayah/${s}/${a}`});
 mk('পৃষ্ঠা নম্বর (১–৬০৪)','৫০','numeric',v=>{const p=+v;if(p>=1&&p<=604)location.hash='#/page/'+p});
 w.append(j);
 w.append(E('h2','sec','প্রতিটি আয়াতে যা পাবেন'));const f=E('section','card feat');
 [['শব্দার্থ','আরবি শব্দ, বাংলা ও ইংরেজি অর্থ, বাংলা উচ্চারণ'],['অনুবাদ','বাংলা ও ইংরেজি পূর্ণ অনুবাদ'],['ব্যাকরণ',"ই'রাব, মূল ধাতু, শব্দের সম্পর্ক"],['হাদিস','আয়াতের উদ্ধৃতি আছে এমন হাদিস']].forEach(([a,b])=>{const d=E('div');d.append(E('i','',a),E('span','',b));f.append(d)});w.append(f);
 m.textContent='';m.append(w);return {title:'ডেইলি শিক্ষা'}}
// ---------- সূরা, পারা ----------
async function surahs(){const M=await META();m.textContent='';
 const sf=E('div','sf'),inp=E('input','',null,{type:'search',placeholder:'সূরার নাম বা নম্বর খুঁজুন','aria-label':'সূরা খুঁজুন'});sf.append(inp);
 const L=E('div','list two');
 const draw=()=>{const q=dig(inp.value.trim().toLowerCase());L.textContent='';let n=0;M.surahs.filter(s=>!q||String(s.n)===q||s.bn.toLowerCase().includes(q)||(s.ar||'').includes(q)).forEach(s=>{n++;L.append(A('#/page/'+s.p,'card li',[E('span','no',bd(s.n)),(()=>{const t=E('div','t');t.append(E('b','',s.bn),E('small','',`${bd(s.ay)} আয়াত · পৃষ্ঠা ${bd(s.p)}`));return t})(),E('span','ar',(s.ar||'').replace('سورة ',''))]))});if(!n)L.append(E('p','em','কোনো সূরা মেলেনি'))};
 inp.oninput=draw;draw();m.append(sf,L);return {title:'সূরা'}}
async function juz(){const M=await META();m.textContent='';const L=E('div','list two');
 M.juz.forEach((p,i)=>{const sn=[...M.surahs].filter(s=>s.p<=p).pop();const end=(M.juz[i+1]||605)-1;L.append(A('#/page/'+p,'card li',[E('span','no',bd(i+1)),(()=>{const t=E('div','t');t.append(E('b','',`পারা ${bd(i+1)}`),E('small','',`পৃষ্ঠা ${bd(p)}–${bd(end)} · সূরা ${sn.bn}`));return t})()]))});
 m.append(L);return {title:'পারা'}}
// ---------- পাঠ-পাতা ----------
// ---------- পৃষ্ঠা-পাঠ: প্রতি লাইনে ৪ সারি (আরবি / বাংলা / ইংরেজি / ইংরেজির বাংলা উচ্চারণ) ----------
const FAR='"Amiri Quran","Amiri",serif',FBN='"Hind Siliguri","Noto Sans Bengali",sans-serif';
const SZ={ar:22,bn:12,en:10.5,pr:10.5};
const cvx=document.createElement('canvas').getContext('2d');
const tw=(t,sz,fam)=>{cvx.font=`${sz}px ${fam}`;return cvx.measureText(t).width};
const longest=(t,sz,fam)=>Math.max(0,...(t||'').split(/\s+/).filter(Boolean).map(x=>tw(x,sz,fam)));
let curFit=null;
function fit(){if(curFit)curFit()}
let rz;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(fit,120)});
const JAR=new Set('بِ لِ كَ فِي مِن إِلَىٰ عَلَىٰ عَن حَتَّىٰ مُنذُ رُبَّ'.split(' ').map(x=>x.replace(/[\u064b-\u0652\u0670\u0671]/g,'')));
const strip=x=>(x||'').replace(/[\u064b-\u0652\u0670\u0671]/g,'');
function hrfKind(t,lem){const l=strip(lem);if(t.includes('NEG'))return 'حرف نفي';if(t.includes('COND'))return 'حرف شرط';if(t.includes('INTG'))return 'حرف استفهام';if(t.includes('CONJ'))return 'حرف عطف';
 if(t.includes('SUB'))return 'حرف مصدري';if(t.includes('CERT'))return 'حرف تحقيق';if(t.includes('RET'))return 'حرف استدراك';if(t.includes('EXP'))return 'حرف استثناء';if(t.includes('RES'))return 'حرف حصر';if(t.includes('T'))return 'حرف';
 if(t.includes('P')&&JAR.has(l))return 'الحروف الجار';return 'حرف'}
// ব্যবহারকারীর ছক: ক্রিয়া / ইসম / হরফ
function tahq(w,V){const t=w.tags||[],lem=strip(w.lem),box=E('div','thq'),p=E('p','th1'),ar=x=>{const s=E('bdi','ar',x);return s},tx=x=>document.createTextNode(x);
 const isV=['PERF','IMPF','IMPV'].some(k=>t.includes(k))&&t.some(k=>k.startsWith('VF:'));
 const isH=!isV&&['P','CONJ','NEG','COND','INTG','SUB','CERT','RET','EXP','RES','T','LOC','VOC','PRO','AMD','EQ','INC','CIRC','PRP','ANS','AVR','EXH','FUT','IMPN','SUP','INL','REM','SUR','COM','CAUS'].some(k=>t.includes(k))&&!['PN','PRON','REL','DEM'].some(k=>t.includes(k));
 // এক লাইনে ধারাবাহিক: শব্দ: অর্থ. লেমা: (বাব-অক্ষর) মাযি-মুযারি' (باب: ওযন)
 if(isV){const v=V[w.lem]||{},pv=v.pv||'',past=pv?pv.split('-')[0]:w.lem;p.append(ar(w.ar),tx(': '+(w.bn||'')+'. '),ar(past),tx(': '));
  if(v.k)p.append(ar('('+v.k+')'),tx(' '));if(pv)p.append(ar(pv),tx(' '));if(v.b)p.append(ar('(باب: '+v.b+')'))}
 else if(isH)p.append(ar(w.lem),tx(': '+(w.bn||'')+' '),ar('('+hrfKind(t,w.lem)+')'));
 else p.append(ar(w.lem),tx(': '+(w.bn||'')));
 box.append(p);return box}
function closeTip(){document.querySelectorAll('.pb .tip').forEach(e=>e.remove());document.querySelectorAll('.pl .on').forEach(e=>e.classList.remove('on'))}
// শব্দের তাহকিক: যেখানে চাপা হয়েছে ঠিক সেখানেই ছোট উইন্ডো (শুধু ওই শব্দের বিশ্লেষণ)
function tip(pb,el,F,i,P,V){const same=pb.querySelector('.tip')&&pb.querySelector('.tip').dataset.i==i;closeTip();if(same)return;
 const w=F[i].w,t=E('div','tip',null,{role:'dialog','aria-label':'শব্দের তাহকিক','data-i':i}),inn=E('div','tin'),ar=E('span','tar');
 const cl=E('button','tx',null,{type:'button','aria-label':'বন্ধ করুন'});cl.innerHTML=ic('<path d="M6 6l12 12M18 6L6 18"/>');cl.onclick=closeTip;
 inn.append(cl,tahq(w,V||{}),E('div','te',w.en||''));
 const pr=pron(w.en,P);if(pr)inn.append(E('div','tp',pr));
 const row=(k,v)=>{if(!v)return;const r=E('div','tr');r.append(E('span','tk',k),E('span','tv',v));inn.append(r)};
 row('মূল ধাতু',w.root);row('লেমা',w.lem);row('ব্যাকরণ',w.gr);
 (w.ir||[]).forEach(it=>{const r=E('div','tr');r.append(E('span','tk ar',it.t),E('span','tv',[it.rb,it.cb,it.mb?'চিহ্ন: '+it.mb:'',it.o?'(উহ্য)':''].filter(Boolean).join(' · ')));inn.append(r)});
 t.append(inn,ar);pb.append(t);
 document.querySelectorAll('.pl [data-i="'+el.dataset.i+'"]').forEach(e=>e.classList.add('on'));
 const P0=pb.getBoundingClientRect(),R=el.getBoundingClientRect(),W=Math.min(310,pb.clientWidth-10),cx=R.left-P0.left+R.width/2;
 const left=Math.max(5,Math.min(pb.clientWidth-W-5,cx-W/2));t.style.width=W+'px';t.style.left=left+'px';
 const h=t.offsetHeight,vh=innerHeight,below=R.bottom+10+h<=vh||R.top-10-h<0;
 t.style.top=(below?R.bottom-P0.top+10:R.top-P0.top-10-h)+'px';t.classList.add(below?'dn':'up');
 ar.style.left=Math.max(14,Math.min(W-14,cx-left))+'px';
 const r2=t.getBoundingClientRect();if(r2.bottom>vh||r2.top<0)t.scrollIntoView({block:'nearest'})}
async function reader(arg){const M=await META(),P=await PRON(),VR=await VERBS();let p=Math.max(1,Math.min(604,+arg||ls.get('last',{}).p||1));
 const d=await PAGE(p);if(!d){m.textContent='পৃষ্ঠা লোড হয়নি';return {title:'মুসহাফ'}}
 ls.set('last',{t:'page',p});m.textContent='';$('sh').hidden=true;
 const sn=[...M.surahs].filter(s=>s.p<=p).pop(),jz=M.juz.filter(x=>x<=p).length;
 const pg=E('div','pager pgs');
 const bk=A('#/page/'+(p-1),'ib',[]),fw=A('#/page/'+(p+1),'ib',[]);bk.innerHTML=ic('<path d="M15 5l-7 7 7 7"/>');fw.innerHTML=ic('<path d="M9 5l7 7-7 7"/>');bk.setAttribute('aria-label','আগের পৃষ্ঠা');fw.setAttribute('aria-label','পরের পৃষ্ঠা');
 if(p<=1)bk.style.visibility='hidden';if(p>=604)fw.style.visibility='hidden';
 const mid=E('div','mid');mid.append(E('b','',`পৃষ্ঠা ${bd(p)}`),E('small','',`${sn.bn} · পারা ${bd(jz)}`));
 const gi=E('input','',null,{type:'number',min:1,max:604,inputmode:'numeric','aria-label':'পৃষ্ঠা নম্বরে যান',value:p});gi.onchange=()=>{const v=+gi.value;if(v>=1&&v<=604)location.hash='#/page/'+v};
 const hm=E('button','ib mbx',null,{type:'button','aria-label':'মেনু'});hm.innerHTML=ic('<path d="M4 7h16M4 12h16M4 17h16"/>');hm.onclick=()=>nv(true);
 pg.append(hm,bk,mid,gi,fw);m.append(pg);
 const pz=E('div','pz'),pb=E('div','pb');const F=d.ayahs.flatMap(a=>a.words.map(w=>({w,a})));
 let lastA=d.ayahs[0];const LINES=[];
 d.lines.forEach(l=>{
  if(l.t!=='text'){const ln=E('div','pl hd');ln.append(E('div','ar hx',l.t==='basmala'?'بِسْمِ ٱللَّهِ ٱلرَّحْمَـٰنِ ٱلرَّحِيمِ':l.text));pb.append(ln);return}
  const cs=[];(l.cells||[]).forEach(c=>{
   if(typeof c==='number'){const x=F[c];if(!x)return;lastA=x.a;cs.push({i:c,ar:x.w.ar,bn:x.w.bn||'',en:x.w.en||'',pr:pron(x.w.en,P)})}
   else if(c.m!=null)cs.push({mk:1,s:lastA.s,a:lastA.a,ar:'﴿'+ard(c.m)+'﴾',bn:bd(c.m),en:'',pr:''});
   else cs.push({ar:c.x,bn:'',en:'',pr:''})});
  const ln=E('div','pl');LINES.push({ln,cs});
  ['ar','bn','en','pr'].forEach((k,ri)=>cs.forEach((c,ci)=>{const e=E('div',(k==='ar'?'a ar':'b '+k)+(c.mk?' mk':'')+(ci===cs.length-1?' lc':''),c[k]);if(c.i!=null)e.dataset.i=c.i;if(c.mk){e.dataset.s=c.s;e.dataset.a=c.a}ln.append(e)}));
  pb.append(ln)});
 pz.append(pb);m.append(pz);
 pb.onclick=e=>{if(e.target.closest('.tip'))return;const c=e.target.closest('[data-i],[data-s]');if(!c){closeTip();return}if(c.dataset.s){location.hash=`#/ayah/${c.dataset.s}/${c.dataset.a}`;return}tip(pb,c,F,+c.dataset.i,P,VR)};
 curFit=async()=>{if(!pb.isConnected)return;await Promise.all([document.fonts.load('22px "Amiri Quran"','ب'),document.fonts.load('12px "Hind Siliguri"','আ')]).catch(()=>{});await document.fonts.ready;
  const W=pb.clientWidth-2;if(W<50)return;
  pb.querySelectorAll('.pl.hd').forEach(ln=>ln.style.setProperty('--hs',Math.max(14,Math.min(W/11,30))+'px'));
  LINES.forEach(({ln,cs})=>{
   const mn=[],fl=[];
   cs.forEach(c=>{const a=tw(c.ar,c.mk?17:SZ.ar,FAR)*1.06+(c.mk?4:8);
    const g=[[c.bn,SZ.bn,FBN],[c.en,SZ.en,FBN],[c.pr,SZ.pr,FBN]];
    mn.push(Math.max(a,...g.map(([t,s,f])=>t?longest(t,s,f)+9:0)));
    fl.push(Math.max(a,...g.map(([t,s,f])=>t?tw(t,s,f)+9:0)))});
   const S=mn.reduce((x,y)=>x+y,0),f=Math.min(1.25,W/S);
   const base=mn.map(x=>x*f),extra=Math.max(0,W-base.reduce((x,y)=>x+y,0));
   const want=fl.map((x,i)=>cs[i].mk?0:Math.max(0,x-mn[i])*f),tw2=want.reduce((x,y)=>x+y,0),give=Math.min(extra,tw2);
   let wd=base.map((x,i)=>x+(tw2>0?give*want[i]/tw2:0));
   const rest=W-wd.reduce((x,y)=>x+y,0),bs=wd.reduce((x,y,i)=>x+(cs[i].mk?0:y),0);
   const out=wd.map((x,i)=>cs[i].mk?x:x+rest*(x/bs));
   ln.style.setProperty('--f',f.toFixed(3));ln.style.gridTemplateColumns=out.map(x=>x.toFixed(2)+'px').join(' ')})};
 fit();return {title:`মুসহাফ · পৃষ্ঠা ${bd(p)}`}}
async function pagePicker(){const l=ls.get('last',{}).p||1;return reader(l)}
// ---------- আয়াত-পাতা ----------
function hadithPanel(a,box){box.textContent='লোড হচ্ছে…';HS(a.s).then(d=>{box.textContent='';const L=d[a.a]||[];
 if(!L.length){box.append(E('p','em','এই আয়াতের সরাসরি উদ্ধৃতি আছে এমন হাদিস পাওয়া যায়নি। (হাদিস-মেলানো শুধু আরবি মতনে আয়াতের হুবহু উদ্ধৃতি ধরে।)'));return}
 L.forEach(h=>{const c=E('div','hd'),t=E('div','tp');t.append(E('span','bk',(BK[h.b]||h.b)+' '+bd(h.n)));
  t.append(E('span','tag'+(h.how==='curated'?' cu':''),h.how==='curated'?'হাতে বাছাই':'আয়াতের উদ্ধৃতি আছে'));
  [...new Set(h.g||[])].forEach(g=>t.append(E('span','tag'+(/daif|maudu/i.test(g)?' gdw':''),GR[g]||g)));
  const b=E('div');b.append(t);const tx=E('div','tx');const bt=[];const set=l=>{tx.className='tx'+(l==='ar'?' ar':'');tx.textContent=h[l]||'—';bt.forEach(x=>x.setAttribute('aria-pressed',x.dataset.l===l))};
  const g=E('div','lg');[['bn','বাংলা'],['en','English'],['ar','আরবি']].forEach(([l,n])=>{const x=E('button','',n,{'data-l':l,'aria-pressed':'false',type:'button'});x.onclick=()=>set(l);g.append(x);bt.push(x)});
  b.append(tx,g);if(h.note)b.append(E('div','note',h.note));c.append(b);box.append(c);set('bn')})})}
function irabPanel(a,box){const ok=a.irab==='masaq';box.append(E('p','lb',ok?"ই'রাব: MASAQ (বিশেষজ্ঞ-যাচাই) · শব্দের সংযোগ: নিয়মে অনুমান":"এই আয়াতে ই'রাব যাচাই-না-করা"));
 if(!a.rel||!a.rel.length){box.append(E('p','em','কোনো সম্পর্ক নেই'));return}
 const c=E('div','card');c.style.padding='6px 14px';a.rel.forEach(r=>{const x=E('div','rl'),f=a.words.filter(w=>r.from.includes(w.i)).map(w=>w.ar).join(' '),t=a.words.filter(w=>r.to.includes(w.i)).map(w=>w.ar).join(' ');
  x.append(E('b','',r.type+(r.conf?' ('+r.conf+')':'')+': '),E('span','ar',f+' ⟷ '+t),document.createTextNode(' — '+r.bn));c.append(x)});box.append(c)}
function wordGrid(y,P){const f=document.createDocumentFragment(),ws=E('div','ws'),det=E('div','det');det.hidden=true;
 y.words.forEach(w=>{const cs=['NOM','ACC','GEN'].find(k=>(w.tags||[]).includes(k))||'',b=E('button','w '+cs,null,{'aria-pressed':'false',type:'button'});
  b.append(E('span','ar',w.ar),E('span','b',w.bn||'—'),E('span','e',w.en||''));const pr=pron(w.en,P);if(pr)b.append(E('span','p','উচ্চারণ: '+pr));
  b.onclick=()=>{const on=b.getAttribute('aria-pressed')!=='true';ws.querySelectorAll('.w').forEach(x=>x.setAttribute('aria-pressed','false'));det.hidden=!on;if(!on)return;b.setAttribute('aria-pressed','true');det.textContent='';
   det.append(E('div','lb',`মূল: ${w.root||'—'} · লেমা: ${w.lem||''}`));if(w.gr)det.append(E('div','',w.gr));
   (w.ir||[]).forEach(it=>{const x=E('div','rl');x.append(E('b','ar',it.t+' '),document.createTextNode([it.rb,it.cb,it.mb?'চিহ্ন: '+it.mb:'',it.o?'(উহ্য)':''].filter(Boolean).join(' · ')));det.append(x)})};ws.append(b)});
 const k=E('div','key');[['nom','মারফূ‘'],['acc','মানসূব'],['gen','মাজরূর']].forEach(([c2,n])=>{const sp=E('span'),i=E('i');i.style.background=`var(--${c2})`;sp.append(i,n);k.append(sp)});
 f.append(ws,k,det);return f}
function trLines(y,P){const d=E('div','trl');const bn=stripNo(y.trBn),en=(y.trEn||'').replace(/^\(\d+\)\s*/,'');
 if(bn){const p=E('p','');p.append(E('b','','বাংলা: '),document.createTextNode(bn));d.append(p)}
 if(en){const p=E('p','en');p.append(E('b','','English: '),document.createTextNode(en));d.append(p);const pr=pron(en,P||{});if(pr){const q=E('p','enp');q.append(E('b','','বাংলা উচ্চারণ: '),document.createTextNode(pr));d.append(q)}}return d}
async function ayah(s,a){const M=await META(),P=await PRON();s=+s;a=+a;
 const y=await loadAyah(s,a);if(!y){m.textContent='আয়াত পাওয়া যায়নি';return {title:'আয়াত'}}
 ls.set('last',{t:'ayah',s,a,p:y.page});const key=s+':'+a;m.textContent='';
 const top=E('div','pager');const mid=E('div','mid');mid.append(E('b','',`সূরা ${surahName(M,s)}`),E('small','',`আয়াত ${bd(a)} / ${bd(M.surahs[s-1].ay)}`));
 const nxt=(ds)=>{let ns=s,na=a+ds;if(na<1){ns--;if(ns<1)return null;na=M.surahs[ns-1].ay}else if(na>M.surahs[s-1].ay){ns++;if(ns>114)return null;na=1}return `#/ayah/${ns}/${na}`};
 const pv=nxt(-1),nx=nxt(1);const L=(h,rot,lbl)=>{const e=h?A(h,'ib',[]):E('span','ib');e.innerHTML=ic(rot?'<path d="M9 5l7 7-7 7"/>':'<path d="M15 5l-7 7 7 7"/>');e.setAttribute('aria-label',lbl);if(!h)e.style.visibility='hidden';return e};
 const sv=E('button','ib bm',null,{type:'button','aria-label':'সংরক্ষণ করুন','aria-pressed':String(isSaved(key))});sv.innerHTML=ic('<path d="M6 3h12v18l-6-4-6 4z"/>');sv.onclick=()=>{const on=toggleSaved(key);sv.setAttribute('aria-pressed',String(on))};
 top.append(L(pv,false,'আগের আয়াত'),mid,sv,L(nx,true,'পরের আয়াত'));m.append(top);
 const big=E('section','card big-ar');big.append(E('div','ar',ayText(y)));m.append(big);
 const tabs=E('div','opts',null,{role:'tablist','aria-label':'আয়াতের অপশন'}),pn=E('div','pn',null,{role:'tabpanel'});
 const T=[['w','শব্দার্থ','অর্থ ও উচ্চারণ'],['t','অনুবাদ','বাংলা ও English'],['g','ব্যাকরণ',"ই'রাব"],['h','হাদিস','সংশ্লিষ্ট']];
 const open=t=>{tabs.querySelectorAll('button').forEach(x=>x.setAttribute('aria-selected',String(x.dataset.t===t)));pn.textContent='';ls.set('tab',t);
  if(t==='w'){pn.append(E('p','hint','শব্দে চাপ দিলে মূল ধাতু ও ব্যাকরণ দেখা যাবে। উচ্চারণ আনুমানিক।'),wordGrid(y,P),trLines(y,P))}
  else if(t==='t'){const c=E('section','card trx');c.append(E('p','',stripNo(y.trBn)||'—'),E('p','en',(y.trEn||'').replace(/^\(\d+\)\s*/,'')));pn.append(c)}
  else if(t==='g')irabPanel(y,pn);else hadithPanel(y,pn)};
 T.forEach(([k,n,sub])=>{const b=E('button','',null,{role:'tab','data-t':k,'aria-selected':'false',type:'button'});b.append(document.createTextNode(n),E('small','',sub));tabs.append(b)});
 tabs.onclick=e=>{const b=e.target.closest('button');b&&open(b.dataset.t)};
 m.append(tabs,pn);open(ls.get('tab','w'));
 const an=E('div','an');an.append(A('#/page/'+y.page,'btn o',[document.createTextNode('মুসহাফে দেখুন')]));m.append(an);
 return {title:`${surahName(M,s)} · ${bd(s)}:${bd(a)}`,back:'#/page/'+y.page}}
// ---------- সংরক্ষিত, সম্পর্কে ----------
async function savedPg(){const M=await META();m.textContent='';const L=saved();
 if(!L.length){m.append(E('p','em','এখনো কিছু সংরক্ষণ করেননি। আয়াত-পাতার উপরের বুকমার্ক বোতামে চাপ দিন।'));return {title:'সংরক্ষিত'}}
 const w=E('div','list');L.forEach(k=>{const [s,a]=k.split(':').map(Number);const r=E('div','card li');r.append(E('span','no',bd(a)),(()=>{const t=E('div','t');t.append(E('b','',`সূরা ${surahName(M,s)}`),E('small','',`আয়াত ${bd(s)}:${bd(a)}`));return t})());
  const go=A(`#/ayah/${s}/${a}`,'btn o',[document.createTextNode('খুলুন')]),rm=E('button','btn o','সরান',{type:'button'});rm.onclick=()=>{toggleSaved(k);savedPg()};r.append(go,rm);w.append(r)});m.append(w);return {title:'সংরক্ষিত'}}
async function about(){m.textContent='';const c=E('section','card about');
 [['শব্দার্থ','SadaqaWorks (MIT)'],["ই'রাব",'MASAQ — বিশেষজ্ঞ-যাচাই (CC BY 3.0)। শব্দের সংযোগ নিয়মে অনুমান করা।'],['অনুবাদ','QuranEnc'],['হাদিস','fawazahmed0/hadith-api (পাবলিক ডোমেইন)। আয়াত↔হাদিস লিংক আরবি মতনে আয়াতের হুবহু উদ্ধৃতি ধরে স্বয়ংক্রিয় মেলানো, হাতে যাচাই-করা নয়।'],['ইংরেজি শব্দার্থের বাংলা উচ্চারণ','CMUdict (BSD) থেকে স্বয়ংক্রিয় রূপান্তর; আনুমানিক, কিছু নাম হাতে বসানো।'],['ফন্ট','Amiri Quran, Hind Siliguri (OFL)']].forEach(([a,b])=>{const d=E('div');d.append(E('b','',a),E('p','lb',b));c.append(d)});m.append(c);return {title:'সম্পর্কে ও উৎস'}}
// ---------- রাউটার ----------
async function route(){nv(false);let h=location.hash||'#/';if(/^#\d+$/.test(h))h='#/page/'+h.slice(1);
 const [,r,x,y]=h.split('/');let res;
 try{res=r===undefined||r===''?await home():r==='surah'?await surahs():r==='juz'?await juz():r==='page'?(x?await reader(x):await pagePicker()):r==='ayah'?await ayah(x,y):r==='shabd'?await SHABD(m,await META(),x,y):r==='saved'?await savedPg():r==='about'?await about():await home()}
 catch(e){m.textContent='কিছু একটা ভুল হয়েছে। আবার চেষ্টা করুন।';console.error(e);res={title:'ডেইলি শিক্ষা'}}
 document.body.classList.toggle('rd',r==='page');if(r!=='page')curFit=null;
 $('ttl').textContent=res.title;document.title=res.title+' — ডেইলি শিক্ষা';const bk=$('bk');bk.hidden=!res.back;bk.onclick=()=>{location.hash=res.back};
 const cur=r==='ayah'?'#/page':'#/'+(r||'');nav.querySelectorAll('a').forEach(a=>a.getAttribute('data-h')===(cur==='#/'?'#/':cur)?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
 window.scrollTo(0,0)}
addEventListener('hashchange',route);route();
})();
