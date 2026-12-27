import cv2,numpy as np
# logo: un solo color, se amplia nitido
l=cv2.imread('img/logo_t.png',-1);a=l[...,3].astype(float)
if l[...,3].min()==255 or (l[...,3]>250).mean()>.9: a=255-l[...,:3].min(2).astype(float)
print('alpha',a.min(),a.max(),(a>128).mean())
b=cv2.resize(a,None,fx=4,fy=4,interpolation=cv2.INTER_CUBIC);b=cv2.GaussianBlur(b,(0,0),1.6);b=np.clip((b-128)*4+128,0,255)
o=np.zeros(b.shape+(4,),np.uint8);o[...,:3]=(40,29,173);o[...,3]=b;cv2.imwrite('img/logo_hd.png',o)
# lote sin cielo
im=cv2.imread('img/lote.jpg');h,w=im.shape[:2];B,G,R=[im[...,i].astype(int) for i in range(3)]
sky=((B>135)&(B>=R-6)&(B>=G-4))
sky[395:]=False
# plataforma: no agujerear
sky[352:,235:915]=False
m=np.where(sky,0,255).astype(np.uint8);n,lab,st,_=cv2.connectedComponentsWithStats(255-m)
m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((2,2),np.uint8));n,lab,st,_=cv2.connectedComponentsWithStats(m)
k=np.zeros_like(m)
for i in range(1,n):
    if st[i,4]>400:k[lab==i]=255
k=cv2.GaussianBlur(k,(0,0),.8);out=np.dstack([im,k]);cv2.imwrite('img/lote_cut.png',out[90:])
# antes / despues alineados
ia=cv2.resize(cv2.imread('img/ia.jpg'),(2000,1125),interpolation=cv2.INTER_AREA)
def feat():
    o=cv2.SIFT_create(6000);k1,d1=o.detectAndCompute(cv2.cvtColor(im,6),None);k2,d2=o.detectAndCompute(cv2.cvtColor(ia,6),None)
    g=[p for p,q in cv2.BFMatcher().knnMatch(d2,d1,k=2) if p.distance<.72*q.distance]
    H,i=cv2.estimateAffinePartial2D(np.float32([k2[p.queryIdx].pt for p in g]),np.float32([k1[p.trainIdx].pt for p in g]),ransacReprojThreshold=4);print(len(g),int(i.sum()),H);return H
H=feat();s=1.55;x0,y0=215,126;W,Hh=int(1020*s),int(571*s)
M=np.array([[s,0,-x0*s],[0,s,-y0*s]]);cv2.imwrite('img/antes.jpg',cv2.warpAffine(im,M,(W,Hh),flags=cv2.INTER_CUBIC),[1,93])
H3=np.vstack([H,[0,0,1]]);cv2.imwrite('img/despues.jpg',cv2.warpAffine(ia,(np.vstack([M,[0,0,1]])@H3)[:2],(W,Hh),flags=cv2.INTER_CUBIC),[1,93])
bg=np.full((870,1280,3),(60,60,200),np.uint8);al=out[90:,:,3:]/255.;c=(out[90:,:,:3]*al+bg*(1-al)).astype(np.uint8)
lw=np.full((o_h:=o.shape[0],o.shape[1],3),255,np.uint8);A=o[...,3:]/255.;lw=(o[...,:3]*A+lw*(1-A)).astype(np.uint8)
r=lambda i:cv2.resize(i,(900,int(i.shape[0]*900/i.shape[1])))
cv2.imwrite('look.png',np.hstack([np.vstack([r(c),r(lw),np.full((120,900,3),255,np.uint8)])[:900],np.vstack([r(cv2.imread('img/antes.jpg')),r(cv2.imread('img/despues.jpg'))])[:900]]) )
