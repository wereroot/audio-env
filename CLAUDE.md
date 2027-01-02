# CLAUDE.md

Estudio de sonido en la terminal. Todo sale de texto: árboles de
[yml2mid](https://gitlab.com/lf3/yml2mid) que tocan FluidSynth y Yoshimi, y mezcla ecasound.
La producción está en `mesa/`, tocar en vivo en `sesion/`, y lo aprendido de cada programa en `guias/`. Leer primero `mesa/README.md` (qué hace cada archivo),
`mesa/CADENA.md` (la cadena y la mesa, con números) y la skill `.claude/skills/componer`.

## Lo básico

```
cd mesa && make
SEMILLA=0 sh suena.sh menor 120       # de la partitura al sonido: work/menor.flac
python3 mira.py menor 120             # cómo salió: ecualizador, presión, valles
sh mezcla.sh work/menor               # solo la mezcla, con los canales ya hechos
TOMAS=carpeta sh sola.sh dias 122     # toca sola y no se repite; "sh sola.sh para" la detiene
VOZ_EN=carpeta sh canta.sh TEMA.flac  # la voz en vivo sobre un tema; perillas en voz.txt
```

`yml2mid`, `midish` y `ecasound` tienen que estar en el `PATH`, y `YOSHIMI` apuntar a su carpeta.

## Cómo se compone

- **Siempre con yml2mid.** La música se guarda como texto: los árboles y las notas de cada vuelta
  elegida van en `obras/NOMBRE/vueltas/`.
- Menor sencillo, cuatro acordes, sin sensible y sin dirección obligada. `i iv III iv`,
  `i iv iv i`. Dos o tres tónicas posibles a la vez, sin pasarse.
- Dos o tres progresiones que formen ABBA y BCBA, en el ritmo armónico y en la forma grande.
- **Tranquilo pero con groove**, alrededor de 120. Búsqueda rítmica y contrabajo.
- Cuando algo ya suena bien, dejarlo de 30 segundos a un minuto, como un cuadro. Después cambiar de a
  un músico, sin que se note.
- Pocos ruidos: uno por sección como mucho, lejos y sin eco.
- Frases enteras en la melodía, con silencios. Nada de dos notas contra dos.

## Cómo suena

- Velocity por debajo de 50 y más volumen, con compresor.
- Un canal para cada uno. midish reparte la batería. Inserto propio con seco y mojado, envíos,
  buses, y el bombo comprimiendo a los demás.
- Ningún sonido va como fue grabado: siempre un cambio chico y propio.
- La presión pareja, sin valles, salvo los que la obra pide. Se mira con `mira.py`.
- Las referencias son por la onda: nunca copiar notas ni samplear discos.

## Reglas

- **Claude no oye: mide.** Decir qué se midió, no que "suena bien". Decide quien escucha.
- Nada nuevo sale al aire sin que lo haya escuchado antes la persona que manda.
- Con alguien cantando o dirigiendo, atender eso primero; lo demás, después.
- El micrófono se abre solo cuando lo piden. La voz grabada, las grabaciones ajenas y el audio
  no van al repo. Tampoco claves, direcciones, nombres de personas ni rutas de una máquina.
- No editar un script mientras corre: escribir uno nuevo y moverlo encima.
- Lo que llegó a gustar no se pisa: se guarda como vuelta elegida y se prueba en otra.
- JACK recuerda para siempre los nombres de servidor: usar los de `yoshimi.sh`, no inventar otros.
