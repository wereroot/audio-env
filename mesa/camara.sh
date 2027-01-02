#!/bin/sh
# camara.sh NAME BPM: a piece for piano and chamber players (obras/viena 120), by FluidSynth. No desk of bands nor compressor: written music keeps its dynamics.
# PIANO: the SoundFont of the piano (Salamander, from freepats.zenvoid.org). SALA how much hall; NIVEL in LUFS (-17)
set -eu
cd "$(dirname "$0")"; n=${1:?usage: camara.sh NAME BPM}; b=${2:?bpm}; o=work/$n; F=-f:f32_le,2,48000; export LADSPA_PATH="${LADSPA_PATH:-/usr/lib/ladspa}"
PIANO=${PIANO:-$(ls "${MUESTRAS:-$HOME/samples}"/salamander/*.sf2 "${MUESTRAS:-$HOME/samples}"/salamander/*/*/*.sf2 2> /dev/null | head -n 1)}; [ -s "$PIANO" ] || { echo "PIANO: no SoundFont" >&2; exit 1; }
mide() { ffmpeg -nostdin -hide_banner -f f32le -ar 48000 -ac 2 -i "$1" -af ebur128 -f null - 2>&1 | gawk '/^ +I:/ { i = $2 } END { print i }'; }
resta() { gawk -v a="$1" -v b="$2" 'BEGIN { print a - b }'; }
python3 "obras/$n/escribe.py"; python3 obra.py "$n" "$b" "${SEMILLA:-0}" > "$o.txt"; python3 camara.py "$n" < "$o.txt"
work/gran "$PIANO" "$o.p.raw" < "$o.piano" > /dev/null 2>&1 & work/gran bancos/mesa.sf2 "$o.c.raw" < "$o.cam" > /dev/null 2>&1 & wait
ecasound -q -z:nodb -z:mixmode,sum -b:1024 $F -a:p -i:"$o.p.raw" -eadb:"$(resta -24 "$(mide "$o.p.raw")")" -a:c -i:"$o.c.raw" -efh:40 -eadb:"$(resta -24.5 "$(mide "$o.c.raw")")" \
	-a:p,c -o:loop,1 -a:sala -i:loop,1 -efh:26 -el:PlateX2,0.5,0.7,0.5,"${SALA:-0.3}" -o:"$o.mez.raw" > work/camara.log 2>&1
ecasound -q -z:nodb -b:1024 $F -i:"$o.mez.raw" $(python3 plug.py 5002123 "Input gain (G)=$(resta "${NIVEL:--17}" "$(mide "$o.mez.raw")")dB" "Threshold (G)=-1.3dB" "Gain boost=0" "Automatic level regulation=0" "Oversampling=22") -o:"$o.fin.raw" >> work/camara.log 2>&1
ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 2 -i "$o.fin.raw" -f s16le "$o.s16" -c:a flac "$o.flac"; echo "$o.s16: $(($(wc -c < "$o.s16") / 192000)) s, $(mide "$o.fin.raw") LUFS"
