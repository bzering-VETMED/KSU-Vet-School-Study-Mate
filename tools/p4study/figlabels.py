"""Generic lab-guide figure → one-term cards.
OCR the label words, group them into labels, find each label's leader line (Hough segment touching the label box,
extended along its direction through dark pixels), erase every label + line, then redraw only the target's line pink."""
import numpy as np, cv2, subprocess, io, csv
PINK=(127,79,217)  # BGR
def ocr(img):
  ok,buf=cv2.imencode('.png',img)
  out=subprocess.run(['tesseract','stdin','stdout','--psm','11','tsv'],input=buf.tobytes(),capture_output=True).stdout.decode()
  W=[]
  for r in csv.DictReader(io.StringIO(out),delimiter='\t',quoting=csv.QUOTE_NONE):
    t=(r.get('text') or '').strip()
    if t and float(r['conf'])>40 and any(c.isalnum() for c in t):
      W.append([int(r['left']),int(r['top']),int(r['left'])+int(r['width']),int(r['top'])+int(r['height']),t])
  return W
def group(W,gx=30,gy=14):
  L=[]
  for w in sorted(W,key=lambda w:(w[1],w[0])):
    for l in L:
      if (abs(w[1]-l['b'][1])<12 and 0<=w[0]-l['b'][2]<gx) or (abs(w[0]-l['b'][0])<40 and 0<=w[1]-l['b'][3]<gy and abs((w[3]-w[1])-(l['h']))<12):
        b=l['b']; l['b']=[min(b[0],w[0]),min(b[1],w[1]),max(b[2],w[2]),max(b[3],w[3])]; l['t']+=' '+w[4]; break
    else: L.append({'b':w[:4],'t':w[4],'h':w[3]-w[1]})
  return L
def ext(g,A,u):
  H,W=g.shape; q=A.astype(float).copy(); last=q.copy(); gap=0
  for _ in range(1500):
    q=q+u; x,y=int(round(q[0])),int(round(q[1]))
    if not(0<=x<W and 0<=y<H): break
    p=np.array([-u[1],u[0]])
    dk=min(g[int(np.clip(round(y+p[1]*k),0,H-1)),int(np.clip(round(x+p[0]*k),0,W-1))] for k in (-1,0,1))
    if dk<150: last=q.copy(); gap=0
    else:
      gap+=1
      if gap>5: break
  return last
def leaders(img,labels,near=28):
  g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY)
  m=(g<150).astype(np.uint8)*255
  for l in labels:
    x0,y0,x1,y1=l['b']; m[max(0,y0-3):y1+3,max(0,x0-3):x1+3]=0
  S=cv2.HoughLinesP(m,1,np.pi/720,30,minLineLength=30,maxLineGap=4)
  S=[] if S is None else S.reshape(-1,4)
  for l in labels:
    x0,y0,x1,y1=l['b']; best=None
    for s in S:
      for (ax,ay,bx,by) in ((s[0],s[1],s[2],s[3]),(s[2],s[3],s[0],s[1])):
        dx=max(x0-ax,0,ax-x1); dy=max(y0-ay,0,ay-y1); d=np.hypot(dx,dy)
        if d<near:
          ln=np.hypot(bx-ax,by-ay)
          if best is None or d-ln/50<best[0]: best=(d-ln/50,(ax,ay,bx,by))
    if best:
      ax,ay,bx,by=best[1]; u=np.array([bx-ax,by-ay],float); u/=np.hypot(*u)
      E=ext(g,np.array([bx,by]),u); l['line']=(int(ax),int(ay),int(E[0]),int(E[1]))
  return labels
def render(img,labels,target,out,crop=None,extra_erase=()):
  a=img.copy(); msk=np.zeros(a.shape[:2],np.uint8)
  for l in labels:
    x0,y0,x1,y1=l['b']; msk[max(0,y0-4):y1+4,max(0,x0-4):x1+4]=255
    if 'line' in l:
      sx,sy,ex,ey=l['line']; cv2.line(msk,(sx,sy),(ex,ey),255,7)
  for x0,y0,x1,y1 in extra_erase: msk[y0:y1,x0:x1]=255
  # white paper: plain fill; artwork: inpaint
  a=cv2.inpaint(a,msk,4,cv2.INPAINT_TELEA)
  white=(img.min(2)>200)&(msk>0); a[white]=255
  T=[l for l in labels if l['t']==target or l.get('id')==target]
  for l in T:
    if 'line' in l:
      sx,sy,ex,ey=l['line']; cv2.line(a,(sx,sy),(ex,ey),PINK,7,cv2.LINE_AA)
      cv2.circle(a,(sx,sy),9,PINK,-1,cv2.LINE_AA); cv2.circle(a,(ex,ey),13,PINK,4,cv2.LINE_AA)
  if crop: a=a[crop[1]:crop[3],crop[0]:crop[2]]
  cv2.imwrite(out,a,[cv2.IMWRITE_JPEG_QUALITY,92])
def debug(img,labels,out):
  o=img.copy()
  for i,l in enumerate(labels):
    x0,y0,x1,y1=l['b']; cv2.rectangle(o,(x0,y0),(x1,y1),(0,160,0),2); cv2.putText(o,str(i),(x0,y0-4),0,0.9,(0,0,255),2)
    if 'line' in l: cv2.line(o,l['line'][:2],l['line'][2:],(0,0,255),3)
  cv2.imwrite(out,o)
