#!/bin/sh
# dirige.sh: a person conducts by voice. The players of director.sh go in and out as they are told (oreja.py), and the voice sings on top (canta). Voice levels: voz.txt.
# VOZ_EN=folder keeps the voice alone, dry; oreja.py listens to that file, so without it there is nobody to obey. "sh dirige.sh para" closes everything
cd "$(dirname "$0")" || exit 1
[ "$1" != para ] || { kill "$(cat work/canta.pid)"; exit; }
[ -z "${VOZ_EN:-}" ] || { GUARDA=$VOZ_EN/voz-$(date +%m%d-%H%M%S).f32; export GUARDA; echo "$GUARDA" > work/voz.donde; }
: > work/dir/orden; rm -f work/canta.fifo; mkfifo work/canta.fifo; work/dirige > work/canta.fifo 2> work/dirige.log & work/canta < work/canta.fifo 2> work/canta.log & p=$!; echo $p > work/canta.pid
wait $p; rm -f work/canta.fifo work/canta.pid
