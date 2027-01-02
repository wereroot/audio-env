# audio-env

Un estudio de sonido entero en la terminal: se escribe música en texto y sale sonido terminado,
con programas libres que se conectan entre sí y sin abrir una sola ventana.

Este proyecto empezó hace unos diez años como
**[lifofernandez/audio-env](https://github.com/lifofernandez/audio-env)**: notas, configuraciones
y scripts para hacer música con JACK, FluidSynth, Yoshimi, midish y ecasound desde una consola.
Este repositorio sale de ahí, y hoy la idea vuelve a estar vigente.

## Por qué ahora

Lo que en 2017 era una preferencia, que todo fuera texto y se manejara con órdenes, hoy
habilita algo que entonces no existía: **un asistente de inteligencia artificial puede trabajar en
este estudio igual que una persona**, porque lee y escribe lo mismo que ella.

- **La música es texto.** Una parte es un árbol YAML de [yml2mid](https://gitlab.com/lf3/yml2mid):
  se lee, se discute, se corrige y se compara entre versiones.
- **La orquesta y la mesa también.** Un instrumento de Yoshimi, un canal o un compresor son un
  renglón. Cambiar el sonido es cambiar un renglón.
- **Se puede medir.** Sonoridad, presión, espectro y silencios salen en números. Quien no oye,
  una máquina, mide; quien oye decide.
- **Se repite.** Con la misma semilla sale la misma música.
- **Corre en una máquina modesta,** sin placa de video ni programas pagos.

Así se hicieron las piezas de `mesa/obras`: una persona pidiendo de palabra ("menos platillo",
"que entre el bajo") y un asistente cambiando texto.

## Por dónde empezar

Hay dos maneras de usarlo. Comparten programas y no dependen una de la otra.

| | Para qué | Cómo |
|---|---|---|
| [`sesion/`](sesion/) | **tocar**: los sintetizadores y la mesa encendidos, esperando notas | `SF2=banco.sf2 sh sesion/iniciar.sh` |
| [`mesa/`](mesa/) | **producir**: de la partitura al archivo terminado, más rápido que el reloj | `cd mesa && make && sh suena.sh menor 120` |

### Un ejemplo chico: una sesión

    SF2=/usr/share/soundfonts/FluidR3_GM.sf2 sh sesion/iniciar.sh

Esa orden hace cinco cosas, en orden:

1. Enciende **JACK**, que es la bornera: todo programa de audio se enchufa ahí.
2. Enciende **FluidSynth**, que toca sonidos grabados, con un par de salidas por canal.
3. Enciende **Yoshimi**, que fabrica sonidos, con un par de salidas por parte.
4. Enciende **ecasound**, que es la mesa, con `confs/mezcla.ecs`.
5. Conecta los 32 cables y avisa si falta alguno.

Sin placa de sonido arranca igual, para probar el cableado. Con placa: `PLACA=hw:0`.
`sh sesion/parar.sh` apaga lo que encendió, y nada más.

### Un ejemplo más largo: una obra

`mesa/obras/menor` está escrita en yml2mid. `suena.sh` la lleva de la partitura al archivo:

    partitura → notas → cómo se toca → quién la toca → un canal por instrumento → mezcla → máster

Cada flecha es un archivo de texto o de sonido que se puede abrir, mirar y rehacer. El mapa
completo, con números, está en [`mesa/CADENA.md`](mesa/CADENA.md).

## Qué hay en cada carpeta

| Carpeta | Qué tiene |
|---|---|
| `sesion/` | encender, conectar y apagar el estudio en vivo |
| `mesa/` | la producción: obras, bancos de sonidos, mezcla |
| `guias/` | lo aprendido de cada programa: [JACK](guias/jack.md), [Yoshimi](guias/yoshimi.md), [FluidSynth](guias/fluidsynth.md), [midish](guias/midish.md), [ecasound](guias/ecasound.md), y los [comandos](guias/comandos.md) originales |
| `confs/`, `extras/` | configuraciones y programas chicos del proyecto original |
| `reaper/` | la plantilla para usarlo con REAPER |
| `reserva/` | lo que se dejó de usar, tal como estaba |

Lo que estaba anotado para investigar, y qué pasó con cada cosa: [`guias/pendientes.md`](guias/pendientes.md).

## Qué hace falta

JACK, ecasound **compilado con JACK**, Yoshimi, FluidSynth, midish, los plugins LADSPA de LSP y
CAPS, ffmpeg, gawk, Python 3 y un compilador de C. Probado en Alpine. Alpine no trae ecasound ni
`jack_connect`: lo primero se compila ([cómo](guias/ecasound.md)) y lo segundo lo
reemplaza `sesion/conecta.c`.

Las grabaciones de instrumentos no están acá: `mesa/README.md` dice cuáles son y de dónde salen.

## Licencia

[BSD de dos cláusulas](LICENSE), igual que yml2mid. Lo que es de otros y viene incluido conserva la suya: `extras/klick`,
`extras/jack_midi_clock`, los archivos de ecasound en `confs/usr/share/ecasound` y los textos de terceros en `extras/` y `reserva/`.
