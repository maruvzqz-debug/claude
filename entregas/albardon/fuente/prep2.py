import cv2,numpy as np
c=cv2.imread('img/lote_cut.png',-1)[:870];w=c[-480:][::-1];cv2.imwrite('img/lote_cut.png',np.vstack([c,w[2:]]))
cv2.imwrite('img/agua.jpg',cv2.imread('img/lote.jpg')[600:960],[1,92])
# plano: paleta neutra
p=cv2.imread('img/plano_c.jpg');p[285:324,760:800]=(100,255,204)
p=cv2.resize(p,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);f=p.astype(int);B,G,R=f[...,0],f[...,1],f[...,2]
mx=f.max(2);mn=f.min(2);o=np.full(p.shape,255,np.uint8);dark=np.clip(mx/255.,0,1)[...,None]
lot=(G>B+40)&(R>B+30)&(G>=R-10);wat=(B>R+40)&(G>R+30);blue=(B>R+40)&(B>G+40);red=(R>G+50)&(R>B+40)
base=np.where(wat[...,None],np.array([200,190,168]),np.array([239,241,243])).astype(float)
o=base.copy()
txt=(mx<150)&~blue&~red;o[txt]=(70,70,70)
g=(~lot&~wat&~blue&~red&~txt);o[g]=np.minimum(f[g].mean(1)[:,None]+20,245)
o[red]=(239,241,243);o[blue]=(239,241,243)
D=lambda m,n:cv2.dilate(m.astype(np.uint8),np.ones((n,n),np.uint8))>0
land=(239,241,243);o[D(red&~dark_txt if 0 else red,9)&~wat]=land;o[D(blue,9)]=land
q=lambda P:np.int32([[800+x*.5786,800+y*.5786] for x,y in P])
cv2.fillPoly(o,[q([(700,325),(935,325),(935,540),(690,540)])],land)
cv2.fillPoly(o,[q([(829,45),(914,85),(608,870),(528,870)])],(200,190,168))
cv2.line(o,*map(tuple,q([(914,85),(608,870)]).tolist()),(90,90,90),2);cv2.line(o,*map(tuple,q([(829,45),(528,870)]).tolist()),(90,90,90),2)
cv2.fillPoly(o,[np.int32([(1965,1040),(1850,1310),(1800,2160),(2640,2160),(2640,1040)])],land);bgm=o.min(2)>225;o[bgm]=land
o=cv2.GaussianBlur(o.astype(np.uint8),(0,0),.7);cv2.imwrite('img/plano_g.jpg',o,[1,92])
cv2.imwrite('look2.png',np.hstack([cv2.resize(o,(1056,864)),cv2.resize(o[800:1300,800:1411],(1056,864))]))
