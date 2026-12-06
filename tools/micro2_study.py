# One-page tap-to-reveal study sheets per lab (Lab Practical 2)
# Run AFTER tools/micro2.py (uses assets it copied). python3 tools/micro2_study.py
import sys,os,time,html
sys.path.insert(0,os.path.dirname(__file__))
from micro2_lab9 import MAIN as M9,ATLAS as A9
from micro2_lab11 import MAIN as M11,ATLAS as A11
from micro2_lab12 import MAIN as M12,ATLAS as A12
from micro2_lab14 import MAIN as M14,ATLAS as A14
E=lambda s:html.escape(str(s),quote=False)
V=str(int(time.time()))
FQ={
'lab14':[('Acidophils','Prolactin + growth hormone ("pro-grow")'),('Basophils','FSH, LH, ACTH, TSH (B-FLAT)'),('Chromophobes','Little/no stain · probably degranulated cells'),
 ('Herring bodies','Store oxytocin + antidiuretic hormone (made in the hypothalamus)'),('Pituicytes','Glial support · they do NOT make hormones'),
 ('Pars intermedia','Melanocyte-stimulating hormone (melanotropes)'),('Hormone route to posterior pituitary','Hypothalamo-hypophyseal TRACT (axons)'),
 ('Hormone route to anterior pituitary','Hypophyseal PORTAL system (blood)'),('Follicular cells / colloid','T4 + T3 / thyroglobulin'),
 ('Parafollicular (C) cells','Calcitonin: LOWERS blood calcium'),('Parathyroid chief cells','Parathyroid hormone: RAISES blood calcium'),
 ('Oxyphil cells','Large red cells · increase with age'),('Zona glomerulosa','Aldosterone / mineralocorticoids (SALT)'),
 ('Zona fasciculata','Cortisol / glucocorticoids (SUGAR) · target of ACTH'),('Zona reticularis','Weak androgens (SEX)'),
 ('Chromaffin (pheochrome) cells','Epinephrine + norepinephrine · adrenal medulla is most like NERVE'),('Islets of Langerhans','Insulin, glucagon, somatostatin')],
'lab12':[('Macula densa','Senses sodium chloride in the tubular fluid'),('Juxtaglomerular cells','Renin (in the afferent arteriole wall)'),
 ('Podocytes','Filtration barrier (foot processes on the glomerular capillaries)'),('Proximal convoluted tubule','Reabsorbs most of the filtrate · 70–80% of cortical tubules'),
 ('Collecting duct','Concentrates urine · fluid headed to the ureter'),('Thin loop of Henle','Part of the nephron · concentrating urine (vs vasa recta = blood)'),
 ('Transitional epithelium / umbrella cells','Stretches (discoidal/fusiform vesicles) · urine storage'),('Ureter smooth muscle','Peristalsis moves urine to the bladder')],
'lab11':[('Choroid plexus','Makes cerebrospinal fluid'),('Ependymal cells','Line ventricles + central canal · cover choroid plexus'),
 ('Lateral horn','Preganglionic SYMPATHETIC neuron cell bodies (thoracolumbar only)'),('Dorsal horn','Sensory input'),('Ventral horn','Motor neurons (motor output)'),
 ('Oligodendrocyte','Myelin in the CNS'),('Microglia','Phagocytosis (immune cells of the CNS)'),('Astrocyte','Support, blood-brain barrier'),
 ('Purkinje cells','Output neurons of the cerebellar cortex (coordination)'),('Dorsal root ganglion','Sensory neuron cell bodies · NO synapses'),
 ('Sympathetic chain ganglion','Postganglionic sympathetic neurons · synapses inside'),('Nucleus vs ganglion','Nucleus = neuron cluster in CNS · ganglion = in PNS')],
'lab9':[('Goblet cells','Mucus'),('Cilia','Mucociliary clearance'),('Seromucous glands','Serous (watery) + mucous secretions'),
 ('Type I pneumocytes','Gas exchange (blood-air barrier)'),('Type II pneumocytes','Surfactant'),('Alveolar macrophages','Clean the alveoli (phagocytosis)'),
 ('Cartilage','Keeps the airway open'),('Smooth muscle','Controls airway diameter'),('Club cells (bronchiole)','Protect/secrete in bronchioles')],
}
LABS=[('lab9','🫁','Lab 9 · Respiratory System',M9,A9),('lab11','🧠','Lab 11 · Central Nervous System',M11,A11),
('lab12','🫘','Lab 12 · Urinary System',M12,A12),('lab14','🧪','Lab 14 · Endocrine System',M14,A14)]
CSS=''':root{--pk:#e14a9a;--pk2:#fde3f1;--pu:#5b2a86;--bg:#faf6fd;--card:#fff;--tx:#241a2e;--mut:#6b5a7a}
@media(prefers-color-scheme:dark){:root{--bg:#17111d;--card:#231a2c;--tx:#f3eaf8;--mut:#b9a6c9;--pk2:#4a2140}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--tx);font:16px/1.45 -apple-system,system-ui,sans-serif}
.wrap{max-width:1200px;margin:0 auto;padding:14px 16px 60px}.back{color:var(--pu);font-weight:600;text-decoration:none}
.hero{background:linear-gradient(135deg,#5b2a86,#e14a9a);color:#fff;border-radius:16px;padding:16px 18px;margin:10px 0 14px}.hero h1{margin:0 0 4px;font-size:1.35rem}.hero p{margin:0;opacity:.95}
.bar{position:sticky;top:0;z-index:5;display:flex;gap:8px;flex-wrap:wrap;align-items:center;background:var(--bg);padding:8px 0}
.bar button{border:0;border-radius:999px;padding:8px 14px;background:var(--pu);color:#fff;font-weight:600}.bar .c{color:var(--mut);font-weight:600}
h2{color:var(--pk);margin:22px 0 8px}.grid{display:grid;grid-template-columns:1fr;gap:14px}@media(min-width:900px){.grid{grid-template-columns:1fr 1fr}}
.it{background:var(--card);border-radius:14px;padding:12px;box-shadow:0 1px 4px #0002}.it img{width:100%;border-radius:10px;display:block}
.q{font-weight:700;margin:8px 0}.t{display:grid;grid-template-columns:110px 1fr;gap:6px;align-items:start;margin:6px 0}.lb{font-weight:700;color:var(--mut);font-size:.9rem;padding-top:6px}
.a{border-radius:8px;padding:6px 10px;cursor:pointer;background:var(--pk);color:transparent;user-select:none;min-height:32px}.a.on{background:var(--pk2);color:var(--tx)}
.src{color:var(--mut);font-size:.8rem;margin-top:6px}.fq .t{grid-template-columns:minmax(120px,38%) 1fr}.fq .lb{color:var(--tx)}'''
JS='''const A=[...document.querySelectorAll('.a')],c=document.getElementById('c');function u(){c.textContent=A.filter(x=>x.classList.contains('on')).length+' / '+A.length+' revealed'}
A.forEach(x=>x.onclick=()=>{x.classList.toggle('on');u()});document.getElementById('h').onclick=()=>{A.forEach(x=>x.classList.remove('on'));u()};document.getElementById('s').onclick=()=>{A.forEach(x=>x.classList.add('on'));u()};u()'''
def row(lb,txt):
    return f'<div class="t"><div class="lb">{lb}</div><div class="a">{E(txt)}</div></div>' if txt else ''
