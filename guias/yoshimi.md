# Yoshimi

Yoshimi fabrica el sonido con ondas, sin grabaciones. Tiene 64 *partes*; cada parte es un
instrumento. Acá se usa sin ventana y se maneja con texto.

## Encenderlo sin ventana

    yoshimi -i -C -J -j        # sin ventana, con consola, audio y MIDI por JACK
    yoshimi -i -C -J -a        # igual, con el MIDI por ALSA

La segunda resuelve una nota vieja de `midishrc`, "midish no se comunica directamente con yoshimi":
con `-a` aparece en ALSA, donde midish lo ve, sin puente.

## Hablarle desde un script

La consola lee de la entrada. Con una tubería que queda abierta se le habla en cualquier momento,
mientras suena:

    printf '/\nset part 1 volume 90\n' > sesion/work/yoshimi.orden

`/` vuelve al principio del menú; conviene ponerlo antes de cada orden.

    set part 2 on
    set part 2 channel 2
    set part 2 destination part       # salida propia
    set part 2
    load instrument /ruta/sonido.xiz

## Una salida para cada parte

Los puertos `yoshimi:track_2_l` y los que siguen **no existen hasta que se los pide** con
`destination part` (o `both`, para que además siga en la mezcla). Sin eso, los cables a esos
puertos fallan. `sesion/iniciar.sh` lo hace para seis partes. Comprobado con una misma nota en los canales 1 y 2: suenan
`track_1` y `track_2`, y `track_3` queda en silencio.

## Bancos hechos con un script

Un `.xiz` es XML comprimido con gzip. `mesa/bancos/yoshimi.py` toma un sonido de los que trae
Yoshimi, cambia unos números y guarda otro instrumento. Hay dos bancos:

| Banco | Para | Sonidos |
|---|---|---|
| `estudio` | `menor`, `dias`, `brindis` | bajo, teclas, cuerda pulsada y ruidos |
| `baile` | `troncos`, `chiringuito`, `mecha` y los demás | bajos, órgano, guitarra, guitarra apagada, acordeón, una 303... |

Algunas recetas que sirvieron:

| Se busca | Se cambia |
|---|---|
| guitarra apagada con la palma | caída corta, `PS_val` (volumen sostenido) en 0 |
| bajo que muerde al principio | envolvente del filtro: ataque corto, valor alto, caída de 42 |
| 303 ácida | un solo filtro con `q` en 96 y la mano en el controlador 74 |
| que las notas no se encimen | `R_dt` (lo que tarda en apagarse) entre 8 y 30 |

Cada instrumento tiene otro volumen de fábrica. `mesa/calibra.py` toca la misma frase con todos,
mide y escribe los niveles en `mesa/yoshimi.BANCO.txt`.

## Armar un sonido con órdenes, sin archivo

`mesa/en-vivo/yoshimi-por-texto.txt` construye instrumentos desde cero por la consola: encender el
motor *padsynth*, elegir la onda, los armónicos y el ancho. Es lento de escribir, pero cada paso se
entiende. Está tomado de una sesión larga en vivo.

## Cuidados

- Un filtro con mucha resonancia puede estallar. `mesa/estalla.py` frena la pieza si un segundo supera por
  22 dB a lo habitual de ese canal.
- Conviene un Yoshimi por grupo de instrumentos, cada uno en su servidor JACK: se calculan a la vez.
