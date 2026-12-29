"""obra.py NAME BPM [SEED]: the trees of obras/NAME through yml2mid. Prints "start length pitch force track", in seconds, for armar.py.
YML2MID is the folder of yml2mid (~/yml2mid when it is not set)."""
import sys,os,subprocess

def lee(f):
    """the notes of a MIDI file: (start, length, pitch, force, track, controls), in quarters"""
    b=open(f,'rb').read(); D=int.from_bytes(b[12:14],'big'); i=14; N=[]
    def vl(j):
        l=0
        while b[j]&128: l=l*128+(b[j]&127); j+=1
        return l*128+b[j],j+1
    while i<len(b):
        L=int.from_bytes(b[i+4:i+8],'big'); j=i+8; e=j+L; t=run=0; on={}; nom=''; C=[]; M=[]
        while j<e:
            x,j=vl(j); t+=x
            if b[j]&128: run=b[j]; j+=1
            if run==255:
                k=b[j]; l,j=vl(j+1)
                if k==3: nom=b[j:j+l].decode()
                j+=l; continue
            if run>=0xf0: l,j=vl(j); j+=l; continue
            if run>>4 in(12,13): j+=1; continue
            p,v=b[j],b[j+1]; j+=2
            if run>>4==11: C.append((t,p,v)); continue
            if run>>4==9 and v: on.setdefault(p,[]).append((t,v))
            elif on.get(p): s,w=on[p].pop(0); M.append((s,t-s,p,w))
        # a control holds from where it is until the next one of its number
        for s,l,p,w in M:
            c={}
            for x,k,v in C:
                if x<=s: c[k]=v
            N.append((s/D,l/D,p,w,nom,' '.join(str(c[k]) for k in (1,74,5,71)) if c else ''))
        i=e
    return N

n=sys.argv[1]; q=60/float(sys.argv[2]); sem=sys.argv[3] if len(sys.argv)>3 else '20'
Y=os.path.expanduser(os.environ.get('YML2MID','~/yml2mid')); o=f'work/{n}'
fs=sorted(f'obras/{n}/{f}' for f in os.listdir(f'obras/{n}') if f.endswith('.yml'))
subprocess.run([Y+'/.venv/bin/python',Y+'/yml2mid',*fs,'-o',o,'-c',''],env={**os.environ,'SEMILLA':sem},stdout=subprocess.DEVNULL,check=True)
for s,l,p,v,t,c in sorted(lee(o+'.mid')):
    if v<=3: continue
    if round(s*4)%2 and abs(s*4-round(s*4))<.02: s+=.012/q # a little swing: the weak sixteenths come 12 ms late, if they are on the grid
    print('%.4f %.4f %d %d %s %s'%(s*q,l*q,p,v,t,c))
