import json,sys,re,subprocess,os
cfg=json.load(open(sys.argv[1]))
D=os.path.dirname(os.path.abspath(sys.argv[1])); os.chdir(D)
name=cfg['name']; FONTS='/home/user/claude/marca'
run=lambda c: subprocess.run(c,shell=True,check=True)
# ---- audio
run(f"ffmpeg -v error -y -i {cfg['mp3']} -af loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000 -ac 2 {name}_vo.wav")
vo=float(subprocess.check_output(f"ffprobe -v error -show_entries format=duration -of csv=p=0 {name}_vo.wav",shell=True))
T=round(vo+1.5,2)
# ---- subtitles
W=[]
for l in open(cfg['words'],encoding='utf8'):
    p=l.split()
    if p: W.append((p[0],float(p[1]),float(p[2])))
chunks=[];cur=[]
for w in W:
    if w[0]=='CODE':
        if cur: chunks.append(cur);cur=[]
        chunks.append([w]);continue
    cur.append(w)
    if len(cur)>=3 or re.search(r"[.,!:?]$",w[0]):
        chunks.append(cur);cur=[]
if cur: chunks.append(cur)
def ts(t): return f"{int(t//3600)}:{int(t%3600//60):02d}:{t%60:05.2f}"
Y="&H00000494&\\3c&H00E6F8FF&";WH="&H00E6F8FF&\\3c&H000B0B0B&";ev=[]
for i,c in enumerate(chunks):
    nxt=chunks[i+1][0][1] if i+1<len(chunks) else T
    endc=min(nxt,c[-1][2]+0.6) if i+1<len(chunks) else T
    if c[0][0]=='CODE':
        ev.append(f"Dialogue: 1,{ts(c[0][1])},{ts(endc)},Code,,0,0,0,,{{\\pos(540,960)\\fscx70\\fscy70\\t(0,120,\\fscx100\\fscy100)}}{cfg['code']}");continue
    for j,(w,a,b) in enumerate(c):
        en=c[j+1][1] if j+1<len(c) else endc
        txt=" ".join((f"{{\\c{Y}}}{w2.upper()}{{\\c{WH}}}" if k==j else w2.upper()) for k,(w2,_,_) in enumerate(c))
        pop="\\fscx92\\fscy92\\t(0,90,\\fscx100\\fscy100)" if j==0 else ""
        ev.append(f"Dialogue: 0,{ts(a)},{ts(en)},Sub,,0,0,0,,{{\\pos(540,1250){pop}}}{txt}")
hdr="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Sub,Montserrat Black,78,&H00E6F8FF,&H00E6F8FF,&H000B0B0B,&H640B0B0B,0,0,0,0,100,100,0,0,1,7,3,5,90,90,0,1
Style: Code,Anton,170,&H00E6F8FF,&H00E6F8FF,&H00000494,&H640B0B0B,0,0,0,0,100,100,6,0,1,9,4,5,40,40,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""
open(f"{name}.ass","w").write(hdr+"\n".join(ev)+"\n")
# ---- badge png
html=open(f"{FONTS}/badge.html").read().replace('4LK26YV',cfg.get('badge',cfg['code'])).replace('>CÓDIGO<','>'+cfg.get('badge_lbl','CÓDIGO')+'<').replace('HASTA -80% · TIEMPO LIMITADO',cfg['strip']).replace('href="common.css"',f'href="{FONTS}/common.css"')
html=html.replace('url(Anton','url('+FONTS+'/Anton')
open(f"{name}_badge.html","w").write(html)
open("shot.js","w").write("""const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});await p.goto('file://'+process.argv[2]);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:process.argv[3],omitBackground:true});await b.close();})();""")
run(f"node shot.js {D}/{name}_badge.html {D}/{name}_badge.png")
# ---- segments
segs=cfg['segments']; fps=30
run(f"ffmpeg -v error -y -i {cfg['flyer']} -filter_complex '[0]scale=1920:1920,crop=1080:1920,boxblur=40:3,eq=brightness=-0.12,format=rgb24[a];color=c=0x2D120D:s=1080x1920,format=rgb24[c];[a][c]blend=all_mode=normal:all_opacity=0.5' -frames:v 1 {name}_bg.png")
parts=[]
for i,s in enumerate(segs):
    st=s['t']; en=segs[i+1]['t'] if i+1<len(segs) else T
    dur=round(en-st,3); n=max(1,int(round(dur*fps)))
    x,y,w,h=s['r']; H=min(cfg.get('hcap',1000),int(round(1000*h/w/2)*2)); zin=s.get('zin',i%2==0)
    z=f"1+0.07*on/{n}" if zin else f"1.07-0.07*on/{n}"
    out=f"{name}_seg{i}.mp4"
    run(f"""ffmpeg -v error -y -loop 1 -t {dur} -i {s.get('img',cfg['flyer'])} -i {name}_bg.png -filter_complex "[0]crop={w}:{h}:{x}:{y},scale=4000:-2,zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1000x{H}:fps={fps},pad=1012:{H+12}:6:6:0xFFF8E6[p];[1]loop=-1:1,fps={fps}[b];[b][p]overlay=(W-w)/2:'max(450,(H-h)/2-40)',setsar=1[o]" -map "[o]" -frames:v {n} -c:v libx264 -preset fast -crf 16 -pix_fmt yuv420p -r {fps} {out}""")
    parts.append(out)
open(f"{name}_list.txt","w").write("".join(f"file '{p}'\n" for p in parts))
run(f"ffmpeg -v error -y -f concat -safe 0 -i {name}_list.txt -c copy {name}_panels.mp4")
os.makedirs(cfg['outdir'],exist_ok=True)
outp=f"{cfg['outdir']}/{name}.mp4"
run(f"""ffmpeg -v error -y -i {name}_panels.mp4 -i {name}_vo.wav -loop 1 -t {T} -i {name}_badge.png -loop 1 -t {T} -i {cfg.get('cta','%s/cta.png'%FONTS)} -filter_complex "\
[0:v][2:v]overlay=0:0:shortest=1[v2];\
[v2][3:v]overlay=0:0:enable='gte(t,{cfg['cta_t']})'[v3];\
[v3]ass={name}.ass:fontsdir={FONTS}[v]" -map "[v]" -map 1:a -t {T} -c:v libx264 -preset medium -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -af apad -movflags +faststart {outp}""")
# preview
ts_=[1.0,T*0.35,cfg['code_t'],T-0.8]
for k,t in enumerate(ts_): run(f"ffmpeg -v error -y -ss {t} -i {outp} -frames:v 1 -vf scale=270:-1 {name}_p{k}.png")
run(f"ffmpeg -v error -y "+" ".join(f"-i {name}_p{k}.png" for k in range(4))+f" -filter_complex hstack=4 {name}_check.png")
print(outp,T)
