#!/bin/bash
# render.sh PART_A PART_B [STEP]  (parts of 300 frames; two processes per part; resumable; writes out/pNN.mp4, and out/pNN.ok when the in-between frames are checked too)
cd "$(dirname "$0")"; mkdir -p out/raw; exec 9>out/.lock; flock -n 9 || { echo "another render.sh is running"; exit 1; }; N=17298; D=out/raw
for p in $(seq $1 ${3:-1} $2); do a=$((p*300)); b=$((a+300)); [ $b -gt $N ] && b=$N; m=$(((a+b)/2)); q=$(printf p%02d $p); [ -f out/$q.ok ] && continue
  have() { n=0; for f in $(seq $a $((b-1))); do [ -f $D/$(printf f%05d $f).jpg ] && n=$((n+1)); done; [ $n -eq $((b-a)) ]; }
  for k in 1 2 3 4; do have && break; find $D -name '*.tmp.*' -delete; python3.11 scene.py range $D $a $m > out/$q.a.log 2>&1 & python3.11 scene.py range $D $m $b > out/$q.b.log 2>&1 & wait
    python3.11 fill.py $D $a $m >> out/$q.a.log 2>&1 & python3.11 fill.py $D $m $b >> out/$q.b.log 2>&1 & wait; done
  have || { echo "$q NOT complete"; continue; }
  python3.11 hard.py $D $a $((m+2-m%2)) > out/$q.h1 2>> out/$q.a.log & h1=$!; python3.11 hard.py $D $((m-m%2)) $b > out/$q.h2 2>> out/$q.b.log & h2=$!; wait $h1 && wait $h2 || { echo "$q check failed"; continue; }
  L=($(cat out/$q.h1 out/$q.h2 | tr ' ' '\n' | sort -nu)); h=$(((${#L[@]}+1)/2)); echo "$q real in-betweens: ${#L[@]}"
  for k in 1 2 3; do [ ${#L[@]} -eq 0 ] && break; find $D -name '*.tmp.*' -delete; python3.11 scene.py odd $D ${L[@]:0:$h} >> out/$q.a.log 2>&1 & [ ${#L[@]} -gt $h ] && python3.11 scene.py odd $D ${L[@]:$h} >> out/$q.b.log 2>&1 & wait
    n=0; for f in ${L[@]}; do [ -f $D/$(printf f%05d $f).real ] && n=$((n+1)); done; [ $n -eq ${#L[@]} ] && break; done
  [ ${#L[@]} -eq 0 ] || [ $n -eq ${#L[@]} ] || { echo "$q in-betweens NOT complete"; continue; }
  python3 comp.py part $D $a $b out/$q.mp4 >> out/$q.a.log 2>&1 && touch out/$q.ok && echo "$q done $(date -u +%H:%M)"
done
