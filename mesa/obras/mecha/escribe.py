import os,sys,json,random
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,".."))
from comun import grilla,Voces,REPARTO,PROG
# mecha: hard EBM. A kick that pushes, a bass in sixteenths that leaves the beat to the kick, a dry sequence that answers, short stabs, long breaks. Minor with the flat second. No snare, no claps
r=random.Random('mecha'+os.environ.get('SEMILLA','0'))
try: t0=int(open('work/tono').read())
except (OSError,ValueError): t0=0
t0=r.choice([-2,0,1,3]) # its own key
AC=dict(i=([60,63,67,70],36),bII=([60,61,65,68],37),iv=([60,63,65,68],41),VII=([58,61,65,68],34)); V=dict(A=(['i'],8),B=(['i','i','i','bII'],2),C=(['iv','i','VII','i'],2))
#  P pad, K keys, L bell, A arpeggio, b bass, B kick, H metal, M hands
F='Bb Bb BbH BbHA BbHAM BbHM bA A BbHA BbHAS BbHMS BbHAMS PS P BbHM BbHAS BbHAMS BbHAM BbH'.split(); X='AAABBACCBBCCCABBCBA'; assert len(F)==len(X)==19
ESC=[67,70,72,74,75,77,79,82,84]; N='................'
FRASE=[['5_______4___3___','1_______________',N,N],['3_______5___4___','2_______________',N,N],['5_______6___7___','5_______________',N,N],['3___2___1_______','2_______________',N,N]]
ARP=r.choice([['1...1.2...1.3...','1...1.2...1.4.2.'],['..1...1.2...1.3.','..1...1.2.4.3...']])
BAJO=r.choice([['.111.111.111.113','.111.111.111.145','.111.111.113.111','.111.113.111.645'],['.113.113.111.131','.113.113.111.154','.113.113.111.131','.113.113.145.316']])
T={n:[] for n in('p_bombo','p_chapa','p_mano','arpegio','ebm_bajo','moto_acorde','ebm_canto','can_pua')}; VP,VT=Voces(),Voces(); fr=-1
for b,(f,x) in enumerate(zip(F,X)):
    ac,cada=V[x]
    def pon(n,hay,U,reg,prog,fuerza):
        k=j=0
        while k<8:
            u,l=grilla(U[j%len(U)] if hay else N,fuerza); c=ac[k//cada%len(ac)]; T[n].append((u,reg(c) if callable(reg) else reg,PROG[prog] if prog else None,0 if isinstance(reg,list) else t0)); k+=l; j+=1
        assert k==8,(n,k)
    pon('p_bombo','B' in f,['1...1...1...1...']*7+['1...1...1...1.1.' if b%2 else '1...1...1.......'],[37],None,1.5)
    pon('p_chapa','H' in f,['..1...1...1...1.'],[48],None,.8)
    pon('p_mano','M' in f,['...1..1....1..2.','...1..1....1.2..'],[62,61],None,.9)
    pon('ebm_canto','P' in f,['1'+'_'*31],lambda c:VP(c,AC[c][0]),'sierras',.5)
    pon('moto_acorde','S' in f,['......1.........','......1...2.....'],lambda c:VT(c,AC[c][0]),'bronce',.9)
    pon('ebm_bajo','b' in f,BAJO,lambda c:(lambda z:[z,z+7,z+12,z+10,z+13,z+15])(AC[c][1]),'bajo',1.1)
    pon('arpegio','A' in f,ARP,lambda c:(lambda z:[z,z+12,z+13,z+10])(AC[c][1]+24),'twang',.8)
for n,U in T.items():
    o=[f"# {n}.yml: written by mecha/escribe.py",f"nombre: '{n}'","complementos: 'enchufes.py'","base: &base","  BPMs: [ 120 ]","  programas: [ 0 ]","  metro: 4/4","  letras: [ '-' ]","  registro: [60, 62, 64, 65, 67, 69, 71, 72, 74]","  alturas: [1]","  duraciones: [1]","  dinamicas: [0]","  fluctuar: { dinamicas: 0.05 }","unidades:"]; vis={}; orden=[]
    for u,R,p,t in U:
        s='{ <<: *base'+(f', programas: [{p}]' if p else '')+f', registro: {[x+t for x in R]}'+''.join(f', {k}: {[round(z*.43,3) for z in w] if k=="dinamicas" else w}' for k,w in u.items())+(', voces: [[0],[1],[2],[3]]' if n in('moto_acorde','ebm_canto') and any(u['dinamicas']) else '')+' }'
        orden.append(vis.setdefault(s,f'u{len(vis)}'))
    o+=[f'  {k}: {s}' for s,k in vis.items()]+[f"  todo: {{ forma: [{', '.join(orden)}] }}",'forma: [ todo ]']; open(f'{D}/{n}.yml','w').write('\n'.join(o)+'\n')
json.dump(dict(tonos=[t0,t0],cinta=[],envio=[(8*b+7,1,['teclas']) for b in(11,16)],secciones=[(8*b,X[b]+':'+F[b]) for b in range(19)],valles=[(0,24)]+[(8*b,8) for b in range(3,19) if 'B' not in F[b]]),open(f'{D}/plan.json','w'))
open(D+"/reparto.py","w").write(REPARTO); print('forma mecha tono',t0)
