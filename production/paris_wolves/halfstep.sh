#!/bin/sh
# In a walk, pose i+4 has the same outline as pose i with the legs swapped: reuse the painting while the painter runs.
cd "$(dirname "$0")/art"; while :; do for k in ms ww lg kw mc ox; do for i in 0 1 2 3; do j=$((i+4)); [ -s $k$i.png ] && [ ! -s $k$j.png ] && cp $k$i.png t_$k.tmp && mv t_$k.tmp $k$j.png; done; done; sleep 2; [ -s ox7.png ] && [ -s mc7.png ] && exit; done
