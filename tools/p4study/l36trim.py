"""Lab 36: move likely-tested radiology cards into a short 'likely on the practical' section; collapse the rest (made by Claude).
Picks weighted by Dr. Cassel's case-study quiz themes (dental age, bulla/TMJ, vertebra parts, IVF, counting vertebrae, dens)."""
import re
f='p4-study-photos/lab36.html'; s=open(f).read()
PICK=['s2','s3','s13','s28','s31','s26','s9','s40','s33','r11','s52','s50','r16','r12','r20','s55','s56','s60','s57','s61','s58','s59']
i=s.find('<h2',s.find('36A · Radiology')-200); i=s.rfind('<h2',0,s.find('36A · Radiology (2'))
end=s.find('<footer>')
rad=s[i:end]
cards={}
for m in re.finditer(r'<div class="t" id="([^"]+)".*?<div class="tap">💗 TAP TO REVEAL</div></div>',rad,re.S): cards[m.group(1)]=m.group(0)
picked=[cards[k] for k in PICK]
rest=rad
for k in PICK: rest=rest.replace(cards[k],'')
H='<h2 style="font-family:Fraunces,Georgia,serif;color:#512888;max-width:760px;margin:24px auto 10px">36A · Radiology · likely on the practical ({})</h2>'.format(len(PICK))
sub='<div class="sub" style="max-width:760px;margin:0 auto 12px">Only 2 radiology questions. These are my best guess, based on Dr. Cassel\'s case-study quiz: tympanic bulla / TMJ, mandible processes, sinuses, dental age, parts of a vertebra, intervertebral foramen, counting vertebrae (T11 anticlinal), C1–C2 / dens.</div>'
det=('<details style="max-width:760px;margin:20px auto"><summary style="cursor:pointer;color:#512888;font-weight:800">📦 All other radiology slides (low priority) · tap to open</summary>'+rest+'</details>')
s=s[:i]+H+sub+'\n'.join(picked)+det+s[end:]
open(f,'w').write(s); print(len(picked),'picked')
