"""orquesta.py NAME BPM < notes > notes: gives each note to who plays it, by the program that the tree wrote (bancos/programas.py), and puts it in the
time of the whole ensemble. Yoshimi's go to work/NAME.y, the recorded ones to work/NAME.g (the figure in front) and NAME.c (the bows and the low voice), both "start length pitch velocity program"; the drums go on to armar.py"""
import sys,importlib.util
from tiempo import mapa
sys.path.insert(0,'bancos'); from programas import N,GRABADOS
n=sys.argv[1]; bpm=float(sys.argv[2]); q=60/bpm; e=importlib.util.spec_from_file_location('r',f'obras/{n}/reparto.py'); R=importlib.util.module_from_spec(e); e.loader.exec_module(R); at=mapa(R.TEMPO,bpm)
SUENA=dict(marimba=.9,arpa=1.8,pviola=.5,pviolin=.5,pbajo=.3) # the shortest that a plucked or struck one rings, in seconds
REV=1.2; I={i:x for x,i in N.items()}; Y=open(f'work/{n}.y','w'); G=open(f'work/{n}.g','w'); C=open(f'work/{n}.c','w')
for l in sys.stdin:
    s,d,p,v,t,g=l.split(); g=int(g); s,d=float(s)/q,float(d)/q; s,d=at(s),at(s+d)-at(s); x=I.get(g,'')
    if 0<g<20: print(f'{s+.4:.4f} {d:.4f} {p} {float(v):.0f} {g}',file=Y)
    elif 20<=g<60:
        if x.endswith('_al_reves'): s,d=max(0,s+min(d,REV)-REV),REV+.05 # backwards it has to arrive, not to leave
        else: d=max(d,SUENA.get(x.split('_')[0],0))
        print(f'{s+.4:.4f} {d:.4f} {p} {float(v):.0f} {g}',file=G if t=='can_pua' else C)
    else: print(s,d,p,v,x if g>=60 else t)
