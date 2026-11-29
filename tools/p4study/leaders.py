"""Detect straight leader lines in lab-guide figures (lines that run over white background), extended along their direction."""
import cv2, numpy as np
def detect(img):
  g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(int); H,W=g.shape
  m=(g<120).astype(np.uint8)*255
  L=cv2.HoughLinesP(m,1,np.pi/720,40,minLineLength=45,maxLineGap=4)
  segs=[]
  for x1,y1,x2,y2 in L.reshape(-1,4):
    d=np.array([x2-x1,y2-y1],float); n=np.hypot(*d); u=d/n; p=np.array([-u[1],u[0]])
    ok=0;tot=0
    for t in np.linspace(0,n,int(n/3)):
      x,y=np.array([x1,y1])+u*t
      a=[g[int(np.clip(round(y+p[1]*s),0,H-1)),int(np.clip(round(x+p[0]*s),0,W-1))] for s in (-5,-4,4,5)]
      tot+=1; ok+= min(a)>225
    if ok/tot>0.5: segs.append((x1,y1,x2,y2))
  # merge collinear
  out=[]
  for s in segs:
    x1,y1,x2,y2=s; a=np.arctan2(y2-y1,x2-x1)%np.pi
    for o in out:
      b=o['a']
      if min(abs(a-b),np.pi-abs(a-b))<0.03:
        # distance of s endpoints to o's line
        u=np.array([np.cos(b),np.sin(b)]); p=np.array([-u[1],u[0]])
        if all(abs(np.dot(np.array(q)-o['p0'],p))<4 for q in [(x1,y1),(x2,y2)]):
          o['pts']+= [(x1,y1),(x2,y2)]; break
    else: out.append({'a':a,'p0':np.array([x1,y1],float),'pts':[(x1,y1),(x2,y2)]})
  res=[]
  for o in out:
    u=np.array([np.cos(o['a']),np.sin(o['a'])]); P=np.array(o['pts'],float)
    t=(P-o['p0'])@u; A=o['p0']+u*t.min(); B=o['p0']+u*t.max()
    # extend both ways while dark pixel within 1px of the line (gap tolerance 3)
    def ext(E,dirv):
      gap=0;last=E.copy();q=E.copy()
      for _ in range(600):
        q=q+dirv; x,y=int(round(q[0])),int(round(q[1]))
        if not(0<=x<W and 0<=y<H): break
        pp=np.array([-dirv[1],dirv[0]])
        dk=min(g[int(round(y+pp[1]*s)),int(round(x+pp[0]*s))] for s in (-1,0,1) if 0<=int(round(y+pp[1]*s))<H and 0<=int(round(x+pp[0]*s))<W)
        if dk<130: gap=0; last=q.copy()
        else:
          gap+=1
          if gap>3: break
      return last
    A=ext(A,-u); B=ext(B,u)
    res.append((A,B))
  return res
