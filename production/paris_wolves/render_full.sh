#!/bin/sh
# render_full.sh VO.wav OUT.mp4 : whole film in resumable 888-frame pieces, four at a time, then joined and muxed with the mix.
set -e; cd "$(dirname "$0")"; T=${PARTS:-/tmp/paris_full}; mkdir -p "$T"
python3 -c "
for i in range(24): print(i*888,(i+1)*888)" | xargs -P 4 -L 1 sh -c 'f=$(printf "%s/%05d.mp4" "$0" "$1"); [ -s "$f" ] || { nice python3 full.py part "$f.tmp.mp4" $1 $2 && mv "$f.tmp.mp4" "$f"; }' "$T"
for f in "$T"/?????.mp4; do echo "file $f"; done > "$T/list.txt"
[ -s "$T/mix.wav" ] || python3 mix.py "$1" "$T/mix.wav" "$T/sfx.wav"
ffmpeg -y -v error -f concat -safe 0 -i "$T/list.txt" -i "$T/mix.wav" -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000" -c:a aac -b:a 192k -shortest -movflags +faststart "$2"
