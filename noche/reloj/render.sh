#!/bin/sh
# Render final reanudable: se salta los fotogramas ya hechos.
O=${1:-/tmp/claude-0/s/275632329522/scratchpad/final}
for s in "C 1-120" "A 1-72" "B 1-72"; do set -- $s
  /tmp/bv/bin/python "$(dirname "$0")/escena.py" --shot $1 --frames $2 --out $O --res 1920x1080 --spp 8 2>&1 | grep --line-buffered -E "FRAME|Error"
done; echo FIN
