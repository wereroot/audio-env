"""engancha.py OUTGOING BPM BARS INCOMING BPM > mix: the last 8 bars of one under the first 8 of the other, beat on beat, and 16 bars more in which the new one goes back to its own tempo.
Both files have their first beat at 0.4 s. Prints on stderr how many bytes of the incoming were used"""
import sys,array
a,ba,ca,b,bb=sys.argv[1:]; ba,ca,bb=float(ba),int(ca),float(bb); R=48000
def lee(f,s,n):
    with open(f,'rb') as h: h.seek(s*4); x=array.array('h',h.read(n*4))
    x.extend([0]*(2*n-len(x))); return x
A0=int((.4+(ca-8)*240/ba)*R); n1=int(8*240/ba*R); A=lee(a,A0,n1)
B0=int(.4*R); k=ba/bb; m=int(8*240/bb*R)+16; n2=int(16*240/((ba+bb)/2)*R); B=lee(b,B0,m+int(n2*max(1,k))+99)
out=array.array('h'); y=0.
for i in range(n1+n2):
    if i<n1: v=k; t=i/n1; p=1. if t<.5 else 2*(1-t); q=min(1.,2*t) if t<.5 else 1.; p,q=p**.7,q**.7
    else: v=k+(1-k)*(i-n1)/n2; p=0.; q=1.
    j=int(y); r=y-j; j*=2
    for c in(0,1):
        z=(B[j+c]*(1-r)+B[j+2+c]*r)*q
        if p: z+=A[2*i+c]*p
        if z>26000 or z<-26000: s=1 if z>0 else -1; w=(abs(z)-26000)/6700; z=s*(26000+6700*w/(1+w)) # soft knee, never clips
        out.append(int(z))
    y+=v
sys.stdout.buffer.write(out.tobytes()); print(B0+int(y),file=sys.stderr)
