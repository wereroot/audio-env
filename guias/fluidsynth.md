# FluidSynth

FluidSynth toca instrumentos grabados, guardados en un SoundFont (`.sf2`).

## Una salida por canal

    fluidsynth -i -s -a jack -m alsa_seq -r 48000 -o audio.jack.multi=yes \
      -o synth.audio-groups=16 -o synth.audio-channels=16 banco.sf2

Da `fluidsynth:l_00` y `r_00` para el canal 1, `l_01` y `r_01` para el 2, y así. `-m jack` recibe el
MIDI por JACK cuando la máquina no tiene el secuenciador de ALSA.

`-i` lo deja sin consola y `-s` abre una por red (`shell.port`), para darle órdenes mientras suena.
Esa consola no pide clave: que no quede a la vista de otras máquinas.

## Un canal para cada golpe

Era lo primero de la lista de pendientes: bombo, caja, platillos y percusión por separado. Está
hecho: midish reparte la batería por canales ([guía](midish.md)) y cada canal sale por su par.

## Bancos hechos con un script

- `mesa/bata/banco.py` arma un SoundFont de batería con golpes sueltos, uno por tecla, según `mesa/bata/kit.BANCO.txt`.
  El segundo número dice quién calla a quién: el platillo cerrado corta al abierto.
- `mesa/bancos/fluid.py` arma otro con instrumentos afinados.

Los golpes no están en el repositorio: hay que poner los propios.

## Sin tiempo real

`mesa/fuentes/gran.c` usa FluidSynth como biblioteca y escribe el sonido en un archivo, sin JACK.
