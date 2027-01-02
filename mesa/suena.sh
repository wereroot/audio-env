#!/bin/sh
# suena.sh NAME BPM [ROOM] [KITDB]: a piece of obras/, from the trees to the sound: work/NAME.s16 (stereo, 48000).
# ROOM, 0 to 1, is how much of the hall is heard; KITDB lifts or lowers the drums.
set -eu
rm -f "work/${1:-}.flac"
cd "$(dirname "$0")"; n=${1:?usage: suena.sh NAME BPM [ROOM] [KITDB]}; bpm=${2:?bpm}; sala=${3:-0.35}; kitdb=${4:-0}; o=work/$n
[ ! -f "obras/$n/mesa.env" ] || { set -a; . "obras/$n/mesa.env"; set +a; } # the sounds and the levels of the desk for this piece
export BANCO="${BANCO:-estudio}"; bata=bata/bata-$BANCO.sf2
[ -x work/yoshimi ] && [ -s "$bata" ] && [ -s bancos/mesa.sf2 ] && [ -d "bancos/yoshimi-$BANCO" ] || { echo "run make first" >&2; exit 1; }
python3 "obras/$n/escribe.py"
python3 obra.py "$n" "$bpm" "${SEMILLA:-20}" > "$o.txt"
python3 toque.py "$bpm" < "$o.txt" > "$o.toque"
# no snare, clap, wood or hat above velocity 80; obras/NAME/balance ("pitch factor" by line) sets back one stroke
b="obras/$n/balance"; [ -s "$b" ] || b=/dev/null
gawk -v b="$b" 'BEGIN { while ((getline x < b) > 0) { split(x, a, " "); k[a[1]] = a[2] } } $5 ~ /^p_/ && ($3 in k) { $4 = int($4 * k[$3]) } ($5 == "p_caja" || $5 == "p_chapa") && $4 > 80 { $4 = 80 } { print }' "$o.toque" > "$o.toque.n" && mv "$o.toque.n" "$o.toque"
python3 orquesta.py "$n" "$bpm" < "$o.toque" > "$o.resto"
# the hand on the filter of the 303 (`acida`, 16 in the bank baile): controller 74 opens over 32 bars, and shakes a little inside every eight
[ "$BANCO" != baile ] || { gawk -v b="$bpm" '$5 == 16 { hay = 1 } { print; if ($1 > m) m = $1 } END { if (!hay) exit; w = 240 / b; print "0.1 -1 71 104 16"; for (t = .2; t < m; t += w / 8) { x = t / w; print t, -1, 74, int(62 + 46 * (.5 - .5 * cos(6.2832 * x / 32)) + 11 * sin(6.2832 * x / 8) + 5 * sin(6.2832 * x / 1.5)), 16 } }' "$o.y" > "$o.y.n" && mv "$o.y.n" "$o.y"; }
python3 armar.py "$n" < "$o.resto"
sec=$(gawk '$1 + $2 > m { m = $1 + $2 } END { print int(m) + 4 }' "$o.y" "$o.g" "$o.c" "$o.kit")
# every channel of the desk apart, all at the same time: the kick, the snare, the metal and the hands, the bass, the keys and the noises of Yoshimi, the figure in front, the bows
g() { work/gran "$1" "$o.$2.raw" > "work/gran.$2.log" 2>&1; }
rm -f "$o".*.raw # an old channel is never taken for a new one
python3 rutea.py "$o" # midish shares out the drums: bata/rutas.msh
for x in bombo caja chapa manos; do g "$bata" $x < "$o.kit.$x" & done
# each sound of Yoshimi says its channel in yoshimi.BANCO.txt; nobody is called to play nothing. The figure is of Yoshimi or a recorded one
toca() { gawk -v c="$1" 'NR == FNR { if ($4 == c) s[$1]; next } $5 in s' "yoshimi.$BANCO.txt" "$o.y" > "$o.$1.en"; grep -qv ' -1 ' "$o.$1.en" || return 0; sh yoshimi.sh "$sec" < "$o.$1.en" > "$o.$1.raw"; }
toca bajo &
toca teclas &
toca efectos &
if [ -s "$o.g" ]; then g bancos/mesa.sf2 figura < "$o.g"; else toca figura; fi &
g bancos/mesa.sf2 cuerdas < "$o.c" &
wait
for x in bajo teclas efectos figura bombo caja chapa manos cuerdas; do [ -s "$o.$x.raw" ] || case $x in bombo) echo "no sound in $x" >&2; exit 1;; *) head -c "$((sec * 384000))" /dev/zero > "$o.$x.raw";; esac; done
# no channel may burst: a second well above its own median stops the piece before the desk
for x in bajo teclas figura; do python3 estalla.py "$o.$x.raw"; done # not the noises: they are few, apart, and each has a long tail
python3 cinta.py "$n" "$bpm"
KIT=$kitdb SALA=$sala sh mezcla.sh "$o"
[ -z "${SUELTOS:-}" ] || exit 0
ffmpeg -nostdin -v error -y -f f32le -ar 48000 -ac 2 -i "$o.fin.raw" -ar 48000 -ac 2 -f s16le "$o.s16" -c:a flac -sample_fmt s32 -bits_per_raw_sample 24 "$o.flac"
echo "$o.s16: $(($(wc -c < "$o.s16") / 192000)) s"
