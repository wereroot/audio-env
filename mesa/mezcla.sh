#!/bin/sh
# mezcla.sh work/NAME: the desk, in ecasound, with the LADSPA plugins of caps and LSP. Out: work/NAME.fin.raw at NIVEL LUFS (-10). See CADENA.md
#
#   channel     dry, and beside it a wet copy through its insert; the two add up
#   strip       its filter, its compressor, its fader; from the same point it is sent to the shared rooms
#   buses       RITMO, BAJO, ARMONIA, FIGURA: each with its own insert. The returns of the rooms come in beside them
#   four bands, that add up in phase, each with its compressor; the glue; the true-peak limiter
#
# Every path from a channel to the bands goes through the same number of loops, so nothing arrives late. dB, from outside or obras/NAME/mesa.env:
# faders BOMBO CAJA CHAPA MANOS BAJO TECLAS CUERDAS FIGURA EFECTOS ECODB LEJOS; how much of each insert is heard I_BOMBO ... I_EFECTOS; bands GRAVE MEDIOB MEDIOA AGUDO;
# rooms LARGA CORTA; KIT all the drums, SALA how much room there is. EQ: the graphic equalizer of the whole, ten octaves from 31 Hz; mira.py says what it lacks. PLANA=1: no compressors. SUELTOS=1: no mix, each channel apart
set -eu
o=$1; export LADSPA_PATH="${LADSPA_PATH:-/usr/lib/ladspa}"; F=-f:f32_le,2,48000; nivel=${NIVEL:--10}; sala=${SALA:-0.35}; R='-f f32le -ar 48000 -ac 2'
# with UN_COMPRESOR=1 only the one at the end of the desk works (fifth word "fin"): the whole mix together, nothing by channel, bus or band
comp() { [ -n "${PLANA:-}" ] || { [ -n "${UN_COMPRESOR:-}" ] && [ "${5:-}" != fin ]; } || python3 plug.py 5002091 "Attack threshold (G)=$1dB" "Ratio=$2" "Attack time (ms)=$3" "Release time (ms)=$4" "Knee (G)=-6dB" "Sidechain mode=1" "Sidechain reactivity (ms)=20"; }
lufs() { ffmpeg -nostdin -hide_banner "$@" -f null - 2>&1 | gawk '/^ +I:/ { i = $2 } END { print i }'; }
mas() { gawk -v a="$1" -v b="$2" -v c="${3:-0}" 'BEGIN { print a + b + c }'; }
junto() { z=; k=0; for x; do z="$z $R -i $o.$x.raw"; k=$((k + 1)); done; lufs $z -filter_complex "amix=inputs=$k:normalize=0,ebur128"; }
# the same loudness before they meet, by families, so that inside each one the balance of who plays stays
y=$(junto bajo teclas | gawk '{ print -20 - $1 }'); k=$(junto bombo caja chapa manos | gawk -v k="${KIT:-0}" '{ print -20 - $1 + k }'); g=$(junto figura cuerdas | gawk '{ print -22 - $1 }')
e=$(junto efectos | gawk '{ print $1 < -65 ? 0 : -25 - $1 }'); r=$(gawk -v s="$sala" 'BEGIN { print 20 * log(s / .35) / log(10) }')
C=; B21=; B22=; B23=; B24=; B31=; B32=
# canal NAME LOOP GAIN BUS WET "insert" "filter and compressor" FADER LONG SHORT: LONG and SHORT, dB to each room; - is nothing
# (ecasound takes effects for one chain at a time, and wants each loop named once for all the chains that read it, and once for all that write it)
canal() {
	[ -z "${SUELTOS:-}" ] || { ecasound -q -z:nodb -z:mixmode,sum -b:1024 -a:s,m $F -i:"$o.$1.raw" -a:s -eadb:$3 -a:m -eadb:$3 $6 -eadb:$5 -a:s,m $F -o:loop,2 -a:x -i:loop,2 $7 -eadb:$8 $F -o:"$o.$1.solo.raw" > "work/solo.$1.log" 2>&1 & return 0; }
	v=$1; [ "$9" = - ] || v=$v,$1_larga; [ "${10}" = - ] || v=$v,$1_corta
	C="$C -a:$1_seco,$1_moja $F -i:$(de $1) -a:$1_seco -eadb:$3 -a:$1_moja -eadb:$3 $6 -eadb:$5 -a:$1_seco,$1_moja $F -o:loop,$2 -a:$v -i:loop,$2 -a:$1 $7 -eadb:$8"
	eval "B$4=\"\${B$4:+\$B$4,}$1\""
	[ "$9" = - ] || { C="$C -a:$1_larga $7 -eadb:$(mas "$8" "$9")"; B31="${B31:+$B31,}$1_larga"; }
	[ "${10}" = - ] || { C="$C -a:$1_corta $7 -eadb:$(mas "$8" "${10}")"; B32="${B32:+$B32,}$1_corta"; }
}
# The kick moves the others: a compressor on each one that listens to the kick and not to itself. While it sounds they step back, and they come in again
# before the next. bomba NAME RATIO RELEASE: how much each one yields. Without a kick nothing happens. BOMBEO=0 takes it off
bomba() { python3 - "$o" "$1" <<'P'
import sys,array
o,n=sys.argv[1:]; x,k=(array.array('f',open(f'{o}.{f}.raw','rb').read()) for f in(n,'bombo')); L=len(x)//2; k.extend([0.]*(2*L-len(k))); y=array.array('f',bytes(16*L))
y[0::4]=x[0::2]; y[1::4]=x[1::2]; y[2::4]=k[0:2*L:2]; y[3::4]=k[1:2*L:2]; y.tofile(open(f'{o}.{n}.cuatro.raw','wb'))
P
	rm -f "$o.$1.sc.raw"; ecasound -q -z:nodb -b:1024 -f:f32_le,4,48000 -i:"$o.$1.cuatro.raw" $(python3 plug.py 5002095 "Attack threshold (G)=${u}dB" "Ratio=$2" "Attack time (ms)=4" "Release time (ms)=$3" "Knee (G)=-6dB" "Sidechain mode=1" "Sidechain type=2" "Sidechain reactivity (ms)=8") -f:f32_le,2,48000 -o:"$o.$1.sc.raw" > "work/bomba.$1.log" 2>&1; rm -f "$o.$1.cuatro.raw"; }
