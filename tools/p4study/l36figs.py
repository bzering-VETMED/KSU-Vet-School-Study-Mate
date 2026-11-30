"""Lab 36B spinal cord: one-term cards from lab-guide Figs 6-38, 6-39A/B/C, 6-40 (all other labels + leader lines erased)."""
import numpy as np, cv2
P='/tmp/claude-0/-home-claude/31594bc3-9d6f-5c02-a55e-32953ff4d455/scratchpad/l36i/p-%d.png'
OUT='/home/claude/repo/p4-study-photos/img/'
PINK=(127,79,217)
def snap(g,l,r=6):
  sx,sy,ex,ey=l; t=np.linspace(0,1,120); best=None; H,W=g.shape
  for a in range(-r,r+1,2):
    for b in range(-r,r+1,2):
      for c in range(-r,r+1,2):
        for d in range(-r,r+1,2):
          xs=np.clip(np.round(sx+a+(ex+c-sx-a)*t).astype(int),0,W-1); ys=np.clip(np.round(sy+b+(ey+d-sy-b)*t).astype(int),0,H-1)
          v=g[ys,xs].mean()
          if best is None or v<best[0]: best=(v,(sx+a,sy+b,ex+c,ey+d))
  return best[1]
# fig: page, crop, text boxes, lines {name:[line]}, number marks (6-40)
A0=(300,240)
K=1/0.966  # my grid readings were on a 0.966-scaled view
def a(l): return tuple(int(round(v*K))+A0[i%2] for i,v in enumerate(l))
B0=(1300,240)
def b(l): return tuple(int(round((v-B0[i%2])*K))+B0[i%2] for i,v in enumerate(l))
FIG={
 'A':dict(page=6,crop=(600,250,1240,1490),text=[(300,240,622,1440),(1200,240,1340,1440)],lines={
   'Dorsal root L3':[a((318,45,575,48))],'Ventral root L3':[a((325,125,565,85))],'Dorsal branch':[a((318,200,500,135))],
   'Ventral branch':[a((318,250,500,148))],'Dorsal root (cut)':[a((318,312,540,285))],'Lumbosacral enlargement':[a((318,415,595,340))],
   'Dura mater':[a((318,520,530,410))],'Termination of denticulate ligament':[a((318,622,550,505))],'L5':[a((325,688,485,630))],
   'Dorsal root S1':[a((318,760,665,738))],'Segment Cd5':[a((318,828,580,785))],'Dorsal root Cd1':[a((318,898,635,882))],
   'Filum terminale':[a((318,968,610,912))],'Spinal ganglion L7':[a((318,1038,530,985))],'Dorsal root S1b':[a((318,1105,555,1075))],
   'Cauda equina':[a((318,1178,595,1178))]}),
 'B':dict(page=6,crop=(1340,370,2240,935),text=[(1850,372,2056,412),(1984,452,2136,488),(2042,531,2218,567),(2042,607,2219,690),(2040,719,2209,795),(1977,831,2194,914),(1660,945,1720,1000)],
   lines={'Central canal':[b((1828,405,1678,605))],'Pia mater':[b((1960,470,1875,540))],'Dura mater':[b((2015,540,1960,555))],
   'Denticulate ligament':[b((2015,612,1950,648))],'Arachnoid':[b((2015,723,1928,705))],'Subarachnoid space':[b((1960,808,1922,725))]}),
 'C':dict(page=6,crop=(800,1560,1800,2265),text=[(1362,1732,1665,1773),(1425,1787,1765,1828),(1552,1947,1765,1988),(1422,2117,1767,2158),(1384,2167,1612,2208),(1315,2219,1620,2262)],
   lines={'Dorsal spinal artery':[(1360,1745,1348,1800)],'Dorsal radicular artery':[(1600,1835,1470,1885)],'Ventral radicular artery':[(1590,2115,1480,2080)],
   'Central branch':[(1378,2190,1300,2080)],'Ventral spinal artery':[(1315,2238,1283,2105)]}),
 '38':dict(page=5,crop=(760,260,1880,950),text=[(1636,553,1808,599),(1626,770,1805,812),(1636,642,1872,686),(780,630,998,673),(774,702,998,746),(727,772,1085,817),(853,840,1136,922)],
   lines={'Dorsal root':[(1632,579,1409,640)],'Ventral root':[(1626,784,1434,704)],'Spinal ganglion':[(1632,665,1504,684)],
   'Dorsal branch':[(1001,653,1109,665)],'Ventral branch':[(1001,723,1058,713)],'Communicating branch':[(1084,797,1154,797)],'Sympathetic trunk ganglion':[(1135,901,1199,869)]}),
}
# Fig 6-40: numbers sit on/next to structures. number box centre -> structure point + arrow start
N40={1:((783,1428),(786,1478),(700,1360)),2:((792,2000),(793,1985),(700,2060)),3:((763,1685),(790,1685),(690,1600)),
 4:((873,1502),(873,1502),None),5:((1108,1722),(1108,1722),None),6:((858,1918),(858,1918),None),7:((960,1572),(960,1572),None),
 8:((920,1762),(920,1762),None),9:((908,2321),(908,2321),None),10:((1441,2117),(1400,2140),(1300,2060)),11:((1862,2661),(1820,2652),(1900,2560))}
