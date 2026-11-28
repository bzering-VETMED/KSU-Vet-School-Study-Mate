"""Make one-term diagram cards: keep only target badge(s) (recolored pink), erase other numbered badges."""
import numpy as np, sys, json
from PIL import Image, ImageDraw
from scipy import ndimage
A='/home/claude/repo/assets/'
SRC={'g31':'p4g31_6q.jpg','g29':'p4g29_1q.jpg','g14':'p4g28_14q.jpg','g15':'p4g28_15q.jpg','sag':'p4skull_sag1.jpg'}
def badges(key):
  a=np.array(Image.open(A+SRC[key]).convert('RGB')).astype(int); r,g,b=a[...,0],a[...,1],a[...,2]
  m=((r>200)&(g<140)&(b>130)) if key=='sag' else ((b>100)&(r<120)&(g<80)&(b-g>50))
  lab,_=ndimage.label(m); out=[]
  for sl in ndimage.find_objects(lab):
    h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
    if h>25 and w>25: out.append((sl[1].start,sl[0].start,w,h))
  out.sort(key=lambda t:(t[1],t[0]))
  return out
# leader lines (start x,y -> tip x,y) read off gridded zooms of the source figures
LINES={'g14':{1:[(365,92,387,287)],2:[(292,125,355,340)],3:[(878,193,733,313)],4:[(207,226,302,271)],5:[(210,280,377,372)],
 6:[(232,380,327,375),(232,380,300,415)],7:[(232,432,365,417)],9:[(332,526,395,390)],10:[(390,617,450,392)],12:[(435,667,497,407)]},
 'g15':{5:[(327,420,567,542)],9:[(242,636,585,707)],11:[(242,710,577,740)],14:[(902,830,640,810)],15:[(872,882,672,867)],
 16:[(340,925,465,882)],17:[(842,935,657,907)],18:[(800,990,670,937)]},'sag':{},'g31':{8:[(386,588,369,440)]},'g29':{9:[(587,587,528,390)],4:[(769,225,597,186)],5:[(819,292,509,232)]}}
ORDER={'g31':list(range(1,10)),'g29':list(range(1,10)),'g14':[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],'g15':list(range(1,20)),'sag':[1,3,2,4]}
def make(key,keep,out):
  im=Image.open(A+SRC[key]).convert('RGB'); d=ImageDraw.Draw(im)
  bs=badges(key); arr=np.array(im)
  for num,(x,y,w,h) in zip(ORDER[key],bs):
    if num in keep:
      sub=arr[y:y+h,x:x+w].astype(int)
      dark=(sub.sum(2)<450)&~((sub[...,0]>230)&(sub[...,1]>230))
      # recolor badge fill pink, keep white digits
      fill=(sub.max(2)-sub.min(2)>40)
      sub2=arr[y:y+h,x:x+w]; sub2[fill]=(217,79,127); arr[y:y+h,x:x+w]=sub2
    else:
      cx,cy=x+w/2,y+h/2; R=max(w,h)/2+6
      yy,xx=np.mgrid[:arr.shape[0],:arr.shape[1]]
      rr=(xx-cx)**2+(yy-cy)**2
      if key!='sag':
        ring=arr[(rr>(R+3)**2)&(rr<(R+8)**2)]
        arr[rr<=R*R]=np.median(ring,axis=0).astype(np.uint8)
  im=Image.fromarray(arr)
  if key!='sag':
    g=np.array(Image.open(A+SRC[key]).convert('L')).astype(int)
    d=ImageDraw.Draw(im)
    for num,(x,y,w,h) in zip(ORDER[key],bs):
      if num not in keep: continue
      cx,cy=x+w/2,y+h/2; R=max(w,h)/2
      for (sx,sy,ex,ey) in LINES[key].get(num,[]):
        d.line([(sx,sy),(ex,ey)],fill=(217,79,127),width=6)
        d.ellipse([ex-9,ey-9,ex+9,ey+9],outline=(217,79,127),width=4)
  if key=='sag':  # photo: erase non-target badges by inpainting
    import cv2
    msk=np.zeros(arr.shape[:2],np.uint8)
    for num,(x,y,w,h) in zip(ORDER[key],bs):
      if num not in keep: cv2.circle(msk,(int(x+w/2),int(y+h/2)),int(max(w,h)/2+14),255,-1)
    im=Image.fromarray(cv2.inpaint(np.array(im)[...,::-1].copy(),msk,7,cv2.INPAINT_TELEA)[...,::-1])
  CROP={'g31':(0,0,940,655),'g14':(110,30,960,790),'g15':(150,300,1010,1040)}
  if key in CROP: im=im.crop(CROP[key])
  im.save(out,quality=92)
if __name__=='__main__':
  for key,keep,out in json.load(open(sys.argv[1])): make(key,keep,out)
