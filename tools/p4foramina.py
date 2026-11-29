"""Build p4-study-photos/foramina.html: tap-to-flip pairs (hole -> what passes; nerve -> which holes)."""
import json, sys, html
HOLES=[
("Cribriform plate","Olfactory (first cranial) nerve, CN I","Ethmoid bone; the fibers run from the nasal mucosa to the olfactory bulb"),
("Optic canal","Optic (second cranial) nerve, CN II","The most rostral nerve exit on the cranial floor"),
("Orbital fissure","Oculomotor (CN III) · Trochlear (CN IV) · Ophthalmic nerve (V1, first branch of trigeminal CN V) · Abducent (CN VI)","The 3 eye-movement nerves plus V1 leave together into the orbit"),
("Round foramen","Maxillary nerve (V2, second branch of trigeminal CN V)","Opens into the alar canal"),
("Alar canal","Maxillary nerve (V2) and maxillary artery","Tunnel in the sphenoid; caudal alar foramen = entry, rostral alar foramen = exit"),
("Caudal alar foramen","Maxillary artery (enters the alar canal)","Entry end of the alar canal"),
("Rostral alar foramen","Maxillary nerve (V2) and maxillary artery (exit the alar canal)","Opens into the pterygopalatine fossa"),
("Oval foramen","Mandibular nerve (V3, third branch of trigeminal CN V)","Lateral to the foramen lacerum"),
("Canal for the trigeminal nerve","Trigeminal (fifth cranial) nerve, CN V","In the petrous temporal bone; V splits into V1, V2, V3"),
("Internal acoustic meatus","Facial (seventh cranial) nerve, CN VII · Vestibulocochlear (eighth cranial) nerve, CN VIII","Inside the cranium, on the petrous temporal bone"),
("Stylomastoid foramen","Facial (seventh cranial) nerve, CN VII (where it leaves the skull)","Caudal to the external acoustic meatus"),
("Jugular foramen","Glossopharyngeal (CN IX) · Vagus (CN X) · Accessory (CN XI)","Inside the cranium; exits externally through the tympano-occipital fissure"),
("Tympano-occipital fissure","Glossopharyngeal (CN IX) · Vagus (CN X) · Accessory (CN XI) · internal carotid artery","External slit between the tympanic bulla and occipital bone"),
("Hypoglossal canal","Hypoglossal (twelfth cranial) nerve, CN XII","The most caudal nerve exit, next to the occipital condyle"),
("Foramen magnum","Spinal cord · spinal roots of the accessory nerve (CN XI) enter here","XI's spinal rootlets climb up from the cervical cord"),
("Infraorbital foramen","Infraorbital nerve (branch of V2) and infraorbital artery","Exit onto the face, above the upper fourth premolar"),
("Maxillary foramen","Infraorbital nerve (V2) and infraorbital artery (enter the infraorbital canal)","Caudal opening in the orbit floor"),
("Sphenopalatine foramen","Caudal nasal nerve (V2) and sphenopalatine artery","Into the nasal cavity"),
("Caudal palatine foramen","Major palatine nerve (V2) and major palatine artery (enter)","Entry of the palatine canal"),
("Major palatine foramen","Major palatine nerve (V2) and major palatine artery (exit onto the hard palate)","On the hard palate, at the level of the upper fourth premolar"),
("Minor palatine foramen","Minor palatine nerve (V2) and minor palatine artery","To the soft palate"),
("Mandibular foramen","Inferior alveolar nerve (branch of V3) and artery (enter the mandibular canal)","Medial side of the ramus of the mandible"),
("Mandibular canal","Inferior alveolar nerve (V3) and inferior alveolar artery","Runs inside the body of the mandible"),
("Mental foramina","Mental nerves (from the inferior alveolar nerve, V3) and mental arteries","Exits on the lateral mandible; usually rostral, middle, and caudal"),
("Alveolar canals","Alveolar nerves and vessels to the tooth roots","In the maxilla"),
("Musculotubal canal","Auditory tube and tensor veli palatini muscle","No nerve: connects the middle ear to the pharynx"),
("Foramen lacerum","Internal carotid artery (loops through it)","No nerve; between the basisphenoid and petrous temporal bone"),
("Retroarticular foramen","Retroarticular vein","No nerve; caudal to the temporomandibular joint"),
("Condyloid canal","Vein connecting the sigmoid sinus to the vertebral venous plexus","No nerve; inside the occipital bone, near the hypoglossal canal"),
("Foramen for the dorsal sagittal sinus","Dorsal sagittal sinus (venous)","No nerve"),
("Transverse canals","Transverse sinus (venous)","No nerve; inside the occipital bone"),
]
NERVES=[
("CN I · Olfactory","Cribriform plate"),
("CN II · Optic","Optic canal"),
("CN III · Oculomotor","Orbital fissure"),
("CN IV · Trochlear","Orbital fissure"),
("CN V · Trigeminal","Canal for the trigeminal nerve → V1 orbital fissure · V2 round foramen → alar canal · V3 oval foramen"),
("V1 · Ophthalmic nerve","Orbital fissure"),
("V2 · Maxillary nerve","Round foramen → alar canal → rostral alar foramen"),
("V3 · Mandibular nerve","Oval foramen"),
("CN VI · Abducent","Orbital fissure"),
("CN VII · Facial","In: internal acoustic meatus · Out: stylomastoid foramen"),
("CN VIII · Vestibulocochlear","Internal acoustic meatus"),
("CN IX · Glossopharyngeal","Jugular foramen → tympano-occipital fissure"),
("CN X · Vagus","Jugular foramen → tympano-occipital fissure"),
("CN XI · Accessory","Spinal roots in through the foramen magnum · Out: jugular foramen → tympano-occipital fissure"),
("CN XII · Hypoglossal","Hypoglossal canal"),
("Infraorbital nerve (V2)","In: maxillary foramen · Out: infraorbital foramen"),
("Inferior alveolar nerve (V3)","In: mandibular foramen · through: mandibular canal · Out: mental foramina (as mental nerves)"),
]
import re as _re
_s=open('/home/claude/repo/p4-study-photos/lab28.html').read(); MAP={}
for m in _re.finditer(r'<div class="t" id="(t\d+[a-c]?)".*?<div class="ph">(.*?)</div><div class="src">(.*?)</div>.*?<div class="n">([^<]*)',_s,_re.S):
  MAP.setdefault(m.group(4).strip(),[]).append([_re.search(r'src="([^"?]+)',m.group(2)).group(1),_re.findall(r'left:([\d.]+)%;top:([\d.]+)%;width:([\d.]+)%;height:([\d.]+)%',m.group(2))])
