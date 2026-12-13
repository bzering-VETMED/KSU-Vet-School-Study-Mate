# Build: Veterinary Systems I · Lecture Exam 5 = the FINAL (Mon 12/14, 1:00 PM · endocrine LC65-74 + review)
# Tap-to-reveal terms page per lecture + Weak spots page + the Final hub + the Systems Lecture hub tile.
# Run from repo root AFTER tools/sys_lec5_practice.py: python3 tools/sys_lec5_terms.py
# Reuses the Exam 3/4 look (css/js read straight out of tools/resp_terms.py). No class slides in this repo.
import os,re,time,html,ast
E=html.escape; V=str(int(time.time()))
HUB='systems-lecture.html'; E5='systems-lec-exam5.html'; E2='systems-lec-exam2.html'
_src=open('tools/resp_terms.py').read()
_vals={n.targets[0].id:n.value.value for n in ast.parse(_src).body
       if isinstance(n,ast.Assign) and isinstance(n.targets[0],ast.Name) and n.targets[0].id in('css','js') and isinstance(n.value,ast.Constant)}
css,js=_vals['css'],_vals['js']
# (slug, title, who, [(term, answer)]) · '★ ' = high-yield/missed → pink row · (S#) = slide
SECS=[
('lc6566','LC65/66 · Intro + Hypothalamus','Basel',[
 ('Autocrine · paracrine · endocrine','Same cell · nearby cell · through the blood (S4)'),
 ('★ Fat-soluble hormones (carrier + inside receptor)','Steroids, vitamin D, T3/T4 · "STD goes inside" · everything else = surface receptor'),
 ('★ Peptide vs steroid half-life','Peptides: proteases + kidney, 10–20 min (insulin dosed often) · steroids: liver glucuronidation, 60–120 min (S10)'),
 ('★ Negative feedback purpose','Homeostasis: prevents deficiency AND overshoot around the set-point (S11)'),
 ('★ Short vs long loop','Short = one step up (pituitary hormone → hypothalamus) · long = from the far end (target hormone → pituitary + hypothalamus)'),
 ('Hypophyseal portal system','Releasing hormones reach the anterior pituitary fast, undiluted · too short-lived to measure (S17–18)'),
 ('★ Posterior pituitary','Hypothalamic AXONS · vasopressin + oxytocin made in hypothalamus, stored in Herring bodies · "Anterior = Asked by hormones, Posterior = Pushed by nerves"'),
 ('★ Vasopressin triggers','High osmolarity (osmoreceptors) · low volume (atrial stretch) · low pressure (carotid baroreceptors) (S24)'),
 ('★ AVPR2 vs AVPR1','AVPR2 = Gs/cAMP → aquaporins, water kept ("2 kidneys") · AVPR1 = Gq/IP3/Ca → vessels squeeze ("V1 = Vessels") (S25)'),
 ('★ Copeptin','Released 1:1 with vasopressin, more stable → measure instead (S28)'),
]),
('lc67','LC67 · Pituitary','Basel',[
 ('Acidophils vs basophils','Acidophils: prolactin, GH · basophils: ACTH, TSH, FSH/LH ("B-FLAT") (S8)'),
 ('★ Shared α chain','TSH, LH, FSH, hCG only ("B-FLAT minus the A") · ACTH has none (S23)'),
 ('★ ACTH gas and brakes','Gas: CRH, vasopressin, Ang II, catecholamines, cytokines, low glucose, stress · brakes: cortisol, opioids, cannabinoids (S14)'),
 ('★ TSH gas and brakes','One gas (TRH), four brakes: T3/T4, somatostatin, dopamine, high cortisol (S23)'),
 ('★ GH gas and brakes','Gas: GHRH, ghrelin, sex steroids · brakes: somatostatin, IGF-1 (S26)'),
 ('★ Dopamine inhibits','Prolactin, MSH, TSH · "Dopamine Don\'ts: Milk, Melanin, Metabolism"'),
 ('★ Dynamic tests','ACTH stim → hypoadrenocorticism · dexamethasone suppression → Cushing\'s · TRH response → equine PPID (S16)'),
 ('★ PPID','Pars intermedia loses dopamine → makes ACTH, no feedback → pergolide (dopamine AGONIST) (S21)'),
 ('MSH in mammals','Minimal pigment effect · inflammation, appetite, energy, sexual behavior, seasonal (S19)'),
 ('★ GH direct effects','Anti-insulin: ↑ gluconeogenesis, ↑ glycogenolysis, ↑ lipolysis, ↓ muscle glucose uptake (S29)'),
 ('★ GH testing','Excess: IGF-1 high, glucose fails to suppress · deficiency: IGF-1 low, GHRH stimulation (S28)'),
 ('Acromegaly vs dwarfism','Older male cats, insulin-resistant diabetes → remove pituitary tumor · German Shepherd pups → check TSH + ACTH too (S31)'),
]),
('lc68','LC68 · Thyroid','Basel',[
 ('★ Synthesis order','Na+/I− symporter (into cell) → pendrin (into follicle) → thyroperoxidase (organify; methimazole blocks) → lysosomes release T4 90% / T3 9% (S9)'),
 ('★ Outer vs inner ring','Outer-ring deiodination → T3 (active) · inner → reverse T3 (inactive) · "Outer = On"'),
 ('★ Carriers','>99% bound (TBG, transthyretin, albumin) · "total follows the seats," free stays normal (S10)'),
 ('★ Hyperthyroid DOWN','Cholesterol, SVR, creatinine, BUN (muscle wasting) · glucose flat · GFR UP (S13–14)'),
 ('★ Primary vs secondary','T4 and TSH opposite = primary · same direction = secondary'),
 ('★ Canine TSH','Limited sensitivity · normal TSH does NOT rule out hypothyroidism (S21)'),
 ('Hypothyroid labs','Non-regenerative anemia, hypercholesterolemia (slow LDL clearance), low tT4 + fT4 (S21)'),
 ('★ Goiter','Thyroid tumor/Graves = TSH LOW · iodine deficiency, goitrogens, pituitary adenoma = TSH HIGH (S22)'),
 ('★ Hyperthyroid cat treatment','Methimazole first (reversible) · hyperthyroidism masks CKD (transcript #54) · I-131, surgery, iodine-restricted diet'),
 ('Calcitonin cells','Parafollicular · directly sense calcium · ≠ parathyroid (S6)'),
]),
('lc6970','LC69/70 · Adrenal + Aldosterone','Basel',[
 ('★ Steroid tree','Cholesterol →(P450scc)→ pregnenolone →(HSD3B2)→ progesterone · sex: CYP17A1 ×2 · salt: CYP21A2 → CYP11B1 → CYP11B2 → aldosterone · sugar: CYP17A1 ×1 → CYP21A2 → CYP11B1 → cortisol'),
 ('★ Glomerulosa','Has CYP11B2, lacks CYP17A1 · "17 = Sugar and Sex only; B2 = aldosterone only" (S18)'),
 ('★ Aldosterone bosses','Angiotensin II (AT1R, Gq) + high K+ (depolarize → Ca2+ channels) · ACTH minor · ANP lowers it (S20–25)'),
 ('★ -pril vs -sartan','ACE inhibitors (benazepril, enalapril) vs ARBs block AT1R (losartan) (S22–23)'),
 ('★ Hyperaldosteronism','Hypertension, hypokalemia, metabolic alkalosis · high ARR = primary → spironolactone/amiloride (S26)'),
 ('★ Hypoaldosteronism','Hypotension, hyperkalemia, acidosis → fludrocortisone (S26)'),
 ('Aldosterone action','Principal cells: ↑ ENaC + ROMK (channels) + Na/K ATPase (pump) → keep Na, lose K (S28–29)'),
 ('★ 11β-HSD2','Cortisol → cortisone so only aldosterone hits the MR · deficiency = pseudohyperaldosteronism with LOW renin and LOW aldosterone (S30)'),
]),
('lc71','LC71 · Glucocorticoids','Basel',[
 ('★ Rate-limiting step','Cholesterol into mitochondria · ACTH → MC2R (Gs) → PKA → StAR + cholesterol-ester hydrolase (S8)'),
 ('★ Exogenous steroids','Suppress CRH + ACTH → adrenal shrinks → sudden stop = adrenal insufficiency → taper (S10)'),
 ('Circadian','Cortisol highest early morning · stress overrides (S11–14)'),
 ('★ Metabolism','Catabolic in muscle/skin/fat/bone · ANABOLIC only in liver · "rob the muscles to feed the brain" (S16–17)'),
 ('★ BP effects','↑ catecholamine response, ↑ Ang II sensitivity, MR activation when 11β-HSD2 saturated (S18)'),
 ('★ PU/PD','↓ vasopressin + ↓ renal response + ↑ GFR (S18)'),
 ('Calcium','↑ urinary Ca loss, ↓ gut absorption (anti-vitamin D) (S18)'),
 ('★ Dex tests','Low dose: no suppression = Cushing\'s · high dose: suppresses = pituitary · no suppression + low ACTH = adrenal tumor (S21)'),
 ('★ Cushing\'s vs Addison\'s','Cushing\'s: older dogs, PU/PD, pot belly → trilostane · Addison\'s: young female dogs, low Na/high K, low glucose → glucocorticoid + DOCP (S21–22)'),
]),
('lc72','LC72 · Catecholamines','Basel',[
 ('★ Enzyme chain','Tyrosine →(tyrosine hydroxylase, RATE-LIMITING)→ L-DOPA →(AADC)→ dopamine →(DβH)→ NE →(PNMT)→ epi · 80% epi (S6)'),
 ('★ Medulla = ganglion','Neural crest · PREganglionic ACh → nicotinic → Ca2+ → exocytosis (S4, S17–18)'),
 ('★ α2 autoreceptor','Gi → ↓ cAMP, harder Ca2+ channel opening → less release (S19)'),
 ('★ Stress crosstalk','ACTH ↑ tyrosine hydroxylase + DβH · cortisol ↑ PNMT · more ENZYME, not more tyrosine (S20, transcript #49)'),
 ('★ Potency','α1 NE > E · β2 E >> NE · others ≈ equal (S9–13)'),
 ('α1','Gq · vasoconstriction, sphincters, mydriasis (S9)'),
 ('★ α2','Gi · ↓ insulin, ↑ glucagon, platelet aggregation (S10) → xylazine hyperglycemia'),
 ('★ β1 · β2 · β3','β1 heart + renin · β2 bronchodilation, muscle vasodilation, ↑ Na/K ATPase · β3 lipolysis (S11–13)'),
 ('★ Agonists','Dobutamine β1 inotrope · albuterol β2 · terbutaline β2 (hyperkalemia) · phenylephrine α1 · clonidine/xylazine α2 (S14)'),
 ('★ Antagonists','Phenoxybenzamine (α1+α2) → pheochromocytoma · prazosin α1 → hypertension · propranolol β1+β2 (bronchoconstriction) · atenolol β1 (S15)'),
]),
('lc73','LC73 · Pancreas','Basel',[
 ('Islet cells','α glucagon · β insulin · δ somatostatin · ε ghrelin · F pancreatic polypeptide (S6)'),
 ('★ Insulin release','Glucose → GLUT2 → ↑ ATP → KATP CLOSES → depolarize → Ca2+ in → insulin out (S9)'),
 ('★ Incretins','CCK, ACh, β-agonists, GLUCAGON, GIP, GLP-1 · anti: somatostatin, α-agonists (S9)'),
 ('★ C-peptide','Released 1:1 with insulin → low with β-cell destruction'),
 ('★ Dimers/hexamers','Only monomers active · dimers ↓ activity, ↑ half-life (S11)'),
 ('★ Insulin on muscle','↑ GLUT4 · anabolic'),
 ('★ Dogs vs cats','"Dogs Don\'t make it (type 1), Cats Can\'t use it (type 2)" (S18)'),
 ('GLP-1','From intestinal L cells · own receptor · ↑ insulin, ↓ glucagon SECRETION (S20)'),
 ('★ Glucagon on liver','↑ glycogenolysis, ↑ gluconeogenesis, ↓ glycogen synthesis, ↓ lipogenesis (S22)'),
 ('★ DKA','Osmotic diuresis → dehydration · insulin + bicarbonate fluids · avoid lots of 0.9% saline (HYPERchloremic acidosis)'),
]),
('lc74','LC74 · Calcium + EPO','Basel',[
 ('★ PTH regulation','↓ Ca → ↓ CaSR → ↑ PTH (S4)'),
 ('★ Vitamin D','Sun (cholecalciferol) → liver (25-OH) → kidney CYP27B1 (PTH) → 1,25 active'),
 ('★ ECaC1 vs ECaC2','ECaC1 = kidney DCT (PTH) · ECaC2/TRPV6 = gut (vitamin D) (S10, S16)'),
 ('★ Primary hyperPTH','↑ PTH, ↑ Ca, ↓ PO4 → calcimimetic, surgery/ablation (S11)'),
 ('★ Nutritional 2° hyperPTH','↑ PTH, ↓ Ca, normal PO4, vitamin D HIGH → calcium ± vitamin D (S11)'),
 ('★ Hypoparathyroidism','↓ PTH, ↓ Ca, ↑ PO4 · no PTH replacement → calcium + vitamin D (S11)'),
 ('★ HHM','↓ PTH, ↑ Ca, ↓ PO4 · PTHrP from tumor (S12)'),
 ('★ Pseudohypoparathyroidism','Normal/↑ PTH, ↓ Ca, ↑ PO4 · PTH resistance (S12)'),
 ('★ Calcitonin','Parafollicular, much weaker than PTH, calms osteoclasts → acute hypercalcemia tx (S13)'),
 ('★ EPO','Low kidney O2 → HIF → EPO · CKD → non-regenerative anemia · prolyl hydroxylase inhibitors → ↑ EPO'),
]),
('review','Review · Basel old material','Basel (21 Q on the final)',[
 ('★ Hemostasis tests','BMBT = platelets (primary) · PT/PTT = factors (secondary)'),
 ('★ Left shift','Degenerative = bands > segs, segs low · regenerative = segs high'),
 ('★ Acid–base','ROME: Respiratory Opposite, Metabolic Equal'),
 ('★ Sclerostin','Osteocytes make it; it brakes osteoBLASTS; load blocks it'),
 ('★ Osteoclasts','Monocyte lineage, acid via carbonic anhydrase, ↑ RANKL, ↓ OPG'),
 ('★ Neuro localization','LMN signs = lesion ON those segments · UMN = above · front LMN + back UMN = C6–T2'),
 ('★ Late PCT','Cl− leaves → lumen positive → paracellular Na+'),
 ('★ TAL','NKCC, water-impermeable, lumen-positive → Ca/Mg, hypotonic · "Loop Loses, Thiazide Takes"'),
 ('★ Intercalated cells','α → H+ (proton pump) · β → HCO3− (Cl/HCO3 exchanger)'),
 ('★ SA node','Fastest phase 4 (HCN) · phase 0 L-type Ca · ACh/β-blockers flatten phase 4 · overdrive suppression'),
 ('★ AV blocks','1st long PR · Mobitz I PR grows · Mobitz II PR constant · 3rd = unrelated → pacemaker · drugs: β-blockers, CCBs, digitalis'),
 ('★ AF vs V-tach','Narrow irregular no P = AF · wide bizarre = ventricular'),
 ('★ Lymph node','Outer cortex B · paracortex T · dendritic cells activate naïve T'),
]),
]
WEAK=[
 ('★ #1: select-all under-picking','Answer every letter T/F before checking · partial credit'),
 ('★ Hypo/hyper flips','Say the direction before reading options (Cushing\'s, chameleon, xylazine, MLCP)'),
 ('★ Paired options','Check BOTH halves (enzymes, medulla, receptors)'),
 ('★ Calcium axis','Low Ca → hyperPTH (secondary) · nutritional → vitamin D HIGH'),
 ('★ Thyroid directions','Down: cholesterol, SVR, creatinine, BUN · glucose flat · GFR up'),
 ('★ ECG','Measure one feature at a time: PR length, QRS width, P for every QRS'),
 ('★ Hall muscle','Skeletal: DHPR shoves RyR1 · cardiac: Ca triggers Ca · SERCA = off · relax = MLCP'),
]
TRAPS={}
SW='<script>if("serviceWorker"in navigator)navigator.serviceWorker.register("sw.js",{updateViaCache:"none"}).then(r=>r.update()).catch(()=>{})</script>'
rows=lambda items:''.join(f'<tr class="{"hy" if t.startswith("★") else ""}"><td>{E(t)}</td><td><span class="ans">{E(a)}</span></td></tr>' for t,a in items)
def pg(fn,title,sub,body,back,backlbl):
    open(fn,'w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{E(title)}</title><style>{css}</style></head><body><div class="wrap"><a class="back" href="{back}?v={V}">← {backlbl}</a><div class="hero"><h1>{E(title)}</h1><p>{sub}</p></div>{body}<div class="foot">🎀 Bethany · K-State CVM Class of 2030 · 🐾</div></div><script>{js}</script>{SW}</body></html>')
