# Build: Lecture Exam 5 (Systems FINAL, endocrine LC65-74 + Basel review) · practice exam, one page, tap-to-check
# Run from repo root BEFORE tools/sys_lec5_terms.py (which adds the hub tile + cache-busts)
# Questions written by Claude in Basel's style from his LC65-74 slides, Case Sets 1-4 and transcripts (not his old exams).
import html,time,re,json,random
E=html.escape; V=str(int(time.time()))
_py=open('tools/sys_lecture.py').read()
CSS=re.search(r"^CSS='''(.*?)'''",_py,re.S|re.M).group(1)
JS=re.search(r"^JS='''(.*?)'''",_py,re.S|re.M).group(1)
SW='<script>if("serviceWorker"in navigator)navigator.serviceWorker.register("sw.js",{updateViaCache:"none"}).then(r=>r.update()).catch(()=>{})</script>'
SA=' (select ALL that apply)'
Q=[
# ---- LC65/66
("LC65/66 Hypothalamus","Insulin must be dosed several times a day, but steroid hormones have prolonged effects. Which pairing explains this?",["Peptides: proteases + renal filtration (fast); steroids: liver glucuronidation (slow)","Peptides: liver glucuronidation (slow); steroids: proteases (fast)","Peptides: carrier-bound (slow); steroids: free in plasma (fast)","Peptides: intracellular receptors (slow); steroids: surface receptors (fast)"],[0],"LC65/66 S10: peptide half-life 10–20 min; steroid 60–120 min"),
("LC65/66 Hypothalamus","Which vasopressin receptor pairing is correct?",["AVPR2: Gs; aquaporins in the collecting duct","AVPR2: Gq; arteriolar contraction","AVPR1: Gs; aquaporins in the collecting duct","AVPR1: Gs; arteriolar contraction"],[0],"S25 · '2 kidneys → AVPR2 (Gs, cAMP)' · 'V1 = Vessels (Gq, IP3/Ca)'"),
("LC65/66 Hypothalamus","What is the purpose of negative feedback loops?",["Promote homeostasis; prevent drift from the set-point","Allow hypothalamic regulation of hormones","Promote increased hormone activity","Promote decreased hormone activity"],[0],"S11: prevents both deficiency AND overshoot"),
("LC65/66 Hypothalamus","A bleeding dog with NORMAL osmolality releases vasopressin. Which sensors triggered it?"+SA,["Atrial stretch receptors","Carotid baroreceptors","Hypothalamic osmoreceptors","Macula densa"],[0,1],"S24: low volume (atrial stretch) + low pressure (baroreceptors). Macula densa → renin"),
("LC65/66 Hypothalamus","Why can't the posterior pituitary be controlled by dopamine or releasing hormones?",["It is hypothalamic axon terminals released by nerve impulses","It lacks a blood supply","It has no hormone receptors","Its hormones are steroids"],[0],"S20–21: vasopressin + oxytocin made in the hypothalamus, stored in Herring bodies. 'Anterior = Asked by hormones, Posterior = Pushed by nerves'"),
# ---- LC67
("LC67 Pituitary","Which DECREASE TSH release?"+SA,["T3/T4","Somatostatin","Dopamine","High cortisol","TRH"],[0,1,2,3],"S23: one gas pedal (TRH), four brakes"),
("LC67 Pituitary","Dopamine inhibits which pituitary hormones?"+SA,["Prolactin","MSH","TSH","ACTH","Growth hormone"],[0,1,2],"'Dopamine Don'ts: Milk, Melanin, Metabolism'"),
("LC67 Pituitary","Why can't a single ACTH value be interpreted?"+SA,["Short half-life","Strong circadian variation","Pulsatile release","Bound to transcortin","Liver glucuronidation"],[0,1,2],"S16 → use dynamic tests instead"),
("LC67 Pituitary","In equine PPID, why doesn't cortisol feedback shut down the ACTH?",["ACTH comes from the pars intermedia, not under HPA control","The adrenal cortex is destroyed","Dexamethasone blocked the receptors","CRH is overproduced"],[0],"S21: treat with pergolide (dopamine AGONIST)"),
("LC67 Pituitary","A cat with poorly controlled diabetes, broad face, big paws. Confirm with?",["Serum IGF-1","ACTH stimulation test","Dexamethasone suppression test","Total T4"],[0],"Acromegaly · GH pulses, so measure IGF-1 (S28)"),
("LC67 Pituitary","A 6-month German Shepherd puppy, small with a puppy coat; TSH and ACTH are low. Treat with?"+SA,["Growth hormone","Levothyroxine","A glucocorticoid","Trilostane","Methimazole"],[0,1,2],"Juvenile panhypopituitarism (transcript #51)"),
# ---- LC68
("LC68 Thyroid","Which goiter is TSH-INDEPENDENT (TSH low)?",["Thyroid adenoma","Iodine deficiency","Goitrogens","Pituitary adenoma"],[0],"S22: 'Tumor in the thyroid = TSH tanks; everything else = TSH pushes'"),
("LC68 Thyroid","A dog has low thyroxine-binding globulin and a healthy thyroid. Expect?",["Low total T4; normal free T4","Low total; low free","Normal total; low free","High total; normal free"],[0],"'Total follows the seats' (S10)"),
("LC68 Thyroid","Hyperthyroid cat. Which DECREASE?"+SA,["Cholesterol","SVR","Creatinine","Glucose","GFR"],[0,1,2],"S13–14: cholesterol, SVR, creatinine, BUN drop · glucose flat · GFR UP"),
("LC68 Thyroid","Which pairing is correct?",["NIS concentrates iodide; thyroperoxidase organifies it","Pendrin concentrates iodide; NIS organifies it","Thyroperoxidase concentrates; pendrin organifies","Deiodinase concentrates; thyroperoxidase organifies"],[0],"S9: symporter → pendrin → peroxidase → pop out"),
("LC68 Thyroid","A hypothyroid dog has a normal TSH. What does it mean?",["It does not rule out hypothyroidism","It rules out hypothyroidism","It confirms secondary hypothyroidism","It confirms primary hypothyroidism"],[0],"S21: canine TSH has limited sensitivity"),
("LC68 Thyroid","Old hyperthyroid cat. Best FIRST treatment if hidden kidney disease is possible?",["Methimazole","Radioactive iodine","Thyroidectomy","Levothyroxine"],[0],"Reversible (transcript #54): hyperthyroidism masks CKD"),
# ---- LC69/70
("LC69/70 Adrenal","Why can the zona glomerulosa make aldosterone but not cortisol?",["It lacks CYP17A1","It lacks CYP11B2","It lacks CYP21A2","It lacks HSD3B2"],[0],"S18 · '17 = Sugar and Sex only; B2 = aldosterone only'"),
("LC69/70 Adrenal","How does high plasma K+ raise aldosterone?",["Depolarizes cells → opens Ca2+ channels","Hyperpolarizes cells → closes Ca2+ channels","Activates AT1R → raises cAMP","Activates MC2R → raises IP3"],[0],"S24"),
("LC69/70 Adrenal","Which RAAS pairing is correct?",["Benazepril blocks ACE; losartan blocks AT1R","Benazepril blocks AT1R; losartan blocks ACE","Enalapril blocks renin; losartan blocks AT1R","Losartan blocks ACE; enalapril blocks AT1R"],[0],"-pril = ACE inhibitor · -sartan = ARB"),
("LC69/70 Adrenal","Which pattern fits hypoaldosteronism?",["Hypotension, hyperkalemia, metabolic acidosis","Hypertension, hypokalemia, metabolic alkalosis","Hypotension, hypokalemia, alkalosis","Hypertension, hyperkalemia, acidosis"],[0],"S26 · treat with fludrocortisone"),
("LC69/70 Adrenal","Shiba Inu: weakness, hypertension, hypokalemia, metabolic alkalosis. Treat with?",["Spironolactone","Deoxycorticosterone","Prednisone","Trilostane"],[0],"Hyperaldosteronism · MR ANTAGONIST (S26)"),
# ---- LC71
("LC71 Glucocorticoids","High-dose dex test: cortisol does NOT suppress and ACTH is LOW. Where?",["Adrenal tumor (primary)","Pituitary tumor","Pars intermedia","Normal dog"],[0],"S21"),
("LC71 Glucocorticoids","Dog on long-term prednisone stopped suddenly and collapses. Why?",["HPA axis suppressed → acute adrenal insufficiency","Rebound ACTH → hypercortisolism","Blocked 11β-HSD2","Zona glomerulosa destroyed"],[0],"S10: taper steroids"),
("LC71 Glucocorticoids","Why are Cushing's dogs PU/PD?",["Cortisol lowers AVP and renal response to it","Cortisol raises AVP and blocks aquaporins","Cortisol blocks ENaC","Cortisol lowers GFR"],[0],"S18 (+ ↑ GFR)"),
("LC71 Glucocorticoids","Which cortisol effects RAISE blood pressure?"+SA,["More vascular response to catecholamines","More angiotensin II sensitivity","MR activation when 11β-HSD2 is saturated","Less vasopressin secretion","Less intestinal Ca2+ absorption"],[0,1,2],"S18 · the last two are true effects, but not BP"),
("LC71 Glucocorticoids","Cortisol is catabolic in ___ and anabolic in ___.",["Muscle; liver","Liver; muscle","Muscle; fat","Fat; muscle"],[0],"S17 · 'rob the muscles to feed the brain'"),
("LC71 Glucocorticoids","Lab: PU/PD, polyphagia, pot belly, high ALP, stress leukogram. Treat with?",["Trilostane","Prednisone","Methimazole","Insulin"],[0],"Cushing's · HSD3B2 inhibitor"),
("LC71 Glucocorticoids","Poodle: vomiting, Na+ low, K+ high, low glucose, bradycardia. Treat with?"+SA,["Deoxycorticosterone","Prednisone","Trilostane","Dopamine","Methimazole"],[0,1],"Addison's · replace BOTH"),
# ---- LC72
("LC72 Catecholamines","Rate-limiting enzyme; enzyme for norepinephrine → epinephrine?",["Tyrosine hydroxylase; PNMT","AADC; PNMT","Dopamine-β-hydroxylase; tyrosine hydroxylase","Tyrosine hydroxylase; dopamine-β-hydroxylase"],[0],"S6"),
("LC72 Catecholamines","During chronic stress, which pairing is correct?",["ACTH ↑ TH + DβH; cortisol ↑ PNMT","Cortisol ↑ TH; ACTH ↑ PNMT","ACTH ↓ TH; cortisol ↓ PNMT","ACTH ↑ AADC; cortisol ↑ DβH"],[0],"S20 + transcript #49 · ACTH builds more ENZYME, not more tyrosine"),
("LC72 Catecholamines","Splanchnic stimulation of a chromaffin cell:",["ACh → nicotinic → Ca2+ enters → exocytosis","NE → muscarinic → Ca2+ enters","ACh → α2 → cAMP up","ACh → muscarinic → Na+ exits"],[0],"S18"),
("LC72 Catecholamines","Which receptor responds MUCH more to epinephrine than norepinephrine?",["β2","α1","β1","α2"],[0],"S12 · 'β2 = Breathe = Epi's receptor'"),
("LC72 Catecholamines","Xylazine (α2 agonist) raises blood glucose by:",["Inhibiting insulin release","Blocking glucagon release","Stimulating PNMT","Increasing GLUT4"],[0],"S10: α2 ↓ insulin, ↑ glucagon"),
("LC72 Catecholamines","Which drug is a β1-selective agonist positive inotrope?",["Dobutamine","Albuterol","Phenylephrine","Isoproterenol"],[0],"S14 · 'Does One-B'"),
("LC72 Catecholamines","Terbutaline helps emergency hyperkalemia because β2:",["Increases Na+/K+ ATPase activity","Increases renin release","Increases lipolysis","Increases glycogenolysis"],[0],"S12, S14 · renin = β1"),
("LC72 Catecholamines","Asthmatic dog needs a β-blocker. Safer choice?",["Atenolol, β1-selective","Propranolol, β1 + β2","Atenolol, β1 + β2","Propranolol, β1-selective"],[0],"S15 · blocking β2 → bronchoconstriction"),
("LC72 Catecholamines","Why is the adrenal medulla a specialized sympathetic ganglion?",["Neural crest origin; receives preganglionic fibers","Neural crest; receives postganglionic fibers","Epithelial origin; preganglionic","Epithelial origin; ACTH-regulated"],[0],"S4, S17"),
# ---- LC73
("LC73 Pancreas","Which INCREASE insulin secretion (incretins)?"+SA,["GLP-1","β-agonists","Glucagon","Somatostatin","α-agonists"],[0,1,2],"S9 · CCK, ACh, β, glucagon, GIP, GLP-1"),
("LC73 Pancreas","Increased blood glucose causes which in β cells?"+SA,["Increased intracellular glucose","Increased ATP","Decreased KATP permeability","Increased KATP permeability","Decreased insulin secretion"],[0,1,2],"S9: ATP closes KATP → depolarize → Ca2+ in → insulin out"),
("LC73 Pancreas","Increasing insulin dimerization will:"+SA,["Decrease the activity","Increase the half-life","Increase the activity","Decrease the half-life"],[0,1],"S11: only monomers bind"),
("LC73 Pancreas","Insulin's effect on skeletal muscle:",["Increased GLUT4 expression","Increased gluconeogenesis","Protein catabolism","Decreased glucose uptake"],[0],"Insulin = fed = anabolic"),
("LC73 Pancreas","Jack Russell in DKA, pH 7.1. Why avoid large volumes of 0.9% saline?",["Hyperchloremic metabolic acidosis","Hypochloremic metabolic alkalosis","Hypernatremic alkalosis","Hyperkalemic acidosis"],[0],"LC57/58 fluid table (transcript 'hypo' = dictation error)"),
("LC73 Pancreas","Glucagon and GLP-1 come from preproglucagon. Where?",["Glucagon: α cells; GLP-1: intestinal L cells","Glucagon: L cells; GLP-1: α cells","Both α cells","Both β cells"],[0],"S20 · GLP-1 has its OWN receptor; it lowers glucagon SECRETION"),
# ---- LC74
("LC74 Calcium + EPO","Chameleon: low Ca, fractures, many follicles. Diagnosis?",["Secondary hyperparathyroidism","Secondary hypoparathyroidism","Primary hyperparathyroidism","Primary hypoparathyroidism"],[0],"Low Ca → MORE PTH (hyper); gland reacting (secondary)"),
("LC74 Calcium + EPO","Nutritional 2° hyperparathyroidism vs UV/vitamin D deficiency: vitamin D levels?",["Nutritional high; deficiency low","Nutritional low; deficiency high","Both low","Both high"],[0],"More PTH → CYP27B1 → more active vitamin D"),
("LC74 Calcium + EPO","Keeshond: Ca 14 (9.4–11.1), PO4 2.3 (2.7–5.4). Treat with?"+SA,["A calcimimetic","Surgery/ablation of the overactive gland","Remove all parathyroids","Vitamin D","Calcium"],[0,1],"Primary hyperPTH (transcript #53) · PTH high"),
("LC74 Calcium + EPO","Old dog with a tumor: high Ca, low PO4, LOW PTH.",["Humoral hypercalcemia of malignancy","Primary hyperparathyroidism","Nutritional hyperparathyroidism","Pseudohypoparathyroidism"],[0],"S12 · PTHrP mimics PTH"),
("LC74 Calcium + EPO","Low Ca, high PO4, normal-to-high PTH:",["Pseudohypoparathyroidism","Hypoparathyroidism","Vitamin D deficiency","Primary hyperparathyroidism"],[0],"S12 · PTH resistance"),
("LC74 Calcium + EPO","Why give calcitonin for vitamin D toxicity?",["Acutely lowers osteoclast activity","Stimulates PTH release","Blocks CYP27B1","Stronger than PTH"],[0],"S13 · 'Calcitonin Calms the Crushers'"),
("LC74 Calcium + EPO","Which intestinal channel is controlled by vitamin D?",["ECaC2 (TRPV6)","ECaC1","ENaC","ROMK"],[0],"S16 · ECaC1 = kidney (PTH)"),
("LC74 Calcium + EPO","Prolyl hydroxylase inhibitors will:",["Increase erythropoietin","Increase calcitonin","Reduce aldosterone","Reduce PTH"],[0],"Save HIF → more EPO"),
# ---- Basel review
("Review · Basel","Dog: petechiae, epistaxis, long BMBT, normal platelets and PT/PTT. Defect?",["Platelet adhesion via vWF–GPIb","Extrinsic pathway","Fibrin formation","Plasmin breakdown"],[0],"Primary hemostasis"),
("Review · Basel","Dog: normal BMBT and platelets, prolonged PT/PTT. Defect?",["Secondary coagulation (factors)","Platelet adhesion","Platelet plug","Fibrinolysis"],[0],"'BMBT = platelets; PT/PTT = factors'"),
("Review · Basel","Pyometra: segs 2.0 (3–11.5), bands 3.0 (0–0.3).",["Degenerative left shift","Regenerative left shift","Stress leukogram","Physiologic leukocytosis"],[0],"Bands > segs, segs low"),
("Review · Basel","Vomiting dog: pH 7.52, HCO3 34, PCO2 46.",["Metabolic alkalosis + respiratory compensation","Respiratory alkalosis","Metabolic acidosis","Respiratory acidosis"],[0],"ROME"),
("Review · Basel","Load-bearing exercise inhibits sclerostin, which helps:",["Osteoblasts","Osteoclasts","Osteocytes","Chondrocytes"],[0],"Osteocytes make sclerostin; it brakes osteoBLASTS"),
("Review · Basel","Which are true of osteoclasts?"+SA,["Monocyte lineage","Acid via carbonic anhydrase","Increased by RANKL","Inhibited by OPG","Raise pH and lay osteoid"],[0,1,2,3],"Last one = osteoblast"),
("Review · Basel","Thoracic limbs LMN, pelvic limbs UMN. Lesion?",["C6–T2","C1–C5","T3–L3","L4–S3"],[0],"LMN = ON the segments; UMN = above"),
("Review · Basel","Late proximal tubule paracellular Na+ is driven by:",["Cl− diffusion making the lumen positive","SGLT making the lumen negative","ENaC","NKCC"],[0],"NKCC = thick ascending limb"),
("Review · Basel","Thick ascending limb: true?"+SA,["NKCC (Na, K, 2Cl)","Water-impermeable","Lumen-positive drives Ca/Mg","Filtrate leaves hypotonic","Thiazide target"],[0,1,2,3],"Thiazides = NCC in the DCT"),
("Review · Basel","Intercalated cells: true?"+SA,["α secretes H+ (acid load)","β secretes HCO3− (base load)","α uses a proton pump","β uses Cl−/HCO3− exchanger","Controlled mainly by vasopressin"],[0,1,2,3],"'Beta = Bicarbonate out' · vasopressin → principal cells"),
("Review · Basel","Diuretic that wastes K+ but spares Ca2+:",["Thiazide","Furosemide","Spironolactone","Amiloride"],[0],"'Loop Loses, Thiazide Takes'"),
("Review · Basel","SA node: true?"+SA,["Pacemaker because it depolarizes fastest","Phase 4 drift via HCN","ACh reduces phase 4 slope","Overdrive-suppresses AV node/Purkinje","Phase 0 via fast Na+"],[0,1,2,3],"Nodal phase 0 = L-type Ca2+"),
("Review · Basel","ECG: PR lengthens each beat until a QRS drops.",["2nd-degree AV block, Mobitz I","Mobitz II","1st-degree","3rd-degree"],[0],"'Mobitz I = Increasing PR'"),
("Review · Basel","ECG: narrow QRS, irregularly irregular, no P waves, wavy baseline.",["Atrial fibrillation","Ventricular tachycardia","Sinus arrhythmia","Ventricular fibrillation"],[0],"Narrow = from above the ventricles"),
("Review · Basel","Mobitz II: true?"+SA,["Constant PR before the drop","Can be caused by β-blockers or CCBs","Pacemaker if symptomatic","Atropine trial if vagal","Lidocaine first"],[0,1,2,3],"LC21/22 AV block slide"),
("Review · Basel","Perpendicular depolarization wave on a lead gives:",["Small or no deflection","Large positive","Large negative","Inverted T"],[0],"LC21/22"),
]
# balance correct letters across A–D (single-answer) and shuffle select-alls
_t=0
for k,(s,stem,opts,ans,why) in enumerate(Q):
    if len(ans)==1:
        n=len(opts); tgt=[0,3,2,1][_t%4]%n; _t+=1
        c=ans[0]; opts=opts[:]; opts[c],opts[tgt]=opts[tgt],opts[c]
        Q[k]=(s,stem,opts,[tgt],why)
    else:
        idx=list(range(len(opts))); random.Random(k*7+3).shuffle(idx)
        Q[k]=(s,stem,[opts[j] for j in idx],sorted(idx.index(a) for a in ans),why)
