"""Professor slides with small blue arrows/lines: recolor them bold pink and crop in around them."""
import numpy as np, sys, cv2
from PIL import Image
from scipy import ndimage
def run(src,out,pad=1.6,minside=520,dr=60,dg=35,bmin=140,gmax=145):
  a=np.array(Image.open(src).convert('RGB')); A=a.astype(int); r,g,b=A[...,0],A[...,1],A[...,2]
  m=(b>bmin)&(b>r+dr)&(b>g+dg)&(g<gmax)
  glove=cv2.dilate(((g>120)&(b>120)&(r<90)).astype(np.uint8),np.ones((25,25),np.uint8))>0
  m&=~glove
  lab,n=ndimage.label(m); keep=np.zeros_like(m)
  for i,sl in enumerate(ndimage.find_objects(lab)):
    comp=lab[sl]==i+1
    if comp.sum()>=40 and max(comp.shape)>=25 and comp.sum()/comp.size<0.45: keep[sl]|=comp
  if keep.sum()==0: return 0
  k=cv2.dilate(keep.astype(np.uint8),np.ones((4,4),np.uint8))>0
  a[k]=(255,0,150)
  ys,xs=np.nonzero(keep); y0,y1,x0,x1=ys.min(),ys.max(),xs.min(),xs.max()
  cx,cy=(x0+x1)/2,(y0+y1)/2; side=max(minside,(x1-x0)*pad,(y1-y0)*pad)
  H,W=a.shape[:2]; side=min(side,W,H)
  X0=int(min(max(0,cx-side/2),W-side)); Y0=int(min(max(0,cy-side/2),H-side))
  Image.fromarray(a[Y0:Y0+int(side),X0:X0+int(side)]).save(out,quality=92); return int(keep.sum())
if __name__=='__main__':
  import json
  for job in json.loads(sys.argv[1]): print(job[1],run(*job[:2],**(job[2] if len(job)>2 else {})))
