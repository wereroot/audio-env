"""escribe.py: the trees of `dias`, one a track, all with the same plan. The motifs are written here by hand; the section gives the pitches (registro) and can silence or move what is under it."""
import os,sys
D=os.path.dirname(os.path.abspath(__file__))
# section: (bass root set, upper set). The upper set hardly moves; the bass changes what it means.
B=dict(la=[33,36,38,40,43,45],re=[38,33,36,40,43,45],fa=[29,33,36,38,41,45],sol=[31,33,38,40,43,45])
U=dict(la=[57,60,62,64,67,69,72],re=[57,60,62,64,67,69,72],fa=[57,60,62,64,67,69,72],sol=[57,59,62,64,67,69,74])
S=[('puerta','la'),('asoma','la'),('entra','la'),('llega','la'),('camina','la'),('gira','re'),('corre','re'),('contesta','fa'),
   ('hueco','fa'),('espera','la'),('vuelve','la'),('motor','la'),('cruza','sol'),('insiste','re'),('afloja','la'),('queda','la')]
# Once a groove has formed and it is good to be in, it stays: these sections are said again so many times (16 bars are 31 seconds). Kick, snare and
# bass go on as they were, without the hole at the end of the eight; above them only one thing at a time comes in or leaves
SOSTIENE=dict(llega=2,corre=2,motor=3); OTRA={} # copy: (section, which one)
for s,n in SOSTIENE.items():
    for i in range(2,n+1): OTRA[f'{s}_{i}']=(s,i)
def copias(s): return [s]+[x for x,(o,_) in OTRA.items() if o==s]
S=[(x,h) for s,h in S for x in copias(s)]
PLAN=dict(planteo=['puerta','asoma','entra','llega'],cuerpo=['camina','gira','corre','contesta'],hueco_y_vuelta=['hueco','espera','vuelve','motor'],salida=['cruza','insiste','afloja','queda'])
def b(d): return '{ <<: *base, '+', '.join(f'{k}: {v}' for k,v in d.items())+' }'
T={}
# kick: whole, on the beat; the bar that turns has one more or one less
T['ebm_bombo']=dict(reg=[36],u=dict(
  cuatro=dict(duraciones=[1],dinamicas=[.9,.84,.88,.84]),
  dobla=dict(alturas=[1]*5,duraciones=[1,1,1,.75,.25],dinamicas=[.9,.84,.88,.84,.6]),
  falta=dict(duraciones=[1],dinamicas=[.9,.84,.88,0]),
  calla=dict(duraciones=[4],dinamicas=[0])),
 f=dict(_='cuatro cuatro cuatro dobla cuatro cuatro cuatro falta',camina='cuatro cuatro cuatro falta cuatro cuatro cuatro calla',contesta='cuatro cuatro cuatro calla cuatro cuatro cuatro falta',puerta='calla '*8,asoma='calla '*8,hueco='calla '*8,espera='calla '*7+'dobla',afloja='cuatro '*7+'falta',queda='cuatro cuatro cuatro falta calla calla calla calla'))
T['ebm_caja']=dict(reg=[42],u=dict(
  dos=dict(duraciones=[1],dinamicas=[0,.72,0,.74]),
  sombra=dict(alturas=[1]*6,duraciones=[1,1,.75,.25,.75,.25],dinamicas=[0,.72,0,.24,.74,.3]),
  calla=dict(duraciones=[4],dinamicas=[0])),
 f=dict(_='dos dos dos sombra dos dos sombra calla',**{k:'calla '*8 for k in('puerta','asoma','entra','hueco','espera','afloja','queda')},vuelve='calla '*4+'dos dos dos sombra'))
