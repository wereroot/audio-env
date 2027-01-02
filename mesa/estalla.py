"""estalla.py FILE [DB]: fails if some second of the channel is DB (22) louder than its median second (f32, 2 channels): a filter that burst"""
import sys,array,math
r=[]; tope=float(sys.argv[2]) if len(sys.argv)>2 else 22
with open(sys.argv[1],'rb') as f:
    while x:=f.read(384000):
        a=array.array('f',x[:len(x)//4*4])[::7]; r.append(10*math.log10(sum(v*v for v in a)/len(a)+1e-18))
v=sorted(q for q in r if q>-90)
if v and v[-1]-v[len(v)//2]>tope: sys.exit('burst in %s: second %d, %.0f dB above the median'%(sys.argv[1],r.index(v[-1]),v[-1]-v[len(v)//2]))
