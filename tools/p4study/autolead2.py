"""Find leader lines: straight dark segments running over white paper, extended along their direction."""
import numpy as np, cv2, sys
sys.path.insert(0,'/home/claude/repo/tools/p4study')
from autolead import badges
def find(a):
  g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY).astype(int); H,W=g.shape
  white=(a.min(2)>225)
  m=(g<150).astype(np.uint8)*255
  L=cv2.HoughLinesP(m,1,np.pi/1440,25,minLineLength=28,maxLineGap=3)
  segs=[]
  for x1,y1,x2,y2 in L.reshape(-1,4):
    d=np.array([x2-x1,y2-y1],float); n=np.hypot(*d); u=d/n; p=np.array([-u[1],u[0]])
    ts=np.linspace(0,n,max(4,int(n/2)))
    ok=0
    for t in ts:
      x,y=x1+u[0]*t,y1+u[1]*t
      s=[white[int(np.clip(y+p[1]*k,0,H-1)),int(np.clip(x+p[0]*k,0,W-1))] for k in (-4,-3,3,4)]
      ok+=all(s)
    if ok/len(ts)>0.8: segs.append((x1,y1,x2,y2))
  # merge collinear
  groups=[]
  for s in segs:
    x1,y1,x2,y2=s; a_=np.arctan2(y2-y1,x2-x1)%np.pi
    for G in groups:
      b=G['a']; 
      if min(abs(a_-b),np.pi-abs(a_-b))<0.04:
        u=np.array([np.cos(b),np.sin(b)]); p=np.array([-u[1],u[0]])
        if all(abs(np.dot(np.array(q,float)-G['p0'],p))<3 for q in [(x1,y1),(x2,y2)]):
          G['pts']+=[(x1,y1),(x2,y2)]; break
    else: groups.append({'a':a_,'p0':np.array([x1,y1],float),'pts':[(x1,y1),(x2,y2)]})
  out=[]
  for G in groups:
    u=np.array([np.cos(G['a']),np.sin(G['a'])]); P=np.array(G['pts'],float); t=(P-G['p0'])@u
    A=G['p0']+u*t.min(); B=G['p0']+u*t.max()
    def ext(E,dv):
      q=E.copy(); last=E.copy(); gap=0
      for _ in range(800):
        q=q+dv; x,y=int(round(q[0])),int(round(q[1]))
        if not(0<=x<W and 0<=y<H): break
        pp=np.array([-dv[1],dv[0]])
        dk=min(g[int(np.clip(round(y+pp[1]*k),0,H-1)),int(np.clip(round(x+pp[0]*k),0,W-1))] for k in (-1,0,1))
        if dk<140: last=q.copy(); gap=0
        else:
          gap+=1
          if gap>3: break
      return last
    A=ext(A,-u); B=ext(B,u)
    if np.hypot(*(B-A))>35: out.append((int(A[0]),int(A[1]),int(B[0]),int(B[1])))
  return out
if __name__=='__main__':
  a=cv2.imread(sys.argv[1]); o=a.copy()
  for i,l in enumerate(find(a)):
    cv2.line(o,l[:2],l[2:],(0,0,255),2); cv2.putText(o,str(i),((l[0]+l[2])//2,(l[1]+l[3])//2),0,0.5,(0,150,0),2); print(i,l)
  cv2.imwrite(sys.argv[2],o)