T['ebm_chapa']=dict(reg=[42],u=dict(
  sola=dict(duraciones=[.5],dinamicas=[0,.5,0,0,0,.42,0,0]),
  contra=dict(duraciones=[.5],dinamicas=[0,.6,0,.56,0,.6,0,.58]),
  fina=dict(duraciones=[.25],dinamicas=[.2,.12,.58,.16,.24,.12,.54,.3,.2,.14,.58,.12,.26,.16,.54,.2]),
  calla=dict(duraciones=[4],dinamicas=[0])),
 f=dict(_=('contra '*3+'calla ')*2,puerta='sola '*8,asoma='sola '*6+'contra contra',entra='calla '*4+'contra '*4,corre=('fina '*3+'calla ')*2,contesta='fina '*4+'sola '*4,hueco='calla '*4+'sola '*4,espera='sola '*8,motor=('fina '*3+'calla ')*2,cruza='calla '*4+'contra '*4,camina='calla '*2+'contra '*6,insiste='fina '*3+'calla '*2+'fina '*3,afloja='contra '*4+'sola '*4,queda='sola '*8))
# hands: they talk in a cycle of three bars, so they never fall twice in the same place of the eight
T['moto_mano']=dict(reg=[55,58,62,65],u=dict(
  dice=dict(alturas=[1,3,2,4,1,2],duraciones=[.75,.25,.5,1,.75,.75],dinamicas=[0,.55,.4,0,.6,.46]),
  sigue=dict(alturas=[2,1,3,3,4],duraciones=[.5,1,.25,.75,1.5],dinamicas=[.5,0,.6,.4,0]),
  pregunta=dict(alturas=[4,3,2,1,2],duraciones=[1.25,.25,.5,1,1],dinamicas=[0,.44,.6,.5,0]),
  calla=dict(duraciones=[4],dinamicas=[0])),
 f=dict(_='calla dice calla sigue calla pregunta calla dice',puerta='calla '*8,entra='calla pregunta calla dice calla sigue calla pregunta',llega='calla '*8,gira='sigue pregunta dice sigue pregunta dice sigue pregunta',contesta='calla '*8,hueco='dice calla calla calla sigue calla calla calla',espera='calla sigue calla pregunta calla dice calla sigue',motor='calla '*8,afloja='calla dice calla calla calla sigue calla calla',queda='dice calla sigue calla pregunta calla calla calla'))
# bass: it dances. Two bars that answer each other between the kicks, cut short, with the jump to the octave; the rhythm stays and the pitches move
R1=dict(duraciones=[.5,.25,.25,.5,.5,.5,.25,.5,.25,.25,.25],dinamicas=[.82,0,.6,0,.7,0,.78,0,.46,.66,0]) # 1, the last sixteenth, the "and" of 2 and of 3, two at the end
R2=dict(duraciones=[.5,.25,.25,.5,.25,.25,.5,.25,.25,.5,.25,.25],dinamicas=[0,.7,0,.8,0,.56,0,.74,0,.64,0,.6])
T['ebm_bajo']=dict(reg='B',u=dict(
  baila=dict(alturas=[1,1,1,1,6,1,1,1,5,6,1],**R1),gira=dict(alturas=[1,6,1,1,1,1,1,4,1,5,1,6],**R2),
  baila_a=dict(alturas=[1,1,1,1,6,1,4,1,1,6,1],**R1),gira_a=dict(alturas=[1,6,1,5,1,4,1,1,1,1,1,3],**R2),
  baila_b=dict(alturas=[1,1,6,1,1,1,5,1,4,1,1],**R1),
  larga=dict(alturas=[1,1],duraciones=[3,5],dinamicas=[.6,0]),
  calla=dict(duraciones=[4],dinamicas=[0])),
 f=dict(_='baila gira baila_a gira_a baila gira baila_b calla',**{k:'calla '*8 for k in('puerta','asoma','espera','queda')},entra='baila calla baila gira baila calla baila_a gira_a',
  hueco='larga larga calla calla calla calla',vuelve='larga larga baila gira baila_a gira_a',afloja='baila gira baila_b calla baila calla larga'))
