# ecasound

ecasound es la mesa: canales, efectos, buses y máster, escritos en una orden o en un archivo.

## Compilarlo con JACK

Alpine no lo trae. Con las cabeceras de JACK instaladas:

    ./configure --enable-jack --disable-oss --disable-arts --disable-pyecasound --disable-rubyecasound \
      --disable-liblilv CXXFLAGS="-O2 -std=gnu++98" CFLAGS="-O2 -std=gnu89"
    make && make install

Los estándares viejos de C y C++ hacen falta con compiladores de hoy. Si al cargar
`confs/mezcla.ecs` contesta `Audio object "jack" does not match any...`, se compiló sin JACK.

## Leer una mezcla

    ecasound -a:1 -i:bombo.wav -a:2 -i:bajo.wav -efh:40 -eadb:-3 -a:1,2 -o:loop,1 -a:3 -i:loop,1 -o:mezcla.wav

`-a` nombra un canal; lo que sigue le pasa a ese canal: entrada, filtro (`-efh`), ganancia en dB
(`-eadb`), salida. `loop,1` es un **bus** interno: ahí se suman y desde ahí sigue.

Tres cosas que no se ven a primera vista:

- Con varios canales, ecasound **divide el volumen** por la cantidad. `-z:mixmode,sum` hace que sume.
- Cada `loop` **atrasa un buffer**. Todos los caminos tienen que cruzar la misma cantidad, si no
  llegan corridos y se cancelan.
- El seco y el mojado de un inserto son dos canales con la misma entrada.

## Plugins

`-el:NOMBRE,valores` carga uno de LADSPA. Los de LSP tienen decenas de controles en orden fijo;
`mesa/plug.py` los pide por su nombre y completa el resto:

    python3 plug.py 5002123 "Threshold (G)=-1.3dB" "Oversampling=22"

Se usan el compresor y el limitador de LSP, y los efectos de CAPS. **No usar el compresor multibanda de LSP
acá adentro: sumaba 19 dB.** Las cuatro bandas se arman con filtros, como explica `mesa/CADENA.md`.

## En vivo

`mesa/en-vivo/cadena.sh` recibe 22 canales por la entrada y devuelve el estéreo terminado, mientras
suena: once pares con su compresor y su sala, cuatro bandas y limitador.
