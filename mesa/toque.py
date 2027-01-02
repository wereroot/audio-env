"""toque.py BPM < notes > notes: somebody plays them. Between obra.py and armar.py, on "start length pitch force track controls".
Each track is a player with a place on the beat, a hand that wanders slowly instead of trembling, and a phrase that grows and lets go."""
import sys,random,math
q=60/float(sys.argv[1]); r=random.Random(11+int(__import__('os').environ.get('SEMILLA','0')))
# track: (where it sits, ms; how far the hand wanders, ms; how much the phrase breathes; how often a weak note is only brushed)
J=dict(p_otra=(-2,3,.28,.10),arpegio=(4,3,.28,.06),p_bombo=(0,1,.05,0),p_caja=(6,2,.10,0),p_chapa=(-3,3,.22,.08),p_mano=(3,3,.30,.10),ebm_bombo=(0,1,.05,0),ebm_caja=(7,2.5,.10,0),ebm_chapa=(-3,3,.22,.08),moto_mano=(3,3,.30,.12),ebm_bajo=(3,2,.14,0),can_pua=(-3,5,.26,0),moto_acorde=(3,2.5,.12,0),ebm_canto=(16,9,.06,0),ruido=(0,9,.2,0))
P={}
for l in sys.stdin:
    s,d,p,v,t,*c=l.split(); P.setdefault(t,{}).setdefault(float(s),[]).append((int(p),float(d),float(v),c))
o=[]
for t,G in P.items():
    pone,vaga,frase,roza=J.get(t,(0,4,.2,.05)); w=0; S=sorted(G); alto=sorted(p for g in G.values() for p,*_ in g); medio=alto[len(alto)//2]; ancho=max(1,alto[-1]-alto[0]); humor=1
    for i,s in enumerate(S):
        b=s/q; w=.86*w+r.gauss(0,vaga*.51); sig=S[i+1]-s if i+1<len(S) else 9; antes=s-S[i-1] if i else 9
        if int(b//16)!=int((s-antes)/q//16) or not i: humor=r.uniform(.92,1.06) # no two phrases are the same
        x=(b%16)/16; f=1+frase*(math.sin(math.pi*min(1,x/1.24)**1.5)-.62) # it grows to the third bar and lets go in the fourth
        m=b%4; k=abs(m-round(m))<.06; f*=1.06 if m<.06 else 1.02 if k else .95 # the weight of the bar
        if antes>.9*q: f*=1.07 # after a breath the hand falls
        if sig<.3*q: f*=.86; w-=1.2 # a note that leads to the next one is lighter, and goes to it
        roce=not k and r.random()<roza
        for z,(p,d,v,c) in enumerate(sorted(G[s])):
            e=v*f*humor*(1+(.22 if frase>.15 else 0)*(p-medio)/ancho)*(.5 if roce else 1)*r.gauss(1,.035)
            if z and len(G[s])>1: e*=1.08 if z==len(G[s])-1 else .84 # the top of the chord sings, the middle does not
            a=max(0,s+(pone+w+z*r.uniform(2,6))/1000); l=d*(1 if t in('ebm_bajo',) else r.uniform(.82,1.12)) if not roce else d*.6
            o.append((a,l,p,max(4,min(49,e)),t,' '.join(c)))
for x in sorted(o): print('%.4f %.4f %d %.1f %s %s'%x)
