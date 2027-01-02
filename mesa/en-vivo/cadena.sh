#!/bin/sh
# cadena.sh: the desk. Twenty two channels of float in, the finished stereo out, in ecasound: eleven stems, each with its own equaliser, compressor and reverb,
# one bus, four bands that add up in phase, each with its compressor, and the true-peak limiter of LSP. Nothing here waits for the end: it works while it sounds.
# Levels of the stems in dB: RAIZ CUERPO AIRE LLUVIA. SUBE: gain into the limiter. PICO: ceiling
cd "$(dirname "$0")/.." || exit 1; mkdir -p work; export LADSPA_PATH="${LADSPA_PATH:-/usr/lib/ladspa}"
comp() { python3 plug.py 5002091 "Attack threshold (G)=$1dB" "Ratio=$2" "Attack time (ms)=$3" "Release time (ms)=$4" "Knee (G)=-6dB" "Sidechain mode=1" "Sidechain reactivity (ms)=20"; }
# the bus by bands: up to 120, 800 and 5000 Hz and above. Two Butterworth filters in a row at each crossing (Linkwitz-Riley, 24 dB an octave), so that the bands add up in phase.
# Each evens its own body, and the kick does not push the voices down. PLANA=1 leaves out the compressors, to test the sum
evena() { [ -n "$PLANA" ] || comp "$@"; }
[ -s work/cadena.args ] && [ work/cadena.args -nt en-vivo/cadena.sh ] && [ -z "$NUEVA" ] || {
	echo "-a:1,2,3,4,5,6,7,8,9,10,11 -i:stdin"
	# the frozen one
	echo "-a:1 -chorder:1,2 -efh:38 $(comp -30 2 60 400) -eadb:${RAIZ:-0} -el:PlateX2,0.45,0.55,0.8,0.18"
	echo "-a:2 -chorder:3,4 -efh:120 $(comp -30 1.8 30 300) -eadb:${CUERPO:-0} -el:PlateX2,0.55,0.62,0.7,0.34"
	echo "-a:3 -chorder:5,6 -efh:300 $(comp -32 2 60 400) -eadb:${AIRE:-0} -el:PlateX2,0.6,0.7,0.6,0.42"
	echo "-a:4 -chorder:7,8 -efh:700 $(comp -32 1.6 10 200) -eadb:${LLUVIA:-0} -el:PlateX2,0.7,0.72,0.5,0.5"
	# the bands with rhythm
	echo "-a:5 -chorder:9,10 -efh:32 $(comp -22 2.5 25 180) -eadb:${RAIZ:-0} -el:PlateX2,0.3,0.2,0.8,0.03"
	echo "-a:6 -chorder:11,12 -efh:130 $(comp -26 2 20 250) -eadb:${CUERPO:-0} -el:PlateX2,0.45,0.4,0.75,0.16"
	echo "-a:7 -chorder:13,14 -efh:220 $(comp -26 2 8 120) -eadb:${AIRE:-0} -el:PlateX2,0.5,0.25,0.7,0.10"
	echo "-a:8 -chorder:15,16 -efh:260 $(comp -28 2 15 250) -eadb:${LLUVIA:-0} -el:PlateX2,0.5,0.6,0.7,0.30"
	# the hits of the machines (kick alone, the rest) and the orchestra
	echo "-a:9 -chorder:17,18 -efh:30 $(comp -14 2 20 140) -eadb:${BOMBO:-0}"
	echo "-a:10 -chorder:19,20 -efh:90 $(comp -20 2 8 110) -eadb:${BATA:-0} -el:PlateX2,0.4,0.2,0.75,0.06"
	echo "-a:11 -chorder:21,22 -efh:70 $(comp -28 2 25 250) -eadb:${ORQUESTA:-0} -el:PlateX2,0.55,0.6,0.7,0.24"
	echo "-a:1,2,3,4,5,6,7,8,9,10,11 -f:f32_le,2,48000 -o:loop,1"
	echo "-a:b1,b2,b3,b4 -i:loop,1"
	echo "-a:b1 -efl:120 -efl:120 $(evena -22 2 30 160) -eadb:${GRAVE:-0}"
	echo "-a:b2 -efh:120 -efh:120 -efl:800 -efl:800 $(evena -26 1.7 25 220) -eadb:${MEDIOB:-0}"
	echo "-a:b3 -efh:800 -efh:800 -efl:5000 -efl:5000 $(evena -28 1.6 15 180) -eadb:${MEDIOA:-0}"
	echo "-a:b4 -efh:5000 -efh:5000 $(evena -34 1.5 6 110) -eadb:${AGUDO:-0}"
	echo "-a:b1,b2,b3,b4 -o:loop,2 -a:master -i:loop,2 $(python3 plug.py 5002123 "Input gain (G)=${SUBE:-10}dB" "Threshold (G)=${PICO:--1.5}dB" "Gain boost=0" "Automatic level regulation=0" "Oversampling=22") -o:stdout"
} > work/cadena.args
exec ecasound -q -z:nodb -z:mixmode,sum -b:1024 -f:f32_le,22,48000 $(cat work/cadena.args) 2> work/ecasound.log
