#!/bin/sh
# suena.sh NAME BPM [ROOM] [KITDB]: a piece of obras/, from the trees to the sound: work/NAME.s16 (stereo, 48000).
# ROOM, 0 to 1, is how much of the hall is heard; KITDB lifts or lowers the drums.
set -eu
rm -f "work/${1:-}.flac"
cd "$(dirname "$0")"; n=${1:?usage: suena.sh NAME BPM [ROOM] [KITDB]}; bpm=${2:?bpm}; sala=${3:-0.35}; kitdb=${4:-0}; o=work/$n
[ ! -f "obras/$n/mesa.env" ] || { set -a; . "obras/$n/mesa.env"; set +a; } # the levels of the desk for this piece
[ -x work/yoshimi ] && [ -s bata/bata.sf2 ] && [ -s bancos/mesa.sf2 ] && [ -d bancos/yoshimi ] || { echo "run make first" >&2; exit 1; }
python3 "obras/$n/escribe.py"
python3 obra.py "$n" "$bpm" "${SEMILLA:-20}" > "$o.txt"
python3 toque.py "$bpm" < "$o.txt" > "$o.toque"
python3 orquesta.py "$n" "$bpm" < "$o.toque" > "$o.resto"
python3 armar.py "$n" < "$o.resto"
sec=$(gawk '$1 + $2 > m { m = $1 + $2 } END { print int(m) + 4 }' "$o.y" "$o.g" "$o.c" "$o.kit")
# every channel of the desk apart, all at the same time: the kick, the snare, the metal and the hands, the bass, the keys and the noises of Yoshimi, the figure in front, the bows
g() { work/gran "$1" "$o.$2.raw" > "work/gran.$2.log" 2>&1; }
rm -f "$o".*.raw # an old channel is never taken for a new one
python3 rutea.py "$o" # midish shares out the drums: bata/rutas.msh
for x in bombo caja chapa manos; do g bata/bata.sf2 $x < "$o.kit.$x" & done
gawk '$5 == 1' "$o.y" | sh yoshimi.sh "$sec" > "$o.bajo.raw" &
gawk '$5 == 2 || $5 == 3' "$o.y" | sh yoshimi.sh "$sec" > "$o.teclas.raw" &
gawk '$5 > 3' "$o.y" | sh yoshimi.sh "$sec" > "$o.efectos.raw" &
g bancos/mesa.sf2 figura < "$o.g" &
g bancos/mesa.sf2 cuerdas < "$o.c" &
wait
for x in bajo teclas efectos figura bombo caja chapa manos cuerdas; do [ -s "$o.$x.raw" ] || case $x in bajo|teclas|figura|bombo) echo "no sound in $x" >&2; exit 1;; *) head -c "$((sec * 384000))" /dev/zero > "$o.$x.raw";; esac; done
python3 cinta.py "$n" "$bpm"
KIT=$kitdb SALA=$sala sh mezcla.sh "$o"
[ -z "${SUELTOS:-}" ] || exit 0
ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 2 -i "$o.fin.raw" -ar 48000 -ac 2 -f s16le "$o.s16" -c:a flac -sample_fmt s32 -bits_per_raw_sample 24 "$o.flac"
echo "$o.s16: $(($(wc -c < "$o.s16") / 192000)) s"