for slug,fav,T,MAIN,ATLAS in LABS:
    fq=''.join(row(E(t),f) for t,f in FQ[slug])
    def items(L):
        out=[]
        for c in L:
            img=f'assets/mic2_{c[0].replace("/","_")}.jpg'
            if not os.path.exists(img): print('missing',img); continue
            out.append(f'<div class="it"><img src="{img}?v={V}" loading="lazy"><div class="q">{E(c[1])}</div>{row("🏷️ Answer",c[2])}{row("🔎 ID clue",c[3])}{row("💡 Function",c[4])}<div class="src">{E(c[5])}</div></div>')
        return ''.join(out)
    hub=f'systems-lp2-{slug}-images.html'
    page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{fav} {E(T)} · Study sheet</title><style>{CSS}</style></head><body><div class="wrap"><a class="back" href="{hub}?v={V}">← Back to {E(T)}</a>
<div class="hero"><h1>{fav} {E(T)} · one-page study sheet</h1><p>Every objective image. Say <b>name → ID clue → function</b> out loud, then tap the pink box.</p></div>
<div class="bar"><button id="h">🙈 Hide all</button><button id="s">👀 Show all</button><span class="c" id="c"></span></div>
<h2>💡 Function questions he could ask</h2><div class="it fq">{fq}</div>
<h2>⭐ Active Learning + lecture images</h2><div class="grid">{items(MAIN)}</div>
<h2>📗 Slide Atlas images</h2><div class="grid">{items(ATLAS)}</div></div><script>{JS}</script></body></html>'''
    open(f'systems-lp2-{slug}-study.html','w').write(page); print(slug,len(MAIN)+len(ATLAS))

# ---- 🔁 Review labs (Practical 1 material: Labs 1, 2, 3, 4, 7) ----
import micro1_data as M1
from micro2_lab14 import REVIEW as R14
FMAP={'lab1':[0],'lab2':[1,2],'lab3':[3,4,5],'lab4':[6,7],'lab7':[8,9]}
REVHUB='systems-lp2-review.html'
revlinks=[]
for slug,title,fav,cards in M1.DECKS:
    fq=''.join(f'<h3 style="margin:10px 0 4px">{E(M1.FUNCS[i][0])}</h3>'+''.join(row(E(t),f) for t,f in M1.FUNCS[i][1]) for i in FMAP[slug])
    its=[]
    for c in cards:
        if not c[0]: continue
        img=f'assets/mic1_{c[0].replace("/","_")}.jpg'
        if not os.path.exists(img): print('missing',img); continue
        its.append(f'<div class="it"><img src="{img}?v={V}" loading="lazy"><div class="q">{E(c[1])}</div>{row("🏷️ Answer",c[2])}{row("🔎 ID clue",c[3])}{row("💡 Function",c[4])}</div>')
    warn='<p style="background:#fde3f1;color:#241a2e;border-radius:10px;padding:8px 12px"><b>⚠️ Your weak spot:</b> Practical 1 misses #6, 7, 8, 14, 17 were here. Check cell height vs width: cuboidal ≈ as tall as wide · columnar = taller than wide.</p>' if slug=='lab2' else ''
    fn=f'systems-lp2-rev{slug[3:]}-study.html'
    page=f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>{fav} Review {E(title)}</title><style>{CSS}</style></head><body><div class="wrap"><a class="back" href="{REVHUB}?v={V}">← Back to Review section</a>
<div class="hero"><h1>🔁 {E(title)} · review study sheet</h1><p>Review from Practical 1 (20–25% of Tuesday). Say <b>name → ID clue → function</b>, then tap.</p></div>{warn}
<div class="bar"><button id="h">🙈 Hide all</button><button id="s">👀 Show all</button><span class="c" id="c"></span></div>
<h2>💡 Function questions he could ask</h2><div class="it fq">{fq}</div>
<h2>🖼️ All images ({len(its)})</h2><div class="grid">{"".join(its)}</div></div><script>{JS}</script></body></html>'''
    open(fn,'w').write(page); print(fn,len(its))
    revlinks.append(f'<a href="{fn}?v={V}">{"⚠️ " if slug=="lab2" else ""}📄 {E(title)}<span>{len(its)} images</span></a>')
