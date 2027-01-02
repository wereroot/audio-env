"""comun.py: from a style to the trees. A style says its chords, its three turns, its patterns, its phrases and who may play; SEMILLA chooses among them: the key, the form, the players.
Patterns are grids of sixteenths: a figure is a note (which degree of the register), _ holds it, . is silence. The phrases are written by hand, never drawn."""
import os,sys,json,random
sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../bancos')); from programas import N as PROG
# B kick, C snare, H metal, M hands, b bass, T keys, P pad, L the lead asks, R another one answers, F a noise at the end. One or two change at a time
# One comes in and another goes out, every eight bars; only in the last third do they all play. N other hands, G a figure over the chord
FORMAS=['M Mb BMb BNb BNbT BHbT BHbG BHCbG BHCbL BMCbL BMCbT MbPT NPTRF BHCMbT BHCMbTL BHCMNbTGL BHCMNbTGPR BHCMNbTGPL BHM',
 'H HN BHN BHNb BHbT BCbT BCbTM BCbGM BHbGM BHbRM BHCbR MbPR NPGRF BCHMbT BCHMbTR BCHMNbTGR BCHMNbTGPL BCHMNbTGPR BHMN',
 'N Nb NbT BNbT BHbT BHbL BMbL BCMbL BCMbG BCNbG BCNbT bNPT PTLF BCHNbT BCHNbTL BCHMNbTGL BCHMNbTGPR BCHMNbTGPL BHNM']
# figures that go up and down the chord: 1 to 4 are its notes, 5 to 8 the same an octave above
FIGURAS=[['1..3..5..3..6...','1..3..5..6..4...'],['5.3.6.4.5.3.....','5.3.6.4.7.5.....'],['..5..6..7..6..5.','..5..6..8..7....'],['1.2.3.5...3.2...','1.2.3.6...5.3...'],['7..6..5.....3..5','7..6..5...4.....'],['5_..3_..6_..5_..','5_..3_..7_..6_..']]
LETRAS=['AAAAABBBBAACCBBBBAA','AAAABBBBAACCBBAABBA','AABBAABBBCCBBAAABBA']
def grilla(s,fuerza=1.):
    s=s.replace(' ','').replace('|',''); assert len(s)%16==0,(s,len(s)); E=[]
    for i,c in enumerate(s):
        if c=='_': E[-1][1]+=.25; continue
        if c=='.':
            if E and not E[-1][2]: E[-1][1]+=.25
            else: E.append([1,.25,0])
            continue
        E.append([int(c),.25,round(fuerza*(.64 if i%16==0 else .58 if i%4==0 else .55 if i%2==0 else .46),3)])
    return dict(alturas=[e[0] for e in E],duraciones=[e[1] for e in E],dinamicas=[e[2] for e in E]),len(s)//16
class Voces:
    # the same chord never comes back in the same position: among its inversions, closed and open, the one nearest to what sounded that was not one of its last three
    def __init__(s): s.antes=None; s.usadas={}
    def __call__(s,c,base):
        b=sorted(base); T=set()
        for k in range(4):
            v=sorted(b[k:]+[x+12 for x in b[:k]])
            for w in(v,sorted([v[0],v[1]+12,v[2],v[3]]),sorted([v[0],v[1],v[2]-12,v[3]]),sorted([v[0]-12,v[1],v[2],v[3]])):
                for d in(-12,0,12):
                    z=tuple(x+d for x in w)
                    if z[0]>=50 and z[-1]<=76 and len(set(z))==4 and z[1]-z[0]>(2 if z[0]<55 else 0): T.add(z)
        u=s.usadas.setdefault(c,[]); q=[z for z in T if z not in u[-3:]] or list(T) or [tuple(b)]
        # four places to start from: the inversion below (if it is not too low), the chord, and those above
        def L(z): return [z[3]-12]+list(z)+[x+12 for x in z[:2]] if z[3]-12>=50 else list(z)+[x+12 for x in z[:3]]
        W=lambda z:{tuple(sorted(L(z)[i:i+4])) for i in range(4)}
        # what the chord before already played is not played again, while there is another way; then, the nearest
        z=min(q,key=lambda z:(len(W(z)&getattr(s,'W',set())),sum(abs(x-y) for x,y in zip(z,s.antes)) if s.antes else abs(sum(z)/4-62),z)); u.append(z); s.antes=z; s.W=W(z)
        return L(z)
def gira(g,k):
    # inside the bar too: the hits of a chord climb one or two inversions and come down
    M=['2314','2413','3241','2134','3142','2431'][k%6]; o=''; j=0 # never the same one twice in a bar
    for c in g:
        if c in '123456789': o+=M[j%4]; j+=1
        else: o+=c
    return o
