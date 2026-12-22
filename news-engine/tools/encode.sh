#!/bin/bash
# يجمع الإطارات مع الصوت وموسيقى هادية تحت الكلام. usage: encode.sh WORKDIR OUT.mp4
WD=$(cd "$1"&&pwd); OUT="$(cd "$(dirname "$2")"&&pwd)/$(basename "$2")"; A=$(cd "$(dirname "$0")/../assets"&&pwd); cd "$WD"
python3 - <<'PY'
import json
d=json.load(open('ts.json'));ts=sorted(t-d['t0'] for t in d['ts'])
idx=[i for i,t in enumerate(ts) if t>=0];s=max(0,idx[0]-1);fr=list(range(s,len(ts)));L=[]
for j,i in enumerate(fr):
  a=max(0,ts[i]);b=ts[fr[j+1]] if j+1<len(fr) else a+1
  L.append(f"file 'fr/{i+1:06d}.jpg'\nduration {max(0.001,b-a):.4f}")
L.append(f"file 'fr/{fr[-1]+1:06d}.jpg'");open('list.txt','w').write('\n'.join(L))
PY
D=$(python3 -c "import subprocess;print(float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0','tts.mp3'],capture_output=True,text=True).stdout)+2)")
F=$(python3 -c "print($D-1.5)")
ffmpeg -y -v error -f concat -safe 0 -i list.txt -i tts.mp3 -stream_loop 2 -i "$A/music.mp3" -filter_complex "[0:v]fps=30,tpad=stop_mode=clone:stop_duration=3,format=yuv420p[vv];[1:a]apad=pad_dur=4,loudnorm=I=-16:TP=-1.5,asplit[x][sc];[2:a]atrim=0:$D,lowpass=f=3000,volume=0.09,afade=t=out:st=$F:d=1.5[m];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[x][md]amix=inputs=2:duration=longest:normalize=0,alimiter=limit=0.95,atrim=0:$D[aa]" -map "[vv]" -map "[aa]" -t $D -c:v libx264 -preset veryfast -crf 24 -c:a aac -b:a 128k -movflags +faststart "$OUT"
ffmpeg -y -v error -ss 3 -i "$OUT" -frames:v 1 -vf scale=960:-1 -q:v 4 "${OUT%.mp4}.jpg"
ls -la "$OUT" "${OUT%.mp4}.jpg"
