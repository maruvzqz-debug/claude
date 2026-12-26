import wave,numpy as np
def L(n):w=wave.open(f'audio/{n}.wav');return np.frombuffer(w.readframes(w.getnframes()),'<i2').astype(float)
R=44100;v,i=L('vo'),L('ins')
def low(x,a,b):
    n=int(.04*R);ts=np.arange(a,b,.005);e=[np.sqrt((x[int(t*R)-n//2:int(t*R)+n//2]**2).mean()) for t in ts];k=int(np.argmin(e));return ts[k],e[k]
a,b=low(i,5.9,6.35),low(i,7.85,8.3);a=(b[0]-2,0);c=low(v,12.45,12.66);print('cortes',a,b,c)
def lv(x,s,e):y=x[int(s*R):int(e*R)];return np.sqrt((y**2).mean())
g=lv(v,10.6,12.3)/lv(i,4.16,5.95);print('ganancia',g)
s=i[int(a[0]*R):int(b[0]*R)]*g;f=int(.01*R);s[:f]*=np.linspace(0,1,f);s[-f:]*=np.linspace(1,0,f)
print('dur',len(s)/R);T=2*R
s=np.pad(s,(0,max(0,T-len(s))));assert len(s)<=T+int(.1*R)
k=int(c[0]*R);V=v.copy();V[k-f:k]*=np.linspace(1,0,f);V[k:k+f]*=np.linspace(0,1,f)
o=np.concatenate([V[:k],s[:T],V[k:]]);w=wave.open('audio/vo2.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes(np.clip(o,-32000,32000).astype('<i2').tobytes())
