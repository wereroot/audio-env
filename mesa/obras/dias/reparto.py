"""reparto.py: who plays what in `dias`, section by section. Two names are the question and the answer. bajo, teclas and pulsada are Yoshimi"""
S='puerta asoma entra llega camina gira corre contesta hueco espera vuelve motor cruza insiste afloja queda'.split()
QUIEN=dict(
 can_pua=dict(puerta=['arpa_al_reves'],hueco=['arpa_al_reves','marimba'],queda=['arpa_al_reves','arpa'],asoma=['marimba','arpa'],entra=['pviola','marimba'],llega=['marimba'],camina=['clarinete'],gira=['arpa'],corre=['pviolin'],contesta=['clarinete','marimba'],espera=['arpa','pviola'],
  vuelve=['pviolin','fagot'],motor=['pulsada'],cruza=['arpa_al_reves','clarinete'],insiste=['pviola'],afloja=['marimba','arpa']),
 moto_acorde=dict(llega=['pviola'],camina=['arpa'],gira=['teclas'],corre=['teclas'],contesta=['violas'],hueco=['violas'],motor=['teclas'],cruza=['chelos'],insiste=['marimba'],afloja=['violas']),
 ebm_canto=dict(contesta=['fagot'],cruza=['clarinete','fagot'],insiste=['chelos']),
 ebm_bajo=dict(entra=['pbajo'],contesta=['pbajo'],hueco=['pbajo'],afloja=['pbajo']),
 moto_mano=dict(entra=['mano_madera'],gira=['mano_parche'],espera=['mano_madera','moto_mano'],insiste=['mano_parche'],afloja=['mano_madera']))
# a noise never comes back in the next section
QUIEN['ruido']=dict(puerta=['radio'],asoma=['burbuja'],entra=['boing'],llega=['marciano'],camina=['ranas','burbuja'],gira=['glitch'],corre=['boing','ovni'],contesta=['burbuja','estrellas'],
 hueco=['ranas','radio'],espera=['marciano','estrellas'],vuelve=['boing','glitch'],motor=['ovni'],cruza=['burbuja','ranas'],insiste=['glitch'],afloja=['estrellas','marciano'],queda=['radio','ranas'])
SIEMPRE=dict(ruido='burbuja',ebm_bajo='bajo',moto_acorde='teclas',can_pua='pulsada',ebm_canto='fagot')
OCTAVA={('ebm_canto','fagot'):-12,('ebm_canto','chelos'):-12,('moto_acorde','chelos'):-12,('can_pua','fagot'):-12}
DB=dict(moto_acorde=-5,ebm_canto=-1,ebm_bajo=4)
# the tempo of everybody (bar, speed): it hurries a little before the hole, falls in it, and comes back with the drums; it ends letting go
TEMPO=[(0,.94),(16,1),(52,1),(62,1.05),(64,.98),(74,.79),(80,.84),(88,1.02),(104,1.04),(112,1),(120,.95),(128,.74)]
TODOS=['yoshimi','grabados','bata']
CINTA=[(15,1,'arranca',['grabados']),(23,1,'atras',['bata']),(31,1,'frena',TODOS),(39,1,'atras',['yoshimi','grabados']),(47,1,'repite',['bata']),
 (55,1,'atras',TODOS),(63,1,'frena',TODOS),(70,2,'atras',['grabados']),(79,1,'arranca',TODOS),(87,1,'repite',['bata','yoshimi']),(95,1,'atras',['bata']),
 (103,1,'frena',['yoshimi','grabados']),(108,1,'atras',['yoshimi','bata']),(111,1,'repite',TODOS),(119,1,'atras',['grabados']),(125,2,'frena',TODOS)]
# what is thrown to the echo and to the big room: (bar, bars, stems). Only the ends: an echo that is always there is not heard
ENVIO=[(3,1,['efectos']),(13,1,['grabados']),(15,1,['grabados','efectos']),(21,1,['grabados']),(23,1,['efectos']),(30,1,['grabados','teclas']),(35,1,['grabados']),(39,1,['grabados','efectos']),(46,1,['teclas']),
 (54,1,['grabados','bata']),(55,1,['efectos']),(58,1,['grabados']),(62,2,['grabados','efectos']),(66,1,['grabados','efectos']),(70,1,['grabados','efectos']),(74,1,['grabados']),(78,2,['grabados','efectos']),(85,1,['grabados']),
 (87,1,['bata','efectos']),(94,1,['teclas']),(98,1,['grabados']),(102,2,['grabados','efectos']),(107,1,['bata']),(110,1,['grabados','teclas']),(114,1,['grabados']),(118,2,['grabados','efectos']),(122,2,['grabados','efectos']),(126,2,['grabados','efectos'])]
