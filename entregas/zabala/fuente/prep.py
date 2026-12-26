import cv2,numpy as np,glob,os
U=glob.glob('/root/.claude/uploads/*/')[0]
def rd(k):return cv2.imread(glob.glob(U+k+'*')[0])
f=rd('a4a633c8')
f[211:251,473:533]=f[211:251,573:633].copy()
S=2;f=cv2.resize(f,None,fx=S,fy=S,interpolation=cv2.INTER_LANCZOS4)
p=np.array([(322,92),(400,92),(426,90),(428,66),(668,68),(673,118),(680,122),(690,190),(702,250),(714,325),(732,405),(746,480),(755,540),(757,684),(757,731),(196,731),(196,690),(230,600),(300,560),(176,541),(190,470),(205,440),(238,330),(262,250),(290,165)])*S
a=np.zeros(f.shape[:2],np.uint8);cv2.fillPoly(a,[p.astype(np.int32)],255);a=cv2.GaussianBlur(a,(5,5),0)
x0,y0,x1,y1=[v*S for v in(170,60,765,731)]
cv2.imwrite('img/edif.png',np.dstack([f,a])[y0:y1,x0:x1])
for k,n,w in[('fc8382fb','living',2200),('58aaf62b','ia',1920),('f0361d01','balcon',1600),('b62a5da4','suite1',1600),('160ed709','suite2',1102),('ef18a1b3','bano',1101),('522a3ff8','cocina',1102),('7f82e5a9','lavadero',1000),('5c918de1','cochera',1105),('26bcef91','suite2b',1097)]:
    i=rd(k)
    if n=='ia':i=i[:975]   # sin la leyenda vieja; se vuelve a rotular en el video
    if n in('cochera','suite2'):i=i[8:]
    if i.shape[1]>w:i=cv2.resize(i,(w,int(i.shape[0]*w/i.shape[1])),interpolation=cv2.INTER_AREA)
    cv2.imwrite(f'img/{n}.jpg',i,[1,90])
l=cv2.imread('img/logo_raw.png',-1);print(l.shape,l[...,3].min(),l[...,3].mean())
bg=np.full((900,1400,3),(40,29,173),np.uint8);A=l[...,3:]/255.;h=l.shape[0]
bg[:h]=(255*(1-A)+l[...,:3]*A);bg[h+20:2*h+20]=(bg[h+20:2*h+20]*(1-A)+255*A)
e=cv2.imread('img/edif.png',-1);A=e[...,3:]/255.;c=(e[...,:3]*A+225*(1-A)).astype(np.uint8)
cv2.imwrite('chk1.png',bg);cv2.imwrite('chk2.png',c)
