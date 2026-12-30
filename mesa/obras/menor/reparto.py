"""reparto.py: what is done to the whole of `menor`: its tempo, the hands on the tape and the echo. Bars: abre 0, A 8, B 24, B 40, A 56 | B 72, C 88, B 104, A 120, cierra 136, end 144"""
TEMPO=[(0,.97),(8,1),(68,1),(72,.98),(74,1),(88,1),(104,.99),(108,1.01),(136,1),(144,.85)]
TODOS=['yoshimi','grabados','bata']
# the reel stops once, between ABBA and BCBA: it is the hinge of the form
CINTA=[(39,1,'repite',['bata']),(71,1,'frena',TODOS),(87,1,'atras',['bata']),(103,1,'atras',['grabados']),(119,1,'doble',['bata']),(142,2,'frena',TODOS)]
ENVIO=[(6,2,['grabados']),(23,1,['teclas']),(35,1,['grabados']),(39,1,['teclas']),(51,1,['grabados']),(62,2,['grabados']),(69,2,['teclas']),(79,1,['bata']),(87,1,['teclas','efectos']),(101,2,['grabados']),(108,1,['grabados']),(119,1,['teclas']),(128,2,['grabados']),(135,1,['teclas']),(139,3,['grabados','teclas'])]
SECCIONES=[(0,'intro'),(8,'A'),(24,'B'),(40,'B'),(56,'A'),(72,'B'),(88,'C'),(104,'B'),(120,'A'),(136,'cierre')]
VALLES=[(0,8),(68,4),(136,12)] # the beginning, the hinge between the two halves, the end