# Week 14 review questions sheet
its=[]
for num,q,a,tell,rem,_ in R14:
    img=f'assets/mic2_c14_ex_q{num:02d}.jpg'
    its.append(f'<div class="it"><img src="{img}?v={V}" loading="lazy"><div class="q">Slide {num} · {E(q)}</div>{row("🏷️ Answer",a)}{row("🔎 ID clue",tell)}{row("💡 Remember",rem)}</div>')
open('systems-lp2-rev14-study.html','w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>🔁 Klimek review questions · Study sheet</title><style>{CSS}</style></head><body><div class="wrap"><a class="back" href="{REVHUB}?v={V}">← Back to Review section</a>
<div class="hero"><h1>🔁 Dr. Klimek’s review picks · study sheet</h1><p>Week 14 Active Learning review questions (✅ confirmed with the transcript).</p></div>
<div class="bar"><button id="h">🙈 Hide all</button><button id="s">👀 Show all</button><span class="c" id="c"></span></div><div class="grid">{"".join(its)}</div></div><script>{JS}</script></body></html>''')
revlinks.insert(0,f'<a href="systems-lp2-rev14-study.html?v={V}">⭐ 📄 Dr. Klimek’s review picks<span>{len(its)} images</span></a>')
h=open(REVHUB).read()
import re
blk=f'<div class="sec main"><h2>📄 One-page study sheets</h2><p>Every Practical 1 image, tap to reveal, plus the function questions. Start with Lab 2.</p>{"".join(revlinks)}</div>'
h=re.sub(r'<div class="sec main"><h2>📄 One-page study sheets</h2>.*?</div>','',h,flags=re.S)
h=h.replace('<div class="sec main"><h2>⭐ Start here</h2>',blk+'<div class="sec main"><h2>⭐ Start here</h2>',1)
open(REVHUB,'w').write(h)
