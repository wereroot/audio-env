# Un set que no termina

`fabrica.sh` hace piezas sin parar, una de cada estilo y cada una con otra semilla. `pasa.py` las toca
encadenadas, con el pulso alineado, como quien pasa música.

    sh set/fabrica.sh &              # desde mesa/; `touch set/para-fabrica` la detiene
    python3 set/pasa.py              # `touch set/ya` pasa a la siguiente, `touch set/para` termina
    SALIDA=- python3 set/pasa.py     # a la salida estándar, en vez de la placa

`engancha.py` une dos piezas: ocho compases juntas al tempo de la que se va, y dieciséis más en los que
la nueva vuelve al suyo.

Este modo guarda archivos terminados. La meta siguiente es que no haga falta: ir del YAML al estéreo
en vivo, sin guardar nada.
