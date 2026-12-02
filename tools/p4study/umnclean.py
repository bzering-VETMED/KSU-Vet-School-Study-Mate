import cv2,numpy as np,sys
def clean(src,out,box,rects,keep=(),badges=()):
    im=cv2.imread(src)[box[1]:box[3],box[0]:box[2]].copy()
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    w=((hsv[...,2]>232)&(hsv[...,1]<28)).astype(np.uint8)*255
    w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(w)
    m=np.zeros(w.shape,np.uint8); found=[]
    for i in range(1,n):
        x,y,ww,hh,a=st[i]
        if 25<=ww<=110 and 25<=hh<=75 and 500<a<9000 and 0.45<a/(ww*hh)<0.95:
            if any(x<=kx-box[0]<=x+ww and y<=ky-box[1]<=y+hh for kx,ky in keep): continue
            cv2.ellipse(m,(x+ww//2,y+hh//2),(ww//2+7,hh//2+7),0,0,360,255,-1); found.append((x+box[0],y+box[1],ww,hh))
    for (x0,y0,x1,y1) in rects:
        x0-=box[0];x1-=box[0];y0-=box[1];y1-=box[1]
        sub=hsv[y0:y1,x0:x1]; dk=(sub[...,2]<90)&(sub[...,1]<90)
        m[y0:y1,x0:x1]|=dk.astype(np.uint8)*255
    for (bx,by,rx,ry) in badges: cv2.ellipse(m,(bx-box[0],by-box[1]),(rx,ry),0,0,360,255,-1)
    m=cv2.dilate(m,np.ones((3,3),np.uint8),2)
    res=cv2.inpaint(im,m,9,cv2.INPAINT_TELEA); cv2.imwrite(out,res)
    ov=im.copy(); ov[m>0]=(255,0,255); cv2.imwrite(out+'.ov.jpg',ov); print(found)

def clean2(src,out,box,lines,badges=(),dots=()):
    im=cv2.imread(src)[box[1]:box[3],box[0]:box[2]].copy()
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV)
    w=((hsv[...,2]>232)&(hsv[...,1]<28)).astype(np.uint8)*255
    w=cv2.morphologyEx(w,cv2.MORPH_CLOSE,np.ones((5,5),np.uint8))
    n,lab,st,cen=cv2.connectedComponentsWithStats(w); m=np.zeros(w.shape,np.uint8)
    for i in range(1,n):
        x,y,ww,hh,a=st[i]
        if 25<=ww<=110 and 25<=hh<=75 and 500<a<9000 and 0.45<a/(ww*hh)<0.95:
            cv2.ellipse(m,(x+ww//2,y+hh//2),(ww//2+7,hh//2+7),0,0,360,255,-1)
    o=lambda p:(p[0]-box[0],p[1]-box[1])
    for a,b in lines:
        cv2.line(m,o(a),o(b),255,14); cv2.circle(m,o(b),20,255,-1)
    for (bx,by,rx,ry) in badges: cv2.ellipse(m,o((bx,by)),(rx,ry),0,0,360,255,-1)
    for (bx,by,r) in dots: cv2.circle(m,o((bx,by)),r,255,-1)
    cv2.imwrite(out,cv2.inpaint(im,m,9,cv2.INPAINT_TELEA))