BAR='<div class="bar"><script defer src="shuffle.js"></script><button id="hide">🙈 Hide all</button><button id="all">👀 Show all</button><span class="n" id="n"></span></div>'
links=''
for _k in range(1,6):
    if os.path.exists(f'systems-lec5-final{_k}.html'):
        links+=f'<a class="tile" href="systems-lec5-final{_k}.html?v={V}"><div class="emoji">📝</div><h2>⭐ Practice Final {_k}</h2><p>33 Q · endocrine + case + review mix · tap to check</p></a>'
if os.path.exists('systems-lec5-practice.html'):
    links+=f'<a class="tile" href="systems-lec5-practice.html?v={V}"><div class="emoji">🎯</div><h2>⭐ Final Practice Exam</h2><p>Basel-style · endocrine LC65–74 + review · tap to check · Shuffle · Misses only</p></a>'
pg('systems-lec5-weak-terms.html','🔴 My weak spots','From the 12/12–13 drills · say it, then tap',BAR+f'<div class="sec"><table>{rows(WEAK)}</table></div>',E5,'Back to the Final')
links+=f'<a class="tile" href="systems-lec5-weak-terms.html?v={V}"><div class="emoji">🔴</div><h2>My weak spots</h2><p>{len(WEAK)} traps from the drills</p></a>'
for slug,title,who,items in SECS:
    fn=f'systems-lec5-{slug}-terms.html'
    pg(fn,'🧪 '+title,f'{E(who)} · {len(items)} terms · say it, then tap the pink box',BAR+f'<div class="sec"><table>{rows(items)}</table></div>',E5,'Back to the Final')
    links+=f'<a class="tile" href="{fn}?v={V}"><div class="emoji">🧠</div><h2>{E(title)}</h2><p>{E(who)} · {len(items)} terms · tap to reveal</p></a>'