for x in T['ebm_bajo']['u'].values(): x['dinamicas']=[round(d*.55,3) for d in x['dinamicas']] # the bass is touched, not struck
# the lead speaks in whole phrases of two bars, never two notes against two. The theme is po-pi-pi, pi-pi-ooo: it runs, stops on a long
# one, starts again the same way and goes somewhere else. The answer has another shape; the tail is what is left of it. Air between them
def m(l,*n): # n: (pitch, length, strength)
    a,d,f=zip(*n); assert abs(sum(d)-l)<1e-9,(l,sum(d)); return dict(alturas=list(a),duraciones=list(d),dinamicas=list(f))
T['can_pua']=dict(reg='U',u=dict(
  popipi=m(8,(2,.5,.6),(5,.25,.42),(5,.75,.5),(5,.25,.42),(6,.25,.48),(3,2,.64),(2,.5,.58),(5,.25,.42),(5,.5,.5),(7,.25,.6),(6,.5,.5),(5,.5,.46),(3,1.5,.54)),
  popipi_r=m(8,(6,.25,.46),(6,.25,.42),(4,.5,.58),(3,.5,.46),(4,.5,.5),(2,2,.6),(1,.75,.5),(3,.25,.42),(1,3,.56)),
  popipi_c=m(4,(2,.5,.5),(5,.25,.4),(5,.75,.46),(3,2.5,.5)),
  rueda=m(8,(1,.5,.5),(3,.25,.4),(4,.5,.48),(1,.5,.52),(3,.25,.42),(5,.75,.54),(1,.5,.54),(3,.25,.44),(6,1.5,.64),(5,.5,.48),(4,2.5,.54)),
  rueda_r=m(8,(7,.5,.6),(6,.25,.44),(4,.75,.5),(6,.5,.54),(4,.25,.42),(3,.75,.48),(4,.5,.5),(3,.25,.4),(1,4.25,.56)),
  rueda_c=m(4,(1,.5,.46),(3,.25,.4),(5,.5,.5),(4,2.75,.48)),
  tropieza=m(8,(4,.25,.5),(4,.5,.6),(5,.25,.44),(4,.5,.5),(2,1.5,.56),(4,.25,.48),(4,.5,.58),(5,.25,.46),(7,4,.64)),
  tropieza_r=m(8,(5,.25,.5),(3,.5,.58),(5,.25,.44),(3,.5,.52),(2,.75,.48),(3,.25,.42),(1,5.5,.58)),
  tropieza_c=m(4,(4,.25,.46),(4,.5,.54),(2,3.25,.48)),
  canta=m(8,(4,1.5,.56),(6,.25,.42),(5,.25,.44),(6,1.5,.62),(3,4.5,.52)),
  canta_r=m(8,(5,1,.54),(4,.5,.44),(3,.5,.46),(4,1.5,.56),(1,4.5,.5)),
  calla=dict(alturas=[1],duraciones=[4],dinamicas=[0])),
 f=dict(_='',puerta='calla calla calla canta calla canta_r',
  asoma='popipi calla popipi_r calla popipi_c calla',
  entra='rueda calla rueda_r calla rueda_c calla',
  camina='calla calla calla tropieza calla tropieza_r',
  contesta='canta calla canta_r calla popipi_c calla',
  hueco='canta calla calla popipi_r calla calla',
  espera='tropieza calla tropieza_r calla tropieza_c calla',
  vuelve='popipi calla rueda calla rueda_r',
  cruza='canta calla popipi_r calla rueda_c calla',
  afloja='rueda calla popipi_r calla calla tropieza_c',
  queda='popipi calla calla canta_r calla calla'))
