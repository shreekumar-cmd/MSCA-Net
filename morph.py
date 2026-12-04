
import cv2, numpy as np
def feat(f):
    im=cv2.imread(f)
    if im is None: return None
    g=cv2.cvtColor(im,cv2.COLOR_BGR2GRAY)
    _,m=cv2.threshold(g,0,255,cv2.THRESH_BINARY+cv2.THRESH_OTSU)
    n,lab,st,_=cv2.connectedComponentsWithStats(m)
    if n<2: return None
    k=1+np.argmax(st[1:,cv2.CC_STAT_AREA]); mk=(lab==k).astype(np.uint8)
    cnts,_=cv2.findContours(mk,cv2.RETR_EXTERNAL,cv2.CHAIN_APPROX_NONE); c=max(cnts,key=cv2.contourArea)
    (cx,cy),(w,h),a=cv2.minAreaRect(c); L,W=max(w,h),min(w,h)
    area=mk.sum(); hull=cv2.contourArea(cv2.convexHull(c)); sol=cv2.contourArea(c)/hull if hull>0 else float('nan')
    col=im[mk>0].mean(0)[::-1]
    return (L/max(W,1e-6),L,W,area/mk.size,sol,col[0],col[1],col[2])
