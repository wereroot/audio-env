"""escribe.py: the trees of `brindis`, to dance on New Year's Eve: bright, no leading tone. Four chords that are at home in F, in A minor or in C, and never say which.
The keys fall three-three-four-three-three over the straight kick; the bass keeps one rhythm and answers in the holes. Large form ABBA BCBA"""
import os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'../../bancos')); from programas import N as PROG
# there is no B in the whole piece: nothing pulls towards C
NEUTRO=[57,60,62,64,67,69,72,74]; PENTA=NEUTRO
AC=dict(
 fa=([57,60,64,67],[29,33,36,36,40,41],NEUTRO),
 lam=([57,60,64,67],[33,36,38,40,43,45],NEUTRO),
 do=([55,60,62,64],[36,38,41,43,45,48],NEUTRO),
 rem=([57,60,62,65],[38,41,43,45,48,50],NEUTRO),
 sol=([57,60,62,67],[31,33,36,38,41,43],NEUTRO)) # without its third
PEDAL=AC['fa'][1]
L=dict(A=(['fa','sol','lam','do'],2),B=(['rem','fa','do','sol'],1),C=(['fa','lam','rem','sol'],4))
S=[('abre','A',8),('A1','A',16),('B1','B',16),('B2','B',16),('A2','A',16),('B3','B',16),('C1','C',16),('B4','B',16),('A3','A',16),('cierra','A',8)]
CORRIDO={}; DUDA=[]
PLAN=dict(entrada=['abre'],abba=['A1','B1','B2','A2'],bcba=['B3','C1','B4','A3'],salida=['cierra'])
def b(d): return '{ <<: *base, '+', '.join(f'{k}: {v}' for k,v in d.items())+' }'
def m(l,*n):
    a,d,f=zip(*n); assert abs(sum(d)-l)<1e-9,(l,sum(d)); return dict(alturas=list(a),duraciones=list(d),dinamicas=list(f))
Z=dict(alturas=[1],duraciones=[4],dinamicas=[0]); T={}
T['ebm_bombo']=dict(reg=[36],u=dict(
  cuatro=dict(duraciones=[1],dinamicas=[.9,.84,.88,.84]),dobla=dict(alturas=[1]*5,duraciones=[1,1,1,.75,.25],dinamicas=[.9,.84,.88,.84,.6]),falta=dict(duraciones=[1],dinamicas=[.9,.84,.88,0]),calla=Z),
 f=dict(abre='calla '*4+'cuatro '*4,A1='cuatro '*15+'falta',B1='cuatro '*15+'dobla',B2='cuatro '*15+'falta',A2='cuatro '*15+'falta',B3='cuatro '*15+'falta',
  C1='calla '*8+'cuatro '*7+'falta',B4='cuatro '*15+'dobla',A3='cuatro '*16,cierra='cuatro '*4+'calla '*4))
T['ebm_caja']=dict(reg=[42],u=dict(dos=dict(duraciones=[1],dinamicas=[0,.7,0,.72]),sombra=dict(alturas=[1]*6,duraciones=[1,1,.75,.25,.75,.25],dinamicas=[0,.7,0,.24,.72,.3]),calla=Z),
 f=dict(A1='calla '*8+'dos dos dos sombra '*2,B1='dos dos dos sombra '*4,B2='dos dos dos sombra '*4,A2='dos dos dos sombra '*4,B3='calla '*8+'dos dos dos sombra '*2,C1='calla '*12+'dos dos dos sombra',B4='dos dos dos sombra '*4,A3='dos dos dos sombra '*3+'calla '*4))
# the metal is open on the off beat
T['ebm_chapa']=dict(reg=[42],u=dict(contra=dict(duraciones=[.5],dinamicas=[0,.6,0,.56,0,.6,0,.58]),
  fina=dict(duraciones=[.25],dinamicas=[.2,.12,.58,.16,.24,.12,.54,.3,.2,.14,.58,.12,.26,.16,.54,.2]),calla=Z),
 f=dict(A1='calla '*4+'contra '*12,B1='contra '*16,B2='fina '*15+'contra',A2='contra '*16,B3='contra '*8+'fina '*8,C1='calla '*8+'contra '*8,B4='fina '*15+'contra',A3='contra '*16,cierra='contra '*4+'calla '*4))