# keys: two chords in parallel fourths, struck and let go
V='[[0],[2],[4]]'
T['moto_acorde']=dict(reg='U',u=dict(
  golpe=dict(alturas=[1,2,1],duraciones=[.75,.75,2.5],dinamicas=[0,.44,0],voces=V),
  dos=dict(alturas=[1,3,1,2],duraciones=[.5,1,.75,1.75],dinamicas=[0,.46,0,.38],voces=V),
  queda_a=dict(alturas=[2,1],duraciones=[3,1],dinamicas=[.4,0],voces=V),
  calla=dict(duraciones=[4],dinamicas=[0])),
 f=dict(_='calla '*8,camina='golpe calla golpe calla dos calla golpe dos',gira='dos calla golpe calla dos calla golpe calla',contesta='queda_a calla queda_a calla dos dos queda_a calla',hueco='calla calla queda_a calla calla calla queda_a calla',motor='golpe golpe dos golpe golpe golpe dos dos',cruza='queda_a dos queda_a dos queda_a dos queda_a dos',afloja='golpe calla calla calla golpe calla calla calla'))
# the voice that answers: twice in the piece, low, and only the end of a phrase
T['ebm_canto']=dict(reg='U',u=dict(
  resto=dict(alturas=[6,5,3,1],duraciones=[1.5,.5,3,3],dinamicas=[.4,.34,.42,0]),
  otro=dict(alturas=[7,5,6,1],duraciones=[.75,.75,3.5,3],dinamicas=[.36,.34,.42,0]),
  calla=dict(duraciones=[4],dinamicas=[0])),
 f=dict(_='calla '*8,contesta='calla calla calla calla resto calla calla',cruza='calla calla resto calla calla otro',insiste='calla calla calla calla calla calla otro'))
# small noises: they answer in the holes, or fall right before a change. Who makes each one is in reparto.py
T['ruido']=dict(reg=[48,55,60,64,69,76],u=dict(
  uno=dict(alturas=[1,3,1],duraciones=[2.5,1,.5],dinamicas=[0,.7,0]),
  dos=dict(alturas=[4,1,2,1],duraciones=[.75,1.75,.5,1],dinamicas=[.6,0,.74,0]),
  sube=dict(alturas=[1,2,3,4,5,6,1],duraciones=[.25,.25,.25,.25,.25,.75,2],dinamicas=[.4,.46,.5,.56,.62,.72,0]),
  largo=dict(alturas=[2,1],duraciones=[3.5,.5],dinamicas=[.66,0]),
  salpica=dict(alturas=[5,1,3,6,1],duraciones=[.25,1.25,.25,.75,1.5],dinamicas=[.62,0,.5,.7,0]),
  calla=dict(duraciones=[4],dinamicas=[0])),
 f=dict(_='calla calla calla uno calla calla calla sube',puerta='calla calla largo calla calla calla uno calla',asoma='calla calla calla dos calla calla calla sube',
  entra='calla calla calla uno calla calla calla salpica',camina='uno calla calla calla dos calla calla largo',contesta='calla uno calla calla calla salpica calla sube',
  hueco='calla calla largo calla calla calla dos calla',espera='calla salpica calla calla calla largo calla sube',vuelve='calla uno calla calla calla dos calla sube',
  cruza='calla calla calla salpica calla calla calla largo',afloja='calla dos calla calla calla largo calla calla',queda='calla calla uno calla calla calla largo calla'))
# Few noises: they distract. One in each section and no more, once at its first place and once at its last, and in one of every three none
for i,(s,_) in enumerate(S):
    v=T['ruido']['f'].get(s,T['ruido']['f']['_']).split(); q=[j for j,x in enumerate(v) if x!='calla']; j=None if i%3==2 or not q else q[0] if i%2 else q[-1]
    T['ruido']['f'][s]=' '.join(x if k==j else 'calla' for k,x in enumerate(v))
