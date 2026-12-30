"""escribe.py: the trees of `dirige`: the material of `menor`, ABBA, with everybody playing all the time, because here it is a person who says who comes in"""
import os
H=os.path.dirname(os.path.abspath(__file__)); M=os.path.join(H,'../menor/escribe.py'); t=open(M).read()
def r(a,b):
    global t
    assert t.count(a)==1,a; t=t.replace(a,b)
r("for x in T['ebm_bajo']['u'].values()","""S=[('A1','A',16),('B1','B',16),('B2','B',16),('A2','A',16)]; PLAN=dict(todo=['A1','B1','B2','A2']); SIEMPRE=dict(
 ebm_bombo=['cuatro cuatro cuatro cuatro cuatro cuatro cuatro dobla '*2]*4,ebm_caja=['dos dos dos sombra '*4]*4,ebm_chapa=['contra '*16,'contra '*16,'fina '*15+'contra','contra '*16],
 moto_mano=['dice calla sigue calla '*4,'dice calla sigue pregunta '*4,'dice calla sigue pregunta '*4,'dice calla sigue calla '*4],ebm_bajo=['baila gira '*8,'anda '*16,'anda '*16,'baila gira '*8])
# another bass, that was sung, with CANTADO=1: it leaves the one to the kick and falls on the sixteenths 4, 7, 10 and 14. The eighth bar walks back to the beginning
T['ebm_bajo']['u'].update(cantado=dict(alturas=[1,1,3,2,1],duraciones=[1,.75,.75,1,.5],dinamicas=[0,.84,.7,.78,.72]),camina=dict(alturas=[1,1,2,3,2,1,6],duraciones=[.5,.5,.5,.5,1,.5,.5],dinamicas=[0,.7,.62,.74,.66,.72,.56]))
if os.environ.get('CANTADO'): SIEMPRE['ebm_bajo']=['cantado '*7+'camina '+'cantado '*7+'camina']*4
for n,v in SIEMPRE.items(): T[n]['f']=dict(zip(('A1','B1','B2','A2'),v))
for x in T['ebm_bajo']['u'].values()""")
r("SEM=int(","""T['ebm_canto']['f']={s:'una fin una fin '*4 for s in('A1','B1','B2','A2')}; SUENA['ebm_canto']={s:'chelos' for s in('A1','B1','B2','A2')}
T['can_pua']['f']=dict(A1='canta calla calla responde calla calla popipi calla calla responde calla calla',B1='popipi calla calla responde calla calla rueda calla calla cola calla calla calla',B2='rueda calla calla rueda_r calla calla popipi calla calla cola calla calla calla',A2='rueda calla calla rueda_r calla calla canta calla calla responde calla calla')
T['ruido']['f']={s:'calla '*7+'largo '+'calla '*7+'sube' for s in('A1','B1','B2','A2')}; SUENA['ruido']=dict(A1='radio',B1='burbuja',B2='estrellas',A2='ovni')
SEM=int(""")
r(' '.join(["print(len(T),'trees',sum(x[2]","for x in S),'bars;","form','","'.join(x[1]","for x in S[1:-1]))"]),"print(len(T),'trees')")
exec(compile(t,M,'exec'),{'__file__':os.path.abspath(__file__),'__name__':'dirige'})
