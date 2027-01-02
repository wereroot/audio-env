#!/bin/sh
# canta.sh FILE...: the pieces, one after the other, with the live voice on top. The levels are in voz.txt and move while it sounds.
# VOZ_EN=folder keeps the voice alone and dry, to sample it. DESDE=seconds starts the first piece there. "sh canta.sh para" closes it, and the microphone with it
cd "$(dirname "$0")" || exit 1
[ "$1" != para ] || { kill "$(cat work/canta.pid)"; exit; }
[ -z "${VOZ_EN:-}" ] || { GUARDA=$VOZ_EN/voz-$(date +%m%d-%H%M%S).f32; export GUARDA; echo "$GUARDA" > work/voz.donde; }
rm -f work/canta.fifo; mkfifo work/canta.fifo; work/canta < work/canta.fifo 2> work/canta.log & p=$!; echo $p > work/canta.pid
d=${DESDE:-0}; for f; do ffmpeg -nostdin -v error -ss "$d" -i "$f" -f s16le -ar 48000 -ac 2 - || break; d=0; done > work/canta.fifo 2> /dev/null
wait $p; rm -f work/canta.fifo work/canta.pid
