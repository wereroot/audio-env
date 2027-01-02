#!/bin/sh
# yoshimi.sh SECONDS < "time length pitch velocity part" > OUT.raw: the notes on Yoshimi, without a window or a sound card, through a
# JACK server of its own that runs faster than the clock. YOSHIMI is its folder; the sounds are our bank (bancos/yoshimi-BANCO), and yoshimi.BANCO.txt says
# how loud each one is. It tries three times, and leaves nothing running behind
set -u
cd "$(dirname "$0")" || exit 1; s=$1; Y=${YOSHIMI:-/usr}; W=$(mktemp -d); export JACK_NO_AUDIO_RESERVATION=1; j=; y=
cat > "$W/notas"; mkfifo "$W/orden"; mkdir "$W/casa"
BANCO=${BANCO:-estudio}
grep '^[1-9]' "yoshimi.$BANCO.txt" | while read -r p v f _; do printf '/\ns p %s on\n/\ns p %s ch %s\n/\ns p %s\nload inst %s\n/\ns p %s vol %s\n/\n' "$p" "$p" "$p" "$p" "$(ls "$PWD"/bancos/yoshimi-$BANCO/*-"$f".xiz)" "$p" "$v"; done > "$W/carga"
cierra() { # politely, and after two seconds not
	for p in $y $j; do kill "$p" 2> /dev/null; done
	for p in $y $j; do i=0; while kill -0 "$p" 2> /dev/null && [ $i -lt 8 ]; do sleep .25; i=$((i + 1)); done; kill -9 "$p" 2> /dev/null; wait "$p" 2> /dev/null; done
	j=; y=
}
trap 'cierra; rm -rf "$W"' EXIT; trap 'exit 1' INT TERM HUP
# JACK remembers eight server names and never forgets the dead ones: the names are few and used again, one for each that runs at the same time
mkdir -p work; for k in 1 2 3 4 5 6 7; do exec 8> "work/jack.$k.lock"; flock -n 8 && break; done; export JACK_DEFAULT_SERVER=mesa_$k
for v in 1 2 3; do
	jackd -r -n "$JACK_DEFAULT_SERVER" -d dummy -r 48000 -p 512 -w "${ESPERA:-2000}" > "$W/jack.log" 2>&1 8>&- & j=$!
	i=0; until grep -q "server starting" "$W/jack.log" 2> /dev/null || [ $i -ge 40 ]; do i=$((i + 1)); sleep .25; done; sleep 1
	HOME=$W/casa "$Y/bin/yoshimi" -i -C -J -j < "$W/orden" > "$W/yoshimi.log" 2>&1 8>&- & y=$!
	exec 7<> "$W/orden"; i=0; until grep -q 'up and running' "$W/yoshimi.log" 2> /dev/null || [ $i -ge 40 ]; do i=$((i + 1)); sleep .25; done
	sleep 1; while read -r l; do echo "$l" >&7; sleep .05; done < "$W/carga"; sleep 2
	timeout -k 5 "${LIMITE:-240}" work/yoshimi "$s" < "$W/notas" > "$W/sale.raw" 2> "$W/toca.log"; r=$?
	exec 7>&-; cierra
	if [ $r = 0 ] && [ "$(($(wc -c < "$W/sale.raw") / 384000))" -ge "$((s - 1))" ] && [ "$(grep -c ' loaded ' "$W/yoshimi.log")" -ge "$(grep -c '^load' "$W/carga")" ]; then cat "$W/sale.raw"; exit 0; fi
	echo "yoshimi.sh: try $v failed (rc $r)" >&2; cp "$W/jack.log" work/jack.log; cp "$W/yoshimi.log" work/yoshimi.log; sleep 2
done
exit 1
