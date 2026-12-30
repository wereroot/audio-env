"""escribe.py: the trees of `menor`. The harmony is a level of the tree: piece, part, section, chord, bar. Three turns of four chords, all in natural
minor: no leading tone, nobody asks to be resolved. The large form is ABBA BCBA, and each letter has its own harmonic rhythm: two bars a chord, one, four."""
import os,sys
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,'../../bancos')); from programas import N as PROG
# chord: what the keys hold (four voices that hardly move), the bass (root, 3rd, 4th, 5th, 7th, octave), what the lead can say over it
AC=dict(
 lam=([57,60,64,67],[33,36,38,40,43,45],[57,60,62,64,67,69,72]),
 rem=([57,60,62,65],[38,41,43,45,48,50],[57,60,62,64,67,69,72]),
 do=([55,60,62,64],[36,38,41,43,45,48],[57,60,62,64,67,69,72]),
 fa=([53,57,60,64],[29,33,36,36,40,41],[57,60,62,65,67,69,72]),
 sol=([55,60,62,65],[31,33,36,38,41,43],[57,60,62,65,67,69,72])) # without its third: neither major nor minor
PEDAL=AC['do'][1]; NEUTRO=[57,60,62,65,67,69,72]; PENTA=[55,57,60,62,64,67,69] # the second one a step lower: its phrases come to rest away from the chord
# letter: (chords, bars each, bars of the section): always sixteen bars
# The chords hardly change; what changes is what one takes them for. A, at home in A: one, four, three, four. It ends in D minor, its fourth. B begins
# on that same D minor and it is now the first: one, minor fifth, four, minor fifth; the fifth has no leading tone, it does not send anybody home, and
# it is the chord that was home before. So B goes back to A by itself. C, at home in C, over a bass that does not move: the same D minor is now a
# second: two, one, four, one
L=dict(A=(['lam','rem','do','rem'],2),B=(['rem','lam','sol','lam'],1),C=(['rem','do','fa','do'],4))
S=[('abre','A',8),('A1','A',16),('B1','B',16),('B2','B',16),('A2','A',16),('B3','B',16),('C1','C',16),('B4','B',16),('A3','A',16),('cierra','A',8)]
# Two or three homes at once. The first time a letter comes, the bass says the root of each chord. When it comes back the chords are the same and the
# bass says another one that has the same notes: the keys are at home in one place, the bass in another, and the lead comes to rest in a third
CORRIDO=dict(lam='rem',rem='lam',do='lam',sol='do',fa='rem'); DUDA=['B2','A2','B4']
PLAN=dict(entrada=['abre'],abba=['A1','B1','B2','A2'],bcba=['B3','C1','B4','A3'],salida=['cierra'])
def b(d): return '{ <<: *base, '+', '.join(f'{k}: {v}' for k,v in d.items())+' }'
def m(l,*n):
    a,d,f=zip(*n); assert abs(sum(d)-l)<1e-9,(l,sum(d)); return dict(alturas=list(a),duraciones=list(d),dinamicas=list(f))
Z=dict(alturas=[1],duraciones=[4],dinamicas=[0]); T={}
# each track: its bars (units) and, for each section, what it does in its bars, one name a bar; '|' only helps to read
T['ebm_bombo']=dict(reg=[36],u=dict(
  cuatro=dict(duraciones=[1],dinamicas=[.9,.84,.88,.84]),dobla=dict(alturas=[1]*5,duraciones=[1,1,1,.75,.25],dinamicas=[.9,.84,.88,.84,.6]),falta=dict(duraciones=[1],dinamicas=[.9,.84,.88,0]),calla=Z),
 f=dict(A1='cuatro '*7+'dobla '+'cuatro '*7+'falta',B1='cuatro '*7+'dobla '+'cuatro '*7+'falta',B2='cuatro '*7+'dobla '+'cuatro '*7+'falta',A2='cuatro '*11+'falta '+'calla '*4,B3='cuatro '*15+'calla',
  C1='cuatro '*15+'falta',B4='cuatro '*7+'dobla '+'cuatro '*7+'falta',A3='cuatro '*7+'dobla '+'cuatro '*8))
T['ebm_caja']=dict(reg=[42],u=dict(dos=dict(duraciones=[1],dinamicas=[0,.72,0,.74]),sombra=dict(alturas=[1]*6,duraciones=[1,1,.75,.25,.75,.25],dinamicas=[0,.72,0,.24,.74,.3]),calla=Z),
 f=dict(B1='dos dos dos sombra '*4,B2='dos dos dos sombra '*4,A2='dos dos dos sombra '*2+'dos dos dos calla '+'calla '*4,B3='calla '*8+'dos dos dos sombra '*2,B4='dos dos dos sombra '*4,A3='dos dos dos sombra '*2+'calla '*8))
