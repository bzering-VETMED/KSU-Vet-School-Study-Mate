# NALANI practice exams: 3 × 50 Q. 30 Q follow the recalled 2026 exam blueprint; 20 Q random (no immune-cell ID).
import sys,os,random,re
sys.path.insert(0,os.path.dirname(__file__))
from micro2_study import CSS,JS,E,V,row
J2="const A=[...document.querySelectorAll('.a')],I=[...document.querySelectorAll('.it')],c=document.getElementById('c');function u(){c.textContent=I.filter(x=>x.querySelector('.a.on')).length+' / '+I.length+' questions checked'}\nA.forEach(x=>x.onclick=()=>{x.classList.toggle('on');u()});document.getElementById('h').onclick=()=>{A.forEach(x=>x.classList.remove('on'));u()};document.getElementById('s').onclick=()=>{A.forEach(x=>x.classList.add('on'));u()};u()"
from micro2_mock import pool_new,pool_rev
A=lambda k:f'assets/mic2_{k.replace("/","_")}.jpg'
B=lambda k:f'assets/mic1_{k.replace("/","_")}.jpg'
# topic: list of (image, question, answer, clue)
T=[
('Endocrine',[(A('lc/adr_medulla'),'What does the region at 5 secrete?','Epinephrine + norepinephrine (catecholamines)','5 = adrenal medulla · chromaffin cells'),
 (A('fig14/e13_p118'),'What does region 5 secrete?','Epinephrine + norepinephrine','Central medulla of the adrenal gland')]),
('Endocrine',[(A('lc/adr_zones'),'Identify layer 3.','Zona fasciculata','Pale, foamy cells in straight cords · middle zone'),
 (A('fig14/e14_p118'),'Identify layer 3.','Zona fasciculata','Long straight cords of pale cells'),
 (A('fig14/e15_p119'),'Identify layer 2.','Zona fasciculata','Big pale foamy cells in lines')]),
('Endocrine',[(A('lc/pth_hi'),'What do the cells at 1 secrete?','Parathyroid hormone (raises blood calcium)','Chief cells in cords, parathyroid'),
 (A('fig14/e11_p117'),'What do the cells at 2 secrete?','Parathyroid hormone','2 = chief cells (small, dark)'),
 (A('c14/al08'),'What hormone does gland 1 secrete?','Parathyroid hormone','1 = parathyroid gland (dense, dark, in the thyroid)')]),
('Endocrine',[(A('lc/pd_vh'),'Identify cell 1.','Acidophil','Pink cytoplasm · prolactin + growth hormone'),
 (A('fig14/e05_p114'),'Identify cell 1.','Acidophil','Pink cell in the pars distalis')]),
('Endocrine',[(A('c14/al03'),'Identify region 1.','Posterior pituitary (pars nervosa / neurohypophysis)','Pale: axons + pituicytes'),
 (A('fig14/e04_p113'),'Identify region 1.','Posterior pituitary (pars nervosa)','Pale top lobe'),
 (A('fig14/e03_p113'),'Identify region 4.','Posterior pituitary (pars nervosa)','Neural lobe, pale')]),
('Endocrine',[(A('lc/thy_fol_parafol'),'What is the main content of 3?','Thyroglobulin (colloid)','Pink follicle contents'),
 (A('fig14/e09_p116'),'What is the main content of 1?','Thyroglobulin (colloid)','Pink material in the follicle')]),
('Endocrine',[(A('fig14/e13_p118'),'What does zone 2 secrete?','Aldosterone (mineralocorticoids)','2 = zona glomerulosa · regulated by angiotensin II'),
 (A('lc/adr_3zones'),'What does zone 3 secrete?','Weak androgens','3 = zona reticularis (next to the medulla)'),
 (A('lc/adr_zones'),'What does zone 3 secrete, and which pituitary hormone stimulates it?','Cortisol (glucocorticoids) · ACTH','3 = zona fasciculata')]),
('Respiratory',[(A('c9/l38_19'),'Completely classify epithelium 1.','Pseudostratified ciliated columnar epithelium with goblet cells','Nuclei at many levels, cilia, goblet cells'),
 (B('w2b/06'),'Completely classify this epithelium.','Pseudostratified ciliated columnar epithelium with goblet cells','Respiratory epithelium')]),
('Respiratory',[(A('c9/al09'),'Identify airway 1.','Bronchus','Cartilage plates + glands'),
 (A('c9/l39_07'),'Identify airway 1.','Bronchus','Cartilage plate (2) + submucosal glands (3)')]),
('Respiratory',[(A('c9/l39_09'),'Identify airway 1.','Bronchiole','No cartilage, no glands, prominent smooth muscle')]),
('Respiratory',[(A('c9/l39_15'),'Identify structure 1.','Alveolar duct','Hallway lined by alveoli, smooth muscle knobs'),
 (A('clean/p104_f14'),'Identify structure 2.','Alveolar duct','Lined only by alveolar openings'),
 (A('clean/p105_f15'),'Identify structure 1.','Alveolar duct','Knobbed septa along a channel')]),
('Respiratory',[(A('clean/p104_f13'),'Identify structure 1.','Alveolar sac','Cluster of alveoli at the dead end'),
 (A('clean/p104_f14'),'Identify structure 3.','Alveolar sac','Cluster of alveoli sharing one space')]),
('Respiratory',[(A('c9/al02'),'Identify structure 1, which extends from the submucosa through the mucosa.','Seromucous gland (and its duct)','Mixed pale + dark acini, opening to the surface'),
 (A('c9/l38_13'),'Identify structure 1.','Seromucous (submucosal) glands','Glands in the submucosa'),
 (A('c9/al06'),'Identify structure 4.','Submucosal seromucous glands','Glands between epithelium and cartilage')]),
('Respiratory',[(A('c9/al05'),'What do the glands at 1 secrete?','Mucus and serous fluid (mixed seromucous)','Pale = mucous, dark = serous'),
 (A('c9/al02'),'What do glands 1 secrete?','Mucus and serous fluid (mixed seromucous)','Mixed glands')]),
('Respiratory',[(A('c9/l39_19'),'Identify cell 2, which forms part of the blood-air barrier.','Type I pneumocyte','Thin, flat nucleus lining the alveolus'),
 (A('clean/p105_f17'),'Identify cell 3, which forms part of the blood-air barrier.','Type I pneumocyte','Flat squamous cell of the alveolar wall')]),
('Nervous',[(A('c11/al03'),'Identify structure 2.','Hippocampus','Curled cortex next to the lateral ventricle'),
 (A('fig/p110_f7'),'Identify structure 1.','Hippocampus','Paired with the dentate gyrus (2)'),
 (A('c11/al02'),'Identify region 3.','Hippocampus','Medial curled cortex')]),
('Nervous',[(A('c11/ex/q25'),'Identify this portion of the CNS.','Cerebellum','Folia with molecular, Purkinje, granular layers'),
 (A('c11/al07'),'Identify the organ.','Cerebellum','Purkinje cell layer between molecular + granular'),
 (A('fig/p112_f11'),'Identify the organ.','Cerebellum','Layers: molecular, Purkinje, granular')]),
('Nervous',[(A('c11/al07'),'Identify layer 1.','Molecular layer','Outer pale layer, few cells'),
 (A('fig/p112_f11'),'Identify layer 2.','Molecular layer','Outer cerebellar layer')]),
('Nervous',[(A('c11/al08'),'Identify cell 1.','Purkinje cell','Big flask-shaped neuron in a single row'),
 (A('fig/p112_f11'),'Identify cell 3.','Purkinje cell','Single row between molecular and granular layers')]),
('Nervous',[(A('clean/p041_f2'),'What is the pink, fibrous material between the neuronal cell bodies?','Neuropil','Axons + dendrites + glial processes in gray matter'),
 (A('clean/p042_f3'),'What is the pink material between the cells?','Neuropil','Gray-matter mesh between cell bodies')]),
('Nervous',[(A('c11/ex/q15'),'Identify this region of white matter.','Ventral funiculus','White matter between the ventral horns / ventral fissure'),
 (A('c11/al10'),'Identify region 12.','Ventral funiculus','Ventral white matter beside the ventral median fissure')]),
('Nervous',[(A('clean/p042_f3'),'Identify cell 2.','Astrocyte','Larger, pale oval nucleus'),
 (A('clean/p041_f2'),'Identify cell 1.','Astrocyte','Pale, larger nucleus'),
 (A('clean/p042_f3'),'Identify cell 1.','Microglial cell','Small elongated (rod) nucleus')]),
('Nervous',[(A('clean/p042_f3'),'Identify cell 3.','Oligodendrocyte','Small round dark nucleus, halo'),
 (A('old/e25_q22'),'Answer the question in the image.','Oligodendrocyte','Small round dark nucleus, no visible cytoplasm'),
 (A('clean/p042_f3'),'Identify cell 1.','Microglial cell','Small rod/comma-shaped nucleus')]),
('Urinary',[(A('c12/ex/q14'),'What division of blood vessels is in the outlined area?','Arcuate vessels','At the corticomedullary junction'),
 (A('old/e25_q02'),'Answer the question in the image.','A. Arcuate','Large vessels at the corticomedullary junction')]),
('Urinary',[(A('fig12/f02_p91'),'Identify vessel 2.','Interlobular artery','Runs up through the cortex between lobules'),
 (A('fig12/f04_p92'),'Identify the vessels at 6.','Interlobular vessels','Between kidney lobules')]),
('Urinary',[(A('c12/al07'),'What is the function of structure 1?','Filtration of blood plasma','1 = glomerulus'),
 (A('c12/ex/q18'),'What is the function of the circled structure?','Filtration of blood plasma','Glomerulus')]),
('Urinary',[(A('fig12/f08_p94'),'Identify the large ducts at 1, at the tip of the medulla.','Papillary collecting ducts (ducts of Bellini)','Biggest collecting ducts, in the renal papilla, opening into the pelvis'),
 (A('fig12/f01_p91'),'Identify region 1, where the largest collecting ducts empty.','Renal papilla','Tip of the medulla pointing into the pelvis')]),
('Urinary',[(A('fig12/f11_p96'),'Identify the organ. Hint: notice the multiple layers of smooth muscle in the wall.','Urinary bladder','Thick wall with smooth muscle bundles in several directions + transitional epithelium (ureter = thinner wall, star-shaped lumen)'),
 (A('fig12/f12_p96'),'Identify the organ. Hint: notice the thick, multilayered muscular wall.','Urinary bladder','Folded urothelium on a thick smooth-muscle wall')]),
('Urinary',[(A('fig12/f12_p96'),'Classify epithelium 1.','Transitional epithelium (urothelium)','Many layers, dome-shaped umbrella cells on top'),
 (A('fig12/f10_p95'),'Classify epithelium 1.','Transitional epithelium (urothelium)','Stretchy layered epithelium with umbrella cells')]),
('Urinary',[(A('c12/al07'),'Identify structure 4.','Macula densa','Crowded nuclei in the distal tubule wall at the vascular pole'),
 (A('c12/al05'),'Identify structure 2.','Macula densa','Dense row of distal-tubule nuclei by the glomerulus'),
 (A('fig14/e06_p93'.replace('fig14','fig12')),'Identify structure 3.','Macula densa','Distal tubule cells next to the juxtaglomerular cells')]),
('Urinary',[(A('c12/al07'),'What is the function of structure 4?','Senses sodium chloride in the tubular fluid (signals juxtaglomerular cells to release renin)','4 = macula densa'),
 (A('c12/al05'),'What does structure 2 sense?','Sodium chloride in the tubular fluid','2 = macula densa')]),
('Urinary',[(A('fig12/f07_p94'),'Identify region 1.','Vascular pole','Where the afferent + efferent arterioles enter and leave'),
 (A('fig12/f07_p94'),'Identify region 1 of this renal corpuscle.','Vascular pole','Opposite the urinary pole (2)')]),
('Integument',[(B('lec/strata'),'Classify the epithelium of the epidermis.','Keratinized stratified squamous epithelium','Many layers, flat surface cells, keratin on top')]),
('Integument',[(B('w2b/15'),'What type of connective tissue makes up the pale area in the bracket (papillary layer of the dermis)?','Loose (areolar) connective tissue','Papillary layer = loose · reticular = dense irregular')]),
('Cardiovascular',[(B('w4/15'),'What is the function of the cells at 1?','Rapid conduction of the electrical impulse for coordinated ventricular contraction','1 = Purkinje fibers, under the endocardium')]),
('Lymphatic',[(B('w7/17'),'Answer the question in the image.','B: spleen','White pulp scattered in red pulp, no cortex/medulla'),
 (B('lec/whitepulp'),'Identify the organ.','Spleen','White pulp + red pulp')]),
('Bone',[(B('w3/22'),'Identify the circled structure.','Osteon (Haversian system)','Concentric lamellae around a central canal')]),
]
T=[(s,[o for o in opts if os.path.exists(o[0])]) for s,opts in T]
assert all(o for s,o in T),[s for s,o in T if not o]
IMM=re.compile(r'lymphocyte|plasma cell|mast cell|macrophage|neutrophil|eosinophil|basophil(?!s · )|monocyte',re.I)
used={o[0] for s,opts in T for o in opts}
filler=[x for x in pool_new()+pool_rev() if x[1] not in used and not IMM.search(x[3])]
links=[]
for k in (1,2,3):
    rnd=random.Random(500+k)
    qs=[(s,)+opts[(k-1)%len(opts)] for s,opts in T]
    qs=[(s,img,q,a,t,'') for s,img,q,a,t in qs]
    fill=rnd.sample(filler,50-len(qs)); qs+= [(f'Extra · {x[0]}',x[1],x[2],x[3],x[4],x[5]) for x in fill]
    rnd.shuffle(qs)
    its=''.join(f'<div class="it"><div class="q">Q{i}. {E(q)}</div><img src="{img}?v={V}" loading="lazy">{row("🏷️ Answer",a)}{row("🔎 ID clue",t)}{row("💡 Function",fn) if fn else ""}<div class="src">{E(s)}</div></div>' for i,(s,img,q,a,t,fn) in enumerate(qs,1))
    fn=f'systems-lp2-nalani{k}.html'
    open(fn,'w').write(f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"><title>NALANI practice exam {k}</title><style>{CSS}</style></head><body><div class="wrap"><a class="back" href="systems-lab-practical2.html?v={V}">← Back to Lab Practical 2</a>
<div class="hero"><h1>🌺 NALANI practice exam #{k}</h1><p>50 questions · 30 follow this year’s exam blueprint (endocrine, respiratory, nervous, urinary, skin, heart, spleen, blood-air barrier, osteon) + 20 extra. Write answers first, then tap.</p></div>
<div class="bar"><button id="h">🙈 Hide all</button><button id="s">👀 Show all</button><span class="c" id="c"></span></div><div class="grid">{its}</div></div><script>{J2}</script></body></html>''')
    links.append(f'<a href="{fn}?v={V}">🌺 NALANI practice exam #{k}<span>50 Q</span></a>')
h=open('systems-lab-practical2.html').read()
h=re.sub(r'<div class="tile"><h2>🌺 NALANI practice exams</h2>.*?</div>','',h,flags=re.S)
i=h.index('<div class="tile">'); h=h[:i]+f'<div class="tile"><h2>🌺 NALANI practice exams</h2>{"".join(links)}</div>'+h[i:]
open('systems-lab-practical2.html','w').write(h); print('nalani ok',len(T),len(filler))
