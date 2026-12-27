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
for t in(1.72,3.2,5.2,9.05,11.1,17.0,22.3,28.0,32.0,34.33,35.72,36.95,37.55,40.1,44.45,48.76,49.62,50.4,52.9):add(t,whoosh(),.16)
for t in(2.05,2.3,3.95,5.7,6.85,8.05,9.3,9.8,10.4,14.05,14.9,15.85,19.4,21.4,25.2,26.4,29.4,31.35,33.2,33.55,34.9,36.05,37.1,37.75,38.8,41.05,42.98,43.5,47.3,51.7):add(t,pop(),.3)
for t in(46.6,):add(t,scr(),.28)
for t in(5.2,11.42,22.55,45.68,50.68):add(t,thud(),.5)
for k in range(12):add(17.5+k*.13,tick(),.2)
for k in range(17):add(24.9+k*.07,tick(),.13)
for k in range(9):add(9.4+k*.111,tick(),.2)
for a,d in((20.1,.8),(30.1,.6)):
    for i in range(int(d/.055)):add(a+i*.055,tick(),.13)
w=wave.open('audio/sfx.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32000).astype('<i2').tobytes())
