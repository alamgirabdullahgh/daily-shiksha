// ডেইলি রুকিয়ার mushaf.js থেকে কপি করা পাতা-ওল্টানো (cut, paint, begin, end, settle, drag)
window.FLIP=function(O){
 var TR=null,RM=matchMedia("(prefers-reduced-motion:reduce)").matches;
 function cut(W,H,mx,my,nx,ny,sg){
  var r=[[0,0],[W,0],[W,H],[0,H]],o=[];
  for(var i=0;i<4;i++){var a=r[i],b=r[(i+1)%4],da=((a[0]-mx)*nx+(a[1]-my)*ny)*sg,db=((b[0]-mx)*nx+(b[1]-my)*ny)*sg;
   if(da>=0)o.push(a);if(da*db<0){var t=da/(da-db);o.push([a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t])}}
  return o.length<3?"polygon(0 0,0 0,0 0)":"polygon("+o.map(function(p){return p[0].toFixed(1)+"px "+p[1].toFixed(1)+"px"}).join(",")+")";
 }
 function paint(x,y){
  var t=TR,W=t.W,H=t.H,y0=t.y0;
  x=Math.max(0,Math.min(2*W,x));
  y-=.055*(t.dir>0?x:2*W-x)*Math.min(1,(2*W-x)/W*(t.dir>0?1:0)+(t.dir>0?0:x/W));
  [0,H].forEach(function(cy){var dx=x-W,dy=y-cy,d=Math.hypot(dx,dy),m=Math.hypot(W,y0-cy);if(d>m){x=W+dx*m/d;y=cy+dy*m/d}});
  t.x=x;t.y=y;
  var vx=x,vy=y-y0,len=Math.hypot(vx,vy);
  if(len<1){t.up.style.clipPath="";t.flapw.hidden=t.shade.hidden=true;return}
  var nx=vx/len,ny=vy/len,mx=x/2,my=(y+y0)/2,k=mx*nx+my*ny;
  t.flapw.hidden=t.shade.hidden=false;
  t.up.style.clipPath=cut(W,H,mx,my,nx,ny,1);
  t.flap.style.clipPath=cut(W,H,mx,my,nx,ny,-1);
  t.flap.style.transform="matrix("+[1-2*nx*nx,-2*nx*ny,-2*nx*ny,1-2*ny*ny,2*k*nx,2*k*ny].join(",")+")";
  /* ভাঁজের রেখা থেকে দূরত্ব অনুযায়ী আলো-ছায়া */
  var ang=Math.atan2(nx,-ny)*180/Math.PI,L=Math.abs(W*nx)+Math.abs(H*ny),at=function(px,py){return (px-W/2)*nx+(py-H/2)*ny+L/2},p=at(mx,my),w=Math.min(1,len/90),
   g=function(stops){return "linear-gradient("+ang+"deg,"+stops.map(function(q){return q[0]+" "+(p+q[1]).toFixed(1)+"px"}).join(",")+")"};
  t.gl.style.background=g([["rgba(0,0,0,0)",-80],["rgba(0,0,0,.04)",-44],["rgba(0,0,0,.015)",-24],["rgba(0,0,0,.19)",0]]);
  /* নিচের পাতার ওপর ভাঁজের ছায়া: ভাঁজের যে পাশটা খোলা (P0-র দিক) */
  t.shade.style.clipPath=t.flap.style.clipPath;
  t.shade.style.background=g([["rgba(0,0,0,0)",-48*w],["rgba(0,0,0,.28)",0]]);
 }
 function begin(dir,y0){
  var st=O.stage,n=O.page()+dir;if(!st)return false;if(n<1||n>O.total()){O.beyond(dir);return false}
  var cur=st.querySelector(".mq-cur");if(!cur)return false;
  var nw=O.sheet(n),up=dir>0?cur:nw,under=dir>0?nw:cur,W=st.clientWidth,H=st.clientHeight;
  under.style.zIndex=1;up.style.zIndex=3;st.appendChild(nw);
  var shade=document.createElement("div");shade.className="mq-shade";
  var flapw=document.createElement("div");flapw.className="mq-flapw";
  var flap=document.createElement("div");flap.className="mq-flap";
  flap.innerHTML='<div class="mq-gl"></div>';
  flapw.appendChild(flap);st.appendChild(shade);st.appendChild(flapw);
  TR={dir:dir,n:n,cur:cur,nw:nw,up:up,under:under,shade:shade,flapw:flapw,flap:flap,gl:flap.lastChild,W:W,H:H,y0:Math.max(0,Math.min(H,y0)),x:0,y:y0,raf:0};
  paint(dir>0?0:2*W,TR.y0);return true;
 }
 function end(ok){
  var t=TR;if(!t)return;TR=null;cancelAnimationFrame(t.raf);
  t.shade.remove();t.flapw.remove();t.up.style.clipPath="";t.cur.style.zIndex=t.nw.style.zIndex="";
  if(ok){t.cur.remove();t.nw.classList.add("mq-cur");O.mark(t.n)}else t.nw.remove();
 }
 function settle(ok,ms){
  var t=TR;if(!t)return;t.busy=ok?1:-1;
  var tx=(t.dir>0)===ok?2*t.W:0,x0=t.x,y0=t.y,ty=t.y0,lift=t.auto?-t.H*.08:0,t0=0,D=RM?0:ms||Math.max(180,420*Math.abs(tx-x0)/(2*t.W));
  if(!D){end(ok);return}
  (function step(now){if(TR!==t)return;if(!t0)t0=now||performance.now();
   var q=Math.min(1,((now||t0)-t0)/D),k=t.auto?q*q*(3-2*q):1-Math.pow(1-q,3);
   paint(x0+(tx-x0)*k,y0+(ty-y0)*k+lift*Math.sin(Math.PI*k));
   if(q<1)t.raf=requestAnimationFrame(step);else end(ok)})();
 }
 function drag(){
  var st=O.stage,p=null;
  st.addEventListener("pointerdown",function(e){
   if(!e.isPrimary||e.button>0||!e.target.closest(".mq-stage")||e.target.closest("button,a,input"))return;
   if(TR)end(TR.busy===1);
   var r=O.stage.getBoundingClientRect();p={id:e.pointerId,x:e.clientX,y:e.clientY,top:r.top,dir:0,v:0,lx:e.clientX,lt:e.timeStamp}});
  st.addEventListener("pointermove",function(e){
   if(!p||e.pointerId!==p.id)return;
   var dx=e.clientX-p.x,dy=e.clientY-p.y;
   if(!p.dir){if(Math.abs(dx)<8||Math.abs(dx)<Math.abs(dy))return;
    if(!begin(dx>0?1:-1,p.y-p.top))return;p.dir=TR.dir;p.x=e.clientX;dx=0;try{st.setPointerCapture(p.id)}catch(x){}}
   if(!TR){p=null;return}
   if(e.timeStamp>p.lt){p.v=(e.clientX-p.lx)/(e.timeStamp-p.lt);p.lx=e.clientX;p.lt=e.timeStamp}
   paint((p.dir>0?0:2*TR.W)+2*dx,TR.y0+dy*.45)});
  function up(e){
   if(!p||e.pointerId!==p.id)return;var q=p;p=null;if(!q.dir||!TR)return;
   var done=q.dir>0?TR.x/(2*TR.W):1-TR.x/(2*TR.W),v=e.timeStamp-q.lt<90?q.v*q.dir:0;
   settle(e.type!=="pointercancel"&&(v>.35||(v>-.35&&done>.3)));
  }
  st.addEventListener("pointerup",up);st.addEventListener("pointercancel",up);
 }
 drag();
 return {
  stop:function(){if(TR)end(TR.busy===1)},
  turn:function(d){if(TR)end(TR.busy===1);if(!RM&&begin(d,O.stage.clientHeight*.8)){TR.auto=true;settle(true,620)}else if(RM&&begin(d,O.stage.clientHeight*.8))end(true)}
 };
};
