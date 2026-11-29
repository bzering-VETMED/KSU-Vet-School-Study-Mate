"""Lab 28 drawing cards: remove words + other structures' lines; one pink pointer for the tested term."""
from PIL import Image, ImageDraw
import numpy as np, cv2
D='/home/claude/repo/p4-study-photos/img/'
PINK=(217,79,127)
def pointer(im,s,e):
  d=ImageDraw.Draw(im); d.line([s,e],fill=PINK,width=5)
  d.ellipse([s[0]-7,s[1]-7,s[0]+7,s[1]+7],fill=PINK); d.ellipse([e[0]-8,e[1]-8,e[0]+8,e[1]+8],outline=PINK,width=3)
def inpaint(a,lines=(),boxes=()):
  m=np.zeros(a.shape[:2],np.uint8)
  for l in lines: cv2.line(m,l[:2],l[2:],255,6)
  for x0,y0,x1,y1 in boxes: m[y0:y1,x0:x1]=255
  return cv2.inpaint(a[...,::-1].copy(),m,3,cv2.INPAINT_TELEA)[...,::-1].copy()
# body / ramus of mandible: base = lighter of the two label variants
a=np.array(Image.open(D+'f611c2fbc04b.jpg').convert('RGB')); b=np.array(Image.open(D+'b31c0f6047fc.jpg').convert('RGB'))
base=np.maximum(a,b)
for name,s,e in [('body',(572,632),(516,517)),('ramus',(361,150),(505,190))]:
  im=Image.fromarray(base.copy()); pointer(im,s,e); im.crop((0,60,1000,719)).save(D+f'md_{name}.jpg',quality=93)
# mandibular canal: erase words, pink over the line
a=np.array(Image.open(D+'fd23482fa0f3.jpg').convert('RGB'))
a[333:352,584:712]=255
im=Image.fromarray(a); pointer(im,(581,339),(530,311)); im.crop((195,0,830,375)).save(D+'md_canal.jpg',quality=93)
# tympanic part: erase words + 2 stray lines, pink on the bulla line
a=np.array(Image.open(D+'9a2c9aacd223.jpg').convert('RGB'))
a=inpaint(a,lines=[(560,632,685,640),(566,666,641,701),(528,642,662,672)],boxes=[(664,660,796,686)])
im=Image.fromarray(a); pointer(im,(662,672),(528,642)); im.crop((200,0,820,780)).save(D+'ty_part.jpg',quality=93)