PADS=['1_______2_______','1___________2___','1_______________','2_____1_________','....1___________','1_______3___2___']
# only drums and hands, work/solo-percu: two or three at a time, and the kick changes its step (straight, half as fast, 3-3-4-3-3, none)
SOLAS=['H HN N NM M BM BMN BH BHN H HM NM N BN BHN HM H BHM HN','N NM M MH H HN BN BNM BM M MN N H BH BHN HN BNH NM N','M MN BM B BH BHN HN N NM BMN BM M MH H BH BHM BMN HN M']
PASOS=['1.......1.......','1..1..1...1..1..','1.........1.....','1...1...1...1...']
# to dance, work/baila (with solo-percu): the kick straight, the claps, and the bass that comes in little by little, in C minor, always leaning on the minor subdominant
# a round bass that sings, over eight bars: A B B A' A B' B C. 1 root, 2 third, 3 fourth, 4 fifth, 5 seventh, 6 octave, 7 tenth, 8 and 9 the fifth and the seventh below; all of the scale
CANTADO=[dict(A='1_____1.4_..5_4_',B='1_____1.6_..5_4_',a='1_____1.4_5_6_7_',b='1_____..6_7_6_5_',C='8_..9_..1_2_3_4_'),dict(A='1___..1_..2_4___',B='1___..1_..5_6___',a='1___..1_4_5_6_5_',b='1___..6_..7_6_4_',C='6_5_4_..3_2_9_8_')]
# the ones to dance, for acid: they jump and answer, always over eight bars, A B B A' A B' B C
SALTADO=[dict(A='1..1.6.1..5.4.5.',B='1..1.6.1..7.6.5.',a='1..1.6.1.4.5.6..',b='1.1..6.5.4.2.4.9',C='8.8.9.1.2.3.4.6.'),dict(A='1.6...1..6.1.54.',B='1.6...1.2.3.4.6.',a='1.6...1..7.6.54.',b='1.6.5.4...1.2.3.',C='6.5.4.3.2.1.9.8.'),dict(A='..1.1.6...1.5.6.',B='..1.1.6...7.6.5.',a='..1.1.6..4.5.1..',b='..1.1.4.5.6.7.6.',C='..8.8.9.9.1.2.4.')]
ACID_=[0]
def ralo(x): # the same bar always, without one of every four notes: the fourth, the eighth...
    k=0; o=''
    for h in x:
        k+=h!='.'; o+='.' if h!='.' and k%4==0 else h
    return o
def abajo(z):
    S=[x for x in range(24,72) if x%12 in(0,2,3,5,7,9 if ACID_[0] else 8,10)]; k=S.index(z); return [S[k+d] for d in(0,2,3,4,6,7,9,-3,-1)]
# acid house, work/acid (with baila): the line of the 303, the open hat between the beats, claps; every chord is minor
# the tenor guitar of afrobeat: one muted string that insists and crosses the beat. 1 root, 2 third, 3 fourth, 4 fifth, 5 seventh, 6 octave
KUTI=[('4.44.5.4.2.44.3.','4.44.5.4.6.5.4.3','4.44.5.4.2.3.1..'),('1.31.4.31.35.4.3','1.31.4.31.65.4.3','1.31.4.3.5.4.31.'),('66.5.66.4.5.6.4.','66.5.66.4.3.4.5.','66.5.66.4.3.2.1.'),('4..45.4..2.45.4.','4..45.4..2.65.4.','4..45.4..5.4.32.')]
BONGOES=[['1211212112112122','1211212112123212'],['2112112121121121','2112112121122321'],['1121121211211212','1121121211212223'],['1212112112121121','1212112112323121']]
ACIDOS=['BH BHC BHCMG BHCMG BHCGb BHCGb BHCMGb G HG BHG BHCGT BHCGT BHCGb BHCGb MG CMG BHCMGb BHCGb BHCMG','BHG BHCMG BHCGb BHCMGb BHCMb BHCTb BHCGb T TG BCMG BHCMG BHCGb BHCMGb BHCGb HG BHG BHCMGb BHCGb BHCM','BHC BHCMb BHCGb BHCMGb BHCMG MG BG BHG BHCMG BHCGb BHCGb BHCGb GT CGT BHCGb BHCMGb BHCGb BHCMGb BHCMG']
RIFFS=[('1.12.1.31.2_.41.','1.12.1.31.6_5_1.','1_12.1.3442_6_2.'),('1..1.2.1.4.1_52.','1..1.2.1.4.2_62.','1..1.2.15_3_4_2.'),('11.2..1.3.1.41.2','11.2..1.3.6.41.2','11.2..1.5_3_4_6.'),('1.2.11.2.4.21.3.','1.2.11.2.4.65.3.','1.2.11.23_4_6_2.')]
MUTEADA=[['1.1.1.1.3.3.1.1.','1.1.1.1.4.4.3.3.'],['5.5.5.4.3.3.4.4.','5.5.5.4.6.5.4.3.'],['1.111.1.3.331.1.','1.111.1.4.443.3.'],['5.3.1.3.5.3.1.3.','6.3.1.3.5.4.3.1.'],['1..1..1.3..3..1.','1..1..1.4..3..3.']]
BAILES=['BH BHN BHb BHMb BHNb BHMb BHTb HMT NT BHT BHMT BCHT BCHMT BCHMGT BCHNG BCHNGb BCHMNGb BCHMNGTb BHMGb', # the first: bass; keys, and the bass goes; more drums; the muted guitar
 'BHG BHMG BCHMG BCHGb BCHMGb BCHNb BCHMTb MT BHT BCHMT BCHMNT NG BHG BCHGb BCHMGb BCHMNGb BCHMNTb BCHMNGTb BHMG','BHb BHNb BCHb BCHMb BCHMTb MT BHT BCHT BCHMT BCHMGT NG BHNG BCHMG BCHMGb BCHMNGb Gb BCHMGb BCHMNGTb BHMT','BHT BHMT BCHT BCHMTb BCHMb BCHNGb BCHMGb HG BHG BCHMG BCHMGT MT BCHMTb BCHNb BCHMNGb BCHMNGb NGb BCHMNGTb BHG']
