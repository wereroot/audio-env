#!/bin/sh
# iniciar.sh: the whole studio in the terminal. JACK, FluidSynth with a pair of outputs for each channel, Yoshimi with a pair for each part,
# the desk in ecasound and the cables. MIDI=alsa: both listen to the ALSA sequencer, where midish, keyboards and aplaymidi are (aconnect). MIDI=jack:
# both listen to JACK (fluidsynth:midi_00, yoshimi:midi in). By itself it takes ALSA when the machine has /dev/snd/seq
#   PLACA=hw:0 sh sesion/iniciar.sh     with a sound card (aplay -l says which)
#   sh sesion/iniciar.sh                without one: driver dummy, to try the wiring
# SF2: the SoundFont. YOSHIMI_PATCH: an .xmz to load. YOSHI: how many parts of Yoshimi have outputs of their own (6). BUFFER 256, RATE 48000
# REAPER=1: no ecasound, the cables go to REAPER, which has to be open. parar.sh stops all this and nothing else
set -u; [ -n "${MIDI:-}" ] || { [ -e /dev/snd/seq ] && MIDI=alsa || MIDI=jack; }
case $MIDI in alsa) FM="alsa_seq -o midi.alsa_seq.id=fluidsynth" YM=-a ;; *) FM="jack -o midi.jack.id=fluidsynth" YM=-j ;; esac
cd "$(dirname "$0")/.." || exit 1; W=$PWD/sesion/work; mkdir -p "$W"; R=${RATE:-48000}; B=${BUFFER:-256}; export YOSHI="${YOSHI:-6}" JACK_NO_AUDIO_RESERVATION=1
[ ! -s "$W/pids" ] || { echo "there is a session already: sh sesion/parar.sh" >&2; exit 1; }
[ -x "$W/conecta" ] || ${CC:-cc} -O2 -o "$W/conecta" sesion/conecta.c -ljack || exit 1
nota() { echo "$2 $1" >> "$W/pids"; echo "$1: $W/$1.log"; }
falla() { echo "$1 did not start:" >&2; tail -n 5 "$W/$1.log" >&2; sh sesion/parar.sh; exit 1; }
hay() { i=0; until "$W/conecta" 2> /dev/null | grep -q "$1"; do i=$((i + 1)); [ $i -lt 40 ] || return 1; sleep .25; done; }

# the options of the driver go stuck to their value: with a space, jackd on Alpine (musl) mixes them up, and 256 becomes 8192 frames, 170 ms
if [ -n "${PLACA:-}" ]; then jackd -R -d alsa -d"$PLACA" -r"$R" -p"$B" -n3 > "$W/jackd.log" 2>&1 &
else jackd -r -d dummy -r"$R" -p"$B" > "$W/jackd.log" 2>&1 & fi; nota jackd $!; hay system: || falla jackd

if [ -n "${SF2:-}" ]; then
	fluidsynth -i -s -a jack -m $FM -r "$R" -R 0 -C 0 -g 0.5 -o shell.port="${FLUID_PORT:-9800}" -o audio.jack.id=fluidsynth -o audio.jack.multi=yes \
		-o synth.midi-bank-select=gm -o synth.audio-groups=16 -o synth.audio-channels=16 "$SF2" > "$W/fluidsynth.log" 2>&1 < /dev/null &
	nota fluidsynth $!; hay fluidsynth:l_09 || falla fluidsynth
else echo "without SF2 there is no FluidSynth"; export FLUID=0; fi

# Yoshimi takes its orders from a pipe that stays open: echo "set part 1 volume 90" > sesion/work/yoshimi.orden
rm -f "$W/yoshimi.orden"; mkfifo "$W/yoshimi.orden"; sleep 2147483647 > "$W/yoshimi.orden" 2> /dev/null & nota pipe $!
yoshimi -i -C -J $YM -R "$R" -b "$B" ${YOSHIMI_PATCH:+--load="$YOSHIMI_PATCH"} < "$W/yoshimi.orden" > "$W/yoshimi.log" 2>&1 & nota yoshimi $!; hay yoshimi:left || falla yoshimi
# an output pair is born only when its part is told to use it; that is why track_2 and the rest were never there
sleep 1; p=1; while [ "$p" -le "$YOSHI" ]; do printf '/\nset part %s on\n/\nset part %s channel %s\n/\nset part %s destination part\n' "$p" "$p" "$p" "$p"; p=$((p + 1)); done | while read -r l; do echo "$l"; sleep .05; done > "$W/yoshimi.orden"

if [ -z "${REAPER:-}" ]; then
	ecasound -q -b:"$B" -f:f32_le,2,"$R" -s:confs/mezcla.ecs > "$W/ecasound.log" 2>&1 < /dev/null & nota ecasound $!; hay ECA_mix:yoshi_1_1 || falla ecasound
	sh sesion/cables.sh ecasound | "$W/conecta" -
else sh sesion/cables.sh reaper | "$W/conecta" -; fi
echo "ready. Cables: sesion/work/conecta   MIDI by $MIDI   stop: sh sesion/parar.sh"
