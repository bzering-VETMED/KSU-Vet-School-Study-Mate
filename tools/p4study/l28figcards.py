"""Lab 28: add clean one-term lab-guide drawing cards for every skull fossa / foramen / canal / fissure term.
Unclear first card (lab photo or video still) -> drawings go first; Dr. Sparks highlight slide -> drawings go right after it."""
import re, time, sys, os
sys.path.insert(0,'/home/claude/repo/tools/p4study')
import figclean, diagcards
P='/home/claude/repo/p4-study-photos/'
SRC={'g4':'📖 lab guide · skull, lateral view','g5':'📖 lab guide · Fig. 5-5 skull, ventral view','g9':'📖 lab guide · Fig. 5-9 occipital bone, caudolateral view',
     'g13':'📖 lab guide · mandibles, lateral view','g14':'📖 lab guide · sagittal section of skull, medial view','g15':'📖 lab guide · cranial cavity floor, dorsal view'}
MAP={'t11':[('g4',2)],'t28':[('g4',18),('g5',4)],'t29':[('g4',19),('g5',5),('g15',10),('g14',15)],'t30':[('g4',21),('g5',6)],
 't31':[('g4',16)],'t32':[('g4',14),('g14',11)],'t33':[('g15',4)],'t34':[('g15',6)],'t35':[('g4',6),('g15',3)],'t36':[('g4',10),('g15',2)],
 't42':[('g4',11),('g5',14)],'t52':[('g4',20),('g5',7)],'t53':[('g15',12),('g14',16)],'t54':[('g5',8),('g15',13),('g14',14)],
 't55':[('g5',13)],'t56':[('g5',11)],'t57':[('g5',19)],'t58':[('g5',21),('g9',5),('g15',19),('g14',8)],'t59':[('g5',9)],
 't61':[('g4',15),('g5',12)],'t62':[('g4',9),('g5',16)],'t66':[('g5',1)],'t67':[('g5',2)],'t68':[('g5',3)],
 't74':[('g13',6)],'t76':[('g13',5)],'t78':[('g13',9)],'t81':[('g13',4)],'t117':[('g9',3)],
 't107':[('rc',0)],'t108':[('mc',0)]}
REGION={'rc':'dg_rcfossa_g15.jpg','mc':'dg_mcfossa_g15.jpg'}
def img_for(fig,n):
  if fig in REGION: return REGION[fig]
  name=f'fig_{fig}_{n}.jpg'
  if fig in ('g14','g15'): diagcards.make(fig,[n],P+'img/'+name)
  else: figclean.make(fig,[n],P+'img/'+name)
  return name
def run():
  TS=str(int(time.time())); h=open(P+'lab28.html').read()
  def card(i): return re.search(r'<div class="t" id="'+i+r'" onclick[^>]*>.*?TAP TO REVEAL</div></div>',h,re.S)
  for tid,figs in MAP.items():
    if card(tid+'d1'): continue   # already done
    m=card(tid); c=m.group(0)
    num=re.search(r'<span>(\d+)\.',c).group(1)
    ans=re.search(r'<div class="ans">.*?</div></div>',c,re.S).group(0)
    src=re.search(r'<div class="src">(.*?)</div>',c,re.S).group(1)
    first_unclear=src.startswith('📷') or src.startswith('🎥')
    new=[]
    for k,(fig,n) in enumerate(figs):
      f=img_for(fig,n); q='Name it: the shaded pink region' if fig in REGION else 'Name it: pink pointer'
      s=SRC['g15'] + (' (region shaded)' if fig in REGION else '') if fig in REGION else SRC[fig]
      new.append((f'{tid}d{k+1}',q,f,s))
    def mk(cid,label,q,f,s): return (f'<div class="t" id="{cid}" onclick="this.classList.toggle(\'open\')"><div class="q"><span>{label}</span>{q}</div>'
      f'<div class="ph"><img loading="lazy" src="img/{f}?v={TS}" alt=""></div><div class="src">{s}</div>{ans}<div class="tap">💗 TAP TO REVEAL</div></div>')
    if first_unclear:
      cid,q,f,s=new[0]
      head=mk(tid,f'{num}.',q,f,s)
      rest=[mk(c2,f'{num}{chr(97+i)}.' if False else f'{num}·{i+2}.',q2,f2,s2) for i,(c2,q2,f2,s2) in enumerate(new[1:])]
      old=re.sub(r'id="'+tid+'"',f'id="{tid}d1"',c,1).replace(f'<span>{num}.</span>',f'<span>{num}·{len(new)+1}.</span>',1)
      block='\n'.join([head]+rest+[old])
    else:
      block='\n'.join([c]+[mk(c2,f'{num}·{i+2}.',q2,f2,s2) for i,(c2,q2,f2,s2) in enumerate(new)])
    h=h[:m.start()]+block+h[m.end():]
    print(tid,'first' if first_unclear else 'after',[x[2] for x in new])
  # drawings-first for cards that already had a drawing variant behind a video/photo
  open(P+'lab28.html','w').write(h)
if __name__=='__main__': run()