def page(p): return cv2.imread(P%p)
def erase(img,boxes,lines,g,whitefill=True):
  m=np.zeros(img.shape[:2],np.uint8)
  for x0,y0,x1,y1 in boxes: m[y0:y1,x0:x1]=255
  for l in lines:
    sx,sy,ex,ey=snap(g,l); cv2.line(m,(sx,sy),(ex,ey),255,8)
  out=cv2.inpaint(img,m,4,cv2.INPAINT_TELEA)
  if whitefill:
    for x0,y0,x1,y1 in boxes:
      sub=img[y0:y1,x0:x1]; o2=out[y0:y1,x0:x1]; o2[sub.min(2)>200]=255
  return out
def arrow(img,s,e):
  cv2.line(img,s,e,PINK,7,cv2.LINE_AA); cv2.circle(img,s,9,PINK,-1,cv2.LINE_AA); cv2.circle(img,e,14,PINK,4,cv2.LINE_AA)
def make(fig,target,out):
  F=FIG[fig]; img=page(F['page']); g=cv2.cvtColor(img,cv2.COLOR_BGR2GRAY).astype(float)
  allL=[l for v in F['lines'].values() for l in v]
  tl=[snap(g,l) for l in F['lines'][target]]
  o=erase(img,F['text'],allL,g)
  for sx,sy,ex,ey in tl: arrow(o,(sx,sy),(ex,ey))
  x0,y0,x1,y1=F['crop']; cv2.imwrite(OUT+out,o[y0:y1,x0:x1],[cv2.IMWRITE_JPEG_QUALITY,92])
def make40(n,out):
  img=page(7); boxes=[(x-30,y-36,x+30,y+36) for (x,y),_,_ in N40.values()]
  boxes[N40_keys.index(10)]=(1405,2085,1478,2150); boxes[N40_keys.index(11)]=(1825,2628,1900,2695)
  o=erase(img,boxes,[],None,whitefill=False)
  _,pt,st=N40[n]
  if st is None:
    cv2.circle(o,pt,26,PINK,5,cv2.LINE_AA); cv2.circle(o,pt,6,PINK,-1,cv2.LINE_AA)
  else: arrow(o,st,pt)
  crop=(330,1370,1260,2090) if n<=8 else ((350,2090,1270,2710) if n==9 else (1250,2030,2130,2710))
  x0,y0,x1,y1=crop; cv2.imwrite(OUT+out,o[y0:y1,x0:x1],[cv2.IMWRITE_JPEG_QUALITY,92])
N40_keys=list(N40)
JOBS=[('A','Lumbosacral enlargement','l36_A_lumbint.jpg'),('A','Filum terminale','l36_A_filum.jpg'),('A','Cauda equina','l36_A_cauda.jpg'),
 ('A','Termination of denticulate ligament','l36_A_dent.jpg'),('A','Dorsal root L3','l36_A_droot.jpg'),('A','Ventral root L3','l36_A_vroot.jpg'),
 ('B','Subarachnoid space','l36_B_subarach.jpg'),('B','Denticulate ligament','l36_B_dent.jpg'),('B','Central canal','l36_B_cc.jpg'),
 ('C','Ventral spinal artery','l36_C_vsa.jpg'),('38','Dorsal root','l36_38_droot.jpg'),('38','Ventral root','l36_38_vroot.jpg')]
if __name__=='__main__':
  for j in JOBS: make(*j); print(j[2])
  for n in N40: make40(n,f'l36_40_{n}.jpg'); print(n)
