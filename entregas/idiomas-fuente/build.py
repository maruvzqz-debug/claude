import sys,re,json,os,shutil,glob,subprocess
from tr import BASE,A
v,l=sys.argv[1:3];S=os.path.dirname(os.getcwd());src=f'{S}/{v}';d=f'{v}_{l}';L={'en':1,'fr':2,'ru':3}[l]
for x in('t','f','audio'):os.makedirs(f'{d}/{x}',exist_ok=True)
os.makedirs(d+'/img',exist_ok=True)
for f in glob.glob(src+'/img/*'):
    t=d+'/img/'+os.path.basename(f)
    if not os.path.lexists(t):os.symlink(f,t)
def rep(s,T,n):
    for r in sorted(T,key=lambda r:-len(r[0])):
        if r[0] not in s:print('FALTA',n,r[0][:60])
        s=s.replace(r[0],r[L].replace(' US$ ',' US$ ') if 0 else r[L])
    return s
h=open(src+'/index.html').read()
# fuentes
F={600:0,700:0,800:0,900:0};css='.src,.il{margin-top:22px}'
if l=='ru':
    for w in F:
        p=glob.glob(f'{S}/fonts/*/package/files/montserrat-cyrillic-{w}-normal.woff2')[0];t=f'{d}/img/c{w}.woff2'
        if not os.path.lexists(t):os.symlink(p,t)
        css+=f'@font-face{{font-family:M;font-weight:{w};src:url(img/c{w}.woff2);unicode-range:U+0400-04FF,U+2116}}'
    css+='@font-face{font-family:P;font-weight:600;src:url(img/m600.woff2)}@font-face{font-family:P;font-weight:600;src:url(img/c600.woff2);unicode-range:U+0400-04FF,U+2116}'
loc="toLocaleString('es-AR',{useGrouping:'always'})";new="toLocaleString('en-US')"+({'en':'','fr':".replace(/,/g,'\\u00a0')",'ru':".replace(/,/g,'\\u00a0')"}[l])
# tiempos en español
if v=='car':
    caps=eval(re.search(r'const caps=(\[\[.*?\]\]);',h).group(1));END=57.98
else:
    of=0;caps=[]
    for m in re.finditer(r'OF=(-?[\d.]+);|CP\((\[\[.*?\]\])\)',h[h.index('OF=0;CP('):]):
        if m.group(1):of=float(m.group(1))
        else:caps+=[[a+of,b] for a,b in eval(m.group(2))]
    END={'bay':77.97,'vol':79.93,'cap':79.96}[v]
cues=json.load(open('cues.json'))[v+l];assert len(cues)==len(caps),(len(cues),len(caps))
W=json.load(open(f'voz/{d}.json'));W=[w for w in W if not w['text'].startswith('[')]
norm=lambda s:re.sub(r'[^\w]','',s.lower())
allw=''.join(norm(w['text']) for w in W);allc=''.join(norm(c[1]) for c in cues)
if allw!=allc:print('AVISO texto difiere',len(allw),len(allc))
pos=0;ws=[];
for w in W:ws.append((pos,w['start'],w['end']));pos+=len(norm(w['text']))
SP=float(os.environ.get('SP','1'));LEAD=.05
k=0;tt=[]
for c in cues:
    s=min(ws,key=lambda x:abs(x[0]-k));tt.append(s[1]/SP+LEAD);k+=len(norm(c[1]))
