#!/bin/sh
# sola.sh NAME BPM: plays the piece unattended, never the same way twice. While one telling sounds, the next one is made, with another SEMILLA and
# a tempo a little to the side. If one fails, the last good one sounds again. TOMAS=folder keeps them. "sh sola.sh para" stops it at the end of the telling
cd "$(dirname "$0")" || exit 1
[ "$1" != para ] || { touch work/para; exit 0; }
n=$1; bpm=$2; rm -f work/para; echo $$ > work/sola.pid; i=${DESDE:-1}
log() { echo "$(date '+%F %T') $*" >> work/sola.log; }
# every telling is kept, without loss, in TOMAS, while the disk has more than 10 GB
graba() { [ -n "${TOMAS:-}" ] || return 0; if [ "$(df -Pk "$TOMAS" | gawk 'NR == 2 { print $4 }')" -gt 10485760 ]; then cp "work/$n.flac" "$TOMAS/$n-sola-$(date +%m%d-%H%M)-$1-$2bpm.flac" || log "not kept"; else log "disk nearly full: not kept"; fi; }
haz() {
	b=$(gawk -v b="$bpm" -v i="$1" 'BEGIN { split("0 -2 1 -3 2 -1 3", d, " "); print b + d[i % 7 + 1] }')
	if SEMILLA=$1 timeout -k 10 900 nice -n 10 sh suena.sh "$n" "$b" > work/haz.log 2>&1 && [ "$(($(wc -c < "work/$n.s16") / 192000))" -gt 60 ]; then mv "work/$n.s16" work/sigue.s16; graba "$1" "$b"; log "telling $1 ready, $b bpm"; else log "telling $1 FAILED: $(tail -n 1 work/haz.log)"; fi
}
[ -s work/sigue.s16 ] || haz "$i"
h=
while [ ! -e work/para ]; do
	# the sound never waits for the next telling: while it is not ready, the last one sounds again
	if [ -s work/sigue.s16 ]; then mv work/sigue.s16 work/ahora.s16; else log "the next one is not ready: the last one again"; fi
	[ -s work/ahora.s16 ] || { sleep 20; i=$((i + 1)); haz "$i"; continue; }
	if [ -z "$h" ] || ! kill -0 "$h" 2> /dev/null; then i=$((i + 1)); haz "$i" & h=$!; fi
	log "sounding"; work/toca < work/ahora.s16 || { log "the card does not open"; sleep 10; }
done
[ -z "$h" ] || wait "$h"
log "stopped"; rm -f work/para work/sola.pid
