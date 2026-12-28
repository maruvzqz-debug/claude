cd /tmp/claude-0/s/743672037009/scratchpad
for x in bay:78:blend vol:80:volare cap:80:terrenos; do IFS=: read d D n <<<$x; cd $d; find f -name '*.jpg' -delete; bash ../mk.sh $D; N=$((D*30)); q=$((N/4+1))
for k in 0 1 2 3; do e=$(((k+1)*q)); [ $e -gt $N ] && e=$N; node shot.js f $((k*q)) $e & done; wait
echo $d cuadros $(ls f | wc -l) de $N
ffmpeg -v error -y -framerate 30 -i f/%05d.jpg -i audio/mix.wav -vf "scale=in_color_matrix=bt601:in_range=pc,format=gbrp,colorlevels=rimax=0.928:gimax=0.928:bimax=0.928,scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,setparams=colorspace=bt709:color_primaries=bt709:color_trc=bt709:range=tv" -af "volume=1.5dB" -c:v libx264 -preset veryfast -crf 25 -maxrate 8M -bufsize 16M -c:a aac -b:a 192k -movflags +faststart -shortest $n.mp4
ffprobe -v error -show_entries format=duration,size -of csv=p=0 $n.mp4; ffmpeg -hide_banner -i $n.mp4 -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):'
ffmpeg -v error -y -i $n.mp4 -vf "fps=1/2.4,scale=216:-1,tile=10x4" -frames:v 1 fin.jpg; find f -name '*.jpg' -delete; cd ..; done
