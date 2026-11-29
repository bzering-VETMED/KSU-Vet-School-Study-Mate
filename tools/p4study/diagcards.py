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

# every leader line in the figure (by badge number; 'x' = lines whose labels were cut off) -> erased, target redrawn pink
LEAD={'g15':{1:[(717,126,593,126)],2:[(415,273,487,305)],3:[(813,357,693,393)],4:[(830,407,705,410)],
 5:[(327,420,567,542)],6:[(830,460,745,455),(830,460,765,478)],7:[(248,563,580,665)],8:[(927,612,607,638)],
 9:[(242,636,585,707)],10:[(927,670,640,673)],11:[(242,710,577,740)],12:[(927,721,633,720)],13:[(927,775,657,753)],
 14:[(902,830,640,810)],15:[(872,882,672,867)],16:[(340,925,465,882)],17:[(842,935,657,907)],18:[(800,990,670,937)],
 19:[(375,998,527,923)],'x':[(368,348,523,500),(282,492,588,645),(242,781,503,831),(290,854,417,872)]},
 'g14':{1:[(365,92,387,287)],2:[(292,125,355,340)],3:[(878,193,733,313)],4:[(207,226,302,271)],5:[(210,280,377,372)],
 6:[(232,380,327,375),(232,380,300,415)],7:[(232,432,365,417)],8:[(241,481,345,436)],9:[(332,526,395,390)],
 10:[(390,617,450,392)],11:[(817,622,776,442)],12:[(435,667,497,407)],13:[(692,712,603,378)],14:[(489,714,503,406)],
 15:[(641,756,560,396)],16:[(548,757,533,409)],
 'x':[(463,45,453,277),(665,68,643,163),(763,98,668,203),(816,150,745,203),(816,150,760,222),(947,250,903,340),
      (1027,295,980,410),(898,574,860,449),(224,330,330,350),(753,670,683,333),(361,567,415,426)]}}
# baked-in figure text to erase (x0,y0,x1,y1)
GLYPH={'g14':[(690,188,712,214),(704,222,728,250),(812,284,836,312),(793,302,808,330),(880,330,896,358),
              (790,336,812,366),(782,386,812,416),(662,390,694,420)]}
ORDER={'g31':list(range(1,10)),'g29':list(range(1,10)),'g14':[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16],'g15':list(range(1,20)),'sag':[1,3,2,4]}
_SN={}
def snap(g,l):
  """nudge both endpoints (+-4px) so the segment sits on the darkest pixels"""
  if l in _SN: return _SN[l]
  H,W=g.shape; sx,sy,ex,ey=l; best=None
  t=np.linspace(0,1,80)
  for a in range(-4,5):
    for b in range(-4,5):
      for c in range(-4,5):
        for d in range(-4,5):
          xs=np.clip(np.round(sx+a+(ex+c-sx-a)*t).astype(int),0,W-1); ys=np.clip(np.round(sy+b+(ey+d-sy-b)*t).astype(int),0,H-1)
          v=g[ys,xs].mean()
          if best is None or v<best[0]: best=(v,(sx+a,sy+b,ex+c,ey+d))
  _SN[l]=best[1]; return best[1]
def make(key,keep,out):
  im=Image.open(A+SRC[key]).convert('RGB'); d=ImageDraw.Draw(im)
  bs=badges(key); arr=np.array(im)
  if key in LEAD:
    import cv2
    g=arr.astype(int).sum(2)/3
    msk=np.zeros(arr.shape[:2],np.uint8)
    for k,ls in LEAD[key].items():
      for (sx,sy,ex,ey) in [snap(g,l) for l in ls]:
        v=np.array([ex-sx,ey-sy],float); v/=np.hypot(*v)
        cv2.line(msk,(int(sx-4*v[0]),int(sy-4*v[1])),(int(ex+3*v[0]),int(ey+3*v[1])),255,6)
    for (x0,y0,x1,y1) in GLYPH.get(key,[]): msk[y0:y1,x0:x1]=255
    arr=cv2.inpaint(arr[...,::-1].copy(),msk,3,cv2.INPAINT_TELEA)[...,::-1].copy()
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
    gg=np.array(Image.open(A+SRC[key]).convert('RGB')).astype(int).sum(2)/3
    d=ImageDraw.Draw(im)
    for num,(x,y,w,h) in zip(ORDER[key],bs):
      if num not in keep: continue
      cx,cy=x+w/2,y+h/2; R=max(w,h)/2
      for (sx,sy,ex,ey) in [snap(gg,l) for l in (LEAD.get(key) or LINES[key]).get(num,[])] if key in LEAD else LINES[key].get(num,[]):
        d.line([(sx,sy),(ex,ey)],fill=(217,79,127),width=6)
        d.ellipse([ex-9,ey-9,ex+9,ey+9],outline=(217,79,127),width=4)
  if key=='sag':  # photo: erase non-target badges by inpainting
    import cv2
    msk=np.zeros(arr.shape[:2],np.uint8)
    for num,(x,y,w,h) in zip(ORDER[key],bs):
      if num not in keep: cv2.circle(msk,(int(x+w/2),int(y+h/2)),int(max(w,h)/2+14),255,-1)
    im=Image.fromarray(cv2.inpaint(np.array(im)[...,::-1].copy(),msk,7,cv2.INPAINT_TELEA)[...,::-1])
  CROP={'g31':(0,0,940,655),'g14':(110,30,960,790),'g15':(150,300,1010,1040)}
  if key in LEAD:
    a2=np.array(im).astype(int)
    if key=='g14':
      keepcols=np.zeros(a2.shape[1],bool)
      for num,(x,y,w,h) in zip(ORDER[key],bs):
        if num in keep: keepcols[max(0,x-4):x+w+4]=True
      a2[792:,~keepcols]=255
    wh=(a2.min(2)>205)&((a2.max(2)-a2.min(2))<16)
    from scipy import ndimage as _nd
    lb,_=_nd.label(wh); edge=set(np.unique(np.concatenate([lb[0],lb[-1],lb[:,0],lb[:,-1]])))-{0}
    a2[np.isin(lb,list(edge))]=255
    im=Image.fromarray(a2.astype(np.uint8))
    DRAW={'g14':(110,40,960,560),'g15':(150,300,1010,1040)}[key]
    x0,y0,x1,y1=DRAW
    for num,(x,y,w,h) in zip(ORDER[key],bs):
      if num in keep: x0,y0,x1,y1=min(x0,x-12),min(y0,y-12),max(x1,x+w+12),max(y1,y+h+12)
    im=im.crop((max(0,x0),max(0,y0),min(im.width,x1),min(im.height,y1)))
  elif key in CROP: im=im.crop(CROP[key])
  im.save(out,quality=92)
if __name__=='__main__':
  for key,keep,out in json.load(open(sys.argv[1])): make(key,keep,out)
