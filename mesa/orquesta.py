"""orquesta.py NAME BPM < notes > notes: who plays each section. What a recorded instrument plays goes to work/NAME.g (for grabados.c)
and what Yoshimi plays to work/NAME.y; the drums go on to armar.py. The question has one instrument and the answer another, and no pair stays for two sections."""
import sys,importlib.util
n=sys.argv[1]; q=60/float(sys.argv[2]); e=importlib.util.spec_from_file_location('r',f'obras/{n}/reparto.py'); R=importlib.util.module_from_spec(e); e.loader.exec_module(R); at=__import__('tiempo').mapa(R.TEMPO,float(sys.argv[2]))
Y=dict(bajo=1,teclas=2,pulsada=3,ranas=4,marciano=5,burbuja=6,boing=7,glitch=8,radio=9,ovni=10,estrellas=11) # the parts of yoshimi.txt
# instrument: (dB, pan, room, the shortest it rings in seconds)
I=dict(marimba=(0,-.25,.5,.9),arpa=(0,.35,.6,1.8),pviola=(0,.2,.6,.5),pviolin=(-1,-.35,.6,.5),pbajo=(2,0,.12,.45),clarinete=(-4,-.2,.7,.12),fagot=(-3,.15,.7,.15),chelos=(-4,.25,.7,.3),violas=(-6,-.1,.8,.3))
G=open(f'work/{n}.g','w'); H=open(f'work/{n}.y','w'); ult={}; N=[l.split() for l in sys.stdin]
for s,d,p,v,t,*c in sorted(N,key=lambda x:float(x[0])):
    s,d,v=float(s),float(d),float(v); k=min(len(R.S)-1,max(0,int((s+.06)/q//32))); a=R.QUIEN.get(t,{}).get(R.S[k])
    if a:
        z,j,sec=ult.get(t,(0,0,-1)) # a silence of a beat and a half passes the word
        if sec!=k: j=0
        elif s-z>1.5*q: j+=1
        ult[t]=(max(s+d,z) if sec==k else s+d,j,k); a=a[j%len(a)]
    if not a and t in R.SIEMPRE: a=R.SIEMPRE[t]
    s,d=at(s/q),at((s+d)/q)-at(s/q) # from here on, the time of the whole ensemble
    rev=a=='arpa_al_reves'; a='arpa' if rev else a
    if a in Y: H.write(f'{s+.4:.4f} {d:.4f} {int(p)} {v:.0f} {Y[a]}\n')
    elif a in I:
        g,pan,sala,suena=I[a]; f=min(1,v/49); largo=max(d,suena); aire=a in('clarinete','fagot','chelos','violas')
        G.write(f'{s+.4:.4f} {largo:.4f} {int(p)+R.OCTAVA.get((t,a),0)} {f:.3f} {a} {g-20*(1-f)+R.DB.get(t,0):.2f} {pan} {sala} {4 if rev else 2 if aire else 0} {-3 if aire else 0} {-4 if aire else 0} {2 if aire else 0}\n')
    else: print(s,d,p,v,a or t)
