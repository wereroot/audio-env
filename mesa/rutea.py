"""rutea.py work/NAME: the drums (work/NAME.kit, "start length pitch velocity") through midish, that shares them out by channels as bata/rutas.msh
says. Writes work/NAME.kit.CHANNEL, one for each channel of the desk. Ticks of half a millisecond"""
import sys,os,struct,subprocess,tempfile
o=sys.argv[1]; CANAL=['bombo','caja','chapa','manos']; T=1920 # ticks a second: 960 a quarter at 120
N=sorted((round(float(s)*T),int(p),int(float(v))) for s,_,p,v in(l.split() for l in open(o+'.kit')))
vistas={}
for t,k,v in N: vistas[t//4,k]=max(v,vistas.get((t//4,k),(0,0))[0]),t
N=sorted((t,k,v) for (_,k),(v,t) in vistas.items())
sig={}; E=[]
for t,p,v in reversed(N): # a hit ends before the next one of its key, or midish would take them for one
    f=min(t+384,sig.get(p,10**9)-2); sig[p]=t; E+=[(t,1,0x99,p,v),(max(t+1,f),0,0x89,p,0)]
def vl(n):
    x=[n&127]; n>>=7
    while n: x.append(n&127|128); n>>=7
    return bytes(reversed(x))
d=b'\0\xff\x51\x03\x07\xa1\x20'+b'\0\xff\x58\x04\x04\x02\x18\x08'; a=0
for t,_,s,p,v in sorted(E): d+=vl(t-a)+bytes([s,p,v]); a=t
d+=b'\0\xff\x2f\0'; r=os.path.abspath('bata/rutas.msh')
with tempfile.TemporaryDirectory() as w:
    open(w+'/bata.mid','wb').write(b'MThd'+struct.pack('>IHHH',6,0,1,960)+b'MTrk'+struct.pack('>I',len(d))+d)
    subprocess.run(['midish','-b'],stdin=open(r),cwd=w,check=True,stdout=subprocess.DEVNULL); b=open(w+'/ruteada.mid','rb').read()
D=int.from_bytes(b[12:14],'big'); i=14; S={c:[] for c in CANAL}; suelto=0
def rl(j):
    l=0
    while b[j]&128: l=l*128+(b[j]&127); j+=1
    return l*128+b[j],j+1
while i<len(b):
    j=i+8; e=j+int.from_bytes(b[i+4:i+8],'big'); t=run=0
    while j<e:
        x,j=rl(j); t+=x
        if b[j]&128: run=b[j]; j+=1
        if run==255: l,j=rl(j+1); j+=l; continue
        if run>>4 in(12,13): j+=1; continue
        if run>>4==9 and b[j+1]:
            c=run&15
            if c<4: S[CANAL[c]].append((t/1920,b[j],b[j+1]))
            else: suelto+=1
        j+=2
    i=e
for c in CANAL: open(f'{o}.kit.{c}','w').writelines('%.4f 0.4 %d %d\n'%x for x in sorted(S[c]))
k=sum(map(len,S.values())); print('midish:',' '.join(f'{c} {len(S[c])}' for c in CANAL))
if k!=len(N) or suelto: sys.exit(f'rutea.py: {len(N)} hits went in and {k} came out ({suelto} without a route)')
