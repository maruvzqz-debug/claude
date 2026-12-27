import numpy as np,wave
R=44100;import json,sys;D=int(sys.argv[1])+1;x=np.zeros(R*D);g=np.random.default_rng(3)
def add(t,s,v):
    i=int(t*R);n=min(len(s),len(x)-i);x[i:i+n]+=s[:n]*v
def tt(d):return np.arange(int(d*R))/R
def whoosh(d=.42):
    n=g.normal(size=int(d*R));f=np.fft.rfft(n);k=np.fft.rfftfreq(len(n),1/R);f*=np.exp(-((np.log(k+1)-np.log(1400))/.8)**2);s=np.fft.irfft(f,len(n));s*=np.sin(np.pi*np.linspace(0,1,len(s)))**2;return s/abs(s).max()
def pop():t=tt(.1);return np.sin(2*np.pi*(260*t+900*t*t))*np.exp(-t*42)
def thud():t=tt(.5);return np.sin(2*np.pi*(48*t+ -14*np.exp(-t*20)))*np.exp(-t*8)+.15*g.normal(size=len(t))*np.exp(-t*60)
def tick():t=tt(.03);return np.sin(2*np.pi*2300*t)*np.exp(-t*190)
def scr(d=.22):n=whoosh(d)*g.normal(size=int(d*R))**2;return n/abs(n).max()
e=json.load(open('ev.json'));E=e['ev'];V=lambda k:sorted(set(round(x,2) for x in E[k].values()))
near=lambda t,L,d:any(abs(t-x)<d for x in L)
W=[t-.17 for t,w in e['sc'] if t>0]+V('slide');W=[t for i,t in enumerate(sorted(W)) if i==0 or t-sorted(W)[i-1]>.25]
for t in W:add(max(t,0),whoosh(),.16)
last=-1
for t in V('pop'):
    if t-last>.12 and not near(t,V('thud'),.1):add(t,pop(),.3);last=t
for t in V('draw'):add(t,scr(),.24)
for t in V('thud'):add(t,thud(),.5)
for a,d in E['tick'].values():
    for i in range(max(1,int(d/.055))):add(a+i*.055,tick(),.13)
w=wave.open('audio/sfx.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((np.clip(x,-1,1)*32000).astype('<i2').tobytes())
