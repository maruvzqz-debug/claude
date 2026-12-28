# r.sh bay_en:nombre ...
B=/tmp/claude-0/s/743672037009/scratchpad/ml
for x in "$@"; do IFS=: read d n <<<$x; cd $B/$d; D=$(python3 -c "import json;print(round(json.load(open('map.json'))['dur'],2))"); F=$(python3 -c "print($D-3)")
find f -name '*.jpg' -delete; SPF=; [ $d = cap_ru ] && SPF=atempo=1.08,; cp ../voz/$d.mp3 audio/vo2.mp3; node shot.js ev $(python3 -c "import json;print(int(json.load(open('map.json'))['an'][-1][1])+1)"); python3 aud.py 90
ffmpeg -y -v error -i audio/vo2.mp3 -stream_loop -1 -i ../../loop.mp3 -i audio/sfx.wav -filter_complex "[0]${SPF}aresample=48000,highpass=f=70,loudnorm=I=-15:TP=-2,apad=whole_dur=$D,aresample=48000,asplit[v][k];[1]aresample=48000,volume=0.42,atrim=0:$D,afade=out:st=$F:d=2.5[m];[m][k]sidechaincompress=threshold=0.03:ratio=5:attack=25:release=350[d];[2]aresample=48000,volume=0.7[s];[v][d][s]amix=3:normalize=0,loudnorm=I=-14:TP=-1.5,aresample=48000,atrim=0:$D" -ac 2 audio/mix.wav
N=$(python3 -c "print(int($D*30))"); q=$((N/4+1))
for k in 0 1 2 3; do e=$(((k+1)*q)); [ $e -gt $N ] && e=$N; node shot.js f $((k*q)) $e & done; wait
echo == $d cuadros $(ls f | wc -l) de $N
CL=$([ -n "$NOCL" ] && echo null || echo colorlevels=rimax=0.928:gimax=0.928:bimax=0.928)
ffmpeg -v error -y -framerate 30 -i f/%05d.jpg -i audio/mix.wav -vf "scale=in_color_matrix=bt601:in_range=pc,format=gbrp,$CL,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv" -af "volume=1.5dB" -c:v libx264 -preset veryfast -crf 25 -maxrate 8M -bufsize 16M -c:a aac -b:a 192k -movflags +faststart -shortest $n.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $n.mp4; ffmpeg -hide_banner -i $n.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):'
ffmpeg -v error -y -i $n.mp4 -vf "fps=1/2.3,scale=216:-1,tile=10x4" -frames:v 1 fin.jpg; find f -name '*.jpg' -delete; done; echo LISTO