def pics(name,k=2):
  L=MAP.get(name,[]); real=[x for x in L if '/dg_' not in x[0]]; dg=[x for x in L if '/dg_' in x[0]]
  return (real[:1]+dg[:1]+real[1:])[:k]
NH={"CN I · Olfactory":["Cribriform plate"],"CN II · Optic":["Optic canal"],"CN III · Oculomotor":["Orbital fissure"],"CN IV · Trochlear":["Orbital fissure"],
"CN V · Trigeminal":["Canal for the trigeminal nerve"],"V1 · Ophthalmic nerve":["Orbital fissure"],"V2 · Maxillary nerve":["Round foramen","Alar canal"],"V3 · Mandibular nerve":["Oval foramen"],
"CN VI · Abducent":["Orbital fissure"],"CN VII · Facial":["Internal acoustic meatus","Stylomastoid foramen"],"CN VIII · Vestibulocochlear":["Internal acoustic meatus"],
"CN IX · Glossopharyngeal":["Jugular foramen","Tympano-occipital fissure"],"CN X · Vagus":["Jugular foramen","Tympano-occipital fissure"],"CN XI · Accessory":["Jugular foramen","Tympano-occipital fissure"],
"CN XII · Hypoglossal":["Hypoglossal canal"],"Infraorbital nerve (V2)":["Maxillary foramen","Infraorbital foramen"],"Inferior alveolar nerve (V3)":["Mandibular foramen","Mental foramina"]}
def npics(n):
  out=[]
  for h in NH.get(n,[]): out+=[(h,x[0]) for x in pics(h,1 if len(NH[n])>1 else 2)]
  return out
