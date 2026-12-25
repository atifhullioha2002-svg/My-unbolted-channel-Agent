#!/bin/bash
# render.sh PART_A PART_B   (parts of 300 frames; resumable; writes out/pNN.mp4 when a part is complete)
cd "$(dirname "$0")"; mkdir -p out/raw; N=17298
for p in $(seq $1 $2); do a=$((p*300)); b=$((a+300)); [ $b -gt $N ] && b=$N; q=$(printf p%02d $p); [ -f out/$q.mp4 ] && continue
  for k in 1 2 3 4; do rm -f out/raw/*.tmp.*; python3.11 scene.py range out/raw $a $b > out/$q.log 2>&1; n=0; for f in $(seq $a $((b-1))); do [ -f out/raw/$(printf f%05d $f).jpg ] && n=$((n+1)); done; [ $n -eq $((b-a)) ] && break; done
  python3 comp.py part out/raw $a $b out/$q.mp4 >> out/$q.log 2>&1 && echo "$q done $(date -u +%H:%M)"
done
