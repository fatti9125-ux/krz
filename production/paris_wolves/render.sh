#!/bin/sh
# render.sh OUT.mp4 : four parallel parts, joined and muxed with the original voiceover (ends after "...the story the internet tells").
set -e; cd "$(dirname "$0")"; T=${TMPDIR:-/tmp}/paris_parts; mkdir -p "$T"; rm -f "$T"/[1-4].mp4
i=0; P=""; for r in "0 370" "370 740" "740 1110" "1110 1500"; do i=$((i+1)); python3 paris.py part "$T/$i.mp4" $r & P="$P $!"; done
for p in $P; do wait $p; done
for i in 1 2 3 4; do echo "file $T/$i.mp4"; done > "$T/list.txt"
ffmpeg -y -v error -f concat -safe 0 -i "$T/list.txt" -i vo/vo_opening.wav -map 0:v -map 1:a -c:v copy -af "atrim=0:61.54,afade=t=out:st=61.46:d=0.04,loudnorm=I=-16:TP=-1.5:LRA=11,aresample=48000,apad" -c:a aac -b:a 192k -t 62.5 -movflags +faststart "$1"
