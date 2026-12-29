#!/bin/sh
# yoshimi.sh SECONDS < "time length pitch velocity part" > OUT.raw: the notes on Yoshimi, without a window or a sound card, through a
# JACK server of its own that runs faster than the clock. YOSHIMI is its folder; yoshimi.txt says what sounds in each part
set -eu
cd "$(dirname "$0")"; s=$1; Y=${YOSHIMI:-/usr}; W=$(mktemp -d); export JACK_DEFAULT_SERVER=mesa$$ JACK_NO_AUDIO_RESERVATION=1
cat > "$W/notas"; mkfifo "$W/orden"; mkdir "$W/casa"
jackd -r -n "$JACK_DEFAULT_SERVER" -d dummy -r 48000 -p 512 -w "${ESPERA:-2000}" > "$W/jack.log" 2>&1 & j=$!
# the server is there when it answers
i=0; until jack_lsp > /dev/null 2>&1 || [ $i -ge 40 ]; do i=$((i + 1)); sleep .25; done
HOME=$W/casa "$Y/bin/yoshimi" -i -C -J -j < "$W/orden" > "$W/yoshimi.log" 2>&1 & y=$!
exec 7> "$W/orden"; trap 'echo "exit force" >&7 || :; exec 7>&-; sleep 1; kill $y $j 2> /dev/null || :; for l in jack yoshimi; do cp "$W/$l.log" "work/$l.$$.log" || :; done; rm -rf "$W"' EXIT
sleep 3
grep '^[1-9]' yoshimi.txt | while read -r p v f; do printf '/\ns p %s on\n/\ns p %s ch %s\n/\ns p %s\nload inst %s\n/\ns p %s vol %s\n/\n' "$p" "$p" "$p" "$p" "$Y/share/yoshimi/banks/$f" "$p" "$v"; done > "$W/carga"
while read -r l; do echo "$l" >&7; sleep .05; done < "$W/carga"
sleep 2
work/yoshimi "$s" < "$W/notas"
