#!/bin/sh
# mezcla.sh work/NAME: the desk, in ecasound. Six stems, each with its filter, its compressor and its room; an echo and a big room for what is thrown to them (work/NAME.envio.raw); one bus; four bands that add up in phase,
# each with its compressor; the glue; and the true-peak limiter. Out: work/NAME.fin.raw at NIVEL LUFS (-10). See CADENA.md
# SALA how much room, KIT dB for the drums, BOMBO BATA BAJO TECLAS GRABADOS dB for a stem, GRAVE MEDIOB MEDIOA AGUDO dB for a band. PLANA=1: no compressors
set -eu
o=$1; export LADSPA_PATH="${LADSPA_PATH:-/usr/lib/ladspa}"; F=-f:f32_le,2,48000; nivel=${NIVEL:--10}; sala=${SALA:-0.35}; R='-f f32le -ar 48000 -ac 2'
comp() { [ -n "${PLANA:-}" ] || python3 plug.py 5002091 "Attack threshold (G)=$1dB" "Ratio=$2" "Attack time (ms)=$3" "Release time (ms)=$4" "Knee (G)=-6dB" "Sidechain mode=1" "Sidechain reactivity (ms)=20"; }
lufs() { ffmpeg -nostdin -hide_banner "$@" -f null - 2>&1 | gawk '/^ +I:/ { i = $2 } END { print i }'; }
dos() { lufs $R -i "$1" $R -i "$2" -filter_complex amix=inputs=2:normalize=0,ebur128; }
mas() { gawk -v a="$1" -v b="$2" -v c="${3:-0}" 'BEGIN { print a + b + c }'; }
por() { gawk -v a="$1" -v b="$2" 'BEGIN { print a * b }'; }
# the same loudness before they meet: Yoshimi and the drums at -20 LUFS, the recordings at -22, because the figures belong inside the sound
y=$(dos "$o.bajo.raw" "$o.teclas.raw" | gawk '{ print -20 - $1 }'); k=$(dos "$o.bombo.raw" "$o.bata.raw" | gawk -v k="${KIT:-0}" '{ print -20 - $1 + k }')
g=$(lufs $R -i "$o.grabados.raw" -af ebur128 | gawk '{ print -22 - $1 }')
e=$(lufs $R -i "$o.efectos.raw" -af ebur128 | gawk '{ print -25 - $1 }'); eco=${ECO:-369} # three sixteenths, in ms
# the gain goes first, so that the threshold of each compressor means the same whatever the piece
ecasound -q -z:nodb -z:mixmode,sum -b:1024 \
	-a:bombo $F -i:"$o.bombo.raw" -eadb:"$(mas "$k" "${BOMBO:-0}")" -efh:28 $(comp -14 2 20 140) \
	-a:bata $F -i:"$o.bata.raw" -eadb:"$(mas "$k" "${BATA:-0}")" -efh:90 $(comp -20 2 8 110) -el:PlateX2,0.4,0.2,0.75,"$(por "$sala" .15)" \
	-a:bajo $F -i:"$o.bajo.raw" -eadb:"$(mas "$y" "${BAJO:-3}")" -efh:30 $(comp -24 2.5 25 180) \
	-a:teclas $F -i:"$o.teclas.raw" -eadb:"$(mas "$y" "${TECLAS:-0}")" -efh:130 $(comp -26 2 20 250) -el:PlateX2,0.45,0.4,0.7,"$(por "$sala" .6)" \
	-a:grabados $F -i:"$o.grabados.raw" -eadb:"$(mas "$g" "${GRABADOS:-0}")" -efh:40 $(comp -26 2 12 200) -el:PlateX2,0.5,0.5,0.65,"$(por "$sala" .9)" \
	-a:efectos $F -i:"$o.efectos.raw" -eadb:"$(mas "$e" "${EFECTOS:-0}")" -efh:180 $(comp -28 3 8 160) -el:PlateX2,0.6,0.6,0.6,"$sala" \
	-a:eco $F -i:"$o.envio.raw" -eadb:"$(mas "$g" "${ECODB:--4}")" -efh:300 -efl:3800 -etd:"$eco",0,5,62,58 -el:PlateX2,0.6,0.5,0.6,0.25 \
	-a:lejos $F -i:"$o.envio.raw" -eadb:"$(mas "$g" "${LEJOS:--7}")" -efh:350 -el:PlateX2,0.7,0.86,0.45,1 \
	-a:bombo,bata,bajo,teclas,grabados,efectos,eco,lejos $F -o:loop,1 \
	-a:b1,b2,b3,b4 -i:loop,1 \
	-a:b1 -efl:120 -efl:120 $(comp -22 2 30 160) -eadb:"${GRAVE:-0}" \
	-a:b2 -efh:120 -efh:120 -efl:800 -efl:800 $(comp -26 1.7 25 220) -eadb:"${MEDIOB:-0}" \
	-a:b3 -efh:800 -efh:800 -efl:5000 -efl:5000 $(comp -28 1.6 15 180) -eadb:"${MEDIOA:-1}" \
	-a:b4 -efh:5000 -efh:5000 $(comp -34 1.5 6 110) -eadb:"${AGUDO:-1.5}" \
	-a:b1,b2,b3,b4 $F -o:loop,2 \
	-a:master -i:loop,2 $(comp -20 2 30 200) $F -o:"$o.mez.raw" > work/mezcla.log 2>&1 || { tail -5 work/mezcla.log >&2; exit 1; }
# the limiter, twice: the second time with what the first one lacked to reach the level
g=$(lufs $R -i "$o.mez.raw" -af ebur128 | gawk -v n="$nivel" '{ print n - $1 }')
for i in 1 2; do
	rm -f "$o.fin.raw"
	ecasound -q -z:nodb -b:1024 $F -i:"$o.mez.raw" $(python3 plug.py 5002123 "Input gain (G)=${g}dB" "Threshold (G)=-1.3dB" "Gain boost=0" "Automatic level regulation=0" "Oversampling=22") -o:"$o.fin.raw" >> work/mezcla.log 2>&1
	g=$(lufs $R -i "$o.fin.raw" -af ebur128 | gawk -v n="$nivel" -v g="$g" '{ print g + n - $1 }')
done
