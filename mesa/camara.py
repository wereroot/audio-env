"""camara.py NAME < notes of obra.py: for written music, without a beat or drums. A slow rubato that leaves the whole length alone, and the force of the tree
opened up for a piano that answers to the touch. work/NAME.piano and work/NAME.cam: "start length pitch velocity program" """
import sys,math
n=sys.argv[1]; L=[l.split() for l in sys.stdin]; T=max(float(l[0])+float(l[1]) for l in L)
w=lambda t: t*.955+.45*math.sin(t*.117)*math.sin(math.pi*min(1,max(0,t/T)))+.16*math.sin(t*.53)
p=open(f'work/{n}.piano','w'); c=open(f'work/{n}.cam','w')
for s,d,h,v,t,g in L:
    s,d,v=float(s),float(d),float(v); a=max(0,w(s)); b=w(s+d)-w(s)
    if t.startswith('piano'): print('%.4f %.4f %s %.0f 0'%(a+.4,b+(.55 if d<1.5 else .2),h,min(104,max(16,100*(v/110)**.72))),file=p)
    else: print('%.4f %.4f %s %.0f %s'%(a+.4,b*(1.06 if d>.5 else 1),h,min(70,max(14,68*(v/100)**.7)),g),file=c)
