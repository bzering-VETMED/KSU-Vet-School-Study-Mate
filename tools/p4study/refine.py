"""Refine hand-traced leader lines: nudge start (+-3) and end (+-R) so the whole segment lies on dark ink; prefer the longest such segment."""
import numpy as np, cv2
def cov(g,l):
  sx,sy,ex,ey=l; n=int(max(abs(ex-sx),abs(ey-sy)))+1; t=np.linspace(0,1,n)
  xs=np.clip(np.round(sx+(ex-sx)*t).astype(int),1,g.shape[1]-2); ys=np.clip(np.round(sy+(ey-sy)*t).astype(int),1,g.shape[0]-2)
  v=np.minimum.reduce([g[ys+dy,xs+dx] for dx in (-1,0,1) for dy in (-1,0,1)])
  return (v<125).mean()
def refine(g,l,R=12,thr=0.97):
  sx,sy,ex,ey=l; best=None
  for a in range(-3,4):
    for b in range(-3,4):
      for c in range(-R,R+1,2):
        for d in range(-R,R+1,2):
          L=(sx+a,sy+b,ex+c,ey+d); k=cov(g,L)
          if k>=thr:
            ln=np.hypot(L[2]-L[0],L[3]-L[1])
            if best is None or ln>best[0]: best=(ln,L)
  return best[1] if best else None