# the hands play a tumbao of two bars, with air
T['moto_mano']=dict(reg=[55,58,62,65],u=dict(
  dice=dict(alturas=[1,3,3,2,4,4,1],duraciones=[.75,.75,.5,.5,.5,.5,.5],dinamicas=[0,.5,0,.42,.6,.5,0]),
  sigue=dict(alturas=[2,1,3,2,4,4],duraciones=[.75,.75,1,.5,.5,.5],dinamicas=[.46,.4,0,.44,.62,.5]),
  pregunta=dict(alturas=[4,3,2,1,2,4],duraciones=[.75,.25,.5,1,.75,.75],dinamicas=[.5,.4,.58,0,.5,.56]),calla=Z),
 f=dict(abre='calla '*4+'dice sigue dice pregunta',A1='dice sigue dice pregunta '*4,B1='dice sigue calla pregunta '*4,B2='dice sigue dice pregunta '*4,A2='dice calla sigue calla '*4,B3='dice sigue dice pregunta '*4,C1='calla '*4+'dice calla sigue calla '+'dice sigue dice pregunta '*2,B4='dice sigue dice pregunta '*4,A3='dice sigue calla pregunta '*4,cierra='dice sigue dice pregunta '+'dice calla sigue calla'))
# bass: always this rhythm, two bars; the pitches move: root, octave, fifth. It leaves the first beat to the kick
R1=dict(duraciones=[.5,.5,.25,.5,.75,.5,.5,.5],dinamicas=[0,.8,0,.66,0,.76,0,.6]); R2=dict(duraciones=[.5,.5,.25,.5,.75,.25,.25,.5,.5],dinamicas=[0,.8,0,.62,0,.7,.5,0,.72])
T['ebm_bajo']=dict(reg='bajo',u=dict(baila=dict(alturas=[1,1,1,6,1,1,1,4],**R1),gira=dict(alturas=[1,1,1,4,1,6,4,1,1],**R2),
  anda=dict(alturas=[1,1,1,1,1,6,1,4],**R1),quieto=dict(alturas=[1,1,4],duraciones=[2.5,.5,1],dinamicas=[.7,0,.46]),calla=Z),
 f=dict(A1='baila gira '*7+'baila calla',B1='anda baila '*7+'anda calla',B2='anda baila '*7+'anda gira',A2='baila gira '*7+'baila calla',B3='anda baila '*7+'anda calla',C1='quieto '*8+'baila gira '*4,B4='anda baila '*7+'anda gira',A3='baila gira '*8,cierra='baila gira '*2+'calla '*4))
for x in T['ebm_bajo']['u'].values(): x['dinamicas']=[round(d*.55,3) for d in x['dinamicas']]
V='[[0],[1],[2],[3]]'
T['moto_acorde']=dict(reg='teclas',u=dict(
  palmera=dict(alturas=[1]*10,duraciones=[.5,.25,.5,.25,.5,.5,.5,.25,.5,.25],dinamicas=[.6,0,.5,0,.54,0,.5,0,.44,0],voces=V),
  aire=dict(alturas=[1]*6,duraciones=[.5,.25,.5,1.25,.5,1],dinamicas=[.58,0,.48,0,.5,0],voces=V),
  tiende=dict(alturas=[1],duraciones=[4],dinamicas=[.48],voces=V),calla=Z),
 f=dict(abre='tiende aire '*4,A1='aire '*8+'palmera aire '*4,B1='palmera '*16,B2='palmera '*3+'aire '+'palmera '*3+'aire '+'palmera '*8,A2='aire aire palmera aire '*4,B3='palmera '*16,C1='tiende '*16,B4='palmera '*16,A3='palmera aire '*8,cierra='aire '*6+'tiende tiende'))
