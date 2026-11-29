"""Leader-line finder for lab-guide figures: LSD segments that run over white paper, merged with collinear segments inside the drawing."""
import numpy as np, cv2, sys
def find(a, white_min=0.7):
  g=cv2.cvtColor(a,cv2.COLOR_BGR2GRAY); H,W=g.shape
  white=(a.min(2)>205)
  L=cv2.createLineSegmentDetector(0).detect(g)[0].reshape(-1,4)
  n=np.hypot(L[:,2]-L[:,0],L[:,3]-L[:,1]); L=L[n>12]; n=n[n>12]
  ang=np.arctan2(L[:,3]-L[:,1],L[:,2]-L[:,0])%np.pi
  def wfrac(l):
    x1,y1,x2,y2=l; d=np.array([x2-x1,y2-y1]); k=np.hypot(*d); u=d/k; p=np.array([-u[1],u[0]])
    ts=np.linspace(0,k,max(4,int(k/2))); ok=0
    for t in ts:
      x,y=x1+u[0]*t,y1+u[1]*t
      ok+=all(white[int(np.clip(y+p[1]*s,0,H-1)),int(np.clip(x+p[0]*s,0,W-1))] for s in (-6,-5,5,6))
    return ok/len(ts)
  seeds=[i for i in range(len(L)) if n[i]>20 and wfrac(L[i])>=white_min]
  used=set(); out=[]
  for i in sorted(seeds,key=lambda i:-n[i]):
    if i in used: continue
    a0=ang[i]; u=np.array([np.cos(a0),np.sin(a0)]); p=np.array([-u[1],u[0]]); P0=L[i][:2]
    members=[]
    for j in range(len(L)):
      da=min(abs(ang[j]-a0),np.pi-abs(ang[j]-a0))
      if da>0.035: continue
      e1=abs(np.dot(L[j][:2]-P0,p)); e2=abs(np.dot(L[j][2:]-P0,p))
      if e1<3 and e2<3: members.append(j)
    ts=np.concatenate([[(L[j][:2]-P0)@u,(L[j][2:]-P0)@u] for j in members])
    # keep the contiguous run containing the seed (gaps <25px)
    order=sorted(members,key=lambda j:min((L[j][:2]-P0)@u,(L[j][2:]-P0)@u))
    runs=[];cur=[]
    for j in order:
      lo,hi=sorted([(L[j][:2]-P0)@u,(L[j][2:]-P0)@u])
      if cur and lo>cur[-1][1]+25: runs.append(cur); cur=[]
      cur.append((lo,hi,j))
    if cur: runs.append(cur)
    for r in runs:
      if any(j==i for _,_,j in r):
        lo=min(x[0] for x in r); hi=max(x[1] for x in r); used|={j for _,_,j in r if j in seeds}
        A=P0+u*lo; B=P0+u*hi; out.append((int(A[0]),int(A[1]),int(B[0]),int(B[1])))
  # drop near-duplicates (two edges of the same stroke)
  res=[]
  for l in out:
    if not any(max(abs(l[0]-m[0])+abs(l[1]-m[1]),abs(l[2]-m[2])+abs(l[3]-m[3]))<8 or max(abs(l[0]-m[2])+abs(l[1]-m[3]),abs(l[2]-m[0])+abs(l[3]-m[1]))<8 for m in res): res.append(l)
  return res
if __name__=='__main__':
  a=cv2.imread(sys.argv[1]); o=a.copy()
  for i,l in enumerate(find(a)):
    cv2.line(o,l[:2],l[2:],(0,0,255),2); cv2.putText(o,str(i),((l[0]+l[2])//2+4,(l[1]+l[3])//2),0,0.45,(0,140,0),1)
  cv2.imwrite(sys.argv[2],o)
