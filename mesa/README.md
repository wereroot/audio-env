# La mesa

De un árbol escrito en YAML con [yml2mid](https://gitlab.com/lf3/yml2mid) al
sonido terminado, en la terminal: FluidSynth, Yoshimi, JACK, LADSPA y ecasound.
Corre más rápido que el tiempo real: cuatro minutos de música, uno de espera.

```
obras/NOMBRE/escribe.py   los motivos y la forma  ->  un YAML por pista
obra.py                   yml2mid                 ->  notas
toque.py                  cómo se toca: el lugar en el pulso, la frase, el roce
orquesta.py               le da cada nota a quien la toca, según el `programas` del árbol
tiempo.py                 el tempo de todo el conjunto, que sube y baja
armar.py, fuentes/gran.c  la batería y los instrumentos grabados, con FluidSynth
yoshimi.sh, yoshimi.txt   bajo, teclas y ruidos, con Yoshimi por JACK
bancos/                   nuestros bancos, el de Yoshimi y el de FluidSynth
cinta.py                  compases al revés, frenadas, arranques y el envío al eco
rutea.py, bata/rutas.msh  midish reparte la batería por canales
mezcla.sh                 la mesa: insertos, envíos, buses, cuatro bandas y el limitador, en ecasound (CADENA.md)
mira.py                   cómo salió: ecualizador por Fourier, presión y valles, espectrograma
suena.sh                  todo lo anterior, en orden
```

## Usar

Hace falta `ffmpeg`, `gawk`, `python3`, un compilador de C, `ecasound`, `jackd`,
`yoshimi`, `midish`, FluidSynth y ALSA con sus cabeceras, los plugins LADSPA de LSP y de
CAPS, y `yml2mid` con su `.venv`.

```
make
sh suena.sh dias 122
work/toca < work/dias.s16
```

`SEMILLA=7 sh suena.sh dias 122` la cuenta de otra manera: cambian de lugar las
frases, los timbres y los trucos de cinta; la forma, la base y el tema quedan.

Para dejarla sola, sin que se repita: `TOMAS=carpeta sh sola.sh dias 122`. Mientras
suena una vuelta arma la siguiente y las guarda. `sh sola.sh para` la termina.

Las vueltas elegidas están en texto, con sus árboles y todas sus notas, en
`obras/dias/vueltas/`. Una pesa 300 KB, y de ahí sale todo el sonido otra vez.

## Los bancos

El árbol elige el sonido con su número (`programas: [ 20 ]`); `python3
bancos/programas.py` los lista. `make` arma los dos bancos en cada máquina:

- `bancos/fluid.py`: un SoundFont con los nueve instrumentos grabados, cada uno de
  cuatro maneras: normal, `_rapida` (leído al doble), `_lenta` (a la mitad) y `_al_reves`.
- `bancos/yoshimi.py`: once instrumentos de Yoshimi, retocados. El volumen de cada
  uno está en `yoshimi.txt`.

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
