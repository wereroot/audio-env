---
name: componer
description: Componer, tocar y mezclar una pieza en la terminal con yml2mid, FluidSynth, Yoshimi, JACK y ecasound (carpeta mesa/). Usar cuando se pida música nueva, cambiar una pieza de mesa/obras, sacar la onda de una lista de canciones, o arreglar cómo suena, cómo está tocada o cómo está mezclada.
---

# Componer con la mesa

La cadena es siempre esta. No se reemplaza por un programa propio que haga todo:

    escribe.py -> yml2mid -> toque.py -> orquesta.py -> FluidSynth / Yoshimi / grabaciones
               -> cinta.py -> ecasound (mezcla.sh) -> work/NOMBRE.flac

    cd mesa && make && sh suena.sh NOMBRE BPM

Un sintetizador propio vale si recibe MIDI por JACK y lo maneja yml2mid, como uno más.

## Pasos

1. **Escuchar la referencia, si hay.** Medir tempo, cuándo entra el grave, dónde está
   el hueco, cómo termina. Se toma la idea, nunca las notas ni el audio.
2. **Escribir** `obras/NOMBRE/escribe.py`: un árbol por pista, todos con el mismo
   plan de secciones de 8 compases. Copiar `obras/dias` y cambiarla.
3. **Elegir quién toca** en el árbol, con `programas` (la tabla `SUENA`), y en `obras/NOMBRE/reparto.py`: el
   tempo del conjunto (`TEMPO`) y los trucos de cinta (`CINTA`).
4. **Generar, medir y hacer escuchar.** Guardar cada prueba con su número y no pisar
   la que gustó. Decir siempre cuál es la que está sonando.

## Qué se busca

Discursivo, ameno y divertido. No hace falta que sea muy bailable: que tenga onda.

- **Frases, no células.** Nunca dos notas contra dos notas: aburre enseguida. Una frase
  de dos compases que se pueda cantar ("popipi pipiooo"): corre, para en una nota larga,
  arranca igual y se va para otro lado. Silencio. La respuesta tiene otra forma y vuelve
  a casa. De la frase queda una cola. Si no se puede cantar, no es una frase.
- **Pocos ruidos.** Uno por sección como mucho, en algunas ninguno, atrás y sin eco. Si
  están todo el tiempo distraen y se pierde la sorpresa.
- **Tranquilo pero con groove.** Cuando ya suena bien, complejo pero atractivo, dejarlo
  como un cuadro, entre 30 segundos y un minuto, y pasar a otra cosa sin que se note.
  Que cambie un instrumento por vez: si cambian todos juntos queda ecléctico.
- **Nada como se grabó.** Cada sonido grabado lleva un cambio chico y propio, que no
  llama la atención.
- **Respiro.** Nadie toca todo el tiempo, tampoco el bajo ni los platillos. Las
  manos hablan en los silencios de la melodía.
- **Cada 8 compases, 16 como mucho, entra algo y sale algo.** Un timbre que se queda
  cansa: la pregunta la hace un instrumento, la respuesta otro, y la pareja cambia.
- **Separarse y juntarse.** Dicen lo mismo y arrancan juntos; unos se apuran y otros
  se frenan un 3 a 5 %, nota por nota, imperceptible; y vuelven a caer juntos,
  exactos. El bombo y el bajo quedan firmes. Nunca a los saltos,
  y pocas veces: dos en una pieza de cuatro minutos. Si es mucho lío, se vuelve a juntar.
- **Leer la grabación más rápido o más lento** (los bancos `_rapida` y
  `_lenta`, y `doble` o `mitad` en la cinta): al
  doble queda chica y nerviosa, a la mitad enorme. La altura escrita y el pulso no cambian.
- **Locuras con el tiempo**, sobre todo en el último compás antes de un cambio:
  compases al revés, frenadas y arranques de cinta, repeticiones que se acortan sobre el pulso, y el
  tempo de todos que cae en el hueco y vuelve.

- **Un bajo que baila:** sincopado, entre los bombos, cortado en seco, con salto a la
  octava. El ritmo queda y se mueven las alturas. Entra temprano y deja huecos.
- **Ruiditos de los bancos locos de Yoshimi**, en los huecos o justo antes de un cambio,
  sin repetir en la sección siguiente. Eco y sala grande solo en los finales de frase.

## Cómo se toca

- **Velocity por debajo de 50, siempre, y más volumen.** Suave es más redondo. El
  compresor queda puesto para que no baje la presión. El bajo, más suave todavía.
- **Que toque alguien.** `toque.py` da a cada pista su lugar en el pulso, una mano que
  se corre despacio en vez de temblar, frases que crecen y aflojan cada cuatro
  compases, acordes apenas abiertos. Todas las notas parejas suena torpe.
- **Dinámica de verdad** en la melodía. Si un timbre no la tiene, se cambia el timbre
  (así se fue el clavicordio).

## Cómo se mezcla

- Cada parte a la misma sonoridad antes de juntarse, y **las figuras adentro del
  conjunto**, no adelante: con más sala, y el nivel a oído.
- **Un canal para cada uno**: bombo, caja, chapa, manos, bajo, teclas, cuerdas, figura y
  efectos. midish reparte la batería. Lo que va adelante lleva un inserto propio que lo
  modifica un poco, con seco y mojado; las salas se comparten por envíos; hay buses. Todo
  está en `mesa/CADENA.md`.
- **El bombo mueve a los demás**: comprime el bajo, los pads y la melodía, que ceden y vuelven.
- **Se mira siempre** con `python3 mira.py NOMBRE BPM`: la presión pareja, sin valles, salvo
  los que se escriben en `VALLES`. A -10 LUFS, con limitador de pico real.
- Pads apenas atrás y con su sala larga.
- Afinar contra el bombo: si suena cerca de sol sostenido, un `la` choca; todo lo que
  tiene altura baja un semitono (`transportar: -1`).

## Antes de darla por buena

- Dura lo que dice el plan. `escribe.py` falla si una pista no cierra.
- `controles` en yml2mid: la capa más larga manda la cantidad de pasos. Si es más
  larga que el motivo, lo alarga.
- Las notas grabadas dicen su octava según quien las grabó: medir la altura de un
  instrumento nuevo antes de usarlo.
- Pico por debajo de -1 dB, sonoridad por sección, y que en mono no se pierda nada.
- Después de tocar un programa en C, `make` sin errores: si falla, queda el viejo
  sonando y no se nota.
- Las grabaciones, las listas de otros y el audio bajado no se suben al repo.

## Armonía que gustó (`obras/menor`)

- Menor sencillo, cuatro acordes, **sin sensible y sin dirección obligada**. `i iv III iv`, casi
  pentatónico; `i iv iv i` es menos obvio que `i v`. El quinto, si aparece, es menor.
- Dos o tres progresiones que hacen ABBA y BCBA, en el ritmo armónico y en la forma grande.
- **Dos o tres tónicas posibles a la vez**: el que era cuarto se escucha después como segundo de
  otro tono. Se logra cambiando el bajo de casa y dejando la melodía. Ambiguo, sin llegar a Debussy.
