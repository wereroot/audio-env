#!/bin/sh
# cables.sh ecasound|reaper: the table of cables, for `conecta -`. Before they were two scripts with a line for each cable (reserva/2020)
# FLUID and YOSHI say how many stereo pairs of each
case ${1:-ecasound} in
ecasound) awk -v f="${FLUID:-10}" -v y="${YOSHI:-6}" 'BEGIN {
	for (i = 1; i <= f; i++) { printf "fluidsynth:l_%02d ECA_mix:fluid_%d_1\nfluidsynth:r_%02d ECA_mix:fluid_%d_2\n", i - 1, i, i - 1, i }
	for (i = 1; i <= y; i++) { printf "yoshimi:track_%d_l ECA_mix:yoshi_%d_1\nyoshimi:track_%d_r ECA_mix:yoshi_%d_2\n", i, i, i, i } }' ;;
reaper) awk -v f="${FLUID:-12}" -v y="${YOSHI:-4}" 'BEGIN { for (i = 1; i <= 4; i++) printf "REAPER:out%d system:playback_%d\n", i, i
	for (i = 1; i <= f; i++) { printf "fluidsynth:l_%02d REAPER:in%d\nfluidsynth:r_%02d REAPER:in%d\n", i - 1, 2 * i - 1, i - 1, 2 * i }
	for (i = 1; i <= y; i++) { printf "yoshimi:track_%d_l REAPER:in%d\nyoshimi:track_%d_r REAPER:in%d\n", i, 2 * (f + i) - 1, i, 2 * (f + i) } }'
	echo '"REAPER:MIDI Output 7" "yoshimi:midi in"' ;;
*) echo "cables.sh ecasound|reaper" >&2; exit 1 ;;
esac
