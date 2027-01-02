# JACK

JACK es la bornera del estudio: cada programa muestra sus salidas y entradas (*puertos*) y los
cables se ponen desde afuera. Un puerto lleva audio o MIDI.

## Ver y conectar

`sesion/conecta.c` hace las dos cosas. Existe porque Alpine no empaqueta `jack_lsp` ni `jack_connect`.

    sesion/work/conecta                                  # puertos, y a qué está conectado cada uno
    echo '"yoshimi:left" "system:playback_1"' | sesion/work/conecta -
    sh sesion/cables.sh ecasound | sesion/work/conecta -    # una tabla entera
    sh sesion/cables.sh ecasound | sesion/work/conecta -d   # desconectarla

Espera a que los puertos aparezcan y dice cuáles nunca llegaron. Con una lista de
`jack_connect`, un cable que fallaba se perdía entre los demás.

## Con placa y sin placa

    jackd -R -d alsa -dhw:0 -r48000 -p256 -n3      # con placa
    jackd -r -d dummy -r48000 -p256                # sin placa: para probar, o para producir

**El valor va pegado a la opción.** Medido en Alpine, con jackd 1.9.22:

| Se escribe | Bloque que da |
|---|---|
| `-r 48000 -p 256` | 8192 cuadros: 170 ms |
| `-r48000 -p256` | 256 cuadros: 5 ms |

Avisa apenas con un `Buffer size set to 8192` en el registro. Se probó con `dummy`; con `alsa`
se escribe igual, por las dudas.

## Más rápido que el reloj

Con la placa `dummy`, un cliente puede pedir *freewheel* (`jack_set_freewheel`): JACK deja de
esperar y todos calculan tan rápido como pueden. Así graba Yoshimi en `mesa/`: ver
`mesa/fuentes/yoshimi.c` y `mesa/yoshimi.sh`.

## Varios servidores

`jackd -n NOMBRE` y `JACK_DEFAULT_SERVER=NOMBRE` permiten varios a la vez, sin mezclarse.
Conviene usar siempre los mismos pocos nombres: JACK anota ocho y no olvida los muertos.
