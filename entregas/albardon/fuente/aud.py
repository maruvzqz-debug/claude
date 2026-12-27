import numpy as np,wave
R=44100;D=60;x=np.zeros(R*D);g=np.random.default_rng(3)
def add(t,s,v):
    i=int(t*R);n=min(len(s),len(x)-i);x[i:i+n]+=s[:n]*v
def tt(d):return np.arange(int(d*R))/R
def whoosh(d=.42):
    n=g.normal(size=int(d*R));f=np.fft.rfft(n);k=np.fft.rfftfreq(len(n),1/R);f*=np.exp(-((np.log(k+1)-np.log(1400))/.8)**2);s=np.fft.irfft(f,len(n));s*=np.sin(np.pi*np.linspace(0,1,len(s)))**2;return s/abs(s).max()
def pop():t=tt(.1);return np.sin(2*np.pi*(260*t+900*t*t))*np.exp(-t*42)
def thud():t=tt(.5);return np.sin(2*np.pi*(48*t+ -14*np.exp(-t*20)))*np.exp(-t*8)+.15*g.normal(size=len(t))*np.exp(-t*60)
def tick():t=tt(.03);return np.sin(2*np.pi*2300*t)*np.exp(-t*190)
def scr(d=.22):n=whoosh(d)*g.normal(size=int(d*R))**2;return n/abs(n).max()
for t in(2.1,3.65,6.1,10.95,15.05,18.75,23.32,26.2,30.25,31.85,35.7,39.55,43.15,50.12,52.7,54.27,56.1):add(t,whoosh(),.16)
for t in(2.16,3.95,6.2,7.6,8.45,9.1,11.6,13.3,17.5,19.4,21.85,24.75,27.8,29.2,30.55,32.8,33.7,36.1,37.05,37.7,38.62,41,41.95,42.6,47.2,47.7,54.95,55.4):add(t,pop(),.3)
for t in(1.3,1.5,4.75,7.55,22.65,49.2):add(t,scr(),.28)
for t in(5.3,19.1,20.85,48.42,54.5):add(t,thud(),.5)
for a,d in((15.1,.9),(44.62,1.1)):
    for i in range(int(d/.055)):add(a+i*.055,tick(),.13)
w=wave.open('audio/sfx.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32000).astype('<i2').tobytes())
