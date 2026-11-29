"""Practical 4 · Lab 33 + 35 image hubs (no usable lab .pptx): ⭐ = the bold-term study-photo cards, 📚 = lab-guide
figures + UMN photos + extra photos Bethany sends. Made by Claude.  python3 tools/p4hub3335.py"""
import sys,re,html,os
sys.path.insert(0,'tools')
import p4lab26 as B, p4guide, p4umn
E=html.escape
A='/mnt/user-data/attachments/31594bc3-9d6f-5c02-a55e-32953ff4d455/'
GP={33:A+'5536940a-Lab_33.pdf',35:A+'f54bb4ad-Lab_35.pdf'}
TITLE={33:'Lab 33 · Cranial nerves',35:'Lab 35 · Brain'}
def study_cards(lab):
    s=open(f'p4-study-photos/lab{lab}.html').read(); out=[]
    for m in re.finditer(r'<div class="t" id="t\d+[a-z]?".*?<div class="q"><span>[^<]*</span>(.*?)</div><div class="ph">(.*?)</div><div class="src">(.*?)</div><div class="ans"><div class="n">([^<]*)</div><div class="s">(.*?)</div></div>',s,re.S):
        q,ph,src,name,sent=m.groups()
        img=re.search(r'src="([^"?]+)',ph).group(1); img=os.path.normpath('p4-study-photos/'+img)
        out.append(dict(name=name,terms=[name.lower()],html=B.card(re.sub('<[^>]+>','',q),src,img,f'<div class="nm">{E(name)}</div><div class="fx">{sent}</div>')))
    return out
for lab in (33,35):
    best=study_cards(lab); extra=[]
    if os.path.exists(GP[lab]): extra+=p4guide.cards(GP[lab],lab,f'p4g{lab}')
    try: extra+=p4umn.cards_for(lab)
    except Exception as e: print('umn',e)
    seen=set(); b2=[]
    for c in best:
        if c['terms'][0] in seen: extra.append(c)
        else: seen.add(c['terms'][0]); b2.append(c)
    got=B.two_area_hub(lab,TITLE[lab],'One tap = full answer. 🐾',b2,extra,'study photos + extra angles')
    print(lab,'best',len(b2),'extra',len(extra),'covered',got)
