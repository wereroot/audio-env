# midish

midish graba y toca MIDI. Acá se usa de otra manera: como **repartidor**. Las notas entran por
un lado y salen cambiadas de canal, de altura o de fuerza.

## Repartir la batería

`mesa/bata/rutas.msh`, entero:

    import "bata.mid"
    ct trk09
    g 0
    sel [mend]
    tevmap {note {0 9} 36..38} {note {0 0} 36..38}    # bombo
    tevmap {note {0 9} 40..45} {note {0 1} 40..45}    # caja
    ...
    export "ruteada.mid"

Cada renglón dice: las teclas 36 a 38 del canal 9 pasan al canal 0. Para mover un golpe de canal
se cambia ese renglón.

## Una nota, varios sintetizadores

`mesa/en-vivo/capas.msh` reparte en vivo cada nota entre las dieciséis partes de Yoshimi, según el registro:

    fmap {note {0 0} 24..52} {note {1 2} 24..52}      # la nota, en el canal 2
    fmap {note {0 0} 24..52} {note {1 5} 12..40}      # y una octava abajo, en el 5
    fvcurve {any {1 2}} (-34)                         # más suave en el 2

Un número negativo va entre paréntesis.

**midish no separa por fuerza.** El filtro mira la altura, nunca la velocity. Se resuelve mandando
la nota a varios canales con una curva distinta en cada uno: al tocar más fuerte crecen unos y otros casi no.

## Sin placa ni secuenciador

Compilado con dispositivos *raw*, `dnew 0 "archivo" ro` lee de una tubería: sirve donde no hay `/dev/snd/seq`.