rows=[];sec=None
for i,(s,stem,opts,ans,why) in enumerate(Q,1):
    if s!=sec:
        rows.append(f'<div class="note" style="margin-top:14px"><b>{E(s)}</b></div>');sec=s
    m=len(ans)>1
    ob=''.join(f'<button class="opt">{chr(65+j)}. {E(o)}</button>' for j,o in enumerate(opts))
    rows.append(f'<div class="q" data-a="{json.dumps(ans)}" data-m="{int(m)}"><h3><span>Q{i}</span>{E(stem)}</h3>{ob}{"<button class=chk>Check ✓</button>" if m else ""}<div class="why">✅ <b>{", ".join(chr(65+a) for a in ans)}</b> · {E(why)}</div></div>')
NOTE='Questions Claude wrote in Basel\'s style from LC65–74, Case Sets 1–4 and his review lectures (not his old exams). Select-alls: answer every letter T/F before ✓ Check.'
open('systems-lec5-practice.html','w').write(f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Final Practice Exam</title><style>{CSS}</style></head><body><div class="wrap"><a class="back" href="systems-lec-exam5.html?v={V}">← Back to the Final</a><div class="hero"><h1>🎯 Final Practice Exam</h1><p>Basel-style · {len(Q)} Q · endocrine LC65–74 + review</p></div><div class="note">{NOTE}</div><div class="bar"><button id="shuf">🎲 Shuffle</button><button id="miss">🔁 Misses only</button><button id="all">↺ Show all</button><span class="score" id="sc"></span></div><div id="qs">{"".join(rows)}</div></div><script>{JS}</script>{SW}</body></html>')
from collections import Counter
print('practice',len(Q),Counter(tuple(q[3]) for q in Q if len(q[3])==1))
