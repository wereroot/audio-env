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
yoshimi.sh                bajo, teclas y ruidos, con Yoshimi por JACK; yoshimi.BANCO.txt: volumen y canal de cada uno
calibra.py, estalla.py    empareja el volumen de los sonidos de Yoshimi; frena la pieza si un filtro estalla
camara.sh, camara.py      música escrita para piano e instrumentos, sin batería ni compresor
set/                      un set que no termina: hace piezas y las encadena al pulso
en-vivo/                  la mesa, midish y los sonidos de una sesión en vivo, para leer
bancos/                   nuestros bancos, el de Yoshimi y el de FluidSynth
cinta.py                  compases al revés, frenadas, arranques y el envío al eco
rutea.py, bata/rutas.msh  midish reparte la batería por canales
mezcla.sh                 la mesa: insertos, envíos, buses, cuatro bandas y el limitador, en ecasound (CADENA.md)
mira.py                   cómo salió: ecualizador por Fourier, presión y valles, espectrograma
suena.sh                  todo lo anterior, en orden
canta.sh, fuentes/canta.c la voz en vivo arriba de un tema: delay, reverb y tono; perillas en voz.txt
director.sh, dirige.sh    los músicos de `dirige` sueltos y en lazo: entran y salen en vivo, al compás
oreja.py                  pasa la voz a texto, acá en la máquina, y obedece: "entra el bajo", "sale el bombo"
voz.py, saca.py           corta las palabras de una grabación; saca las notas y el ritmo de algo cantado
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

## Las obras

| Obra | Qué es | Banco |
|---|---|---|
| `menor` 120 | cuatro acordes menores, tranquila, con groove | estudio |
| `dias` 122 | la primera: pregunta, silencio y respuesta | estudio |
| `brindis` 113 | para bailar, tempo firme | estudio |
| `dirige` 120 | músicos sueltos, para dirigir en vivo | estudio |
| `chiringuito` 108, `troncos` 113, `cencerro` 118, `palmera` 120, `nuevaola` 122 | cinco estilos de baile sobre la misma forma, `obras/comun.py` | baile |
| `mecha` 128 | rápida, con un bajo ácido | baile |
| `nube` 116 | ambiente con pulso, muy despacio en los acordes | baile |
| `viena` 120 | atonal, para piano y cámara: `sh camara.sh viena 120` | grabados |

El banco lo dice `mesa.env` de cada obra. Las variables de ese archivo mueven también los niveles de la mesa.
Un archivo `balance` en la carpeta de la obra, con renglones `tecla factor`, echa atrás un golpe de la batería.

Las vueltas elegidas están en texto, con sus árboles y todas sus notas, en
`obras/dias/vueltas/`. Una pesa 300 KB, y de ahí sale todo el sonido otra vez.

## Los bancos

El árbol elige el sonido con su número (`programas: [ 20 ]`); `python3
bancos/programas.py` los lista. `make` arma los bancos en cada máquina:

- `bancos/fluid.py`: un SoundFont con los nueve instrumentos grabados, cada uno de
  cuatro maneras: normal, `_rapida` (leído al doble), `_lenta` (a la mitad) y `_al_reves`.
- `bancos/yoshimi.py`: dos bancos de Yoshimi, `estudio` (once instrumentos) y `baile` (dieciséis),
  retocados. `yoshimi.BANCO.txt` dice el volumen de cada uno y a qué canal de la mesa va.

| Variable | Qué es | Si no está |
|---|---|---|
| `YML2MID` | la carpeta de yml2mid | `~/yml2mid` |
| `YOSHIMI` | dónde está instalado Yoshimi | `/usr` |
| `MUESTRAS` | la carpeta de las grabaciones | `~/samples` |
| `LADSPA_PATH` | la carpeta de los plugins | `/usr/lib/ladspa` |
| `BANCO` | qué bancos usar: `estudio` o `baile` | lo que diga la obra, o `estudio` |
| `PIANO` | el SoundFont de piano de `camara.sh` | el de Salamander en `MUESTRAS` |
| `UN_COMPRESOR=1` | un solo compresor, al final de la mesa | no |
| `DERECHO=1` | semicorcheas derechas, sin swing | no |
| `NIVEL` | la sonoridad final, en LUFS | `-10` |

## Las grabaciones no están acá

- `salamander/`: [Salamander Grand Piano](https://freepats.zenvoid.org/Piano/acoustic-grand-piano.html), para `camara.sh`.
- `vsco2/`: [VSCO 2 Community Edition](https://github.com/sgossner/VSCO-2-CE), CC0.
- `tr909/` y `maquinas/`: golpes de TR-909, TR-808, LinnDrum y otras, que no son
  nuestros para repartir. `bata/kit.BANCO.txt` dice cuál va en cada tecla.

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

## Dirigir en vivo

```
make && sh director.sh 120                 # prepara a los músicos; 116 y 124 para mover el tempo
VOZ_EN=carpeta COPIA=toma.s16 sh dirige.sh va &
echo 'bombo 1' >> work/dir/orden           # entra al compás siguiente; 0 sale, +3 sube, "todo 1", "solo bajo", "tempo 124"
python3 oreja.py MODELO_DE_WHISPER         # opcional: las órdenes, por el micrófono
sh dirige.sh para
```

De la boca al oído pasan unos 13 ms. Una orden hablada tarda entre 5 y 10 segundos en entenderse, así que
para algo exacto conviene escribirla. Pedir por el micrófono es un juego, no el centro del proyecto.
