"""Build p4-study-photos/lab36.html — Lab 36A (head + spine radiology, Dr. Cassel deck) + 36B (spinal cord bold terms)."""
import subprocess, csv, io, shutil, time, os, html
from PIL import Image, ImageOps
R='/home/claude/repo/p4-study-photos/'; X='/tmp/claude-0/-home-claude/31594bc3-9d6f-5c02-a55e-32953ff4d455/scratchpad/l36x/'
TS=str(int(time.time()))
def ocrboxes(path,pad=8):
  im=Image.open(path).convert('L'); W,H=im.size; res=[]
  for sc,v in ((1,im),(1,ImageOps.invert(im)),(2,im.resize((W*2,H*2))),(2,ImageOps.invert(im).resize((W*2,H*2)))):
    tmp='/tmp/_o.png'; v.save(tmp)
    out=subprocess.run(['tesseract',tmp,'-','--psm','11','tsv'],capture_output=True,text=True).stdout
    for r in csv.DictReader(io.StringIO(out),delimiter='\t',quoting=csv.QUOTE_NONE):
      t=(r.get('text') or '').strip()
      if t and float(r['conf'])>35 and sum(c.isalnum() for c in t)>=2:
        x,y,w,h=[int(int(r[k])/sc) for k in ('left','top','width','height')]
        if h>H*0.12 or w>W*0.6: continue
        res.append((x-pad,y-pad,x+w+pad,y+h+pad))
  # merge overlapping / same-line neighbours
  res.sort(); M=[]
  for b in res:
    for m in M:
      if b[0]<=m[2]+25 and b[2]>=m[0]-25 and b[1]<=m[3]+4 and b[3]>=m[1]-4:
        m[0]=min(m[0],b[0]);m[1]=min(m[1],b[1]);m[2]=max(m[2],b[2]);m[3]=max(m[3],b[3]);break
    else: M.append(list(b))
  return [(round(max(0,a)/W*100,2),round(max(0,b)/H*100,2),round((min(W,c)-max(0,a))/W*100,2),round((min(H,d)-max(0,b))/H*100,2)) for a,b,c,d in M]
