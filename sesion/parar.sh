#!/bin/sh
# parar.sh: stops what iniciar.sh started, by its number, the last one first. Before it was `killall` by name, and it took other people's programs too
cd "$(dirname "$0")" || exit 1; [ -s work/pids ] || { echo "there is no session"; exit 0; }
awk '{ l[NR] = $0 } END { for (i = NR; i; i--) print l[i] }' work/pids | while read -r p n; do
	kill "$p" 2> /dev/null || continue; i=0
	while kill -0 "$p" 2> /dev/null && [ $i -lt 12 ]; do sleep .25; i=$((i + 1)); done; ! kill -0 "$p" 2> /dev/null || kill -9 "$p"; echo "stopped $n"
done; rm -f work/pids work/yoshimi.orden
