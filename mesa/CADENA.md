# La cadena, de la tesis al máster

De la partitura al archivo final hay cuatro tramos. Cada uno lee un archivo y deja
otro, así que se puede entrar por cualquier lado, mirar y volver a hacer solo eso.
Todo queda en `work/`; `N` es el nombre de la obra.

```
 TESIS         obras/N/escribe.py ──► un YAML por pista ──► yml2mid ──► N.mid
                                                                         │
 QUIEN TOCA    obra.py ──► toque.py ──► orquesta.py ◄── bancos/programas.py, tiempo.py
               (notas)     (la mano)        │
                      ┌──────────┬──────────┼───────────┬──────────┬──────────┐
 CANALES       batería ──► midish (bata/rutas.msh) ──► bombo  caja  chapa  manos
               bajo  teclas  cuerdas  figura  efectos            (FluidSynth y Yoshimi)
                                  │
                              cinta.py ──► envío ──► eco y sala grande ──────────┐
                                  │                                              │
 ECASOUND      bombo ──► compresor lateral de bajo, teclas, cuerdas y figura     │
               canal:  seco + mojado (inserto) ──► filtro, compresor, fader      │
                          │                          │                           │
                       envíos                      buses                         │
                  sala larga, corta     RITMO  BAJO  ARMONIA  FIGURA             │
                          └──────────────┬───────────┘◄──────────────────────────┘
                      ┌──────────┬───────┴──┬───────────┐
                   < 120 Hz   120-800    800-5000    > 5000 Hz
                      └──────────┴──────┬───┴───────────┘
                    ecualizador gráfico ──► compresor de conjunto ──► limitador ──► N.flac
                                                                                      │
 MIRAR                                                        mira.py: barras, presión, valles
```

## 1. La tesis

`escribe.py` escribe un árbol YAML por pista. Todos tienen el mismo plan: secciones de
ocho compases que contienen motivos. La sección manda sobre el motivo: le cambia el
`registro`. `yml2mid` los convierte en un solo MIDI y `obra.py` lo pasa a una
lista de notas: `comienzo duración altura velocity pista`, en segundos.

## 2. Quién toca y cómo

- `toque.py`, la mano: el lugar de cada pista en el pulso, la frase de cuatro
  compases y el roce. **Ninguna nota pasa de 49 de velocity**; en `baile`, la caja y los platillos, de 80.
- `orquesta.py`: le da cada nota a quien la toca, según el número que el
  árbol escribió en `programas`. Aplica
  también el tempo del conjunto (`TEMPO`), para que todos aflojen y vuelvan juntos.

## 3. Los canales

Se generan los nueve a la vez, secos, en 48 kHz, estéreo y coma flotante: `N.CANAL.raw`.

| Canal | Quién lo hace |
|---|---|
| bombo, caja, chapa, manos | FluidSynth con `bata/bata-BANCO.sf2`; los reparte **midish** |
| bajo, teclas, efectos | Yoshimi; el canal de cada sonido está en `yoshimi.BANCO.txt` |
| figura | FluidSynth con `bancos/mesa.sf2`, o Yoshimi en el banco `baile`: lo que va adelante |
| cuerdas | FluidSynth con `bancos/mesa.sf2`: los arcos y la voz grave |

`rutea.py` pasa la batería a MIDI, toda por un canal, y midish la abre y la reparte
según `bata/rutas.msh`. Para mover un golpe de canal se cambia ese archivo. Si entra un
golpe y no sale, la cadena se detiene. En `menor`: 1724 entran, 1724 salen, la misma
fuerza, 0,3 ms de corrimiento como mucho.

Yoshimi corre sin ventana, en un servidor JACK propio con la placa `dummy` y en
*freewheel*: no espera al reloj. `cinta.py` trabaja después, sobre los canales, y escribe
`N.envio.raw`, los finales de frase de la lista `ENVIO`, que es lo que va al eco. Un eco
que está siempre no se oye.

## 4. La mezcla en ecasound

Es `mezcla.sh`. Cada renglón `canal` de ese archivo es un canal de la mesa.

### Cada canal

Primero se mide cada familia y se la lleva a la misma sonoridad. **La ganancia va
antes del compresor**: así su umbral significa lo mismo en cualquier obra.

| Canal | Inserto (la copia mojada) | Mojado | Sala larga | Sala corta | Bus |
|---|---|---|---|---|---|
| bombo | saturación, debajo de 900 Hz | -16 dB | | | RITMO |
| caja | compresor 6:1, aplastada | -9 | | -15 | RITMO |
| chapa | phaser lento | -5 | | -20 | RITMO |
| manos | filtro que sigue al golpe | -5 | -22 | -11 | RITMO |
| bajo | saturación, de 180 a 2500 Hz | -15 | | | BAJO |
| teclas | chorus | -4 | -5 | | ARMONIA |
| cuerdas | chorus y phaser | -4 | -5 | | ARMONIA |
| figura | filtro que se mueve solo, y saturación | -5 | -13 | -8 | FIGURA |
| efectos | phaser | -6 | -8 | | FIGURA |

El seco queda siempre entero y el mojado se suma: se cambia con `I_CANAL`. Los efectos son
de CAPS; los compresores y el limitador, de LSP. `plug.py` pide cada control por su nombre.

