# Lo que estaba anotado para investigar

La lista viene del `README` y del `TODO` originales. Acá dice qué pasó con cada cosa.

## Hecho

| Pendiente | Cómo quedó |
|---|---|
| Un Makefile | `mesa/Makefile` arma programas y bancos. No instala paquetes: la lista está en el README |
| Canales separados para la batería | midish, FluidSynth y ecasound: bombo, caja, chapa y manos |
| Yoshimi con una salida por instrumento | `destination part`: [yoshimi.md](yoshimi.md) |
| midish con Yoshimi | `yoshimi -a`, o midish por tuberías. La primera no se probó acá: faltaba el secuenciador de ALSA |
| Un repartidor MIDI (amidmap, qmidiroute, mididings) | alcanzó con midish: [midish.md](midish.md) |
| Arpegiadores (arpage, qmidiarp) | no hicieron falta: el arpegio se escribe en yml2mid |
| Reverb y efectos en ecasound | LADSPA, con CAPS y LSP: [ecasound.md](ecasound.md) |

## Corregido

| Archivo | Qué tenía |
|---|---|
| `stop.sh` | le faltaba el `!` de la primera línea, y apagaba por nombre programas ajenos. Ahora `sesion/parar.sh` |
| `init.sh` | dos lecturas de opciones que se pisaban, y mucho comentado. Ahora `sesion/iniciar.sh` |
| `conectar-eca.sh`, `audio-connect.sh` | un renglón por cable. Ahora la tabla sale de `sesion/cables.sh` |
| `confs/mezcla.ecs` | pedía seis grabaciones que solo estaban en una máquina. Quedaron como ejemplo, comentadas |

Los originales están en `reserva/2020/`.

## Sin probar

AMS, Bristol, amsynth, liquidsfz, jackctlmmc, gjacktransport, el MIDI por la red (qmidinet) y la placa
FireWire. `klick`, `jack_midi_clock` y la plantilla de REAPER quedaron como estaban, sin probar.
