"""Build p4-study-photos/head-nerves.html: 2-panel left-lateral schematic of head nerves + their holes, tap reveal."""
import json, sys
OUT='/home/claude/repo/p4-study-photos/head-nerves.html'
# nerve: [name, path, width, pin(x,y)]   holes: [name, (x,y), pin(x,y)]
P1=dict(vb="216 140 236 142",title="Panel 1 · Orbit (CN I–IV, VI + ophthalmic V1)",
N=[
["Olfactory (first cranial) nerve","M318 186 L298 182 M318 192 L298 192 M318 198 L298 202",1.1,[306,162],[306,184]],
["Optic (second cranial) nerve","M380 226 L322 222 L266 208",2.4,[232,240],[290,214]],
["Oculomotor (third cranial) nerve","M392 236 L334 236 L292 236 L262 228",1.6,[262,252],[276,232]],
["Ciliary ganglion","",0,[310,258],[292,236]],
["Trochlear (fourth cranial) nerve","M414 160 L376 196 L334 236 L296 212 L262 190",1.2,[420,192],[396,177]],
["Trigeminal (fifth cranial) nerve","M438 250 L396 250",3,None],
["Ophthalmic nerve","M396 250 L334 236 L314 230",1.8,[368,262],[364,244]],
["Frontal nerve","M314 230 L278 190 L240 168",1.1,None],
["Infratrochlear nerve","M312 228 L284 214 L234 196",1,None],
["Ethmoidal nerve","M316 228 L300 196 L286 166",1,None],
["Ciliary nerves","M310 232 L270 216",0.9,[286,254],[290,224]],
["Abducent (sixth cranial) nerve","M430 262 L334 236 L306 226 L266 222",1.1,[412,270],[402,255]]],
H=[
["Cribriform plate",[318,192],[332,170]],
["Optic canal",[322,222],[330,206]],
["Orbital fissure",[334,236],[338,262]],
["Ethmoidal foramen",[300,196],[312,176]]])
P1b=dict(vb="90 204 330 116",title="Panel 2 · Maxillary nerve (V2)",
N=[
["Maxillary nerve","M396 250 L346 252 L302 258 L262 248",2.4,[370,236],[372,251]],
["Zygomatic nerve","M300 256 L272 232 L252 222",1.1,None],
["Pterygopalatine ganglion","",0,[300,284],[290,262]],
["Pterygopalatine nerve","M286 256 L272 274",1.3,[290,300],[280,265]],
["Minor palatine nerve","M272 274 L304 300",1,None],
["Major palatine nerve","M272 274 L230 284 L170 290",1,None],
["Caudal nasal nerve","M272 274 L232 254 L190 252",1,None],
["Infraorbital nerve","M262 248 L170 250 L118 250",1.8,None],
["Superior alveolar branches","M222 250 L218 268 M180 250 L176 268",1,[204,280],[219,264]]],
H=[
["Round foramen",[346,252],[352,272]],
["Alar canal (exits at rostral alar foramen)",[302,258],[318,276]],
["Maxillary foramen",[262,248],[254,232]],
["Infraorbital foramen",[118,250],[118,232]],
["Sphenopalatine foramen",[232,254],[222,238]],
["Caudal palatine foramen",[230,284],[240,302]],
["Major palatine foramen",[176,290],[188,306]]])
P2=dict(vb="100 150 400 230",title="Panel 3 · Mandibular nerve (V3) + facial nerve (CN VII)",
N=[
["Trigeminal (fifth cranial) nerve","M440 250 L396 252 L376 264",2.6,[410,236],[418,251]],
["Mandibular nerve (V3)","M376 264 L364 290",2.2,[346,276],[370,277]],
["Lingual nerve","M364 290 L320 328 L232 324",1.3,None],
["Inferior alveolar nerve","M364 290 L354 302 L250 298 L134 294",1.3,None],
["Mylohyoid nerve","M360 296 L336 348",1,None],
["Auriculotemporal nerve","M376 268 L420 232 L446 190",1,None],
["Facial (seventh cranial) nerve","M452 236 L438 242 L454 272 L440 294",2.2,[476,250],[446,256]],
["Auriculopalpebral nerve","M440 294 L420 270 L404 222",1.3,[404,300],[426,280]],
["Rostral auricular branches","M406 226 L444 186 L468 170",0.9,None],
["Palpebral branches","M406 228 L330 212 L270 200",0.9,None],
["Dorsal buccal branch","M440 294 L330 284 L190 272",1.3,None],
["Ventral buccal branch","M440 296 L330 318 L182 308",1.3,None],
["Vestibulocochlear (eighth cranial) nerve","M452 236 L434 230 L462 226",1.4,[470,214],[458,227]]],
H=[
["Oval foramen",[376,264],[366,246]],
["Mandibular foramen",[354,302],[346,316]],
["Mental foramina",[136,294],[136,312]],
["Internal acoustic meatus",[440,234],[428,214]],
["Stylomastoid foramen",[454,272],[468,282]]])
P2b=dict(vb="360 220 290 270",title="Panel 4 · Caudal cranial nerves (CN IX–XII) + ganglia",
N=[
["Glossopharyngeal (ninth cranial) nerve","M476 262 L452 316 L420 322",1.3,None],
["Proximal ganglion of the vagus","",0,[504,236],[480,258]],
["Distal ganglion of the vagus","",0,[540,292],[490,296]],
["Vagus (tenth cranial) nerve","M480 258 L490 296 L544 360 L604 430",2,None],
["Cranial laryngeal nerve","M490 300 L468 360 L456 386",1.1,None],
["Pharyngeal plexus","",0,[420,300],[454,320]],
["Caudal laryngeal nerve","M604 470 L524 430 L470 394",1.1,[612,452],[588,462]],
["Cranial cervical ganglion","",0,[548,322],[504,312]],
["Accessory (eleventh cranial) nerve","M482 262 L520 290 L612 326",1.3,None],
["Hypoglossal (twelfth cranial) nerve","M496 258 L476 318 L424 350 L392 352",1.5,None]],
H=[
["Jugular foramen (exits at tympano-occipital fissure)",[480,262],[462,242]],
["Hypoglossal canal",[496,258],[516,250]]])
FLOOR='''<path d="M50 262 Q58 238 110 226 L230 176 Q300 128 420 132 Q500 138 530 190 L620 300 L640 330" fill="none" stroke="#b9a6c8" stroke-width="1.2" stroke-dasharray="5 4"/>
<path d="M50 262 Q52 285 90 290 L330 318 Q370 326 392 340 Q430 372 470 386 L640 440" fill="none" stroke="#b9a6c8" stroke-width="1.2" stroke-dasharray="5 4"/>
<path d="M90 276 L300 300 Q340 306 360 290 L372 250" fill="none" stroke="#e3d6ee" stroke-width="0.8"/>
<ellipse cx="398" cy="200" rx="84" ry="56" fill="#f6f0fa" stroke="#d9c8e8"/><text x="420" y="196">brain</text>
<circle cx="248" cy="206" r="16" fill="none" stroke="#b9a6c8"/><path d="M455 160 L478 92 L512 168" fill="none" stroke="#b9a6c8"/>
<text x="40" y="330">Rostral (nose)</text><text x="560" y="120">Caudal (neck)</text><text x="160" y="330" class="dim">mandible</text>'''
page='''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Head Nerves Trace</title>
<style>body{margin:0;background:#fff9fd;color:#493451;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}.wrap{max-width:820px;margin:auto;padding:16px}
.back{display:inline-block;margin:0 0 10px;padding:8px 14px;border-radius:999px;background:#f3eafb;color:#65328c;font-weight:800;text-decoration:none}
.hero{color:#fff;background:linear-gradient(135deg,#5d347e,#8855b8 55%,#df78ad);padding:18px;border-radius:22px;margin-bottom:10px}.hero h1{margin:0;font-size:22px}.hero p{margin:6px 0 0;font-size:14px}
button{font:inherit;font-weight:800;border:0;border-radius:12px;padding:10px 14px;background:#f3eafb;color:#65328c}
h2{font-size:18px;color:#512888;margin:22px 0 8px}.card{background:#fff;border:1px solid #eadff2;border-radius:18px;padding:8px}
.list{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:4px 12px;font-size:15px;margin-top:8px}.list div{cursor:pointer;padding:6px 8px;border-radius:8px}
.lh{font-size:13px;font-weight:800;color:#8a6b99;margin:10px 0 0}.key{font-size:13px;color:#8a6b99;margin:6px 2px}
svg text{font-family:inherit;fill:#8a6b99}.pn text{fill:#493451;font-weight:700;font-size:9px}</style></head><body><div class="wrap">
<a class="back" href="index.html">← Study Photos</a>
<div class="hero"><h1>⚡ Head nerves + their holes · trace it</h1><p>Left side of head · nose left, neck right, dorsal up. Yellow circles = nerves (numbers) · purple squares = holes (letters). Tap a marker or a row to reveal. Say it out loud first.</p></div>
<div style="display:flex;gap:8px;flex-wrap:wrap;align-items:center"><button onclick="setAll(true)">Reveal all</button><button onclick="setAll(false)">Hide all</button><span id="ct" style="font-size:14px;color:#8a6b99;font-weight:700"></span></div>
<div id="panels"></div>
<p class="key">Schematic: accurate for which hole each nerve uses and which way it runs (dorsal, ventral, rostral), not exact scale.</p>
<script>
const PANELS=__DATA__, FLOOR=__FLOOR__;
const NS="http://www.w3.org/2000/svg";const st=[];
function el(t,a,p){const e=document.createElementNS(NS,t);for(const k in a)e.setAttribute(k,a[k]);p.appendChild(e);return e}
PANELS.forEach((P,pi)=>{const box=document.getElementById('panels');
 const h=document.createElement('h2');h.textContent=P.title;box.appendChild(h);
 const card=document.createElement('div');card.className='card';box.appendChild(card);
 card.innerHTML='<svg width="100%" viewBox="'+P.vb+'" style="font-size:'+(12*(+P.vb.split(' ')[2])/680*1.6)+'px">'+FLOOR+'<g class="nv" fill="none" stroke="#d9a400" stroke-linecap="round" stroke-linejoin="round"></g><g class="hl"></g><g class="pn"></g></svg>';
 const K=(+P.vb.split(' ')[2])/680;const svg=card.querySelector('svg'),nv=svg.querySelector('.nv'),hl=svg.querySelector('.hl'),pn=svg.querySelector('.pn');
 const L1=document.createElement('div');L1.className='lh';L1.textContent='Nerves';box.appendChild(L1);const l1=document.createElement('div');l1.className='list';box.appendChild(l1);
 const L2=document.createElement('div');L2.className='lh';L2.textContent='Holes';box.appendChild(L2);const l2=document.createElement('div');l2.className='list';box.appendChild(l2);
 P.N.forEach((a,i)=>{if(a[2])el('path',{d:a[1],'stroke-width':a[2]*Math.max(K*1.6,0.6)},nv);else el('circle',{cx:a[4][0],cy:a[4][1],r:7*K*1.6,fill:'#d9a400',stroke:'#8a6a00','stroke-width':1.2*K},nv);});
 P.H.forEach(h=>{el('circle',{cx:h[1][0],cy:h[1][1],r:5*K*1.6,fill:'#fff',stroke:'#512888','stroke-width':2.2*K},hl)});
 function pin(label,xy,kind,name,list){const R=11*K*1.6;const g=el('g',{style:'cursor:pointer'},pn);let s;
  if(kind=='n')s=el('circle',{cx:xy[0],cy:xy[1],r:R,fill:'#fff6cc',stroke:'#b38600','stroke-width':1.5*K},g);
  else s=el('rect',{x:xy[0]-R,y:xy[1]-R,width:2*R,height:2*R,rx:3*K,fill:'#efe6f8',stroke:'#512888','stroke-width':1.5*K},g);
  const t=el('text',{x:xy[0],y:xy[1]+0.5*K,'text-anchor':'middle','dominant-baseline':'central',style:'font-size:'+(13*K*1.6)+'px'},g);t.textContent=label;
  const row=document.createElement('div');list.appendChild(row);const o={open:false,s,row,name,label,kind};st.push(o);
  const tog=()=>{o.open=!o.open;draw(o);count()};g.addEventListener('click',tog);row.addEventListener('click',tog);draw(o)}
 P.N.forEach((a,i)=>{let xy=a[3];
  if(a[2]&&!a[3]){const nums=a[1].match(/-?[\\d.]+/g).map(Number),n=nums.length,ex=nums[n-2],ey=nums[n-1],px=nums[n-4],py=nums[n-3];let dx=ex-px,dy=ey-py,d=Math.hypot(dx,dy)||1;xy=[ex+dx/d*16*K*1.6,ey+dy/d*16*K*1.6];}
  else if(a[4]){el('line',{x1:a[3][0],y1:a[3][1],x2:a[4][0],y2:a[4][1],stroke:'#b38600','stroke-width':1.2*K,'stroke-dasharray':(3*K)+' '+(3*K)},pn);}
  pin(String(i+1),xy,'n',a[0],l1)});
 P.H.forEach((h,i)=>el('line',{x1:h[1][0],y1:h[1][1],x2:h[2][0],y2:h[2][1],stroke:'#512888','stroke-width':1.2*K,'stroke-dasharray':(3*K)+' '+(3*K)},pn));P.H.forEach((h,i)=>pin(String.fromCharCode(65+i),h[2],'h',h[0],l2));
});
function draw(o){o.row.innerHTML='<b style="color:'+(o.kind=='n'?'#9a7000':'#512888')+'">'+o.label+'</b>  '+(o.open?o.name:'?');o.row.style.background=o.open?(o.kind=='n'?'#fff3c4':'#efe6f8'):'transparent';
 o.s.setAttribute('fill',o.open?(o.kind=='n'?'#ffd84d':'#c9b2e6'):(o.kind=='n'?'#fff6cc':'#efe6f8'))}
function setAll(v){st.forEach(o=>{o.open=v;draw(o)});count()}
function count(){document.getElementById('ct').textContent=st.filter(o=>o.open).length+' of '+st.length+' revealed'}
count();
</script></div></body></html>'''
page=page.replace('__DATA__',json.dumps([P1,P1b,P2,P2b])).replace('__FLOOR__',json.dumps(FLOOR))
open(OUT,'w').write(page)
print('ok')
