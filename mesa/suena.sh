#!/bin/sh
# suena.sh NAME BPM [ROOM] [KITDB]: a piece of obras/, from the trees to the sound: work/NAME.s16 (stereo, 48000).
# ROOM, 0 to 1, is how much of the hall is heard; KITDB lifts or lowers the drums.
set -eu
cd "$(dirname "$0")"; n=${1:?usage: suena.sh NAME BPM [ROOM] [KITDB]}; bpm=${2:?bpm}; sala=${3:-0.35}; kitdb=${4:-0}; o=work/$n
[ -x work/yoshimi ] && [ -s bata/bata.sf2 ] || { echo "run make first" >&2; exit 1; }
python3 "obras/$n/escribe.py"
python3 obra.py "$n" "$bpm" > "$o.txt"
python3 toque.py "$bpm" < "$o.txt" > "$o.toque"
python3 orquesta.py "$n" "$bpm" < "$o.toque" > "$o.resto"
python3 armar.py "$n" < "$o.resto"
sec=$(gawk '$1 + $2 > m { m = $1 + $2 } END { print int(m) + 4 }' "$o.y" "$o.g" "$o.kit")
# every stem apart, all at the same time: the kick (keys 36 to 38) and the rest of the drums, the bass, the keys and the noises of Yoshimi, the recordings
gawk '$3 >= 36 && $3 <= 38' "$o.kit" | work/gran bata/bata.sf2 "$o.bombo.raw" > work/gran.log 2>&1 &
gawk '$3 < 36 || $3 > 38' "$o.kit" | work/gran bata/bata.sf2 "$o.bata.raw" > work/gran.log 2>&1 &
gawk '$5 == 1' "$o.y" | sh yoshimi.sh "$sec" > "$o.bajo.raw" &
gawk '$5 == 2 || $5 == 3' "$o.y" | sh yoshimi.sh "$sec" > "$o.teclas.raw" &
gawk '$5 > 3' "$o.y" | sh yoshimi.sh "$sec" > "$o.efectos.raw" &
python3 grabaciones.py > work/grabaciones.txt
work/grabados work/grabaciones.txt "$o.g" "$o.grabados.raw" "$o.sala.raw" > "$o.afina" &
wait
for x in bombo bata bajo teclas efectos grabados; do [ -s "$o.$x.raw" ] || { echo "no sound in $x" >&2; exit 1; }; done
python3 cinta.py "$n" "$bpm"
ECO=$(gawk -v b="$bpm" 'BEGIN { print 45000 / b }') KIT=$kitdb SALA=$sala sh mezcla.sh "$o"
ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 2 -i "$o.fin.raw" -ar 48000 -ac 2 -f s16le "$o.s16" -c:a flac -sample_fmt s32 -bits_per_raw_sample 24 "$o.flac"
echo "$o.s16: $(($(wc -c < "$o.s16") / 192000)) s"
