#!/bin/sh
# fabrica.sh: makes pieces without end, one style after another, each with another seed, and leaves them in set/cinta (sound) and set/textos (trees and notes). pasa.py joins them.
# ESTILOS: "name:bpm ..."; `touch set/para-fabrica` stops it after the present one. It also stops when 15 GB of disk are left
cd "$(dirname "$0")/.." || exit 1; mkdir -p work set/cinta set/textos; rm -f set/para-fabrica; i=$(cat set/vuelta.txt 2> /dev/null || echo 1)
while :; do
	for x in ${ESTILOS:-chiringuito:108 troncos:113 cencerro:118 palmera:120 nuevaola:122}; do
		[ ! -e set/para-fabrica ] || { rm -f set/para-fabrica; exit 0; }
		[ "$(df -Pk . | awk 'NR == 2 { print $4 }')" -gt 15728640 ] || { echo "disk: 15 GB left" >&2; exit 1; }
		n=${x%:*}; b=$((${x#*:} + i % 3)); f=$n-$i-$b; [ ! -e "set/cinta/$f.s16" ] || continue
		if NIVEL=${NIVEL:--13} SEMILLA=$i nice -n 10 sh suena.sh "$n" "$b" > work/fabrica.out 2>&1; then
			mkdir -p "set/textos/$f"; cp obras/"$n"/*.yml "set/textos/$f/"; cp "work/$n.toque" "set/textos/$f/notas.txt"; mv "work/$n.s16" "set/cinta/.$f"; mv "set/cinta/.$f" "set/cinta/$f.s16"; echo "$f"
		else echo "$f failed: $(tail -n 1 work/fabrica.out)" >&2; fi
	done; i=$((i + 1)); echo "$i" > set/vuelta.txt
done
