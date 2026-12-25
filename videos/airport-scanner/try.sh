#!/bin/bash
# try.sh NAME COLS t1 t2 ...   low-res stills split over two processes, then a sheet with overlays
O=/tmp/claude-0/s/386605904950/scratchpad/scanner/try_$1; rm -rf $O; mkdir -p $O; C=$2; N=$1; shift 2; T=("$@"); A=(); B=(); if [ "$1" = ends ]; then M=$(python3 -c "print(($2+$3)/2)"); A=(ends $2 $M); B=(ends $M $3); else for i in "${!T[@]}"; do if [ $((i%2)) = 0 ]; then A+=(${T[$i]}); else B+=(${T[$i]}); fi; done; fi
export RX=${RX:-800} RY=${RY:-450} SPP=${SPP:-5}; cd "$(dirname "$0")"
F='FRAME|ERROR|Error|File "/home'; (timeout ${TO:-112} python3.11 scene.py still $O "${A[@]}" 2>&1 | grep -E "$F" | grep -vE "EGL|FRAME") & ( [ ${#B[@]} -gt 0 ] && timeout ${TO:-112} python3.11 scene.py still $O "${B[@]}" 2>&1 | grep -E "$F" | grep -vE "EGL|FRAME") & wait
python3 comp.py sheet $O $C $O.jpg