T['ebm_chapa']=dict(reg=[42],u=dict(sola=dict(duraciones=[.5],dinamicas=[0,.5,0,0,0,.42,0,0]),contra=dict(duraciones=[.5],dinamicas=[0,.6,0,.56,0,.6,0,.58]),
  fina=dict(duraciones=[.25],dinamicas=[.2,.12,.58,.16,.24,.12,.54,.3,.2,.14,.58,.12,.26,.16,.54,.2]),calla=Z),
 f=dict(abre='calla '*4+'sola '*4,A1='sola '*8+'contra '*8,B1='contra '*16,B2='fina '*15+'contra',A2='contra '*12+'sola '*4,B3='contra '*16,C1='sola '*16,B4='fina '*15+'contra',A3='contra '*8+'sola '*8,cierra='sola '*4+'calla '*4))
T['moto_mano']=dict(reg=[55,58,62,65],u=dict(dice=dict(alturas=[1,3,2,4,1,2],duraciones=[.75,.25,.5,1,.75,.75],dinamicas=[0,.55,.4,0,.6,.46]),sigue=dict(alturas=[2,1,3,3,4],duraciones=[.5,1,.25,.75,1.5],dinamicas=[.5,0,.6,.4,0]),
  pregunta=dict(alturas=[4,3,2,1,2],duraciones=[1.25,.25,.5,1,1],dinamicas=[0,.44,.6,.5,0]),calla=Z),
 f=dict(A1='calla '*8+'dice calla sigue calla '*2,B1='dice calla sigue pregunta '*4,B2='dice calla sigue pregunta '*4,A2='dice calla sigue calla '*4,B3='calla '*8+'dice calla sigue calla '*2,C1='dice sigue pregunta calla '*4,B4='dice calla sigue pregunta '*4,A3='dice calla sigue calla '*3+'calla '*4))
# bass: the same drawing in every bar, two bars that answer each other; it is the chord that moves it. In C it does not move at all
R1=dict(duraciones=[.5,.25,.25,.5,.5,.5,.25,.5,.25,.25,.25],dinamicas=[.82,0,.6,0,.7,0,.78,0,.46,.66,0]); R2=dict(duraciones=[.5,.25,.25,.5,.25,.25,.5,.25,.25,.5,.25,.25],dinamicas=[0,.7,0,.8,0,.56,0,.74,0,.64,0,.6])
T['ebm_bajo']=dict(reg='bajo',u=dict(baila=dict(alturas=[1,1,1,1,6,1,1,1,4,6,1],**R1),gira=dict(alturas=[1,6,1,1,1,1,1,4,1,5,1,6],**R2),anda=dict(alturas=[1,1,1,1,1,1,4,1,1,6,1],**R1),
  quieto=dict(alturas=[1,1,6,1,1],duraciones=[1.75,.25,.5,1,.5],dinamicas=[.72,0,.5,0,.44]),calla=Z),
 f=dict(A1='baila gira '*7+'baila calla',B1='anda '*15+'calla',B2='anda '*15+'calla',A2='baila gira '*5+'baila calla '+'calla '*4,B3='anda '*15+'calla',C1='quieto '*15+'calla',B4='anda '*15+'calla',A3='baila gira '*8))
for x in T['ebm_bajo']['u'].values(): x['dinamicas']=[round(d*.55,3) for d in x['dinamicas']]
# keys: they say the harmony, so that it is heard. In A it sounds long and is answered by two short ones; in B every chord falls on the one and again before the three
V='[[0],[1],[2],[3]]'
T['moto_acorde']=dict(reg='teclas',u=dict(larga=dict(alturas=[1,1],duraciones=[3.25,.75],dinamicas=[.6,0],voces=V),cortas=dict(alturas=[1]*5,duraciones=[.75,.5,1,.75,1],dinamicas=[0,.5,0,.44,0],voces=V),
  paso=dict(alturas=[1]*4,duraciones=[1.25,.25,1.5,1],dinamicas=[.6,0,.48,0],voces=V),paso_b=dict(alturas=[1]*5,duraciones=[1.25,.25,.75,.75,1],dinamicas=[.6,0,.46,0,.42],voces=V),
  tiende=dict(alturas=[1],duraciones=[4],dinamicas=[.5],voces=V),calla=Z),
 f=dict(abre='larga cortas '*4,A1='larga cortas '*8,B1='paso paso paso paso_b '*4,B2='paso paso paso paso_b '*4,A2='larga cortas '*8,B3='paso paso paso paso_b '*4,C1='tiende larga cortas calla '*4,B4='paso paso paso paso_b '*4,A3='larga cortas '*8,cierra='larga cortas '*3+'tiende larga'))
