"""reparto.py: what is done to the whole of `dias`: its tempo, the hands on the tape and the echo. Who plays is in the trees (escribe.py)"""
S='puerta asoma entra llega camina gira corre contesta hueco espera vuelve motor cruza insiste afloja queda'.split()
SOSTIENE=dict(llega=2,corre=2,motor=3) # as in escribe.py. The bars below are those of the piece without the stays: lugar() finds them in the long one
def lugar(b): # the beginning of a section is that of its first copy; the rest happens in the last one
    i,o=int(b)//8,b-int(b)//8*8; a=8*sum(SOSTIENE.get(x,1) for x in S[:i]); return a+o+(8*(SOSTIENE.get(S[i],1)-1) if o and i<16 else 0)
# the tempo of everybody (bar, speed): it hurries a little before the hole, falls in it, and comes back with the drums; it ends letting go
TEMPO=[(0,.94),(16,1),(52,1),(62,1.05),(64,.98),(74,.79),(80,.84),(88,1.02),(104,1.04),(112,1),(120,.95),(128,.74)]
TODOS=['yoshimi','grabados','bata']
CINTA=[(23,1,'atras',['bata']),(38,1,'doble',['bata']),(47,1,'repite',['bata']),(53,1,'mitad',['bata']),(63,1,'frena',TODOS),(70,2,'atras',['grabados']),(79,1,'arranca',TODOS),
 (87,1,'repite',['bata']),(94,1,'doble',['bata']),(103,1,'frena',['yoshimi','grabados']),(108,1,'mitad',['bata']),(111,1,'repite',['bata']),(125,2,'frena',TODOS)]

# what is thrown to the echo and to the big room: (bar, bars, stems). Only the ends: an echo that is always there is not heard
ENVIO=[(3,1,['efectos']),(13,1,['grabados']),(15,1,['grabados','efectos']),(21,1,['grabados']),(23,1,['efectos']),(30,1,['grabados','teclas']),(35,1,['grabados']),(39,1,['grabados','efectos']),(46,1,['teclas']),
 (54,1,['grabados','bata']),(55,1,['efectos']),(58,1,['grabados']),(62,2,['grabados','efectos']),(66,1,['grabados','efectos']),(70,1,['grabados','efectos']),(74,1,['grabados']),(78,2,['grabados','efectos']),(85,1,['grabados']),
 (87,1,['bata','efectos']),(94,1,['teclas']),(98,1,['grabados']),(102,2,['grabados','efectos']),(107,1,['bata']),(110,1,['grabados','teclas']),(114,1,['grabados']),(118,2,['grabados','efectos']),(122,2,['grabados','efectos']),(126,2,['grabados','efectos'])]
ENVIO=[(c,k,[x for x in q if x!='efectos'] if len(q)>1 else q) for c,k,q in ENVIO] # the noises do not go to the echo with the others
# another telling (SEMILLA): the hands on the tape do other things to the drums
import os,random
_s=int(os.environ.get('SEMILLA','0'))
if _s:
    _z=random.Random(_s+1); CINTA=[(c+(_z.choice((0,0,-4)) if q==['bata'] and c>20 else 0),k,_z.choice(('atras','doble','mitad','repite')) if q==['bata'] else w,q) for c,k,w,q in CINTA]
TEMPO=[(lugar(b),v) for b,v in TEMPO]; CINTA=[(lugar(c),*x) for c,*x in CINTA]; ENVIO=[(lugar(c),*x) for c,*x in ENVIO]
