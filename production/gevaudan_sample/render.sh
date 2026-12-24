#!/bin/sh
# render.sh OUT.mp4 : four parallel parts, joined and muxed with the narration. Needs art (gen.py) and vo.wav (vo.py).
set -e; cd "$(dirname "$0")"; T=${KRZ_FILM:-/root/film}/parts; mkdir -p $T; rm -f $T/*.mp4
i=0; P=""; for r in "0 300" "300 640" "640 1040" "1040 1440"; do i=$((i+1)); python3 film.py part $T/$i.mp4 $r & P="$P $!"; done
for p in $P; do wait $p; done
for i in 1 2 3 4; do echo "file $T/$i.mp4"; done > $T/list.txt
ffmpeg -y -v error -f concat -safe 0 -i $T/list.txt -i ${KRZ_FILM:-/root/film}/vo/vo.wav -map 0:v -map 1:a -c:v copy -af "aresample=48000,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,apad" -c:a aac -b:a 192k -t 60 -movflags +faststart "$1"
