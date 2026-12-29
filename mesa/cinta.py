"""cinta.py NAME BPM: hands on the tape, before the mix. The list CINTA of obras/NAME/reparto.py says (bar, bars, what, stems):
atras: that stretch backwards; frena: the reel stops; arranca: it starts from nothing; repite: its first quarter over and over, shorter each time.
What is moved keeps its place and its length, so the pulse is still there when it ends."""
import sys,importlib.util,array
from tiempo import mapa
n=sys.argv[1]; e=importlib.util.spec_from_file_location('r',f'obras/{n}/reparto.py'); R=importlib.util.module_from_spec(e); e.loader.exec_module(R); at=mapa(R.TEMPO,float(sys.argv[2]))
STEM=dict(yoshimi=['bajo','teclas','efectos'],grabados=['grabados'],bata=['bombo','bata'])
for c,k,que,quienes in R.CINTA:
    a,b=(int((at(4*x)+.4)*48000) for x in(c,c+k)); L=b-a
    for x in [z for y in quienes for z in STEM[y]]:
        with open(f'work/{n}.{x}.raw','r+b') as f:
            f.seek(a*8); s=array.array('f',f.read(L*8)); s.extend([0.]*(2*L-len(s))); o=array.array('f',bytes(8*L))
            if que=='repite':
                lim=[]; z=L//(4*k); p=0
                while p<L: lim.append((p,z)); p+=z; z=max(1500,z*3//4) if len(lim)>1 else z
            j=0
            for i in range(L):
                if que=='atras': y=L-1-i
                elif que=='frena': u=i/L; y=L*(u-u*u/2)
                elif que=='arranca': u=i/L; y=L*(.5+u*u/2)
                else:
                    if j+1<len(lim) and i>=lim[j+1][0]: j+=1
                    y=i-lim[j][0]
                q=int(y); r=y-q; w=min(q+1,L-1); g=min(1,i/240,(L-i)/240)
                if que=='repite': g*=min(1,(y+1)/120)
                if que=='frena': g*=min(1,(L-i)/(L*.12))
                o[2*i]=(s[2*q]*(1-r)+s[2*w]*r)*g; o[2*i+1]=(s[2*q+1]*(1-r)+s[2*w+1]*r)*g
            f.seek(a*8); f.write(o.tobytes())
    print('bar',c,que,*quienes)
# the send: a tape with only the thrown ends, that mezcla.sh takes to the echo and to the big room
import os
z=max(os.path.getsize(f'work/{n}.{x}.raw') for x in('grabados','teclas','efectos'))
with open(f'work/{n}.envio.raw','wb') as f:
    f.truncate(z)
    for c,k,quienes in R.ENVIO:
        a,b=(int((at(4*x)+.4)*48000) for x in(c,c+k)); L=b-a; o=array.array('f',bytes(8*L))
        for x in quienes:
            with open(f'work/{n}.{x}.raw','rb') as g: g.seek(a*8); s=array.array('f',g.read(L*8))
            for i in range(len(s)): o[i]+=s[i]*min(1,(i//2)/480,(L-i//2)/2400)
        f.seek(a*8); f.write(o.tobytes())
print(len(R.ENVIO),'sends to the echo')
