#!/bin/bash
# render.sh PART_A PART_B [STEP]  (parts of 300 frames; two processes per part; resumable; writes out/pNN.mp4 when a part is complete)
cd "$(dirname "$0")"; mkdir -p out/raw; N=17298
for p in $(seq $1 ${3:-1} $2); do a=$((p*300)); b=$((a+300)); [ $b -gt $N ] && b=$N; m=$(((a+b)/2)); q=$(printf p%02d $p); [ -f out/$q.mp4 ] && continue
  for k in 1 2 3 4; do find out/raw -name '*.tmp.*' -delete; python3.11 scene.py range out/raw $a $m > out/$q.a.log 2>&1 & python3.11 scene.py range out/raw $m $b > out/$q.b.log 2>&1 & wait
    python3.11 fill.py out/raw $a $m >> out/$q.a.log 2>&1 & python3.11 fill.py out/raw $m $b >> out/$q.b.log 2>&1 & wait
    n=0; for f in $(seq $a $((b-1))); do [ -f out/raw/$(printf f%05d $f).jpg ] && n=$((n+1)); done; [ $n -eq $((b-a)) ] && break; done
  python3 comp.py part out/raw $a $b out/$q.mp4 >> out/$q.a.log 2>&1 && echo "$q done $(date -u +%H:%M)"
done
