"""escribe.py: the trees of `dias`, one a track, all with the same plan. The motifs are written here by hand; the section gives the pitches (registro) and can silence or move what is under it."""
import os
D=os.path.dirname(os.path.abspath(__file__))
# section: (bass root set, upper set). The upper set hardly moves; the bass changes what it means.
B=dict(la=[33,36,38,40,43,45],re=[38,33,36,40,43,45],fa=[29,33,36,38,41,45],sol=[31,33,38,40,43,45])
U=dict(la=[57,60,62,64,67,69,72],re=[57,60,62,64,67,69,72],fa=[57,60,62,64,67,69,72],sol=[57,59,62,64,67,69,74])
S=[('puerta','la'),('asoma','la'),('entra','la'),('llega','la'),('camina','la'),('gira','re'),('corre','re'),('contesta','fa'),
   ('hueco','fa'),('espera','la'),('vuelve','la'),('motor','la'),('cruza','sol'),('insiste','re'),('afloja','la'),('queda','la')]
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
# the lead says one clear thing in each section: a question of one bar, a bar of silence, the answer with the same rhythm that
# comes home, silence; then the same question again, and another ending
def m(a,d,f): assert len(a)==len(d)==len(f) and sum(d)==4; return dict(alturas=a,duraciones=d,dinamicas=f)
LLAMA=[.5,.5,.5,1,1.5]; SALTA=[.75,.75,.5,.5,1.5]; REPICA=[.25,.25,.5,1,2]; SUBE=[.5,.5,1.5,1.5]; ANCHA=[1.5,2.5]
fl=[.5,.42,.46,.64,.52]; fs=[.6,.46,.54,.44,.6]; fr=[.42,.46,.62,.5,.56]; fu=[.44,.5,.64,.5]; fa=[.6,.5]
T['can_pua']=dict(reg='U',u=dict(
  llama=m([5,5,4,5,2],LLAMA,fl),llama_r=m([4,4,3,2,1],LLAMA,fl),llama_f=m([5,5,4,3,1],LLAMA,fl),
  salta=m([1,4,1,4,6],SALTA,fs),salta_r=m([6,4,3,2,1],SALTA,fs),salta_f=m([1,4,1,4,1],SALTA,fs),
  repica=m([6,6,6,5,4],REPICA,fr),repica_r=m([4,4,4,3,1],REPICA,fr),repica_f=m([6,6,6,4,1],REPICA,fr),
  sube=m([2,4,7,6],SUBE,fu),sube_r=m([6,4,2,1],SUBE,fu),sube_f=m([2,4,7,4],SUBE,fu),
  ancha=m([4,6],ANCHA,fa),ancha_r=m([3,1],ANCHA,fa),
  calla=dict(alturas=[1],duraciones=[4],dinamicas=[0])),
 f=dict(_='',puerta='calla calla calla calla ancha calla ancha_r calla',
  asoma='llama calla llama_r calla llama calla llama_f calla',
  entra='salta calla salta_r calla salta calla salta_f calla',
  camina='calla calla calla calla repica calla repica_r calla',
  contesta='sube calla sube_r calla sube calla sube_f calla',
  hueco='ancha calla ancha_r calla calla calla llama calla',
  espera='repica calla repica_r calla repica calla repica_f calla',
  vuelve='llama calla llama_r calla salta calla salta_r calla',
  cruza='sube calla sube_r calla ancha calla ancha_r calla',
  afloja='salta calla salta_r calla llama calla llama_f calla',
  queda='llama calla calla calla llama_r calla calla calla'))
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
# The drift. In these sections the lead, the hands and the keys say the same motif, begun together. Then one hurries and
# the others hold back, a few beats a minute, a little more with every note: nobody hears it start. In the middle they are the farthest
# apart, and they come back the same way until the last bar finds them together. Kick and bass do not move.
import math
# in each eight turns every track is silent in some, so that the others are heard; never in the first or the last
# the two rhythms that all of them share turn by turn: the call three times, and the jump
RITMOS=[(LLAMA,[.6,.46,.52,.64,.5]),(SALTA,[.62,.44,.54,.42,.6])]
ORDEN=[0,0,0,1]*4
ARCOS=[['llega'],['gira','corre'],['motor'],['insiste']]
def deriva(n,x,lineas,callan,**mas): # x: how late (or early, below 0) it is at the farthest, in quarters for each eight bars
    for a in ARCOS:
        Q=32*len(a); pasa=lambda q: round(q+x*len(a)*math.sin(math.pi*q/Q)**2,4); q=0; v=[]
        for i in range(Q//4):
            u=[]; R,F=RITMOS[ORDEN[i%16]]; F=[0]*len(F) if i%8 in callan and 0<i<Q//4-1 else F; h=lineas[i%4]
            for d in R: u.append(round(pasa(q+d)-pasa(q),4)); q+=d
            T[n]['u'][f'{a[0]}{i}']=dict(alturas=[h[y%len(h)] for y in range(len(R))],duraciones=u,dinamicas=F,**mas); v.append((q,f'{a[0]}{i}'))
        for i,k in enumerate(a): T[n]['f'][k]=' '.join(y for z,y in v if 32*i<z<=32*i+32)
    print(n,'between %.0f and %.0f bpm'%tuple(122/(1+w*abs(x)*math.pi/32) for w in(1,-1)))
deriva('can_pua',-.5,[[5,5,4,5,2],[4,4,3,2,1],[5,5,4,5,2],[1,4,1,4,1]],(2,5))
deriva('moto_mano',.5,[[4,4,3,1,2],[4,4,2,3,1],[4,4,3,1,2],[1,4,1,4,2]],(1,4))
deriva('moto_acorde',.25,[[3,3,2,3,1],[2,2,1,1,1],[3,3,2,3,1],[1,2,1,2,1]],(1,3,6),voces='[[0],[2]]')
# the lead breathes: from hardly there to clear, some 9 dB inside each turn
for x in T['can_pua']['u'].values(): x['dinamicas']=[round(max(0,d*1.5-.24),3) if d else 0 for d in x['dinamicas']]
SUAVE=.43 # no velocity reaches 50: a rounder tone; the level and the compressor of suena.sh give the pressure back
def largo(u): return sum(u['duraciones'])*max(1,len(u['dinamicas'])//len(u['duraciones'])) if len(u['duraciones'])<len(u['dinamicas']) else sum(u['duraciones'])
TOT={}
for n,t in T.items():
    # everything with a pitch goes a semitone down: the kick rings at G sharp
    o=[f"# {n}.yml: written by escribe.py; the plan is the same in every track",f"nombre: '{n}'","complementos: 'enchufes.py'","base: &base",
       "  BPMs: [ 122 ]","  metro: 4/4","  letras: [ '-' ]",f"  registro: {t['reg'] if isinstance(t['reg'],list) else (B if t['reg']=='B' else U)['la']}",*(['  transportar: -1'] if t['reg'] in('B','U') else []),"  alturas: [1]","  duraciones: [1]","  dinamicas: [0]","  fluctuar: { dinamicas: 0.05 }","unidades:"]
    for k,u in t['u'].items(): o.append(f'  {k}: '+b({**u,'dinamicas':[round(x*SUAVE,3) for x in u['dinamicas']]}))
    for s,h in S:
        f=t['f'].get(s,t['f']['_']).split(); L=sum(largo(t['u'][x]) for x in f); TOT[n]=TOT.get(n,0)+L
        r='' if isinstance(t['reg'],list) else f"registro: {(B if t['reg']=='B' else U)[h]}, "
        o.append(f"  s_{s}: {{ {r}forma: [{', '.join(f)}] }}")
    for k,v in PLAN.items(): o.append(f"  {k}: {{ forma: [{', '.join('s_'+x for x in v)}] }}")
    o.append('forma: [ '+', '.join(PLAN)+' ]'); open(f'{D}/{n}.yml','w').write('\n'.join(o)+'\n')
assert all(abs(x-32*len(S))<1e-2 for x in TOT.values()),TOT
print(len(T),'trees',len(S)*8,'bars',round(len(S)*32*60/122),'s')
