# La mesa

De un árbol escrito en YAML con [yml2mid](https://gitlab.com/lf3/yml2mid) al
sonido terminado, en la terminal: FluidSynth, Yoshimi, JACK, LADSPA y ecasound.
Corre más rápido que el tiempo real: cuatro minutos de música, uno de espera.

```
obras/NOMBRE/escribe.py   los motivos y la forma  ->  un YAML por pista
obra.py                   yml2mid                 ->  notas
toque.py                  cómo se toca: el lugar en el pulso, la frase, el roce
orquesta.py               quién toca cada sección (obras/NOMBRE/reparto.py)
tiempo.py                 el tempo de todo el conjunto, que sube y baja
armar.py, fuentes/gran.c  la batería, con FluidSynth y el banco de bata/
yoshimi.sh, yoshimi.txt   bajo, teclas y ruidos, con Yoshimi por JACK
fuentes/grabados.c        los instrumentos grabados, también al revés
cinta.py                  compases al revés, frenadas, arranques y el envío al eco
mezcla.sh                 seis stems, ecos, cuatro bandas y el limitador, en ecasound (CADENA.md)
suena.sh                  todo lo anterior, en orden
```

## Usar

Hace falta `ffmpeg`, `gawk`, `python3`, un compilador de C, `ecasound`, `jackd`,
`yoshimi`, FluidSynth y ALSA con sus cabeceras, los plugins LADSPA de LSP y de
CAPS, y `yml2mid` con su `.venv`.

```
make
sh suena.sh dias 122
work/toca < work/dias.s16
```

| Variable | Qué es | Si no está |
|---|---|---|
| `YML2MID` | la carpeta de yml2mid | `~/yml2mid` |
| `YOSHIMI` | dónde está instalado Yoshimi | `/usr` |
| `MUESTRAS` | la carpeta de las grabaciones | `~/samples` |
| `LADSPA_PATH` | la carpeta de los plugins | `/usr/lib/ladspa` |
| `NIVEL` | la sonoridad final, en LUFS | `-10` |

## Las grabaciones no están acá

- `vsco2/`: [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE), CC0.
- `tr909/` y `maquinas/`: golpes de TR-909, TR-808, LinnDrum y otras, que no son
  nuestros para repartir. `bata/kit.txt` dice cuál va en cada tecla.

## Cómo está pensada

- **Tocar suave y levantar después.** Ninguna nota pasa de 49 de velocity; la
  presión la devuelven el nivel y los compresores.
- **La sección manda sobre el motivo.** Todas las pistas tienen el mismo árbol. Cada
  ocho compases entra algo y sale algo.
- **Pregunta, silencio, respuesta.** Pregunta un instrumento y contesta otro.
- **Se separan y se juntan.** En los arcos, unas pistas se apuran y otras se frenan
  apenas, nota por nota, y vuelven a caer juntas. El bombo y el bajo no se mueven.
- **El bombo y el bajo afinados.** El bombo suena cerca de sol sostenido: las
  pistas con altura de `dias` bajan un semitono para no chocar con él.