# The drift. In these sections the lead, the hands and the keys say the same motif, begun together. Then one hurries and
# the others hold back, a few beats a minute, a little more with every note: nobody hears it start. In the middle they are the farthest
# apart, and they come back the same way until the last bar finds them together. Kick and bass do not move.
import math
# in each eight turns every track is silent in some, so that the others are heard; never in the first or the last
# the rhythm that all of them share is the theme: its first bar and its second, and after them the answer
RITMOS=[([.5,.25,.75,.25,.25,2],[.6,.42,.5,.42,.48,.64]),([.5,.25,.5,.25,.5,.5,1.5],[.58,.42,.5,.6,.5,.46,.54]),([.25,.25,.5,.5,.5,2],[.46,.42,.58,.46,.5,.6]),([.75,.25,3],[.5,.42,.56])]
ORDEN=[0,1,2,3]*4
ARCOS=[copias('llega'),['gira']+copias('corre'),copias('motor'),['insiste']]; SEPARA=[0,.5,0,.5] # how much of the drift each arc has: in the first and the third they stay together
AIRE=[{6,7},set(range(8,12)),set(range(8,16)),set()] # bars of each arc where the lead is silent and the groove is alone
def deriva(n,x,lineas,callan,**mas): # x: how late (or early, below 0) it is at the farthest, in quarters for each eight bars
    for a,sep,aire in zip(ARCOS,SEPARA,AIRE):
        Q=32*len(a); pasa=lambda q: round(q+x*sep*len(a)*math.sin(math.pi*q/Q)**2,4); q=0; v=[]
        for i in range(Q//4):
            u=[]; R,F=RITMOS[ORDEN[i%16]]; F=[0]*len(F) if (i%8 in callan and 0<i<Q//4-1) or (n=='can_pua' and i in aire) else F; h=lineas[i%4]
            for d in R: u.append(round(pasa(q+d)-pasa(q),4)); q+=d
            T[n]['u'][f'{a[0]}{i}']=dict(alturas=[h[y%len(h)] for y in range(len(R))],duraciones=u,dinamicas=F,**mas); v.append((q,f'{a[0]}{i}'))
        for i,k in enumerate(a): T[n]['f'][k]=' '.join(y for z,y in v if 32*i<z<=32*i+32)
    print(n,'between %.0f and %.0f bpm'%tuple(122/(1+w*abs(x)*max(SEPARA)*math.pi/32) for w in(1,-1)))
deriva('can_pua',-.5,[[2,5,5,5,6,3],[2,5,5,7,6,5,3],[6,6,4,3,4,2],[1,3,1]],())
deriva('moto_mano',.5,[[1,3,3,3,4,2],[1,3,3,4,3,2,1],[4,4,2,1,2,1],[1,2,1]],(1,3,4))
deriva('moto_acorde',.25,[[1,2,2,2,3,1],[1,2,2,3,2,2,1],[3,3,2,1,2,1],[1,2,1]],(1,2,3,5,6),voces='[[0],[2]]')
# the copies: the same bars, and the hole of the last one only at the end of the whole stay
for n,t in T.items():
    for s in SOSTIENE:
        c=copias(s); v=t['f'].get(s,t['f']['_']).split()
        if n in('can_pua','moto_mano','moto_acorde'): continue # deriva wrote them
        for i,x in enumerate(c):
            w=v[:]
            if n in('ebm_bombo','ebm_caja','ebm_bajo','ebm_chapa') and x!=c[-1]: w[-1]=w[0]
            if n=='ebm_chapa': w=[('contra','fina','contra')[i%3] if y!='calla' else y for y in w]
            if n=='ruido' and x!=c[-1]: w=['calla']*8
            t['f'][x]=' '.join(w)
# the lead breathes: from hardly there to clear, some 9 dB inside each turn
for x in T['can_pua']['u'].values(): x['dinamicas']=[round(max(0,d*1.5-.24),3) if d else 0 for d in x['dinamicas']]
# who plays each section: names of bancos/programas.py. The question takes one, the answer the next one, and so on
SUENA=dict(
 can_pua=dict(puerta='arpa_al_reves',asoma='marimba arpa_rapida',entra='pviola_rapida marimba_lenta',llega='marimba marimba marimba_rapida',camina='clarinete_lenta clarinete',gira='arpa arpa_rapida arpa_lenta',corre='pviolin_rapida pviolin pviolin_lenta',contesta='clarinete marimba_lenta',hueco='arpa_al_reves marimba_lenta',espera='arpa_lenta pviola_rapida',vuelve='pviolin_rapida fagot',motor='pulsada',cruza='arpa_al_reves clarinete',insiste='pviola pviola_rapida pviola_lenta',afloja='marimba_lenta arpa_rapida',queda='arpa_al_reves arpa_lenta'),
 moto_acorde=dict(puerta='teclas',asoma='teclas',entra='teclas',llega='pviola_lenta',camina='arpa',gira='teclas',corre='teclas',contesta='violas',hueco='violas',espera='teclas',vuelve='teclas',motor='teclas',cruza='chelos',insiste='marimba_lenta marimba_rapida',afloja='violas',queda='teclas'),
 ebm_canto=dict(puerta='fagot',asoma='fagot',entra='fagot',llega='fagot',camina='fagot',gira='fagot',corre='fagot',contesta='fagot_lenta',hueco='fagot',espera='fagot',vuelve='fagot',motor='fagot',cruza='clarinete fagot_rapida',insiste='chelos_lenta',afloja='fagot',queda='fagot'),
 ebm_bajo=dict(puerta='bajo',asoma='bajo',entra='pbajo',llega='bajo',camina='bajo',gira='bajo',corre='bajo',contesta='pbajo',hueco='pbajo',espera='bajo',vuelve='bajo',motor='bajo',cruza='bajo',insiste='bajo',afloja='pbajo',queda='bajo'),
 ruido=dict(puerta='radio',asoma='burbuja',entra='boing',llega='marciano',camina='ranas burbuja',gira='glitch',corre='boing ovni',contesta='burbuja estrellas',hueco='ranas radio',espera='marciano estrellas',vuelve='boing glitch',motor='ovni',cruza='burbuja ranas',insiste='glitch',afloja='estrellas marciano',queda='radio ranas'),
 moto_mano=dict(puerta='manos',asoma='manos',entra='mano_madera',llega='manos',camina='manos',gira='mano_parche',corre='manos',contesta='manos',hueco='manos',espera='mano_madera manos',vuelve='manos',motor='manos',cruza='manos',insiste='mano_parche',afloja='mano_madera',queda='manos'))
# SEMILLA, when it is not 0, tells the piece again another way: the phrases change places, and so do those who play them. Form, base and theme stay
SEM=int(os.environ.get('SEMILLA','0'))
if SEM:
    import random; z=random.Random(SEM); fr=['popipi','rueda','tropieza']; ot=fr[:]; z.shuffle(ot); otra=dict(zip(fr,ot))
    for s in T['can_pua']['f']: T['can_pua']['f'][s]=' '.join(otra.get(x.split('_')[0],x.split('_')[0])+x[len(x.split('_')[0]):] for x in T['can_pua']['f'][s].split())
    for n in('can_pua','moto_acorde','ruido'): # nobody plays two sections in a row
        k=[s for s in SUENA[n] if n!='can_pua' or s not in('puerta','queda')]; v=[SUENA[n][s] for s in k]; best=(99,v)
        for _ in range(200):
            z.shuffle(v); c=sum(bool({x.split('_')[0] for x in a.split()}&{x.split('_')[0] for x in b.split()}) for a,b in zip(v,v[1:]))
            if c<best[0]: best=(c,v[:])
        SUENA[n].update(zip(k,best[1]))
# Like a painting: from one section to the next only one of them changes its player, by turns, and the others stay. So each is heard for some three
# sections, and the piece goes to another place without a seam. A phrase and its answer are of the same family, in its different ways
TURNO=['can_pua','moto_acorde','moto_mano']; ORIG=[x for x,_ in S if x not in OTRA]
for n in TURNO:
    w=SUENA[n]; ahora=None
    for i,x in enumerate(ORIG):
        if ahora is None or TURNO[i%3]==n: ahora=w[x]
        fam=ahora.split()[0].split('_')[0]; w[x]=' '.join(y for y in ahora.split() if y.split('_')[0]==fam)
    if '-v' in sys.argv: print(n,[w[x] for x in ORIG])
for w in SUENA.values(): # a copy keeps the players of its section, and begins with the next one
    for x,(s,i) in OTRA.items(): q=w[s].split(); w[x]=' '.join(q[(i-1)%len(q):]+q[:(i-1)%len(q)])
sys.path.insert(0,os.path.join(D,'../../bancos')); from programas import N as PROG
GRAVE={('ebm_canto','fagot'),('ebm_canto','chelos'),('moto_acorde','chelos'),('can_pua','fagot')} # these go an octave down
for n,w in SUENA.items():
    t=T[n]; u={}; f={}
    for s,_ in S:
        q=w[s].split(); j=0; f[s]=[]; antes='calla'
        for x in t['f'].get(s,t['f']['_']).split():
            if x=='calla': f[s].append(x); u[x]=t['u'][x]; antes=x; continue
            if antes=='calla' and any(y!='calla' for y in f[s]): j+=1 # a silence passes the word
            p=q[j%len(q)]; k=f'{x}__{p}'; f[s].append(k); antes=x; u[k]={**t['u'][x],'programas':[PROG[p]]}
            if (n,p.split('_')[0]) in GRAVE: u[k]['transportar']=-13
        f[s]=' '.join(f[s])
    t['u'],t['f']=u,{'_':'',**f}
SUAVE=.43 # no velocity reaches 50: a rounder tone; the level and the compressor of suena.sh give the pressure back
def largo(u): return sum(u['duraciones'])*max(1,len(u['dinamicas'])//len(u['duraciones'])) if len(u['duraciones'])<len(u['dinamicas']) else sum(u['duraciones'])
TOT={}
for n,t in T.items():
    # everything with a pitch goes a semitone down: the kick rings at G sharp
    o=[f"# {n}.yml: written by escribe.py; the plan is the same in every track",f"nombre: '{n}'","complementos: 'enchufes.py'","base: &base",
       "  BPMs: [ 122 ]","  programas: [ 0 ]","  metro: 4/4","  letras: [ '-' ]",f"  registro: {t['reg'] if isinstance(t['reg'],list) else (B if t['reg']=='B' else U)['la']}",*(['  transportar: -1'] if t['reg'] in('B','U') else []),"  alturas: [1]","  duraciones: [1]","  dinamicas: [0]","  fluctuar: { dinamicas: 0.05 }","unidades:"]
    for k,u in t['u'].items(): o.append(f'  {k}: '+b({**u,'dinamicas':[round(x*SUAVE,3) for x in u['dinamicas']]}))
    for s,h in S:
        f=t['f'].get(s,t['f']['_']).split(); L=sum(largo(t['u'][x]) for x in f); TOT[n]=TOT.get(n,0)+L
        r='' if isinstance(t['reg'],list) else f"registro: {(B if t['reg']=='B' else U)[h]}, "
        o.append(f"  s_{s}: {{ {r}forma: [{', '.join(f)}] }}")
    for k,v in PLAN.items(): o.append(f"  {k}: {{ forma: [{', '.join('s_'+y for x in v for y in copias(x))}] }}")
    o.append('forma: [ '+', '.join(PLAN)+' ]'); open(f'{D}/{n}.yml','w').write('\n'.join(o)+'\n')
assert all(abs(x-32*len(S))<1e-2 for x in TOT.values()),TOT
print(len(T),'trees',len(S)*8,'bars',round(len(S)*32*60/122),'s')
