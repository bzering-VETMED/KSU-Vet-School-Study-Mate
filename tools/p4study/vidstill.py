"""Clean a pre-lab video still from Bethany's notes: hide the caption box (term name) and green note boxes so only anatomy + probe remain."""
import numpy as np, cv2, pytesseract
from scipy import ndimage
def green_boxes(a):
  b,g,r=[a[...,i].astype(int) for i in range(3)]
  m=(g>150)&(g-r>25)&(g-b>60)
  m=ndimage.binary_closing(m,iterations=3); lab,_=ndimage.label(m); out=[]
  for sl in ndimage.find_objects(lab):
    h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
    if w>40 and h>12 and (lab[sl]>0).mean()>0.6: out.append((sl[1].start,sl[0].start,sl[1].stop,sl[0].stop))
  return out
def caption_box(a):
  """dark rounded box bottom-left holding white caption text"""
  H,W=a.shape[:2]; y0=int(H*0.72); x1=int(W*0.5)
  sub=a[y0:,:x1]; g=cv2.cvtColor(sub,cv2.COLOR_BGR2GRAY)
  white=(g>200)&(sub.max(2).astype(int)-sub.min(2)<40)
  dark=g<45
  # text rows/cols: white pixels whose neighbourhood is mostly dark
  dd=cv2.blur(dark.astype(np.float32),(25,25))
  txt=white&(dd>0.45)
  if txt.sum()<30: return None
  ys,xs=np.nonzero(txt)
  # dark box extent around the text
  x0b,x1b,y0b,y1b=xs.min(),xs.max(),ys.min(),ys.max()
  return (max(0,x0b-30),y0+max(0,y0b-25),min(W,x1b+30),min(H,y0+y1b+25))
def clean(src,dst):
  a=cv2.imread(src); H,W=a.shape[:2]
  boxes=green_boxes(a); cb=caption_box(a)
  if cb: boxes.append(cb)
  for x0,y0,x1,y1 in boxes:
    x0,y0,x1,y1=max(0,x0-6),max(0,y0-6),min(W,x1+6),min(H,y1+6)
    reg=a[y0:y1,x0:x1]; k=max(31,(min(x1-x0,y1-y0)//2)|1)
    a[y0:y1,x0:x1]=cv2.GaussianBlur(cv2.resize(cv2.resize(reg,(max(1,(x1-x0)//12),max(1,(y1-y0)//12))),(x1-x0,y1-y0)),(k,k),0)
  cv2.imwrite(dst,a,[cv2.IMWRITE_JPEG_QUALITY,90]); return boxes