def escribir(D,e):
    r=random.Random(os.path.basename(D.rstrip('/'))+os.environ.get('SEMILLA','0')); i=r.randrange(3); F=FORMAS[i].split(); X=LETRAS[r.randrange(3)]; assert len(F)==len(X)==19
    tono=r.choice(e['tonos']); el=lambda k,n: r.sample(e[k],min(n,len(e[k]))); bajo=r.choice(e['suena_bajo']); teclas=el('suena_teclas',3); pad=r.choice(e['suena_pad']); SIN=os.path.exists('work/sin-teclas'); pad='sierras' if SIN else pad; SOLO=os.path.exists('work/solo-percu'); BAILA=SOLO and os.path.exists('work/baila'); F=BAILES[0 if open('work/tempo').read().strip()=='122' else 1+i].split() if BAILA else SOLAS[i].split() if SOLO else F; ACID=BAILA and os.path.exists('work/acid'); F=ACIDOS[i].split() if ACID else F; assert len(F)==19; voz=el('suena_voz',3)
    q=el('pregunta',3); a=el('responde',3); bs=el('bajo',3); ts=el('teclas',3); mano=el('mano',3); fg=r.sample(FIGURAS,3); quien=r.sample([v for v in e['suena_voz'] if v!='solo']+['guitarra','campana'],2); chapa=el('chapa',2); bombo=r.choice(e['bombo']); caja=r.choice(e['caja'])
    T={n:[] for n in('p_bombo','p_caja','p_chapa','p_mano','p_otra','arpegio','ebm_bajo','moto_acorde','ebm_canto','can_pua','ruido')}
    VT,VP=Voces(),Voces()
    va={k:-1 for k in 'MNHTGbLR'}
    if BAILA: tono=0; teclas=r.sample(['rhodes','organo','rhodes'],3); e['acordes']=dict(i=([60,63,67,70],36),iv=([60,63,65,68],41),ii=([60,62,65,68],38),VI=([60,63,67,68],44)); e['vueltas']=dict(A=(['i','iv'],4),B=(['i','iv','VI','iv'],2),C=(['iv','ii'],4)); fg=r.sample(MUTEADA,3); quien=['muteada']*2
    if ACID:
        e['acordes']=dict(i=([60,63,67,69],36),ii=([57,60,62,65],38),v=([58,62,65,67],43)); e['vueltas']=dict(A=(['i','i','i','ii'],2),B=(['i','v','ii','v'],2),C=(['ii','i'],4)); kuti=r.choice(KUTI); # dorian: every chord of it is minor
        quien=['acida']*2; x,y,z=r.choice(RIFFS); fg=[[x,x,x,y,x,x,x,z]]*3
        e['drums']['p_mano']=[60,61,62]; mano=[x+y for x,y in r.sample(BONGOES,3)] # bongos in sixteenths: they liked them
        e['drums']['p_chapa']=[48,48,46]; chapa=[['..1...1...1...1.'],['..1...1...1...1.']]; ts=[['..1..1....1..1..','..1..1....1.1...'],['..1...1...1..1..','..1...1...1.1...']]
    ACID_[0]=ACID
    # it modulates: at the first break the piece goes up a fourth, to the key of its minor subdominant, and the next piece begins there (work/tono)
    ini=fin=tono; gira_en=99
    if ACID:
        try: ini=int(open('work/tono').read())
        except (OSError,ValueError): ini=0
        fin=(ini+5+5)%12-5; gira_en=next(b for b in range(5,19) if 'B' not in F[b]); open('work/tono','w').write(str(fin)); print('key',ini,'to',fin,'at bar',8*gira_en)
    if BAILA: e['drums']['p_caja']=[42,43,41]; caja=['....1.......1...','....2.......2...','....1.......1..2'][i]; e['repique']='....1.....1.1.12'; e['corte']='1...1...1.......'
    for b,(f,x) in enumerate(zip(F,X)):
        if BAILA: tono=ini if b<gira_en else fin
        for k in va: # each time that one comes in, it comes with something else
            if k in f and (not b or k not in F[b-1]): va[k]+=1
        ac,cada=e['vueltas'][x]; sig=F[b+1] if b<18 else ''; cambia='B' in f and (('B' not in sig) or b%4==3)
        def pon(n,hay,U,reg=None,prog=None,fuerza=1.):
            # U: units one after another, repeated until the eight bars are full
            k=0; j=0; grupos=[]
            hay=hay and (not SOLO or n[:2]=='p_' or BAILA and n in('ebm_bajo','moto_acorde','arpegio','can_pua'))
            while k<8:
                u,l=grilla(U[j%len(U)] if hay else '................',fuerza); g=k//cada
                c=ac[g%len(ac)]; R=e['drums'].get('p_mano' if n=='p_otra' else n) if reg is None else reg(c); p=prog(j) if prog else None
                T[n].append((u,R,PROG[p] if p else None,0 if reg is None else tono)); k+=l; j+=1
            assert k==8,(n,k)
        m=lambda U,ult: (U*8)[:7]+[ult]
        if BAILA: bombo='1...1...1...1...' if b%4<3 else '1...1...1...1.1.'
        elif SOLO: bombo=PASOS[(b//2+i)%4]; cambia=False
        pon('p_bombo','B' in f,m([bombo],e['corte'] if cambia else bombo),fuerza=1.45)
        if ACID: e['drums']['p_caja']=[42,42,42]; caja='11..............' # toc toc: a wood block on the first two sixteenths of the bar, no fills, no claps
        pon('p_caja','C' in f,m([caja],e['repique'] if cambia and not ACID else caja),fuerza=1.2)
        if ACID: chapa=[x if isinstance(x,str) else x[0] for x in chapa]
        pon('p_chapa','H' in f,[chapa[va['H']%len(chapa)]],fuerza=.95)
        pon('p_mano','M' in f,[mano[va['M']%2]],fuerza=1.)
        pon('p_otra','N' in f,[mano[2]],fuerza=.92)
        AIRE=BAILA and (ACID or F[2]!='BHb' or b>=12)
        if AIRE: Z=SALTADO[(b//6+i)%3] if ACID else CANTADO[(b//4+i)%2]; pon('ebm_bajo','b' in f,[Z[x] for x in 'ABBaAbBC'],lambda c:abajo(e['acordes'][c][1]),lambda j:'bajo',.76)
        B=bs[0 if b<6 or b>=15 else 1 if b<11 else 2]
        if not AIRE: pon('ebm_bajo','b' in f,m(B,'................') if cambia else B,lambda c:(lambda z:[z,z+7,z+12,z+e['color'].get(c,10),z-5])(e['acordes'][c][1]),lambda j:bajo,.5 if BAILA else .72)
        K=[gira(ts[va['T']%len(ts)][j%len(ts[va['T']%len(ts)])],b*3+j) for j in range(8)]; pon('moto_acorde','T' in f and (BAILA or not SIN),K,lambda c:VT(c,e['acordes'][c][0]),lambda j:teclas[va['T']%len(teclas)],.95)
        GUI=ACID # the guitar first; the next time that a line comes in, the 303
        if GUI: x=ralo(kuti[0]); pon('arpegio','G' in f,[x,x,'.'*16,'.'*16]*2,lambda c:(lambda z:[z,z+3,z+5,z+7,z+10,z+12])(e['acordes'][c][1]+24),lambda j:'muteada',.8)
        else: pon('arpegio','G' in f,fg[(va['G']+b//2)%3],lambda c:(lambda z:[z,z+12,z+7,z+10,z+3,z+15])(e['acordes'][c][1]+12) if ACID else [z-12 for z in e['acordes'][c][0]]+e['acordes'][c][0] if BAILA else e['acordes'][c][0]+[z+12 for z in e['acordes'][c][0]],lambda j:quien[va['G']%2],.74)
        pon('ebm_canto','P' in f,[PADS[(b*5+j*(1+b%2)+j//3)%6] for j in range(8)],lambda c:VP(c,e['acordes'][c][0]),lambda j:pad,.40)
        v=b%3; S='................'*2; Q=q[b%len(q)]; A=a[(b+b//3)%len(a)]; esc=lambda c:e['escala']
        L=[Q,S,A,S] if 'L' in f else [S,A,S,Q] if 'R' in f else [S]; w=(v+('R' in f))%len(voz)
        LLAMA=[('..4.3.4...5.4.3.','......5.4.3.2...'),('5.5...4.3.......','..3.4...5...6...'),('....6.5.4.5.....','..5.4...3.2.1...')][(i+b//4)%3]
        if ACID: S1='................'; pon('can_pua',b>=2 and 'G' in f and not GUI and 'T' not in f and len(f)>2 and b%4!=3,[S1,S1,S1,LLAMA[0],S1,S1,S1,LLAMA[1]],lambda c:(lambda z:[z,z+3,z+5,z+7,z+10,z+12])(e['acordes'][c][1]+24),lambda j:'muteada',.8) # a short answer, once every four bars, above all the rest
        else: pon('can_pua','L' in f or 'R' in f,L,esc,lambda j,w=w:voz[(w+j//2)%len(voz)],1.05)
        pon('ruido','F' in f,['................']*7+['1_2_3_4_5_6_....'],lambda c:[48,55,60,64,67,72],lambda j:['estrellas','burbuja'][b%2],1.)
    V='voces: [[0],[1],[2],[3]]'; pred='1'
    for n,U in T.items():
        o=[f"# {n}.yml: written by comun.py",f"nombre: '{n}'","complementos: 'enchufes.py'","base: &base","  BPMs: [ 120 ]","  programas: [ 0 ]","  metro: 4/4","  letras: [ '-' ]","  registro: [60, 62, 64, 65, 67, 69, 71, 72, 74]","  alturas: [1]","  duraciones: [1]","  dinamicas: [0]","  fluctuar: { dinamicas: 0.05 }","unidades:"]
        vis={}; orden=[]
        for u,R,p,t in U:
            s='{ <<: *base'+(f', programas: [{p}]' if p else '')+(f', registro: {[x+t for x in R]}' if R else '')+''.join(f', {k}: {[round(z*.43,3) for z in w] if k=="dinamicas" else w}' for k,w in u.items())+(', '+V if n in('moto_acorde','ebm_canto') and any(u['dinamicas']) else '')+' }'
            orden.append(vis.setdefault(s,f'u{len(vis)}'))
        o+=[f'  {k}: {s}' for s,k in vis.items()]+[f"  todo: {{ forma: [{', '.join(orden)}] }}",'forma: [ todo ]']; open(f'{D}/{n}.yml','w').write('\n'.join(o)+'\n')
    # the hands on the tape and the echo, where the form turns
    par=[b for b in range(18) if 'B' in F[b] and 'B' not in F[b+1]]; ll=[b for b in range(19) if 'T' in F[b]]
    json.dump(dict(tonos=[ini,fin],cinta=[] if ACID else [(8*b+7,1,r.choice(['repite','atras']),['bata']) for b in par[:1]]+[(8*16+7,1,'doble',['bata'])],envio=[(8*b+7,1,['teclas']) for b in ll[1::4]]+[(8*b+s,1,['grabados']) for b in range(19) if set(F[b])&{'L','R'} for s in((5,) if 'L' in F[b] else (7,))],
        secciones=[(8*b,X[b]+':'+F[b]) for b in range(19)],valles=[(0,24)]+[(8*b,8) for b in range(3,19) if 'B' not in F[b]]),open(f'{D}/plan.json','w'))
    print('forma',i,X,'tono',tono,'| bajo',bajo,'| teclas',*teclas,'| pad',pad,'| voz',*voz)
REPARTO='''import json,os
P=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'plan.json'))); TEMPO=[(0,1),(152,1)]; CINTA=P['cinta']; ENVIO=sorted(P['envio']); SECCIONES=[tuple(x) for x in P['secciones']]; VALLES=[tuple(x) for x in P['valles']]
'''