### El bombo mueve a los demás

Bajo, teclas, cuerdas y figura tienen un compresor que no se escucha a sí mismo:
escucha al bombo. Ceden cuando pega y vuelven antes del siguiente. Medido en `menor`:

| ms después del bombo | 0 | 30 | 60 | 100 | 150 | 200 | 300 | 400 |
|---|---|---|---|---|---|---|---|---|
| bajo, dB | -4,1 | -7,1 | -6,8 | -6,0 | -4,9 | -3,3 | -0,8 | 0 |
| teclas, dB | -3,3 | -5,4 | -5,1 | -4,7 | -4,2 | -3,3 | -1,5 | -0,3 |
| figura, dB | -2,2 | -3,6 | -3,4 | -2,9 | -2,6 | -1,9 | -0,4 | 0 |

Sin bombo no pasa nada. `BOMBEO=0` lo saca.

### Los buses y las salas

RITMO lleva además una copia muy comprimida, 15 dB abajo (`DURO`), que sostiene la presión
sin aplastar los golpes. La sala larga es de los pads; la corta, del ritmo y la figura. Son
dos salas compartidas: todos suenan en el mismo lugar. El eco cae cada tres semicorcheas
del tempo de ese momento: un retardo fijo se sale del pulso cuando el conjunto afloja.

Todos los caminos pasan por la misma cantidad de vueltas de ecasound, así llegan juntos.

### El bus, por frecuencias

| Banda | Compresor: umbral, relación, ataque, caída | Nivel | Qué cuida |
|---|---|---|---|
| hasta 120 Hz | -22 dB, 2:1, 30 ms, 160 ms | 0 dB | el cuerpo del bombo y del bajo |
| 120 a 800 Hz | -26 dB, 1,7:1, 25 ms, 220 ms | 0 dB | que las voces no se embarren |
| 800 a 5000 Hz | -28 dB, 1,6:1, 15 ms, 180 ms | +1 dB | que se entiendan las figuras |
| desde 5000 Hz | -34 dB, 1,5:1, 6 ms, 110 ms | +1,5 dB | el aire, sin que los platillos pinchen |

Se separa por bandas para que el bombo no baje las voces cada vez que pega. En cada
cruce hay dos filtros Butterworth seguidos (`-efl -efl`, `-efh -efh`), 24 dB por octava:
así las bandas vuelven a sumar en fase. Se comprueba con `PLANA=1`, que saca todos los
compresores.

### El máster

0. El ecualizador gráfico, diez octavas (`EQ`). Se ajusta con lo que dice `mira.py`.
1. Un compresor de conjunto: -20 dB, 2:1, 30 ms, 200 ms.
2. El limitador de LSP, con techo en -1,3 dB y sobremuestreo.
3. Se mide y se corrige: la segunda pasada lleva el resultado a `NIVEL`, -10 LUFS.

## 5. Mirar cómo salió

`python3 mira.py N BPM` dibuja un ecualizador gráfico por Fourier, la presión cada dos
compases y los valles. **La presión tiene que ser pareja, sin valles, salvo los que la obra
quiere**, que se escriben en `VALLES` de su `reparto.py`. Deja el espectrograma en `work/N.png`.

## 6. Cuánto retrasa la mesa

Medido el 30 de diciembre de 2026 en un i5-7300U, 20 segundos de `menor` con todos los canales,
insertos, buses y bandas, y con otra mezcla corriendo al mismo tiempo:

| Buffer de ecasound | El golpe sale | Tarda en hacer 20 s |
|---|---|---|
| 1024 | 95 ms después | 7,1 s |
| 256 | 31 ms | 8,7 s |
| 128 | 20 ms | 11,4 s |
| 64 | 15 ms | 10,5 s |

El sonido cruza cuatro buffers, uno por cada vuelta (`loop`), más unos 10 ms fijos. Entonces **con
128 se puede pensar en tocar en vivo**. Probado
contra un reloj que pide cada bloque a tiempo, como una placa, con 10,7 ms de colchón: 18 segundos con
256, 128 y 64, ningún corte. Falta la prueba larga, con la placa y el sintetizador, que suman su retraso.

Dos cosas de hoy no sirven en vivo como están, porque leen el canal entero antes de empezar: la
medida de sonoridad y la segunda pasada del nivel. En vivo van con ganancias fijas,
sacadas de un ensayo. El compresor lateral hoy es un paso aparte y habría que meterlo en la
misma orden.

## Tocar la mesa

Con los stems ya hechos, la mezcla sola tarda poco más de un minuto:

```
BAJO=5 FIGURA=1 I_FIGURA=-2 sh mezcla.sh work/menor   # dB por canal, y cuánto inserto
GRAVE=1 AGUDO=0 sh mezcla.sh work/menor          # dB por banda
SALA=0.5 NIVEL=-14 sh mezcla.sh work/menor       # más sala, más bajo
```

`mezcla.sh` deja `work/N.fin.raw`; `suena.sh` hace además el `flac` y el `s16`. Los niveles propios de una
obra van en `obras/N/mesa.env`. Lo que dijo ecasound está en `work/mezcla.log`.
