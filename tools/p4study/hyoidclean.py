"""Rebuild Lab 28 hyoid drawing cards: clean base (max of all label variants) + one pink pointer per term, no words."""
from PIL import Image, ImageDraw
import numpy as np
from scipy import ndimage
D='/home/claude/repo/p4-study-photos/img/'
FS={'tympanohyoid':'bf8354e218c5','stylohyoid':'09fd99e52116','epihyoid':'1f5f61d14c75',
    'ceratohyoid':'78db3a4728c1','basihyoid':'f5be7e5ce97e','thyrohyoid':'6ab3a8763c8c'}
# text boxes (x0,y0,x1,y1) of each term's own label, and which line component is the true pointer (picked by tip)
TIP={'tympanohyoid':(701,351),'stylohyoid':(648,380),'epihyoid':(591,454),'ceratohyoid':(593,512),
     'basihyoid':(619,542),'thyrohyoid':(667,494)}
A={k:np.array(Image.open(D+v+'.jpg').convert('RGB')).astype(int) for k,v in FS.items()}
base=np.max(list(A.values()),axis=0).astype(np.uint8)
PINK=(217,79,127)
for k,a in A.items():
  m=((base.astype(int)-a).sum(2)>90)
  lab,_=ndimage.label(ndimage.binary_dilation(m,iterations=1))
  tx,ty=TIP[k]
  # component containing the tip
  ys,xs=np.nonzero(lab>0); d=(xs-tx)**2+(ys-ty)**2; c=lab[ys[d.argmin()],xs[d.argmin()]]
  ys,xs=np.nonzero(lab==c)
  t=((xs-tx)**2+(ys-ty)**2).argmin(); s=((xs-tx)**2+(ys-ty)**2).argmax()
  im=Image.fromarray(base.copy()); dr=ImageDraw.Draw(im)
  sx,sy,ex,ey=xs[s],ys[s],xs[t],ys[t]
  dr.line([(sx,sy),(ex,ey)],fill=PINK,width=5)
  dr.ellipse([sx-7,sy-7,sx+7,sy+7],fill=PINK)
  dr.ellipse([ex-8,ey-8,ex+8,ey+8],outline=PINK,width=3)
  im=im.crop((300,180,1000,724))
  im.save(D+f'hy_{k}.jpg',quality=93); print(k,(sx,sy),'->',(ex,ey))
