"""saca.py VOICE.f32 FROM TO [BPM]: the melody that a voice sang, on the grid of the piece: bar, sixteenth, length in sixteenths, pitch. The voice and the music of dirige.sh start at the same sample"""
import sys,array,math
V,p,q=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); bpm=float(sys.argv[4]) if len(sys.argv)>4 else 120; a=array.array('f'); f=open(V,'rb'); f.seek(int(p*48000)*4); a.frombytes(f.read(int((q-p)*48000)*4)); a=[sum(a[i:i+8])/8 for i in range(0,len(a)-8,8)]; R=6000; H=60; W=300
F=[]
for i in range(0,len(a)-W-100,H):
    w=a[i:i+W]; e=10*math.log10(sum(v*v for v in w)/W+1e-12); n=None
    if e>-44:
        c=[0]*101; b0=sum(v*v for v in w[:200])
        for L in range(13,101): x=a[i+L:i+L+200]; c[L]=sum(u*v for u,v in zip(w,x))/math.sqrt(b0*sum(v*v for v in x)+1e-12)
        t=max(c); L=next((L for L in range(14,100) if c[L]>.9*t and c[L]>=c[L-1] and c[L]>=c[L+1]),0) if t>.6 else 0
        if L: d=(c[L-1]-c[L+1])/(2*(c[L-1]-2*c[L]+c[L+1])+1e-9); n=69+12*math.log2(R/(L+d)/440)
    F.append((e,n))
N=[]; i=0; s16=60/bpm/4
while i<len(F):
    if F[i][0]<-44: i+=1; continue
    j=i+1; top=F[i][0]
    while j<len(F) and F[j][0]>max(-44,top-14) and not(j-i>7 and F[j][0]-min(x[0] for x in F[j-4:j])>5): top=max(top,F[j][0]); j+=1
    n=sorted(x[1] for x in F[i:j] if x[1]); t=p+i*.01
    if j-i>=6 and n: N.append((t,(j-i)*.01,n[len(n)//2],top))
    i=max(j,i+1)
for t,d,n,e in N: g=t/s16; print(f'{int(g//16)%64:3d}.{g%16:5.1f}  {d/s16:4.1f}  {n:5.1f}  {e:.0f}')