T['ebm_canto']=dict(reg='voz',u=dict(una=dict(alturas=[3],duraciones=[4],dinamicas=[.36]),calla=Z),f=dict(C1='una una calla calla '*4,A3='calla '*8+'una calla '*4))
# the lead: whole phrases of two bars that can be sung, and then silence; the answer has another shape
T['can_pua']=dict(reg='canta',u=dict(
  popipi=m(8,(5,.5,.6),(5,.25,.42),(6,.75,.54),(5,.5,.46),(4,1.5,.6),(3,.5,.46),(4,.5,.5),(5,.25,.42),(6,.75,.58),(7,2.5,.6)),
  responde=m(8,(7,.75,.58),(6,.25,.42),(5,.5,.5),(6,1.5,.58),(4,.5,.46),(5,.5,.5),(3,1,.54),(2,.5,.44),(3,2.5,.54)),
  rueda=m(8,(3,.75,.52),(4,.75,.5),(6,1,.6),(5,.5,.46),(4,1,.52),(3,.75,.5),(4,.75,.52),(5,2.5,.58)),
  rueda_r=m(8,(6,.75,.56),(5,.75,.5),(3,1,.56),(4,.5,.46),(5,1.5,.56),(3,.5,.46),(2,3,.54)),
  canta=m(8,(4,1.5,.56),(6,.25,.42),(7,.25,.44),(8,1.5,.62),(7,.5,.46),(6,4,.54)),
  cola=m(4,(6,.25,.46),(7,.5,.54),(5,3.25,.48)),calla=Z),
 f=dict(abre='calla '*6+'canta',A1='calla '*8+'canta calla calla responde calla calla',B1='popipi calla calla responde calla calla '*2,B2='rueda calla calla rueda_r calla calla popipi calla calla cola calla calla calla',
  A2='rueda calla calla rueda_r calla calla canta '+'calla '*6,B3='calla '*8+'popipi calla calla responde calla calla',C1='calla '*4+'canta '+'calla '*10,B4='popipi calla calla responde calla calla rueda calla calla cola calla calla calla',A3='canta calla calla rueda_r calla calla popipi calla calla responde calla calla',cierra='calla calla canta calla calla calla calla'))
for x in T['can_pua']['u'].values(): x['dinamicas']=[round(max(0,d*1.5-.24),3) if d else 0 for d in x['dinamicas']]
T['ruido']=dict(reg=[48,55,60,64,69,76],u=dict(sube=dict(alturas=[1,2,3,4,5,6,1],duraciones=[.25,.25,.25,.25,.25,.75,2],dinamicas=[.4,.46,.5,.56,.62,.72,0]),calla=Z),
 f=dict(B2='calla '*15+'sube',C1='calla '*15+'sube'))
SUENA=dict(can_pua=dict(abre='arpa_al_reves',A1='marimba',B1='marimba marimba_rapida',B2='arpa arpa_rapida',A2='marimba_lenta arpa',B3='pviola marimba',C1='arpa_lenta',B4='marimba pviolin',A3='arpa marimba',cierra='arpa_al_reves'),
 moto_acorde={**{s:'teclas' for s,*_ in S},'C1':'violas'},ebm_canto=dict(C1='chelos',A3='clarinete'),ebm_bajo={s:'bajo' for s,*_ in S},ruido=dict(B2='burbuja',C1='estrellas'),
 moto_mano=dict(abre='mano_madera',A1='manos',B1='manos',B2='manos',A2='mano_madera',B3='manos',C1='mano_parche',B4='manos',A3='manos',cierra='mano_madera'))