last=W[-1]['end']/SP+LEAD
if v=='car' and l!='ru':pass
tail=max(END-caps[-1][0],last-tt[-1]+1.2);DUR=round(tt[-1]+tail,2)
AN=[[0,0]]+[[round(t,3),round(c[0],3)] for t,c in zip(tt,caps)][1:]+[[DUR,round(caps[-1][0]+END-caps[-1][0],3)]]
if tail>END-caps[-1][0]:AN[-1]=[DUR,round(caps[-1][0]+tail,3)]
nc=[[round(t,3),c[0]] for t,c in zip(tt,cues)]
sl=[(round((b[1]-a[1])/(b[0]-a[0]),2),round(a[0],1)) for a,b in zip(AN,AN[1:])];print(d,'dur',DUR,'ritmos extremos',sorted(sl)[:3],sorted(sl)[-4:])
json.dump({'an':AN,'dur':DUR},open(d+'/map.json','w'))
fit="""
(()=>{const lim=e=>e.classList.contains('tag')?960:Math.min(1000,e.clientWidth||1000);document.querySelectorAll('.sc').forEach(s=>{const o=s.style.display;s.style.display='block';s.querySelectorAll('.h,.tag,.src,.lab').forEach(e=>{if(!e.textContent.trim()||e.id=='geo')return;const T=e.style.transform;e.style.transform='none';const W=e.style.whiteSpace;e.style.whiteSpace='nowrap';let w;if(e.classList.contains('tag')){w=e.offsetWidth}else{const r=document.createRange();r.selectNodeContents(e);w=0;for(const q of r.getClientRects())w=Math.max(w,q.width);w=Math.max(w,r.getBoundingClientRect().width>1080?r.getBoundingClientRect().width:0)}
let m=lim(e);if(e.id=='k3')m=700;if(e.id=='t6'&&document.getElementById('n6'))m=720;const z=m/w;if(z<1&&z>0){window.FIT=(window.FIT||[]).concat([[e.textContent.slice(0,30),+z.toFixed(2)]]);e.innerHTML='<div style="zoom:'+z.toFixed(3)+'">'+e.innerHTML+'</div>'}
if(e.classList.contains('h')||e.classList.contains('src'))e.style.whiteSpace='nowrap';else e.style.whiteSpace=W;e.style.transform=T});s.style.display=o})})();
"""
warp='<script>'+f'const AN={json.dumps(AN)},NC={json.dumps(nc,ensure_ascii=False)};'+"""const mp=t=>{let i=AN.length-2;while(i>0&&t<AN[i][0])i--;const a=AN[i],b=AN[i+1];return a[1]+(t-a[0])*(b[1]-a[1])/(b[0]-a[0])},rb=window.render;window.render=t=>{rb(mp(t));let c='';NC.forEach(x=>{if(t>=x[0]-.04)c=x[1]});document.getElementById('cap').innerHTML=c?'<span>'+c+'</span>':'';const g=Math.floor(t*8);document.getElementById('grain').style.transform=`translate(${g*37%90}px,${g*53%90}px)`};document.fonts.ready.then(()=>0);window.FITF=()=>{"""+fit+"};render(0)</script>"
if v!='car':
    b=open(src+'/base.js').read();b=rep(b,BASE,'base').replace('left:500px;top:1000px;font-size:52px','left:560px;top:940px;font-size:52px').replace(loc,new);b=b.replace('>ежегодный налог на недвижимость','><span style="font-size:82%;white-space:nowrap">ежегодный налог на недвижимость</span>').replace('Проект <span class=hl>подходит</span>','<span style="font-size:90%">Проект <span class=hl>подходит</span></span>');open(d+'/base.js','w').write(b);shutil.copy(src+'/base.css',d+'/base.css')
    if css:open(d+'/base.css','a').write(css)
else:h=h.replace('</style>',css+'</style>',1)
h=rep(h,A[v],v)
h=h.replace('Comment <span class=hl>payer ?</span>','<span style="font-size:90%">Comment <span class=hl>payer ?</span></span>')
if v=='car':h=h.replace('font:900 68px M','white-space:nowrap;font:900 %dpx M'%{'en':58,'fr':58,'ru':52}[l])
h=h.replace(loc,new);h=re.sub(r"US\$ ","US$\u00a0",h)
open(d+'/index.html','w').write(h.replace('<!doctype html>',f'<!doctype html><html lang={l}>')+warp)
sh=open(S+'/base/shot.js').read()
sh=sh.replace("document.fonts.load(w+' 40px M')","document.fonts.load(w+' 40px M','AaЖж€')").replace("document.fonts.load('600 40px P')","document.fonts.load('600 40px P','AaЖж')")
sh=sh.replace("document.head.append(i)}});","document.head.append(i)}FITF();window.FIT&&console.log('')});if(mode=='t')console.log(JSON.stringify(await p.evaluate(()=>window.FIT||[])));",1)
sh=sh.replace("for(let t=0;t<d;t+=.1)render(t)","for(let t=0;t<d;t+=.1)rb(t)")
if v=='car':sh=sh.replace("ev:EVR,sc:SC.map(s=>[s.t0+s.off,!!s.wipe])","ev:{},sc:[]")
open(d+'/shot.js','w').write(sh)
# audio: eventos en tiempo real
inv="\nMP=json.load(open('map.json'))['an']\ndef iv(s):\n    i=len(MP)-2\n    while i>0 and s<MP[i][1]:i-=1\n    a,b=MP[i],MP[i+1];return a[0]+(s-a[1])*(b[0]-a[0])/max(.001,b[1]-a[1])\n"
if v=='car':
    a=open(src+'/aud.py').read();a=a.replace('def add(t,s,v):\n    i=int(t*R)',"def add(t,s,v):\n    i=int(iv(t)*R)")
else:
    a=open(S+'/base/aud.py').read();a=a.replace("V=lambda k:sorted(set(round(x,2) for x in E[k].values()))","V=lambda k:sorted(set(round(iv(x),2) for x in E[k].values()))").replace("W=[t-.17 for t,w in e['sc'] if t>0]","W=[iv(t)-.17 for t,w in e['sc'] if t>0]").replace("add(a+i*.055,tick(),.13)","add(iv(a)+i*.055,tick(),.13)")
i=a.index('def add(');a=a[:i]+'import json'+inv+a[i:];a=re.sub(r'x=np\.zeros\([^)]*\)','x=np.zeros(R*110)',a)
assert 'iv(' in a[a.index('def tt'):] or v=='car'
open(d+'/aud.py','w').write(a)
