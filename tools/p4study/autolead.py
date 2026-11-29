"""Auto-find badges + their leader lines in lab-guide figures; draw a debug overlay."""
import numpy as np, cv2, sys
from scipy import ndimage
def badges(a):
  r,g,b=[a[...,i].astype(int) for i in (2,1,0)]
  m=(b>100)&(r<120)&(g<80)&(b-g>50)
  lab,_=ndimage.label(m); out=[]
  for sl in ndimage.find_objects(lab):
    h=sl[0].stop-sl[0].start; w=sl[1].stop-sl[1].start
    if h>25 and w>25: out.append((sl[1].start,sl[0].start,w,h))
  return sorted(out,key=lambda t:(t[1],t[0]))
def trace(g,start,ang,maxlen=900):
  H,W=g.shape; u=np.array([np.cos(ang),np.sin(ang)]); p=np.array(start,float); last=p.copy(); gap=0
  for i in range(maxlen):
    p=p+u; x,y=int(round(p[0])),int(round(p[1]))
    if not(0<=x<W and 0<=y<H): break
    if g[y,x]<140: last=p.copy(); gap=0
    else:
      gap+=1
      if gap>4: break
  return last
def lines_from(g,bx):
  H,W=g.shape; x,y,w,h=bx; cx,cy=x+w/2,y+h/2; R=max(w,h)/2
  found=[]
  for k in range(360):
    a=np.radians(k); sx,sy=cx+np.cos(a)*(R+5),cy+np.sin(a)*(R+5)
    # test straight ray darkness from ring outward
    t=np.arange(0,45); xs=np.clip((sx+np.cos(a)*t).astype(int),0,W-1); ys=np.clip((sy+np.sin(a)*t).astype(int),0,H-1)
    v=(g[ys,xs]<150).mean()
    if v>0.85: found.append((k,v))
  # cluster angles
  groups=[]
  for k,v in found:
    if groups and k-groups[-1][-1][0]<=3: groups[-1].append((k,v))
    else: groups.append([(k,v)])
  if len(groups)>1 and found and found[0][0]<=3 and found[-1][0]>=356: groups[0]=groups.pop()+groups[0]
  res=[]
  for gp in groups:
    k=sorted(gp,key=lambda t:-t[1])[len(gp)//2 if False else 0][0]
    ks=[t[0] for t in gp]; k=ks[len(ks)//2]
    a=np.radians(k); s=(cx+np.cos(a)*(R+3),cy+np.sin(a)*(R+3))
    e=trace(g,s,a); res.append((int(s[0]),int(s[1]),int(e[0]),int(e[1])))
  return res
if __name__=='__main__':
  f,out=sys.argv[1],sys.argv[2]
  a=cv2.imread(f); g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
  o=a.copy()
  for i,bx in enumerate(badges(a)):
    for l in lines_from(g,bx):
      cv2.line(o,l[:2],l[2:],(0,0,255),2); print(i,bx[:2],l)
    cv2.putText(o,str(i),(bx[0],bx[1]-4),0,0.7,(0,160,0),2)
  cv2.imwrite(out,o)