SPINE=[ # (term, image(s), sentence)
 ('Epidural space',[],'Space between the spinal dura mater and the periosteum of the vertebral canal; holds loose connective tissue, fat and blood vessels (the ventral internal vertebral venous plexuses run here).'),
 ('Subarachnoid space',['l36_B_subarach.jpg'],'Space between the arachnoid and the pia mater; contains cerebrospinal fluid. (Not listed in the guide but on his bold list.)'),
 ('Spinal nerve roots / rootlets',['l36_38_droot.jpg','l36_38_vroot.jpg','l36_40_10.jpg','l36_40_11.jpg','l36_A_droot.jpg','l36_A_vroot.jpg'],'Dorsal + ventral rootlets → join into dorsal and ventral roots → combine at the intervertebral foramen to form the spinal nerve. Dorsal root = sensory (has the spinal ganglion); ventral root = motor.'),
 ('Cervical intumescence',[],'Enlargement of the spinal cord from about the C6 segment through T1 (lies in vertebrae C5–C7); more white matter + neuron cell bodies for the thoracic limb (brachial plexus).'),
 ('Lumbar intumescence',['l36_A_lumbint.jpg'],'Enlargement from about the L4 segment caudally (lies in mid-lumbar vertebrae) for the pelvic limb (lumbosacral plexus). The guide figure calls it the lumbosacral enlargement.'),
 ('Conus medullaris',[],'Narrow, tapering caudal end of the spinal cord parenchyma, between the 6th and 7th lumbar vertebrae.'),
 ('Filum terminale',['l36_A_filum.jpg'],'Narrow cord of meninges (may include an extension of the neural tube + central canal) that attaches the conus medullaris to the caudal vertebrae.'),
 ('Cauda equina',['l36_A_cauda.jpg'],'"Horse tail": the conus medullaris + the adjacent caudal lumbar, sacral and caudal nerve roots that run caudally in the vertebral canal before exiting.'),
 ('Denticulate ligaments',['l36_B_dent.jpg','l36_A_dent.jpg'],'Longitudinal thickening of the pia on the lateral surface of the cord; attaches segmentally to the arachnoid and dura laterally, midway between the roots of adjacent segments.'),
 ('Ventral spinal artery',['l36_C_vsa.jpg'],'Single longitudinal artery along the ventral midline (ventral median fissure) of the cord, formed by spinal branches; continuous cranially with the basilar artery at the foramen magnum.'),
 ('Dorsal horn',['l36_40_7.jpg'],'Dorsal gray-matter column; receives the entering dorsal (sensory) rootlets.'),
 ('Ventral horn',['l36_40_8.jpg'],'Ventral gray-matter column; motor neuron cell bodies send axons out through the ventral rootlets.'),
 ('Lateral horn',['l36_40_9.jpg'],'Small lateral gray-matter column in the thoracolumbar region (T12 shown); holds preganglionic sympathetic neuron cell bodies.'),
 ('Central canal',['l36_40_3.jpg','l36_B_cc.jpg'],'Small canal in the centre of the gray matter; remnant of the embryonic neural tube, continuous rostrally with the fourth ventricle.'),
 ('Dorsal median sulcus',['l36_40_1.jpg'],'Shallow longitudinal groove along the dorsal midline of the cord.'),
 ('Dorsal funiculus',['l36_40_4.jpg'],'White matter between the dorsal median sulcus and the dorsolateral sulcus (where the dorsal rootlets enter).'),
 ('Lateral funiculus',['l36_40_5.jpg'],'White matter between the dorsolateral sulcus (dorsal rootlets) and the ventrolateral sulcus (ventral rootlets).'),
 ('Ventral funiculus',['l36_40_6.jpg'],'White matter between the ventral rootlets and the ventral median fissure.'),
 ('Ventral median fissure',['l36_40_2.jpg'],'Deep longitudinal groove along the ventral midline; the ventral spinal artery lies in it.'),
]
RAD=[ # (deck page, question, answer, sentence)
 (10,'Name this view + the cranial vs facial bones','Lateral view (right or left lateral) of the skull','Routine skull view; best for the nasal cavity and sinuses. Cranial bones: occipital, parietal, frontal, sphenoid, temporal. Facial bones: incisive, nasal, maxilla, zygomatic, lacrimal, mandible, palatine, vomer, pterygoid.'),
 (12,'Name this view','Dorsoventral (DV) view (cat left, dog right)','Routine view; evaluates the nasal cavity and sinuses, dental arcades and tympanic bullae.'),
 (14,'Name this specialized view','Open-mouth ventrodorsal (VD) view','Evaluates the nasal cavity, sinuses and maxillary dental arcades; opening the mouth removes superimposition of the mandible.'),
 (15,'Name this specialized view','Open-mouth ventrodorsal (VD) view','Same view as the previous card: nasal cavity, sinuses, maxillary dental arcades, no mandible superimposed.'),
 (16,'Name this specialized view + what it evaluates','Rostrocaudal view','Evaluates the frontal sinuses.'),
 (17,'Name this specialized view + what it evaluates','Open-mouth frontal (rostrocaudal) view','Evaluates the tympanic bullae.'),
 (18,'Name this specialized view + what it evaluates','"Nose-up" lateral oblique view','Evaluates the temporomandibular joints.'),
 (20,'Name this specialized view','Lateral oblique view of the mandible','Evaluates the left and right mandible separately; mark right and left, because one side is projected more dorsally than the other.'),
 (22,'Name this specialized view','Lateral oblique view of the maxilla','Evaluates left and right nasal cavity, dental arcades and tympanic bullae.'),
 (24,'What do you evaluate on a dental radiograph?','Dental radiograph','Crown, root, enamel, pulp cavity, region of the periodontal ligament, lamina dura, alveolar crest.'),
 (26,'Young, adult or senior? How can you tell?','Dentition: age-related changes','With age: the pulp cavity gets smaller, the apical foramen closes, the alveolar crest regresses and alveolar bone becomes sclerotic.'),
 (31,'Vertebral formula of the dog and cat?','C7 · T13 · L7 · S3 · Cd variable','Cervical 7, thoracic 13, lumbar 7, sacral 3 (fused), caudal variable.'),
 (43,'Name each colour-outlined structure','Vertebral anatomy on radiographs','Intervertebral disc space, endplate, vertebral body, intervertebral foramen, articular facet joint, vertebral canal.'),
 (44,'Lumbar vs cervical intervertebral foramina: how do they differ?','Intervertebral foramina','Lumbar: articular facets vertical (look like "giraffe heads"). Cervical: facets horizontal (lose the giraffe-head shape).'),
 (45,'What does this oblique cervical view show?','Oblique cervical radiograph','Shows the ventrolateral intervertebral foramina.'),
 (46,'Name the two arrowed vertebrae + their key features','C1 (atlas) and C2 (axis)','Atlas: large transverse processes (wings) perforated by the transverse foramen. Axis: dens, large dorsal spinous process, longest cervical vertebra.'),
 (47,'C3–C5: what changes along the series?','Cervical vertebrae C3–C5','Bodies become progressively shorter; spinous processes become more prominent from C4 caudally.'),
 (48,'Name the two arrowed vertebrae','C7 (top) and C6 (bottom)','C7: taller dorsal spinous process. C6: large transverse processes that extend ventrally.'),
 (49,'Thoracic vertebrae: where do they start + which way do the spinous processes point?','Thoracic vertebrae','Start at the cervicothoracic junction; tall spinous processes angled caudally.'),
 (50,'Name the vertebra whose spinous process is perpendicular','T11, the anticlinal vertebra','Spinous process is perpendicular to the spine, where the spinous processes change direction (caudal → cranial).'),
 (51,'Which vertebra does each rib go with?','Ribs','Each rib is associated with the cranial aspect of its respective vertebra (T12 rib labeled).'),
 (52,'Name the arrowed feature','Costal fovea','Where the ribs articulate with the vertebrae, cranially and caudally.'),
 (53,'Name the arrowed features','Articular processes',''),
 (54,'Name the 3 labeled sites','Thoracolumbar junction · intervertebral foramen · lumbosacral junction',''),
 (55,'Lumbar vs thoracic vertebrae: 3 differences?','Lumbar vertebrae','Bodies longer than thoracic (especially in cats); spinous processes angled cranially; transverse processes angled cranially and ventrally.'),
 (56,'Name the 4 labeled structures','Lumbar vertebrae (VD view)','Intervertebral disc space, transverse process, spinous process, cranial and caudal articular processes.'),
 (58,'Normal or pathology? (ventral margins of L3–L4)','Normal: diaphragm attachments','The ventral margin of L3 and L4 may be irregular or mildly indistinct where the diaphragm attaches (pathology mimic).'),
 (59,'Normal or pathology? (circled disc space)','Normal: T10–T11 disc space','The intervertebral disc space of T10–11 is often narrow (normal); a pathology mimic.'),
 (60,'Name the colour-coded parts','Sacrum','Three fused segments (red), lumbosacral articulation (blue), caudal vertebrae of variable number (green).'),
 (61,'Name the colour-coded parts','Sacrum (VD view)','Continuous smooth arch between sacrum and ilium (red), sacroiliac joints (blue), lumbosacral articulation (green).'),
 (64,'Name this anomaly + why it matters','Sacralization of L7','Seen in German Shepherds; may predispose to cauda equina syndrome and prevent symmetrical positioning of the pelvis on VD views.'),
]
EXTRA={46:[(57.5,75,6.5,8),(65,81.5,7,8),(77.5,24,15,7.5)]}
SPEC={ # per-picture answers where one bold term covers several structures
 'l36_38_droot.jpg':('Dorsal root','Sensory root of the spinal nerve; carries the spinal ganglion (sensory neuron cell bodies). Joins the ventral root at the intervertebral foramen.'),
 'l36_38_vroot.jpg':('Ventral root','Motor root of the spinal nerve; axons from ventral horn neurons. Joins the dorsal root at the intervertebral foramen to form the spinal nerve.'),
 'l36_A_droot.jpg':('Dorsal root (L3)','Sensory root of the third lumbar spinal nerve, seen in the opened vertebral canal.'),
 'l36_A_vroot.jpg':('Ventral root (L3)','Motor root of the third lumbar spinal nerve, seen in the opened vertebral canal.'),
 'l36_40_10.jpg':('Dorsal rootlets','Small bundles that enter the cord along the dorsolateral sulcus and gather into the dorsal (sensory) root.'),
 'l36_40_11.jpg':('Ventral rootlets','Small bundles that leave the cord along the ventrolateral sulcus and gather into the ventral (motor) root.'),
 'l36_B_dent.jpg':('Denticulate ligament','Pia thickening on the side of the cord (cross-section view) that anchors it to the arachnoid and dura.'),
 'l36_A_dent.jpg':('Termination of the denticulate ligament','Where the denticulate ligament ends caudally along the cord.'),
 'l36_B_cc.jpg':('Central canal','Small canal in the centre of the gray matter (cross-section with meninges).'),
}
def card(cid,label,q,img,src,name,sent,blur=()):
  bl=''.join(f'<span class="bl" style="left:{x}%;top:{y}%;width:{w}%;height:{h}%"></span>' for x,y,w,h in blur)
  ph=f'<div class="ph"><img loading="lazy" src="img/{img}?v={TS}" alt="">{bl}</div>' if img else '<div class="ph" style="padding:28px;text-align:center;background:#fdeef5;border-radius:10px;color:#b0306a;font-weight:800">📷 No picture yet: photograph it at lab</div>'
  return (f'<div class="t" id="{cid}" onclick="this.classList.toggle(\'open\')"><div class="q"><span>{label}</span>{q}</div>{ph}'
          f'<div class="src">{src}</div><div class="ans"><div class="n">{html.escape(name)}</div><div class="s">{html.escape(sent)}</div></div><div class="tap">💗 TAP TO REVEAL</div></div>')
