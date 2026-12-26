import numpy as np,wave
R=44100;D=60;x=np.zeros(R*D);g=np.random.default_rng(3)
def add(t,s,v):
    t=t+2 if t>=12.6 else t;i=int(t*R);n=min(len(s),len(x)-i);x[i:i+n]+=s[:n]*v
def tt(d):return np.arange(int(d*R))/R
def whoosh(d=.42):
    n=g.normal(size=int(d*R));f=np.fft.rfft(n);k=np.fft.rfftfreq(len(n),1/R);f*=np.exp(-((np.log(k+1)-np.log(1400))/.8)**2);s=np.fft.irfft(f,len(n));s*=np.sin(np.pi*np.linspace(0,1,len(s)))**2;return s/abs(s).max()
def pop():t=tt(.1);return np.sin(2*np.pi*(260*t+900*t*t))*np.exp(-t*42)
def thud():t=tt(.5);return np.sin(2*np.pi*(48*t+ -14*np.exp(-t*20)))*np.exp(-t*8)+.15*g.normal(size=len(t))*np.exp(-t*60)
def tick():t=tt(.03);return np.sin(2*np.pi*2300*t)*np.exp(-t*190)
def scr(d=.22):n=whoosh(d)*g.normal(size=int(d*R))**2;return n/abs(n).max()
for t in(6.8,14.95,21.2,25.15,28.5,30.1,34.1,34.45,35.75,37.0,45.65,49.6,51.7):add(t,whoosh(),.16)
for t in(.75,12.8,13.95,15.75,17.4,20.05,22.8,24,26.1,28.65,32.55,36.05,37.65,39.35,40.08,40.9,42.3,48.6,50.6)+tuple(7+i*.22 for i in range(4)):add(t,pop(),.3)
for t in(3,3.75,4.5,5.2,17.2,24.15,33.45,44.95):add(t,scr(),.28)
for t in(5.88,8.95,15.8,34.1,45.0,49.85):add(t,thud(),.5)
for a,d in((10.6,.7),(43.36,1.4)):
    for i in range(int(d/.055)):add(a+i*.055,tick(),.13)
add(10.75,np.r_[np.zeros(int(1.9*R)),pop()],.3) # etiqueta balcones
w=wave.open('audio/sfx.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32000).astype('<i2').tobytes())
