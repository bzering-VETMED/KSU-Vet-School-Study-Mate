"""🔎 Search ALL Practical 4 bold-term photo decks (Labs 26–35, ⭐ bold + 📚 extra) from one page.
Builds gross-anatomy-p4-search.html with an inline index (name, lab, deck, card #, photo, note).
Results link to  gross-anatomy-labNN-bold.html#card=N  (boldsearch.js opens that card revealed).
Re-run after ANY deck rebuild:  python3 tools/p4search.py      (made by Claude, Dec 2 2026)"""
import os,re,json,time,html
from bs4 import BeautifulSoup
LABS=range(26,36)
DECKS=(('bold','⭐ Bold'),('extra','📚 Extra'))
V=str(int(time.time()))
def txt(el): return re.sub(r'\s+',' ',el.get_text(' ')).strip() if el else ''
idx=[]
for lab in LABS:
    for key,label in DECKS:
        fn=f'gross-anatomy-lab{lab}-{key}.html'
        if not os.path.exists(fn): continue
        s=BeautifulSoup(open(fn).read(),'html.parser')
        for i,c in enumerate(s.select('section.card')):
            nm=c.select_one('.an .nm, .ans .name, .an .name, .nm')
            name=txt(nm) or txt(c.select_one('.an')) or txt(c.select_one('.q'))
            fx=txt(c.select_one('.an .fx, .ans .clue, .fx'))
            img=c.select_one('.pic img, .an img, .ans img')
            src=img.get('src','') if img else ''
            idx.append([lab,key,i,name,fx[:220],src])