SSX='/tmp/claude-0/-home-claude/31594bc3-9d6f-5c02-a55e-32953ff4d455/scratchpad/ss/'
def ss_cards():
  from pptx import Presentation
  P=Presentation(SSX+'ss.pptx'); out=[]
  for i,sl in enumerate(P.slides,1):
    if i<5: continue
    texts=[sh.text_frame.text.strip() for sh in sl.shapes if sh.has_text_frame and sh.text_frame.text.strip()]
    if not texts: continue
    title=texts[0].replace('\n',' ').replace('\x0b',' ')
    rest=' · '.join(t.replace('\n','; ').replace('\x0b',' ') for t in texts[1:] if t.lower().replace(' ','')!=title.lower().replace(' ',''))
    out.append((i,title,rest))
  return out
def build():
  head=open(R+'lab34.html').read(); head=head[:head.find('<body>')].replace('Lab 34 Bold Terms','Lab 36 Bold Terms')
  cards=[]; nav=[]
  cards.append('<h2 style="font-family:Fraunces,Georgia,serif;color:#512888;max-width:760px;margin:10px auto">36B · Spinal cord (3 questions)</h2>')
  for i,(t,imgs,s) in enumerate(SPINE,1):
    nav.append(f'<a href="#t{i}">{t.lower()}</a>')
    if not imgs: cards.append(card(f't{i}',f'{i}.','Name it: (no picture yet — find it on the prosection)','', '🧠 no photo yet',t,s)); continue
    for k,im in enumerate(imgs):
      cid=f't{i}' if k==0 else f't{i}v{k}'
      n2,s2=SPEC.get(im,(t,s))
      cards.append(card(cid,f'{i}.' if k==0 else f'{i}·{k+1}.','Name it: pink pointer',im,'📖 lab guide · Figs 6-38 to 6-40 (other labels removed)',n2,s2))
  cards.append('<h2 style="font-family:Fraunces,Georgia,serif;color:#512888;max-width:760px;margin:24px auto 10px">36A · Radiology (2 questions) · Dr. Cassel</h2><div class="sub" style="max-width:760px;margin:0 auto 12px">No bold list posted for radiology — these are the labeled radiographs from the lecture deck. Slide words are blurred; tap to reveal.</div>')
  for j,(pg,q,a,s) in enumerate(RAD,1):
    src=X+f'hi-{pg:02d}.jpg'; dst=f'l36rad_{pg:02d}.jpg'; shutil.copy(src,R+'img/'+dst)
    cards.append(card(f'r{j}',f'R{j}.',q,dst,f'📚 Dr. Cassel · Radiographic Anatomy of the Skull and Axial Skeleton · slide {pg}',a,s,ocrboxes(src)+EXTRA.get(pg,[])))
  nav.append('<a href="#r1">📡 radiology</a>')
  cards.append('<h2 style="font-family:Fraunces,Georgia,serif;color:#512888;max-width:760px;margin:24px auto 10px">36A · Radiograph ID study set · Dr. Cassel</h2><div class="sub" style="max-width:760px;margin:0 auto 12px">One structure shaded per slide (blue or pink). Name the shaded structure; slide words blurred.</div>')
  for j,(pg,title,rest) in enumerate(ss_cards(),1):
    src=SSX+f's-{pg:02d}.jpg'; dst=f'l36ss_{pg:02d}.jpg'; shutil.copy(src,R+'img/'+dst)
    q='Name the numbered structures 1–8' if pg==58 else ('Name the dental formula shown' if 48<=pg<=51 else 'Name the shaded / arrowed structure')
    cards.append(card(f's{j}',f'S{j}.',q,dst,f'📚 Dr. Cassel · Radiographic Anatomy study set · slide {pg}',title,rest,ocrboxes(src)))
  nav.append('<a href="#s1">🩻 study set</a>')
  body=(f'<body><a href="index.html?v={TS}" style="display:inline-block;margin:0 0 10px;padding:8px 14px;border-radius:999px;background:#f3eafb;color:#65328c;font-weight:800;text-decoration:none">← Bold Term Study Photos</a>'
    f'<h1>Lab 36: Spinal cord + radiology</h1><div class="sub">19 spinal cord bold terms + radiology cards · one target per picture · tap a card to reveal</div>'
    f'<div class="nav"><details class="nav"><summary>Term list (spoilers)</summary>{" ".join(nav)}</details></div>'
    '<div class="bar"><button onclick="document.querySelectorAll(\'.t\').forEach(e=>e.classList.add(\'open\'))">Show all answers</button><button onclick="document.querySelectorAll(\'.t\').forEach(e=>e.classList.remove(\'open\'))">Hide all</button></div>'
    '<div class="fix"><h2>📷 Photograph at lab</h2><div class="h">No picture in the lab guide for these, so get them on the prosection:</div><ul><li><a href="#t1">Epidural space</a></li><li><a href="#t4">Cervical intumescence</a></li><li><a href="#t6">Conus medullaris</a></li></ul></div>'
    + '\n'.join(cards) + '<footer>🎀 Bethany · K-State CVM Class of 2030</footer></body></html>')
  open(R+'lab36.html','w').write(head+body)
  print('cards',sum(c.startswith('<div class="t"') for c in cards))
if __name__=='__main__': build()
