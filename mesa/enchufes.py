# enchufes.py: métodos de usuario para yml2mid. Con SEMILLA en el entorno la vuelta se puede repetir igual
import os, random
if not hasattr( random, 'sembrada' ): # se carga de nuevo en cada unidad: se siembra una sola vez, si no todas sortean lo mismo
  random.seed( os.environ.get( 'SEMILLA' ) ); random.sembrada = True

def fluctuar( entrada, factor ):
  # cada valor se corre un poco, para los dos lados
  return [ max( .02, a + random.uniform( -factor / 2, factor / 2 ) ) for a in entrada ]

def barajar( entrada, veces ):
  # el mismo material en otro orden: ninguna secuencia llega a ser melodía
  o = []
  for v in range( veces ):
    p = list( entrada ); random.shuffle( p ); o += p
  return o

def ralear( entrada, parte ):
  # calla una parte de las articulaciones
  return [ 0 if random.random() < parte else a for a in entrada ]

def golpes( largo, cuantos, compas, antes = 0 ):
  # el sorteo de un compás, siempre el mismo para la vuelta: otra pista lo puede volver a hacer y saber dónde cayó.
  # antes: cuántas pistas atrás está la que sortea (cada pista lleva su semilla 100 más arriba)
  a = random.Random( ( int( os.environ.get( 'SEMILLA' ) or 0 ) - 100 * antes ) * 64 + compas )
  return set( a.sample( range( 1, largo ), min( cuantos, largo - 1 ) ) )

def sin_tierra( entrada, q ):
  # cualquiera de los golpes menos la tierra. q: [ cuántos, compás ]
  g = golpes( len( entrada ), *q )
  return [ a if n in g else 0 for n, a in enumerate( entrada ) ]

def completar( entrada, q ):
  # lo que la otra pista deja libre, y nada más. q: [ cuántos, compás, antes ], los mismos de la otra
  g = golpes( len( entrada ), *q )
  return [ 0 if n in g else a for n, a in enumerate( entrada ) ]

def hoqueto( entrada, q ):
  # una sola línea repartida entre varios: cada golpe es de uno, o de nadie, y nunca más de dos seguidos del mismo. Todas las pistas hacen el mismo sorteo y cada una toca lo suyo.
  # q: [ cuál soy, cuántos somos, compás, antes ]
  yo, somos, compas, antes = q
  a = random.Random( ( int( os.environ.get( 'SEMILLA' ) or 0 ) - 100 * antes ) * 64 + 31 + compas ); de = []
  while len( de ) < len( entrada ):
    v = a.choice( list( range( 1, somos + 1 ) ) * 2 + [ 0 ] )
    if de[ -2: ] != [ v, v ]: de.append( v )
  return [ x if d == yo else 0 for d, x in zip( de, entrada ) ]
