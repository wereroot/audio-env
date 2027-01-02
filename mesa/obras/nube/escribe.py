import os,sys,json,random
D=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(D,".."))
from comun import grilla,Voces,REPARTO,PROG
# nube: ambient with a beat, after the spirit of the early nineties: warm pads that hold for bars, a round bass, a bell that says four notes and waits, soft drums far behind. Minor, slow
r=random.Random('nube'+os.environ.get('SEMILLA','0'))
try: t0=int(open('work/tono').read())
except (OSError,ValueError): t0=0
AC=dict(i=([58,62,63,67],36),iv=([60,63,65,67],41),VI=([60,63,67,68],44),v=([58,62,65,67],43)); V=dict(A=(['i','iv'],4),B=(['i','VI','iv','v'],2),C=(['VI','iv'],4))
#  P pad, K keys, L bell, A arpeggio, b bass, B kick, H metal, M hands
F='P PA PAH PbAH PbBH PbBHL PbBHL PbBHLA PAL P PL PbKL PbBHK PbBHKM PbBHKML PbBHMLA PbBHAL PAL PA'.split(); X='AAABBBCCAAABBCCBBAA'; assert len(F)==len(X)==19
ESC=[67,70,72,74,75,77,79,82,84]; N='................'
FRASE=[['5_______4___3___','1_______________',N,N],['3_______5___4___','2_______________',N,N],['5_______6___7___','5_______________',N,N],['3___2___1_______','2_______________',N,N]]
ARP=['1...3...2...4...','1...3...4...2...']
BAJO=['1_______....1_..','1_______........']; OLA=['1_________..2_..','1_______........']
T={n:[] for n in('p_bombo','p_chapa','p_mano','arpegio','ebm_bajo','moto_acorde','ebm_canto','can_pua')}; VP,VT=Voces(),Voces(); fr=-1
for b,(f,x) in enumerate(zip(F,X)):
    ac,cada=V[x]
    def pon(n,hay,U,reg,prog,fuerza):
        k=j=0
        while k<8:
            u,l=grilla(U[j%len(U)] if hay else N,fuerza); c=ac[k//cada%len(ac)]; T[n].append((u,reg(c) if callable(reg) else reg,PROG[prog] if prog else None,0 if isinstance(reg,list) else t0)); k+=l; j+=1
        assert k==8,(n,k)
    pon('p_bombo','B' in f,['1.........1.....','1.....1...1.....'],[36],None,.95)
    pon('p_chapa','H' in f,['..1...1...1...1.'],[48],None,.5)
    pon('p_mano','M' in f,['....1.......2...','....1.....2.....'],[62,61],None,.6)
    pon('ebm_canto','P' in f,['1'+'_'*31],lambda c:VP(c,AC[c][0]),'sierras',.62)
    pon('moto_acorde','K' in f,['..1_______......','......2_______..'],lambda c:VT(c,AC[c][0]),'rhodes',.7)
    pon('ebm_bajo','b' in f,BAJO if b%2 else OLA,lambda c:[AC[c][1],AC[c][1]+7],'bajo_ola',.8)
    pon('arpegio','A' in f,ARP,lambda c:[z+12 for z in AC[c][0]],'rhodes',.5)
    if 'L' in f: fr+=1
    pon('can_pua','L' in f,FRASE[fr%4]+FRASE[(fr+1)%4],lambda c:ESC,'campana',.8)
for n,U in T.items():
    o=[f"# {n}.yml: written by nube/escribe.py",f"nombre: '{n}'","complementos: 'enchufes.py'","base: &base","  BPMs: [ 120 ]","  programas: [ 0 ]","  metro: 4/4","  letras: [ '-' ]","  registro: [60, 62, 64, 65, 67, 69, 71, 72, 74]","  alturas: [1]","  duraciones: [1]","  dinamicas: [0]","  fluctuar: { dinamicas: 0.05 }","unidades:"]; vis={}; orden=[]
    for u,R,p,t in U:
        s='{ <<: *base'+(f', programas: [{p}]' if p else '')+f', registro: {[x+t for x in R]}'+''.join(f', {k}: {[round(z*.43,3) for z in w] if k=="dinamicas" else w}' for k,w in u.items())+(', voces: [[0],[1],[2],[3]]' if n in('moto_acorde','ebm_canto') and any(u['dinamicas']) else '')+' }'
        orden.append(vis.setdefault(s,f'u{len(vis)}'))
    o+=[f'  {k}: {s}' for s,k in vis.items()]+[f"  todo: {{ forma: [{', '.join(orden)}] }}",'forma: [ todo ]']; open(f'{D}/{n}.yml','w').write('\n'.join(o)+'\n')
json.dump(dict(tonos=[t0,t0],cinta=[],envio=[(8*b+7,1,['teclas']) for b in(7,11,13,15)],secciones=[(8*b,X[b]+':'+F[b]) for b in range(19)],valles=[(0,24)]+[(8*b,8) for b in range(3,19) if 'B' not in F[b]]),open(f'{D}/plan.json','w'))
open(D+"/reparto.py","w").write(REPARTO); print('forma nube tono',t0)