SEM=int(os.environ.get('SEMILLA','0'))
if SEM: # another telling: other players for the lead, and the phrases change places. The harmony and the form stay
    import random; z=random.Random(SEM); fam=['marimba','arpa','pviola','pviolin']; w=fam[:]; z.shuffle(w); otra=dict(zip(fam,w)); fr=['popipi','rueda','canta']; q=fr[:]; z.shuffle(q); cam=dict(zip(fr,q))
    for s,v in SUENA['can_pua'].items():
        if s not in('abre','cierra'): SUENA['can_pua'][s]=' '.join(otra[x.split('_')[0]]+x[len(x.split('_')[0]):] for x in v.split())
    T['can_pua']['f']={s:' '.join(cam.get(x,x) for x in v.split()) for s,v in T['can_pua']['f'].items()}
BAJA={('ebm_canto','chelos'),('ebm_canto','clarinete')} # these go an octave down
SUAVE=.43
def largo(u): return sum(u['duraciones'])*(len(u['dinamicas'])//len(u['duraciones']) if len(u['dinamicas'])>len(u['duraciones']) else 1)
for n,t in T.items():
    U={}; A={}; nodos=[]; tot=0; cuerdo=t['reg'] if isinstance(t['reg'],str) else None
    for s,letra,cuantos in S:
        ac,cada=L[letra]; w=SUENA.get(n,{}).get(s,'').split(); j=0; antes='calla'; hubo=False; q=0; grupo={}; orden=[]
        for x in t['f'].get(s,'calla '*cuantos).split():
            if x=='calla': k='calla'
            else:
                if antes=='calla' and hubo: j+=1 # a silence passes the word
                k=x if not w else f'{x}__{w[j%len(w)]}'; hubo=True
                U[k]=t['u'][x] if not w else {**t['u'][x],'programas':[PROG[w[j%len(w)]]],**({'transportar':-13} if (n,w[j%len(w)].split('_')[0]) in BAJA else {})}
            antes=x; U.setdefault('calla',Z)
            i=int(q//(4*cada)); 
            if i not in grupo: grupo[i]=[]; orden.append(i)
            grupo[i].append(k); q+=largo(t['u'][x])
        assert abs(q-4*cuantos)<1e-6,(n,s,q/4); tot+=q; hijos=[]
        for i in orden:
            c=ac[i%4]; sube=AC[c][0]+[x+12 for x in AC[c][0]]
            r=dict(teclas=AC[c][0],bajo=PEDAL if letra=='C' else AC[CORRIDO[c] if s in DUDA else c][1],canta=(PENTA if s in DUDA else NEUTRO) if letra=='B' else AC[c][2],voz=AC[c][0])[cuerdo] if cuerdo else None
            nodos.append(f"  {s}_{i+1}_{c}: {{ "+(f'registro: {r}, ' if r else '')+f"forma: [{', '.join(grupo[i])}] }}"); hijos.append(f'{s}_{i+1}_{c}')
        nodos.append(f"  s_{s}: {{ forma: [{', '.join(hijos)}] }}")
    assert tot==4*sum(x[2] for x in S)
    o=[f"# {n}.yml: written by escribe.py. Piece, part, section, chord, bar",f"nombre: '{n}'","complementos: 'enchufes.py'","base: &base","  BPMs: [ 120 ]","  programas: [ 0 ]","  metro: 4/4","  letras: [ '-' ]",
       f"  registro: {t['reg'] if not cuerdo else NEUTRO}",*(['  transportar: -1'] if cuerdo else []),"  alturas: [1]","  duraciones: [1]","  dinamicas: [0]","  fluctuar: { dinamicas: 0.05 }","unidades:"]
    o+=[f'  {k}: '+b({**u,'dinamicas':[round(x*SUAVE,3) for x in u['dinamicas']]}) for k,u in U.items()]+nodos
    o+=[f"  {k}: {{ forma: [{', '.join('s_'+x for x in v)}] }}" for k,v in PLAN.items()]+['forma: [ '+', '.join(PLAN)+' ]']; open(f'{D}/{n}.yml','w').write('\n'.join(o)+'\n')
print(len(T),'trees',sum(x[2] for x in S),'bars; form',' '.join(x[1] for x in S[1:-1]))
