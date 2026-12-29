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
 STEMS             bombo      batería      bajo       teclas    efectos    grabados
                   FluidSynth FluidSynth   Yoshimi    Yoshimi   Yoshimi    FluidSynth
                      └──────────┴──────────┼───────────┴──────────┴──────────┘
                                         cinta.py ──► envío ──► eco y sala grande ─┐
                                           │                                       │
 ECASOUND      cada stem: ganancia, filtro, compresor, sala
                                        bus (loop,1) ◄─────────────────────────────┘
                      ┌──────────┬─────────┴┬───────────┐
                   < 120 Hz   120-800    800-5000    > 5000 Hz
                      └──────────┴─────────┬┴───────────┘
                                        suma (loop,2)
                              compresor de conjunto ──► limitador ──► N.flac
```

## 1. La tesis

`escribe.py` escribe un árbol YAML por pista. Todos tienen el mismo plan: secciones de
ocho compases que contienen motivos. La sección manda sobre el motivo: le cambia el
`registro`. `yml2mid` los convierte en un solo MIDI y `obra.py` lo pasa a una
lista de notas: `comienzo duración altura velocity pista`, en segundos.

## 2. Quién toca y cómo

- `toque.py`, la mano: el lugar de cada pista en el pulso, la frase de cuatro
  compases y el roce. **Ninguna nota pasa de 49 de velocity.**
- `orquesta.py`: le da cada nota a quien la toca, según el número que el
  árbol escribió en `programas`. Aplica
  también el tempo del conjunto (`TEMPO`), para que todos aflojen y vuelvan juntos.

## 3. Los stems

Se generan los seis a la vez, secos, en 48 kHz, estéreo y coma flotante.

| Stem | Quién lo hace | Archivo |
|---|---|---|
| bombo | FluidSynth, teclas 36 a 38 de `bata/kit.txt` | `N.bombo.raw` |
| batería | FluidSynth, el resto del kit | `N.bata.raw` |
| bajo | Yoshimi, parte 1 | `N.bajo.raw` |
| teclas | Yoshimi, partes 2 y 3 | `N.teclas.raw` |
| efectos | Yoshimi, partes 4 a 11: ranas, marcianos, burbujas, radio | `N.efectos.raw` |
| grabados | FluidSynth con `bancos/mesa.sf2`: marimba, arpa, cuerdas, maderas | `N.grabados.raw` |

Yoshimi corre sin ventana, en un servidor JACK propio con la placa `dummy` y en
*freewheel*: no espera al reloj. `cinta.py` trabaja después, sobre los stems: así
puede dar vuelta la batería sola y dejar el resto derecho. Escribe además
`N.envio.raw`: una pista con solo los finales de frase de la lista `ENVIO`, que es lo
que va al eco. Un eco que está siempre no se oye.

## 4. La mezcla en ecasound

Es una sola orden, `mezcla.sh`, con una cadena (`-a:`) por stem.

### Antes de juntarse

Primero se mide cada familia y se la lleva a la misma sonoridad. **La ganancia va
antes del compresor**: así su umbral significa lo mismo en cualquier obra.

| Stem | Llega a | Corta debajo de | Compresor: umbral, relación, ataque, caída | Sala |
|---|---|---|---|---|
| bombo | -20 LUFS, con la batería | 28 Hz | -14 dB, 2:1, 20 ms, 140 ms | nada |
| batería | -20 LUFS, con el bombo | 90 Hz | -20 dB, 2:1, 8 ms, 110 ms | 0,15 |
| bajo | -20 LUFS, con las teclas, y 3 dB más | 30 Hz | -24 dB, 2,5:1, 25 ms, 180 ms | nada |
| teclas | -20 LUFS, con el bajo | 130 Hz | -26 dB, 2:1, 20 ms, 250 ms | 0,6 |
| grabados | -19 LUFS | 40 Hz | -26 dB, 2:1, 12 ms, 200 ms | 0,9 |
| efectos | -25 LUFS | 180 Hz | -28 dB, 3:1, 8 ms, 160 ms | 1 |
| eco | con los grabados, 4 dB menos | 300 Hz, y arriba de 3800 Hz | nada | 0,25 fija |
| sala grande | con los grabados, 7 dB menos | 350 Hz | nada | toda |

El eco lo arma `cinta.py`: cae cada tres semicorcheas, cinco veces, según el tempo de ese
momento. Un retardo fijo se sale del pulso cuando el conjunto afloja. Ocho ruidos distintos salen con
un volumen propio en `yoshimi.txt`, porque cada banco viene grabado a su manera.

La sala es `PlateX2`, de CAPS; el número se multiplica por `SALA` (0,35). Los
grabados llevan más sala, para que las figuras queden adentro del conjunto.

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

1. Un compresor de conjunto: -20 dB, 2:1, 30 ms, 200 ms.
2. El limitador de LSP, con techo en -1,3 dB y sobremuestreo.
3. Se mide y se corrige: la segunda pasada lleva el resultado a `NIVEL`, -10 LUFS.

Los compresores y el limitador son plugins LADSPA de LSP. `plug.py` los pide por el nombre
de cada control y deja los demás como vienen.

## Tocar la mesa

Con los stems ya hechos, la mezcla sola tarda unos segundos:

```
BAJO=5 GRABADOS=-1 ECODB=-8 sh mezcla.sh work/dias       # dB por stem; el bajo ya tiene 3
GRAVE=1 AGUDO=0 sh mezcla.sh work/dias          # dB por banda
SALA=0.5 NIVEL=-14 sh mezcla.sh work/dias       # más sala, más bajo
```

`mezcla.sh` deja `work/N.fin.raw`; `suena.sh` hace además el `flac` y el `s16`. Lo que
dijo ecasound está en `work/mezcla.log`.