data={"holes":[{"f":a,"b":b,"n":c,"p":[(a,x[0]) for x in pics(a)],"fp":([x for x in MAP.get(a,[]) if "/dg_" in x[0]]+pics(a,1))[:1]} for a,b,c in HOLES],"nerves":[{"f":a,"b":b,"n":"","p":npics(a)} for a,b in NERVES]}
ts=sys.argv[1] if len(sys.argv)>1 else "0"
page='''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Foramina Pairs</title>
<style>body{margin:0;background:#fff9fd;color:#493451;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}.wrap{max-width:760px;margin:auto;padding:18px}
.hero{color:#fff;background:linear-gradient(135deg,#5d347e,#8855b8 55%,#df78ad);padding:20px;border-radius:24px;margin-bottom:12px}.hero h1{margin:0;font-size:23px}.hero p{margin:6px 0 0}
.back{display:inline-block;margin:0 0 10px;padding:8px 14px;border-radius:999px;background:#f3eafb;color:#65328c;font-weight:800;text-decoration:none}
.tabs{display:flex;gap:8px;margin:8px 0}.tabs button,.ctl button{font:inherit;font-weight:800;border:0;border-radius:12px;padding:10px 12px;background:#f3eafb;color:#65328c}.tabs button.on{background:#512888;color:#fff}
.card{background:#fff;border:1px solid #eadff2;border-radius:22px;min-height:230px;padding:22px;display:flex;flex-direction:column;justify-content:center;text-align:center;cursor:pointer;box-shadow:0 6px 18px rgba(81,40,136,.08)}
.card .k{font-size:13px;font-weight:800;color:#b0306a;letter-spacing:.04em}.card .f{font-size:26px;font-weight:900;color:#512888;margin:8px 0}.card .b{display:none;font-size:20px;font-weight:800;color:#2f2236;margin-top:12px;line-height:1.35}.card .n{display:none;font-size:15px;color:#8a6b99;margin-top:10px}
.card.open .b,.card.open .n,.card.open .pics{display:block}.fp{position:relative;display:inline-block;margin:8px auto 0;max-width:100%}.fp img{max-height:190px;max-width:100%;border-radius:12px;display:block}.fp .bl{position:absolute;backdrop-filter:blur(9px);-webkit-backdrop-filter:blur(9px);background:rgba(255,255,255,.15);border-radius:6px}.card.open .fp .bl{backdrop-filter:none;-webkit-backdrop-filter:none;background:none}.pics{display:none;margin-top:12px}.pics figure{margin:10px 0}.pics img{width:100%;border-radius:14px}.pics figcaption{font-size:13px;font-weight:800;color:#b0306a;margin-top:4px}.card .tap{color:#d94f7f;font-weight:800;margin-top:14px}.card.open .tap{display:none}
.ctl{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin:12px 0}.pos{text-align:center;color:#8a6b99;font-weight:700}
.end{text-align:center;color:#b0306a;font-weight:800;display:none}</style></head><body><div class="wrap">
<a class="back" href="index.html?v=TS">← Study Photos</a>
<div class="hero"><h1>🕳️ Foramen ↔ Nerve pairs</h1><p>Tap to flip · swipe ← → for next/previous. Say the answer out loud first. 5 practical questions ride on this (Lab 28 foramina 2 + Lab 33 "name and number" 3).</p></div>
<div class="tabs"><button id="m0" class="on" onclick="mode(0)">Hole → what passes</button><button id="m1" onclick="mode(1)">Nerve → which hole</button></div>
<div class="pos" id="pos"></div>
<div class="card" id="card" onclick="if(!sw)flip();sw=false"><div class="k" id="k"></div><div class="fp" id="fp"></div><div class="f" id="f"></div><div class="b" id="b"></div><div class="n" id="n"></div><div class="pics" id="pics"></div><div class="tap">💗 TAP TO FLIP</div></div>
<div class="end" id="end">🎉 Last card · tap 🎲 Shuffle to go again</div>
<div class="ctl"><button onclick="go(-1)">◀ Prev</button><button onclick="flip()">Reveal</button><button onclick="go(1)">Next ▶</button><button onclick="shuf()">🎲 Shuffle</button><button onclick="reset()">↺ Reset</button></div>
<script>const D=DATA;let M=0,L=D.holes.slice(),i=0;
function show(){const c=L[i];document.getElementById('card').classList.remove('open');document.getElementById('k').textContent=M?'WHICH HOLE(S)?':'WHAT PASSES THROUGH?';
document.getElementById('f').textContent=c.f;document.getElementById('b').textContent=c.b;document.getElementById('n').textContent=c.n;const fp=(!M&&c.fp&&c.fp.length)?c.fp[0]:null;document.getElementById('fp').innerHTML=fp?('<img src="'+fp[0]+'?v=TS" alt="">'+fp[1].map(b=>'<span class="bl" style="left:'+b[0]+'%;top:'+b[1]+'%;width:'+b[2]+'%;height:'+b[3]+'%"></span>').join('')):'';
document.getElementById('pics').innerHTML=M?c.p.map(x=>'<figure><img loading="lazy" src="'+x[1]+'?v=TS" alt=""><figcaption>📍 '+x[0]+'</figcaption></figure>').join(''):'';
document.getElementById('pos').textContent=(i+1)+' / '+L.length;document.getElementById('end').style.display=i==L.length-1?'block':'none';}
function flip(){document.getElementById('card').classList.toggle('open')}
function go(d){i=Math.max(0,Math.min(L.length-1,i+d));show()}
function shuf(){for(let j=L.length-1;j>0;j--){const r=Math.floor(Math.random()*(j+1));[L[j],L[r]]=[L[r],L[j]]}i=0;show()}
function reset(){L=(M?D.nerves:D.holes).slice();i=0;show()}
function mode(m){M=m;document.getElementById('m0').className=m?'':'on';document.getElementById('m1').className=m?'on':'';reset()}
let sx=null,sy=null,sw=false;const cd=document.getElementById('card');
cd.addEventListener('touchstart',e=>{sx=e.touches[0].clientX;sy=e.touches[0].clientY;sw=false},{passive:true});
cd.addEventListener('touchend',e=>{if(sx===null)return;const dx=e.changedTouches[0].clientX-sx,dy=e.changedTouches[0].clientY-sy;sx=null;
 if(Math.abs(dx)>50&&Math.abs(dx)>Math.abs(dy)*1.5){sw=true;go(dx<0?1:-1);}},{passive:true});
document.addEventListener('keydown',e=>{if(e.key=='ArrowRight'||e.key=='PageDown')go(1);else if(e.key=='ArrowLeft'||e.key=='PageUp')go(-1);else if(e.key==' '||e.key=='Enter'){e.preventDefault();flip()}});show();</script></div></body></html>'''
page=page.replace('DATA',json.dumps(data)).replace('TS',ts)
open('/home/claude/repo/p4-study-photos/foramina.html','w').write(page)
print(len(HOLES),len(NERVES))
