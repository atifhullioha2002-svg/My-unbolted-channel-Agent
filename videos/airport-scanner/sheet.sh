#!/bin/bash
# sheet.sh DIR COLS OUT  : contact sheet of stills, with overlays burnt in
python3 "$(dirname "$0")/comp.py" sheet "$1" "$2" "$3"
