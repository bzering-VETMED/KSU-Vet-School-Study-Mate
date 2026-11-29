"""One-term figure cards: erase every leader line, badge and figure text except the target; target badge + line turn pink."""
import numpy as np, cv2, sys, json
from PIL import Image, ImageDraw
from scipy import ndimage
sys.path.insert(0,'/home/claude/repo/tools/p4study')
from figlines import FIG
A='/home/claude/repo/assets/'; PINK=(217,79,127)
_SN={}
def snap(g,l):
  if l in _SN: return _SN[l]
  H,W=g.shape; sx,sy,ex,ey=l; best=None; t=np.linspace(0,1,80)
  for a in range(-3,4):
    for b in range(-3,4):
      for c in range(-3,4):
        for d in range(-3,4):
          xs=np.clip(np.round(sx+a+(ex+c-sx-a)*t).astype(int),0,W-1); ys=np.clip(np.round(sy+b+(ey+d-sy-b)*t).astype(int),0,H-1)
          v=g[ys,xs].mean()
          if best is None or v<best[0]: best=(v,(sx+a,sy+b,ex+c,ey+d))
  _SN[l]=best[1]; return best[1]
def badge_boxes(a):
  r,g,b=[a[...,i].astype(int) for i in range(3)]
  m=(b>100)&(r<120)&(g<80)&(b-g>50)
  lab,_=ndimage.label(m); out=[]
  for sl in ndimage.find_objects(lab):
    h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
    if h>22 and w>22: out.append((sl[1].start,sl[0].start,w,h))
  return out
def make(key,keep,out,region=None):
  F=FIG[key]; arr=np.array(Image.open(A+F['src']).convert('RGB')); g=arr.astype(int).sum(2)/3
  bxs=badge_boxes(arr)
  def box_of(n):
    cx,cy=F['badge'][n]; return min(bxs,key=lambda b:(b[0]+b[2]/2-cx)**2+(b[1]+b[3]/2-cy)**2)
  msk=np.zeros(arr.shape[:2],np.uint8)
  for k,ls in F['lines'].items():
    for l in ls:
      sx,sy,ex,ey=snap(g,l); v=np.array([ex-sx,ey-sy],float); v/=np.hypot(*v)
      cv2.line(msk,(int(sx-4*v[0]),int(sy-4*v[1])),(int(ex+3*v[0]),int(ey+3*v[1])),255,6)
  for x0,y0,x1,y1 in F.get('glyph',[]): msk[y0:y1,x0:x1]=255
  arr=cv2.inpaint(arr[...,::-1].copy(),msk,3,cv2.INPAINT_TELEA)[...,::-1].copy()
  for n in F['badge']:
    x,y,w,h=box_of(n)
    if n in keep:
      sub=arr[y:y+h,x:x+w]; fill=(sub.astype(int).max(2)-sub.astype(int).min(2)>40); sub[fill]=PINK
    else:
      cv2.circle(arr,(int(x+w/2),int(y+h/2)),int(max(w,h)/2+4),(255,255,255),-1)
  a2=arr.astype(int); wh=(a2.min(2)>205)&((a2.max(2)-a2.min(2))<16)
  lb,_=ndimage.label(wh); edge=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
  a2[np.isin(lb,list(edge))]=255
  im=Image.fromarray(a2.astype(np.uint8)); d=ImageDraw.Draw(im)
  for n in keep:
    for l in F['lines'].get(n,[]):
      sx,sy,ex,ey=snap(g,l)
      d.line([(sx,sy),(ex,ey)],fill=PINK,width=5); d.ellipse([ex-9,ey-9,ex+9,ey+9],outline=PINK,width=4)
  if region:  # translucent shaded polygon for region terms
    ov=Image.new('RGBA',im.size,(0,0,0,0)); od=ImageDraw.Draw(ov); od.polygon(region,fill=PINK+(80,)); od.line(region+[region[0]],fill=PINK+(255,),width=4)
    im=Image.alpha_composite(im.convert('RGBA'),ov).convert('RGB')
  x0,y0,x1,y1=F['draw']
  for n in keep:
    x,y,w,h=box_of(n); x0,y0,x1,y1=min(x0,x-12),min(y0,y-12),max(x1,x+w+12),max(y1,y+h+12)
  im.crop((max(0,x0),max(0,y0),min(im.width,x1),min(im.height,y1))).save(out,quality=92)
if __name__=='__main__':
  for key,keep,out in json.load(open(sys.argv[1])): make(key,keep,out)