# the voice below, only in C and at the end: one note for each chord
T['ebm_canto']=dict(reg='voz',u=dict(una=dict(alturas=[3],duraciones=[4],dinamicas=[.36]),fin=dict(alturas=[3,1],duraciones=[2,2],dinamicas=[.3,0]),calla=Z),f=dict(C1='una fin calla calla '*4,A3='calla '*8+'una fin '*4))
# the lead speaks over the chord in A, in phrases of two bars, one chord yes and one no; in B it floats over all of them, with notes that belong to the four; in C it is silent
T['can_pua']=dict(reg='canta',u=dict(
  popipi=m(8,(2,.5,.6),(5,.25,.42),(5,.75,.5),(5,.25,.42),(6,.25,.48),(4,2,.64),(2,.5,.58),(5,.25,.42),(5,.5,.5),(7,.25,.6),(6,.5,.5),(5,.5,.46),(4,1.5,.54)),
  responde=m(8,(6,.25,.46),(6,.25,.42),(4,.5,.58),(3,.5,.46),(4,.5,.5),(2,2,.6),(1,.75,.5),(3,.25,.42),(2,3,.56)),
  rueda=m(8,(1,.5,.5),(3,.25,.4),(4,.5,.48),(1,.5,.52),(3,.25,.42),(5,.75,.54),(1,.5,.54),(3,.25,.44),(6,1.5,.64),(5,.5,.48),(4,2.5,.54)),
  rueda_r=m(8,(7,.5,.6),(6,.25,.44),(4,.75,.5),(6,.5,.54),(4,.25,.42),(3,.75,.48),(4,.5,.5),(3,.25,.4),(2,4.25,.56)),
  canta=m(8,(4,1.5,.56),(6,.25,.42),(5,.25,.44),(6,1.5,.62),(4,4.5,.52)),
  cola=m(4,(4,.25,.46),(4,.5,.54),(2,3.25,.48)),calla=Z),
 f=dict(abre='calla '*6+'canta',A1='calla '*8+'canta calla calla responde calla calla',B1='calla '*8+'popipi calla calla responde calla calla',B2='rueda calla calla rueda_r calla calla popipi calla calla cola calla calla calla',
  A2='rueda calla calla rueda_r calla calla canta '+'calla '*6,B3='calla '*16,C1='calla '*16,B4='popipi calla calla responde calla calla rueda calla calla cola calla calla calla',A3='canta calla calla rueda_r calla calla popipi calla calla responde calla calla',cierra='calla calla canta calla calla calla calla'))
for x in T['can_pua']['u'].values(): x['dinamicas']=[round(max(0,d*1.5-.24),3) if d else 0 for d in x['dinamicas']]
# noises: four in the whole piece, where the letter changes
T['ruido']=dict(reg=[48,55,60,64,69,76],u=dict(sube=dict(alturas=[1,2,3,4,5,6,1],duraciones=[.25,.25,.25,.25,.25,.75,2],dinamicas=[.4,.46,.5,.56,.62,.72,0]),largo=dict(alturas=[2,1],duraciones=[3.5,.5],dinamicas=[.66,0]),calla=Z),
 f=dict(A1='calla '*15+'largo',A2='calla '*13+'largo calla calla',B3='calla '*15+'sube',A3='calla '*11+'largo '+'calla '*4))
# who plays: one of them changes at a time
SUENA=dict(can_pua=dict(abre='arpa_al_reves',A1='marimba',B1='marimba marimba_rapida',B2='arpa arpa_rapida',A2='arpa_lenta arpa',B3='arpa',C1='arpa',B4='pviolin pviolin_rapida',A3='marimba_lenta marimba',cierra='arpa_al_reves'),
 moto_acorde={**{s:'teclas' for s,*_ in S},'C1':'violas'},ebm_canto=dict(C1='chelos',A3='clarinete'),ebm_bajo={s:'bajo' for s,*_ in S},ruido=dict(A1='radio',A2='estrellas',B3='burbuja',A3='ovni'),
 moto_mano=dict(A1='manos',B1='manos',B2='manos',A2='mano_madera',B3='mano_madera',C1='mano_parche',B4='manos',A3='manos'))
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
