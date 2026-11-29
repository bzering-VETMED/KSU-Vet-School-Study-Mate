"""Add one of Bethany's screenshots as an extra study-photo card right after a term's card (made by Claude).
python3 tools/p4addphoto.py LAB TERM_ID SRC_IMAGE "question" "source tag" """
import sys,re,time
from PIL import Image
lab,tid,src,q,tag=sys.argv[1:6]; ts=str(int(time.time()))
f=f'p4-study-photos/lab{lab}.html'; s=open(f).read()
m=re.search(r'<div class="t" id="%s".*?<div class="ans">(.*?)</div><div class="tap">💗 TAP TO REVEAL</div></div>'%tid,s,re.S)
ans=m.group(1); n=1
while f'id="{tid}v{n}"' in s: n+=1
nid=f'{tid}v{n}'; img=f'img/{lab}_{nid}.jpg'
Image.open(src).convert('RGB').save('p4-study-photos/'+img,quality=92)
num=tid[1:]+'+'*n
card=(f'<div class="t" id="{nid}" onclick="this.classList.toggle(\'open\')"><div class="q"><span>{num}</span>{q}</div>'
 f'<div class="ph"><img loading="lazy" src="{img}?v={ts}" alt=""></div><div class="src">{tag}</div><div class="ans">{ans}</div><div class="tap">💗 TAP TO REVEAL</div></div>')
s=s[:m.end()]+card+s[m.end():]; open(f,'w').write(s); print(nid,img)
