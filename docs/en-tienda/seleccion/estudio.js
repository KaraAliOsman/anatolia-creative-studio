'use strict';
const $=id=>document.getElementById(id);
const player=$('film'), app=$('app');
const [token,initial]=location.hash.slice(1).split('.');
const pad=x=>String(x).padStart(2,'0');
const mime='video/mp4; codecs="avc1.64001f, mp4a.40.2"';
const enc=new TextEncoder();
let key,items=[],current,order=[],filter='',all=false,active=null,noticeTimer,focusPoster;
const urlOf=(blob)=>URL.createObjectURL(blob);
const urlFor=id=>location.pathname+(filter?'?tienda='+items.find(x=>x.group===filter).cityCode:'')+'#'+token+(id===1?'':'.'+id);
const timer=t=>Math.floor(t/60)+':'+pad(Math.round(t%60));
async function openData(bytes,tag) {
 return crypto.subtle.decrypt({name:'AES-GCM',iv:bytes.subarray(0,12),additionalData:enc.encode(tag)},key,bytes.subarray(12));
}
async function read(name,tag){
 const r=await fetch('reels/'+name,{credentials:'omit'});
 if(!r.ok)throw Error('Archivo sin conexión');
 return openData(new Uint8Array(await r.arrayBuffer()),tag);
}
async function image(name,tag) {return urlOf(new Blob([await read(name,tag)],{type:'image/webp'}))}
function msg(message){
 $('notice').textContent=message;$('notice').hidden=false;clearTimeout(noticeTimer);
 noticeTimer=setTimeout(()=>$('notice').hidden=true,2600);
}
function jump(el){$(el).scrollIntoView({behavior:matchMedia('(prefers-reduced-motion: reduce)').matches?'instant':'smooth',block:'start'})}
function makeGrid(){
 $('grid').replaceChildren();
 order=items.filter(v=>!filter||v.group===filter);
 $('order').textContent=filter?filter+' · 3 anuncios':'12 videos en cuatro ciudades';
 for(const v of order){
  const b=document.createElement('button');b.className='tile';b.dataset.id=v.id;
  b.setAttribute('aria-label','Ver '+v.name+', '+v.group+', '+Math.round(v.time)+' segundos');
  b.innerHTML='<span class="thumb"><img loading="lazy" alt=""><span class="ord"></span><i class="triangle"></i><span class="clock"></span></span><span class="caption"></span>';
  b.querySelector('img').src=v.src;b.querySelector('.ord').textContent=pad(order.indexOf(v)+1);
  b.querySelector('.clock').textContent=timer(v.time);b.querySelector('.caption').textContent=v.name; const where=document.createElement('span'); where.textContent=v.group; where.className='where'; b.append(where);
  b.onclick=()=>{select(v.id,true);jump('sala')};
  $('grid').append(b);
 }
 mark();
}
function sequence(){return order.includes(current)?order:items}
function neighbor(dir){const seq=sequence();return seq[seq.indexOf(current)+dir]}
function mark(){
 document.querySelectorAll('.tile').forEach(b=>b.setAttribute('aria-current',Number(b.dataset.id)===current?.id));
 if(!current)return;
 const seq=sequence(),n=seq.indexOf(current);
 $('pos').textContent=pad(n+1);$('total').textContent=pad(seq.length);
 $('progress').style.width=((n+1)/seq.length*100)+'%';
 $('prev').disabled=!n;$('next').disabled=n===seq.length-1;
 const next=seq[n+1]||seq[0];
 $('peek').parentElement.style.visibility=seq.length===1?'hidden':'visible';
 $('peek').previousElementSibling.textContent=n<seq.length-1?'A continuación':'Volver al inicio';
 $('preview').src=next.src;$('peektitle').textContent=next.name+' · '+next.group;
 $('peek').onclick=()=>select(next.id,true);
}
function label(){
 const isOn=!player.paused&&!player.ended;
 app.classList.toggle('playing',isOn);
 $('label').textContent=isOn?'Pausar':player.ended?'Repetir':player.currentTime?'Continuar':'Reproducir';
}
function hideWait(){$('wait').hidden=true;$('again').hidden=true}
function loading(s='Cargando video…'){$('status').textContent=s;$('wait').hidden=false;$('again').hidden=true}
function dispose(){
 if(active){active.abort.abort();URL.revokeObjectURL(active.url||'');active=null}
 player.pause();player.removeAttribute('src');player.load();player.controls=false;
 $('cover').hidden=false;hideWait();
}
function select(id,playNow=false){
 const v=items[id-1]||items[0];dispose();current=v;
 $('cat').textContent=v.group;
 $('duration').textContent=timer(v.time);$('title').textContent=v.name;
 $('title').classList.toggle('compact',v.name.length>22);
 $('story').textContent=v.desc;$('frame').src=v.src;
 player.setAttribute('aria-label',v.name+' · '+v.group+' · Español');
 if(focusPoster)URL.revokeObjectURL(focusPoster);
 image(v.id+'.img','p'+v.id).then(url=>{if(current===v){$('frame').src=url;focusPoster=url}else URL.revokeObjectURL(url)}).catch(()=>{});
 history.replaceState(null,'',urlFor(v.id));mark();label();
 if(playNow)start();
}
function next(dir,playNow=true){const v=neighbor(dir);if(v)select(v.id,playNow)}
function setAll(v){all=v;$('all').setAttribute('aria-pressed',v);$('all').lastElementChild.textContent=v?'En secuencia':'Ver seguidos'}
function failed(job){
 if(active!==job)return;
 job.abort.abort();player.pause();$('cover').hidden=false;player.controls=false;
 loading('No se pudo abrir este video.');$('again').hidden=false;
}
function once(el,event,job){return new Promise((resolve,reject)=>{
 const abort=()=>{cleanup();reject(Error('Cancelado'))},ok=()=>{cleanup();resolve()};
 function cleanup(){el.removeEventListener(event,ok);el.removeEventListener('error',abort);job.abort.signal.removeEventListener('abort',abort)}
 if(job.abort.signal.aborted)return abort();
 el.addEventListener(event,ok,{once:true});el.addEventListener('error',abort,{once:true});job.abort.signal.addEventListener('abort',abort,{once:true});
})}
async function* chunks(id,job){
 const parts=items[id-1].parts;
 for(let j=0;j<parts.length;j++)yield* streamPart(parts[j],job,j);
}
async function* streamPart(id,job,j){
 const r=await fetch((id.startsWith('D')||id.endsWith('CL')?'reels/':'../reels/')+id+'.dat',{signal:job.abort.signal,credentials:'omit'});
 if(!r.ok)throw Error('Video sin conexión');
 const reader=r.body.getReader();let block=new Uint8Array(4),offset=0,n=0,received=0;
 const total=Number(r.headers.get('content-length'));
 for(;;){
  const {done,value}=await reader.read();if(done)break;
  received+=value.byteLength;
  if(job.simple && total && active===job)$('status').textContent='Cargando '+Math.floor((j?85:0)+(j?15:85)*received/total)+' %';
  for(let i=0;i<value.byteLength;){
   const size=Math.min(block.length-offset,value.byteLength-i);
   block.set(value.subarray(i,i+size),offset);i+=size;offset+=size;
   if(offset<block.length)continue;
   offset=0;
   if(block.length===4){
    const length=new DataView(block.buffer).getUint32(0);
    if(length<28||length>16e6)throw Error('Fragmento incorrecto');
    block=new Uint8Array(length);
   }else{
    const part=await openData(block,id+'/'+n);
    if(active!==job)return;
    block=new Uint8Array(4);n++;yield part
   }
  }
 }
 if(offset||block.length!==4||n<2)throw Error('Video incompleto');
}
function requestPlay(job){
 player.muted=false;
 const result=player.play();
 if(result)result.catch(e=>{
  if(active!==job||e.name==='AbortError')return;
  if(e.name==='NotAllowedError'){hideWait();$('cover').hidden=false;player.controls=true;label()}
  else if(!job.simple)start(true);
  else failed(job);
 });
}
async function start(simple=false){
 dispose();loading();
 const id=current.id;
 const job=active={id,abort:new AbortController(),url:'',simple:simple||!(window.MediaSource && MediaSource.isTypeSupported(mime))};
 try{
  if(!job.simple){
   const ms=new MediaSource(),ready=once(ms,'sourceopen',job);
   player.src=job.url=urlOf(ms);requestPlay(job);
   await ready;if(active!==job)return;
   const sb=ms.addSourceBuffer(mime);ms.duration=current.time;
   for await(const part of chunks(id,job)){
    if(active!==job)return;
    sb.appendBuffer(part);await once(sb,'updateend',job)
   }
   if(active===job&&ms.readyState==='open')ms.endOfStream()
  }else{
   const parts=[];
   for await(const part of chunks(id,job))parts.push(part);
   if(active!==job)return;
   player.src=job.url=urlOf(new Blob(parts,{type:'video/mp4'}));requestPlay(job)
  }
 }catch(e){if(active!==job)return;if(!job.simple)return start(true);failed(job)}
}
function toggle(){
 if(!active||active.abort.signal.aborted)return start();
 if(!player.src)return;
 if(player.paused){if(player.ended)player.currentTime=0;requestPlay(active)}
 else player.pause();
}
player.onplaying=()=>{if(active){$('cover').hidden=true;hideWait();player.controls=true;label()}};
player.onpause=label;
player.onended=()=>{label();if(all&&neighbor(1))next(1);else{if(all)setAll(false);$('cover').hidden=false;player.controls=false}};
player.onerror=()=>{const j=active;if(j&&!j.abort.signal.aborted){if(!j.simple)start(true);else failed(j)}};
$('play').onclick=toggle;$('cover').onclick=toggle;$('again').onclick=()=>start();
$('all').onclick=()=>{setAll(!all);if(all){if(player.ended&&!neighbor(1))select(sequence()[0].id,true);else if(player.paused)toggle()}};
$('next').onclick=()=>next(1);$('prev').onclick=()=>next(-1);
$('up').onclick=()=>jump('sala');$('indice').onclick=()=>jump('lista');
$('retry').onclick=()=>location.reload();
$('share').onclick=async()=>{
 try{await navigator.clipboard.writeText(location.href);msg('Enlace copiado. Abre este video y la colección completa.')}
 catch{$('fullUrl').value=location.href;$('dialog').showModal();$('fullUrl').select()}
};
$('closeDialog').onclick=()=>$('dialog').close();
document.querySelectorAll('[data-filter]').forEach(b=>b.onclick=()=>{
 filter=b.dataset.filter;document.querySelectorAll('[data-filter]').forEach(a=>a.setAttribute('aria-pressed',a===b));
 makeGrid();if(!order.includes(current))select(order[0].id);else history.replaceState(null,"",urlFor(current.id));
});
document.addEventListener('keydown',e=>{
 if(e.ctrlKey||e.metaKey||e.altKey||e.shiftKey||!current||$('dialog').open||['INPUT','VIDEO'].includes(e.target.tagName))return;
 if(e.key==='ArrowRight'||e.key==='ArrowLeft'){e.preventDefault();next(e.key==='ArrowRight'?1:-1,!player.paused);jump('sala')}
 if(e.code==='Space'&&e.target.tagName==='BODY'){e.preventDefault();toggle()}
});
window.addEventListener('hashchange',()=>location.reload());
async function init(){
 try{
  if(!token||token.length!==43)throw Error('acceso');
  const bytes=Uint8Array.from(atob(token.replaceAll('-','+').replaceAll('_','/')+'='),c=>c.charCodeAt(0));
  key=await crypto.subtle.importKey('raw',bytes,'AES-GCM',false,['decrypt']);
  items=JSON.parse(new TextDecoder().decode(await read('menu.dat','menu')));
  for(const item of items)item.src='data:image/webp;base64,'+item.poster;
  $('access').hidden=true;app.hidden=false;
  const city=new URLSearchParams(location.search).get('tienda');
  filter=items.find(x=>x.cityCode===city)?.group||'';
  document.querySelectorAll('[data-filter]').forEach(x=>x.setAttribute('aria-pressed',x.dataset.filter===filter));
  makeGrid();select(order.find(x=>x.id===Number(initial))?.id||order[0].id);
  image('telon.img','bg').then(url=>$('textile').src=url).catch(()=>{});
 }catch(e){
  $('accessText').textContent=!token||e.name==='OperationError'||e.message==='acceso'?'Para ver los videos, abre el enlace completo que te compartieron.':'No se pudo cargar la presentación. Revisa la conexión y vuelve a intentarlo.';
  $('retry').hidden=!token;
 }
}
init();
