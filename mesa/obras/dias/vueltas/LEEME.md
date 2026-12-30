# Vueltas elegidas

Cada carpeta es una vuelta entera de `dias`, en texto: `SEMILLA-TEMPO`.

| Archivo | Qué es |
|---|---|
| `*.yml` | los árboles de yml2mid, uno por pista |
| `notas.txt` | las notas que salen de los árboles: comienzo, duración, altura, fuerza, pista, programa |
| `toque.txt` | las mismas, tocadas como una persona |
| `yoshimi.txt`, `grabados.txt`, `bateria.txt` | lo que recibe cada sintetizador, ya con el tempo del conjunto |

La 33 (a 121) y la 34 (a 125) se hicieron con el código del commit `8dc0a4c`. Con ese
commit, `SEMILLA=33 sh suena.sh dias 121` vuelve a dar la misma pieza. La 34 se mezcló
después con los ruidos más abajo (`EFECTOS=-13`).

La carpeta `cuadro-33-120` es la versión larga de esta rama: `SEMILLA=33 sh suena.sh dias 120`.