labs_present=sorted({r[0] for r in idx})
data=json.dumps(idx,ensure_ascii=False,separators=(',',':'))
chips=''.join(f'<button class="chip" data-lab="{l}">Lab {l}</button>' for l in labs_present)
page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>🔎 Search bold-term photos · Practical 4</title><style>
*{{box-sizing:border-box}}body{{margin:0;background:#fffafd;color:#34213f;font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Arial,sans-serif}}
.wrap{{max-width:1000px;margin:auto;padding:12px}}.hero{{padding:18px 20px;border-radius:22px;color:#fff;background:linear-gradient(135deg,#4b1f70,#8d4eb1 55%,#e05fa8)}}.hero h1{{margin:0;font-size:clamp(24px,3vw,34px)}}.hero p{{margin:5px 0}}
.back{{display:inline-block;margin:0 0 10px;padding:8px 14px;border-radius:999px;background:#f3eafb;color:#65328c;font-weight:800;text-decoration:none}}
.sbar{{position:sticky;top:0;z-index:5;background:#fffafdf2;padding:10px 0}}#q{{width:100%;font-size:19px;padding:13px 16px;border:2px solid #d9bfe9;border-radius:999px;outline:none;color:#4b1f70}}#q:focus{{border-color:#e05fa8}}
.chips{{display:flex;gap:6px;flex-wrap:wrap;margin-top:8px}}.chip{{border:0;border-radius:999px;padding:7px 12px;font-weight:800;background:#f3eafb;color:#65328c;font-size:14px;cursor:pointer}}.chip.on{{color:#fff;background:linear-gradient(120deg,#6a3392,#e05fa8)}}
#meta{{font-weight:800;color:#b0679a;margin:8px 2px;font-size:14px}}#res{{display:grid;gap:8px}}
.r{{display:flex;gap:12px;align-items:center;padding:9px;border-radius:16px;background:#fff;border:1px solid #e6d9f0;border-left:6px solid #7b42a0;text-decoration:none;color:inherit}}.r:hover{{background:#faf4fd}}
.r img{{width:96px;height:72px;object-fit:cover;border-radius:10px;flex:none;background:#eee}}.r .no{{width:96px;height:72px;border-radius:10px;flex:none;background:#efe2f7;display:flex;align-items:center;justify-content:center;font-size:26px}}
.r b{{display:block;color:#5d2d82;font-size:16px}}.r .tag{{display:inline-block;margin:3px 0;font-size:12px;font-weight:800;color:#fff;background:#b0679a;border-radius:999px;padding:2px 8px}}.r .tag.x{{background:#8a6b99}}.r small{{display:block;color:#8a6b99;font-size:13px;line-height:1.35;max-height:2.7em;overflow:hidden}}
mark{{background:#ffe0f0;color:inherit;border-radius:3px}}@media(max-width:600px){{.r img,.r .no{{width:72px;height:56px}}}}
</style></head><body><div class="wrap"><a class="back" href="gross-anatomy-practical4.html?v={V}">← Back to Practical 4</a>
<div class="hero"><h1>🔎 Search bold-term photos</h1><p>Labs {labs_present[0]}–{labs_present[-1]} · ⭐ bold + 📚 extra decks · {len(idx)} cards · tap a result to open that card with the answer showing</p></div>
<div class="sbar"><input id="q" type="search" placeholder="Type a term… e.g. vagus, zygomatic, lacrimal sac" autocomplete="off" autocapitalize="off" spellcheck="false" autofocus><div class="chips"><button class="chip on" data-lab="all">All labs</button>{chips}<button class="chip" data-deck="bold">⭐ Bold only</button></div></div>
<div id="meta"></div><div id="res"></div></div>
<script>const D={data};
function norm(s){{return (s||'').toLowerCase().normalize('NFD').replace(/[\\u0300-\\u036f]/g,'').replace(/[^a-z0-9]+/g,' ').trim()}}
const N=D.map(r=>[norm(r[3]),norm(r[4])]);let lab='all',boldOnly=false;
const q=document.getElementById('q'),res=document.getElementById('res'),meta=document.getElementById('meta');
function esc(s){{return s.replace(/[&<>"]/g,c=>({{'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;'}})[c])}}
function hl(s,t){{let e=esc(s);t.forEach(x=>{{if(x.length>1)e=e.replace(new RegExp('('+x.replace(/[.*+?^${{}}()|[\\]\\\\]/g,'\\\\$&')+')','ig'),'<mark>$1</mark>')}});return e}}
function run(){{const v=q.value.trim(),t=norm(v)?norm(v).split(' '):[];
 history.replaceState(null,'',v?'#q='+encodeURIComponent(v):location.pathname+location.search);
 let a=[],b=[];D.forEach((r,i)=>{{if(lab!=='all'&&r[0]!=lab)return;if(boldOnly&&r[1]!=='bold')return;
  if(!t.length){{a.push(i);return}}const n=N[i][0],f=N[i][1];
  if(t.every(x=>n.includes(x)))a.push(i);else if(t.every(x=>(n+' '+f).includes(x)))b.push(i)}});
 if(t.length)a.sort((x,y)=>((N[x][0].startsWith(t[0])?0:1)-(N[y][0].startsWith(t[0])?0:1))||(D[y][1]==='bold')-(D[x][1]==='bold')||D[x][0]-D[y][0]||D[x][2]-D[y][2]);
 const h=a.concat(b);
 meta.textContent=!t.length?('Type a term · '+h.length+' cards in view'):(h.length?(a.length+' card'+(a.length==1?'':'s')+' named that'+(b.length?' · '+b.length+' more mention it':'')):'No match · check spelling or try fewer words');
 res.innerHTML=(t.length?h:h.slice(0,0)).slice(0,120).map((i,k)=>{{const r=D[i],pic=r[5]?'<img src="'+esc(r[5])+'" loading="lazy">':'<span class="no">🧠</span>';
  return '<a class="r" href="gross-anatomy-lab'+r[0]+'-'+r[1]+'.html?v={V}#card='+r[2]+'">'+pic+'<div><b>'+hl(r[3]||'(card)',t)+'</b><span class="tag'+(r[1]==='bold'?'':' x')+'">Lab '+r[0]+' · '+(r[1]==='bold'?'⭐ Bold':'📚 Extra')+' · card '+(r[2]+1)+(k>=a.length?' · mentioned':'')+'</span><small>'+hl(r[4],t)+'</small></div></a>'}}).join('')}}
document.querySelectorAll('.chip').forEach(c=>c.onclick=()=>{{if(c.dataset.deck){{boldOnly=!boldOnly;c.classList.toggle('on',boldOnly)}}else{{lab=c.dataset.lab;document.querySelectorAll('.chip[data-lab]').forEach(x=>x.classList.toggle('on',x===c))}}run()}});
q.addEventListener('input',run);
const m=decodeURIComponent(location.hash.slice(1)).match(/^q=(.+)/);if(m)q.value=m[1];run();
</script><script>if("serviceWorker"in navigator)navigator.serviceWorker.register("sw.js",{{updateViaCache:"none"}}).then(r=>r.update()).catch(()=>{{}})</script></body></html>'''
open('gross-anatomy-p4-search.html','w').write(page)
print('indexed',len(idx),'cards from labs',labs_present)

# ── Idempotent: put a 🔎 Search button on the Practical 4 hub and every Lab 26–35 hub (right under the hero).
BTN=('<a class="p4search" href="gross-anatomy-p4-search.html?v={v}{q}" style="display:block;margin:12px 0;padding:16px 18px;border-radius:18px;'
     'background:linear-gradient(135deg,#6a3392,#e05fa8);color:#fff;font-weight:900;font-size:19px;text-decoration:none">🔎 Search bold-term photos'
     '<span style="display:block;font-size:13px;font-weight:700;opacity:.92">{sub}</span></a>')
def inject(fn,sub,q=''):
    if not os.path.exists(fn): return 0
    s=open(fn).read()
    s=re.sub(r'<a class="p4search".*?</a>','',s,flags=re.S)
    m=re.search(r'<div class="hero">.*?</div>',s,re.S)
    if not m: return 0
    s=s[:m.end()]+BTN.format(v=V,q=q,sub=sub)+s[m.end():]
    open(fn,'w').write(s); return 1
n=inject('gross-anatomy-practical4.html',f'Type any term · all {len(idx)} photo cards, Labs {labs_present[0]}–{labs_present[-1]} · opens the card with the answer')
for lab in labs_present: n+=inject(f'gross-anatomy-lab{lab}-images.html','Find any term across all Practical 4 labs · inside a deck, use the 🔎 Search button')
print('search buttons on',n,'hub pages')