de() { [ -s "$o.$1.sc.raw" ] && echo "$o.$1.sc.raw" || echo "$o.$1.raw"; }
rm -f "$o".*.sc.raw; u=$(lufs $R -i "$o.bombo.raw" -af ebur128 | gawk '{ print $1 - 2 }') # the threshold follows the loudness of the kick
if [ "${BOMBEO:-1}" != 0 ]; then bomba bajo 3 130 & bomba teclas 2 190 & bomba cuerdas 2 220 & bomba figura 1.5 120 & wait; fi
#      channel loop gain bus  wet                 insert                                                  filter and compressor              fader             long short
canal bombo    11 "$k" 21 "${I_BOMBO:--16}"   "-efl:900 -el:Saturate,2,9,0.1"                         "-efh:28 $(comp -14 2 20 140)"     "${BOMBO:-0}"    -   -
canal caja     12 "$k" 21 "${I_CAJA:--9}"     "-efh:250 $(comp -34 6 2 70)"                           "-efh:120 $(comp -20 2 8 110)"     "${CAJA:-0}"     -   -15
canal chapa    13 "$k" 21 "${I_CHAPA:--5}"    "-el:PhaserII,0.12,0,0.7,0.6,0.3"                       "-efh:300 $(comp -20 2 8 110)"     "${CHAPA:-0}"    -   -20
canal manos    14 "$k" 21 "${I_MANOS:--5}"    "-el:AutoFilter,1,0,700,0.55,0.6,0.9,0.3,0.5 -eadb:7"           "-efh:110 $(comp -20 2 8 110)"     "${MANOS:-0}"    -22 -11
canal bajo     15 "$y" 22 "${I_BAJO:--15}"    "-efh:180 -efl:2500 -el:Saturate,5,12,0.2"              "-efh:30 $(comp -24 2.5 25 180)"   "${BAJO:-3}"     -   -
canal teclas   16 "$y" 23 "${I_TECLAS:--4}"   "-el:ChorusI,14,3.2,0.21,1,0,0.1"                       "-efh:130 $(comp -26 2 20 250)"    "${TECLAS:-0}"   -5  -
canal cuerdas  17 "$g" 23 "${I_CUERDAS:--4}"  "-el:ChorusI,22,5,0.13,1,0,0.2 -el:PhaserII,0.05,0,0.6,0.7,0.2" "-efh:120 $(comp -26 2 20 250)" "${CUERDAS:-2}" -5 -
canal figura   18 "$g" 24 "${I_FIGURA:--5}"   "-el:AutoFilter,1,0,900,0.5,0.7,0.35,0.12,0.4 -el:Saturate,2,6,0.15 -eadb:12" "-efh:70 $(comp -26 2 12 200)"     "${FIGURA:-3}"   -13 -8
canal efectos  19 "$e" 24 "${I_EFECTOS:--6}"  "-el:PhaserII,0.3,0,0.9,0.9,0.5"                        "-efh:180 $(comp -28 3 8 160)"     "${EFECTOS:--5}" -8  -
[ -z "${SUELTOS:-}" ] || { wait; exit 0; } # each channel in its own file, for dirige.sh
for b in 21 22 23 24 31 32; do eval "C=\"\$C -a:\$B$b -o:loop,$b\""; done
[ -z "${MUESTRA:-}" ] || { echo "$C"; exit; }
ecasound -q -z:nodb -z:mixmode,sum -b:1024 $C \
	-a:eco $F -i:"$o.eco.raw" -eadb:"$(mas "$g" "${ECODB:--4}")" -efh:300 -efl:3800 -el:PhaserII,0.08,0,0.5,0.5,0.2 -o:loop,33 \
	-a:lejos $F -i:"$o.envio.raw" -eadb:"$(mas "$g" "${LEJOS:--7}")" -efh:350 -o:loop,34 \
	-a:RITMO,RITMO_duro -i:loop,21 -a:RITMO $(comp -18 1.6 25 120) -a:RITMO_duro -efh:60 $(comp -36 8 3 90) -eadb:"${DURO:--15}" \
	-a:BAJO -i:loop,22 \
	-a:ARMONIA -i:loop,23 $(comp -24 1.6 30 260) \
	-a:FIGURA -i:loop,24 $(comp -24 1.6 15 200) \
	-a:larga -i:loop,31 -efh:280 -efl:6500 -el:PlateX2,0.6,0.82,0.5,1 -eadb:"$(mas "${LARGA:--2}" "$r")" \
	-a:corta -i:loop,32 -efh:300 -el:PlateX2,0.5,0.4,0.6,1 -eadb:"$(mas "${CORTA:-0}" "$r")" \
	-a:vuelve_eco -i:loop,33 -el:PlateX2,0.6,0.5,0.6,0.25 \
	-a:vuelve_lejos -i:loop,34 -el:PlateX2,0.7,0.86,0.45,1 \
	-a:RITMO,RITMO_duro,BAJO,ARMONIA,FIGURA,larga,corta,vuelve_eco,vuelve_lejos $F -o:loop,1 \
	-a:b1,b2,b3,b4 -i:loop,1 \
	-a:b1 -efl:120 -efl:120 $(comp -22 2 30 160) -eadb:"${GRAVE:-0}" \
	-a:b2 -efh:120 -efh:120 -efl:800 -efl:800 $(comp -26 1.7 25 220) -eadb:"${MEDIOB:-0}" \
	-a:b3 -efh:800 -efh:800 -efl:5000 -efl:5000 $(comp -28 1.6 15 180) -eadb:"${MEDIOA:-1}" \
	-a:b4 -efh:5000 -efh:5000 $(comp -34 1.5 6 110) -eadb:"${AGUDO:-1.5}" \
	-a:b1,b2,b3,b4 $F -o:loop,2 \
	-a:master -i:loop,2 -el:Eq10X2,"${EQ:-0,0,0,0,0,0,0,0,0,0}" $([ -n "${UN_COMPRESOR:-}" ] && comp -22 2.5 25 180 fin || comp -20 2 30 200) $F -o:"$o.mez.raw" > work/mezcla.log 2>&1 || { tail -5 work/mezcla.log >&2; exit 1; }
[ "$(wc -c < "$o.mez.raw")" -gt 1000000 ] || { tail -5 work/mezcla.log >&2; exit 1; }
# the limiter, twice: the second time with what the first one lacked to reach the level
g=$(lufs $R -i "$o.mez.raw" -af ebur128 | gawk -v n="$nivel" '{ print n - $1 }')
for i in 1 2; do
	rm -f "$o.fin.raw"
	ecasound -q -z:nodb -b:1024 $F -i:"$o.mez.raw" $(python3 plug.py 5002123 "Input gain (G)=${g}dB" "Threshold (G)=-1.3dB" "Gain boost=0" "Automatic level regulation=0" "Oversampling=22") -o:"$o.fin.raw" >> work/mezcla.log 2>&1
	g=$(lufs $R -i "$o.fin.raw" -af ebur128 | gawk -v n="$nivel" -v g="$g" '{ print g + n - $1 }')
done
