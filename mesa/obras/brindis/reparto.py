"""reparto.py: the whole of `brindis`. To dance: the tempo does not move. Bars: abre 0, A 8, B 24, B 40, A 56 | B 72, C 88, B 104, A 120, cierra 136, end 144"""
TEMPO=[(0,1),(144,1)]
CINTA=[(39,1,'repite',['bata']),(71,1,'atras',['bata']),(119,1,'doble',['bata'])]
ENVIO=[(6,2,['grabados']),(23,1,['teclas']),(35,1,['grabados']),(51,1,['grabados']),(69,2,['teclas']),(94,2,['grabados']),(108,1,['grabados']),(119,1,['teclas']),(128,2,['grabados']),(139,3,['grabados','teclas'])]
SECCIONES=[(0,'intro'),(8,'A'),(24,'B'),(40,'B'),(56,'A'),(72,'B'),(88,'C'),(104,'B'),(120,'A'),(136,'cierre')]
VALLES=[(0,8),(88,8),(136,12)]