total=sum(len(x[3]) for x in SECS)
HCSS=re.search(r'<style>.*?</style>',open(E2).read(),re.S).group(0)
open(E5,'w').write(f'<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="theme-color" content="#8855b8"><title>🧪 Systems I · Final</title>{HCSS}</head><body><div class="wrap"><section class="hero"><h1>🧪 Final · Endocrine + Review</h1><p>Mon 12/14 · 1:00 PM · 97 Q · LC65–74 (64 Q) + review (33 Q)</p></section><div class="nav"><a href="{HUB}?v={V}">← Back to Lecture</a></div><div class="grid">{links}</div><div class="footer">KSU Vet School Study Mate · Fall 2026</div></div>{SW}</body></html>')
TILE=f'<a class="tile" href="{E5}?v={V}"><div class="emoji">🧪</div><h2>Final · Endocrine</h2><p>Mon 12/14 · LC65–74 + review · {total} terms · ⭐ current</p></a>'
h=open(HUB).read()
h=re.sub(r'<a class="tile" href="systems-lec-exam5\.html[^"]*">.*?</a>','',h,flags=re.S)
h=h.replace(' · ⭐ current</p>','</p>')
h=h.replace('<div class="grid">','<div class="grid">'+TILE,1)
h=re.sub(r'(href="systems-lec-exam\d\.html)\?v=\d+"',lambda m:f'{m.group(1)}?v={V}"',h)
open(HUB,'w').write(h)
for f in ['veterinary-systems.html','fall2026.html','index.html']:
    if os.path.exists(f):
        t=open(f).read(); open(f,'w').write(re.sub(r'(href="(?:veterinary-systems|systems-lecture|fall2026)\.html)\?v=\d+"',lambda m:f'{m.group(1)}?v={V}"',t))
sw=open('sw.js').read(); open('sw.js','w').write(re.sub(r"ksu-study-mate-v(\d+)-\d+",lambda m:f"ksu-study-mate-v{int(m.group(1))+1}-{V}",sw))
print(E5,total,'terms',[len(x[3]) for x in SECS])
