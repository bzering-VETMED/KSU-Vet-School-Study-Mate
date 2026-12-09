# Mock Lab Practical 2 exams (50 Q: ~40 new labs, ~10 review) + tonight's quiz misses
import sys,os,random,html
sys.path.insert(0,os.path.dirname(__file__))
from micro2_study import CSS,JS,E,V,row
J2="const A=[...document.querySelectorAll('.a')],I=[...document.querySelectorAll('.it')],c=document.getElementById('c');function u(){c.textContent=I.filter(x=>x.querySelector('.a.on')).length+' / '+I.length+' questions checked'}\nA.forEach(x=>x.onclick=()=>{x.classList.toggle('on');u()});document.getElementById('h').onclick=()=>{A.forEach(x=>x.classList.remove('on'));u()};document.getElementById('s').onclick=()=>{A.forEach(x=>x.classList.add('on'));u()};u()"
import micro2_lab9 as L9,micro2_lab11 as L11,micro2_lab12 as L12,micro2_lab14 as L14,micro1_data as M1
def pool_new():
    out=[]
    for lab,m in (('Lab 9',L9),('Lab 11',L11),('Lab 12',L12),('Lab 14',L14)):
        for c in m.MAIN+m.ATLAS:
            img=f'assets/mic2_{c[0].replace("/","_")}.jpg'
            if os.path.exists(img): out.append((lab,img,c[1],c[2],c[3],c[4]))
        for num,q,a,tell,rem,_ in m.EXAM:
            img=f'assets/mic2_c{ {"Lab 9":9,"Lab 11":11,"Lab 12":12,"Lab 14":14}[lab]}_ex_q{num:02d}.jpg'
            if os.path.exists(img): out.append((lab,img,q,a,tell,rem))
    return out
def pool_rev():
    out=[]
    for slug,t,f,cards in M1.DECKS:
        for c in cards:
            if not c[0]: continue
            img=f'assets/mic1_{c[0].replace("/","_")}.jpg'
            if os.path.exists(img): out.append(('Review '+t.split('·')[0].strip(),img,c[1],c[2],c[3],c[4]))
    for num,q,a,tell,rem,_ in L14.REVIEW:
        img=f'assets/mic2_c14_ex_q{num:02d}.jpg'
        if os.path.exists(img): out.append(('Review (Klimek)',img,q,a,tell,rem))
    return out
N,R=pool_new(),pool_rev()
links=[]
for k in (1,2,3):
    rnd=random.Random(100+k); qs=rnd.sample(N,40)+rnd.sample(R,10); rnd.shuffle(qs)
    its=''.join(f'<div class="it"><div class="q">Q{i}. {E(q)}</div><img src="{img}?v={V}" loading="lazy">{row("🏷️ Answer",a)}{row("🔎 ID clue",t)}{row("💡 Function",fn)}<div class="src">{E(lab)}</div></div>' for i,(lab,img,q,a,t,fn) in enumerate(qs,1))
    fn=f'systems-lp2-mock{k}.html'
    open(fn,'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>🎯 Mock practical {k}</title><style>{CSS}</style></head><body><div class="wrap"><a class="back" href="systems-lab-practical2.html?v={V}">← Back to Lab Practical 2</a>
<div class="hero"><h1>🎯 Mock Lab Practical 2 · #{k}</h1><p>50 questions like Tuesday: 40 from Labs 9, 11, 12, 14 + 10 review. Write all 50 on paper FIRST, then tap to check. Full terms only.</p></div>
<div class="bar"><button id="h">🙈 Hide all</button><button id="s">👀 Show all</button><span class="c" id="c"></span></div><div class="grid">{its}</div></div><script>{J2}</script></body></html>''')
    links.append(f'<a href="{fn}?v={V}">🎯 Mock practical #{k}<span>50 Q</span></a>')
MISS=[('Pars intermedia makes which hormone?','Melanocyte-stimulating hormone (melanotropes)'),
('Second name for chromaffin cells?','Pheochrome cells (tumor = pheochromocytoma)'),
('Islets of Langerhans make which 3 hormones?','Insulin, glucagon, somatostatin (alpha/beta/delta cells look the same on H&E)'),
('Which tubule is NEVER in a medullary ray?','Distal convoluted tubule (the proximal tubule’s straight part DOES run in rays)'),
('Cerebellar layers, surface → in?','Molecular layer → Purkinje cell layer → granular layer → white matter'),
('Pyramidal cells are in the cerebrum or cerebellum?','Cerebrum ⚠️ (cerebellum = Purkinje cells)'),
('Gas-exchange airways, largest → smallest?','Respiratory bronchiole → alveolar duct → alveolar sac → alveoli'),
('Seromucous gland: which cells are pale, which are dark?','Pale = mucous cells (mucus washes out) · dark granular = serous cells · both = mixed seromucous gland'),
('Gland embedded in the thyroid, small dark cells in cords?','Parathyroid gland · chief cells → parathyroid hormone → RAISES calcium (keep your first answer!)'),
('Glial cells of the pars nervosa? Do they make hormones?','Pituicytes · NO'),
('Pink swellings in the pars nervosa, not capillaries because…?','Herring bodies · no endothelium, no red blood cells · store oxytocin + antidiuretic hormone'),
('Thyroid develops from which structure?','The tongue (dorsal surface), then migrates down the neck'),
('System carrying oxytocin + antidiuretic hormone to the posterior pituitary?','Hypothalamo-hypophyseal tract (axons) · portal system = anterior pituitary'),
('Big cells in pits on the bone surface?','Osteoclasts · resorb bone (clasts chew, blasts build, cytes sit in lacunae)'),
('Thin dark band with purple granules in thick skin?','Stratum granulosum (keratohyalin granules)'),
('PALS stands for? Which cells?','Periarteriolar lymphoid sheath · T lymphocytes'),
('Ureter epithelium: classify and name','Classify = transitional epithelium · name = urothelium')]
fq=''.join(row(E(q),a) for q,a in MISS)
open('systems-lp2-misses.html','w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>📋 My misses · Practical 2</title><style>{CSS}</style></head><body><div class="wrap"><a class="back" href="systems-lab-practical2.html?v={V}">← Back to Lab Practical 2</a>
<div class="hero"><h1>📋 My misses (Sun quiz)</h1><p>Say each answer out loud, then tap. Re-test until all are instant.</p></div>
<div class="bar"><button id="h">🙈 Hide all</button><button id="s">👀 Show all</button><span class="c" id="c"></span></div><div class="it fq">{fq}</div></div><script>{JS}</script></body></html>''')
links.insert(0,'<a href="systems-lp2-misses.html?v='+V+'">📋 My misses (Sun quiz)<span>17</span></a>')
h=open('systems-lab-practical2.html').read()
import re
h=re.sub(r'<div class="tile"><h2>🎯 Mock practicals</h2>.*?</div>','',h,flags=re.S)
tile=f'<div class="tile"><h2>🎯 Mock practicals</h2>{"".join(links)}</div>'
i=h.index('<div class="tile">'); h=h[:i]+tile+h[i:]
open('systems-lab-practical2.html','w').write(h); print('mock ok',len(N),len(R))
