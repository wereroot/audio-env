"""mira.py NAME BPM [FILE]: looks at how a piece came out. FILE is work/NAME.flac when it is not said.
 1. a graphic equalizer: how much there is in each octave, by Fourier, beside a slope of 4.5 dB an octave, which is what one hears as even
 2. the pressure along the piece, two bars a step, with its sections
 3. the valleys: where it falls 4 dB or more under the usual for two bars or longer. The ones the piece wants are in VALLES of its reparto.py (bar, bars)
 4. the spectrogram, work/NAME.png
Exit code: how many valleys nobody asked for."""
import sys,subprocess,importlib.util,array,math,cmath
from tiempo import mapa
n=sys.argv[1]; bpm=float(sys.argv[2]); f=sys.argv[3] if len(sys.argv)>3 else f'work/{n}.flac'; e=importlib.util.spec_from_file_location('r',f'obras/{n}/reparto.py'); R=importlib.util.module_from_spec(e); e.loader.exec_module(R); at=mapa(R.TEMPO,bpm)
sec=getattr(R,'SECCIONES',[]); quiso=getattr(R,'VALLES',[]); nom=lambda c: next((s for b,s in reversed(sec) if b<=c),'')
a=array.array('f',subprocess.run(['ffmpeg','-nostdin','-v','error','-i',f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout); dur=len(a)/48000
def fft(x):
    N=len(x)
    if N==1: return x
    p,q=fft(x[::2]),fft(x[1::2]); w=[cmath.exp(-2j*math.pi*k/N)*q[k] for k in range(N//2)]
    return [p[k]+w[k] for k in range(N//2)]+[p[k]-w[k] for k in range(N//2)]
N=4096; H=[.5-.5*math.cos(2*math.pi*i/N) for i in range(N)]; O=[31.25*2**i for i in range(10)]; P=[0.]*10; M=160
for m in range(M):
    i=int((len(a)-N)*(m+.5)/M); X=fft([complex(a[i+j]*H[j]) for j in range(N)])
    for k in range(1,N//2):
        b=round(math.log2(k*48000/N/31.25))
        if 0<=b<10: P[b]+=abs(X[k])**2
D=[10*math.log10(p+1e-12) for p in P]; D=[d+1.5*i for i,d in enumerate(D)]; z=sorted(D)[5] # an octave has 3 dB less at -6 dB/oct; 1.5 a band makes the slope of 4.5 look flat
print('EQ    '+'  '.join(f'{(f"{x/1000:g}k" if x>=1000 else f"{x:.0f}"):>4s}' for x in O))
for y in range(9,-13,-3): print(f'{y:+3d} dB '+'  '.join(' ███' if d-z>=y else '    ' for d in D))
# pressure: ebur128, the last 3 seconds, ten times a second
t=subprocess.run(['ffmpeg','-nostdin','-hide_banner','-i',f,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr; S=[]
for l in t.splitlines():
    if ' S:' in l and ' t: ' in l: S.append((float(l.split(' t: ')[1].split()[0]),float(l.split(' S:')[1].split()[0])))
at4=lambda c: at(4*c)+.4; fin=next((c for c in range(999) if at4(c)>=dur-3),0); L=[]
for c in range(0,fin,2):
    v=[y for x,y in S if at4(c)+1.5<=x<at4(c+2)+1.5]; L.append((c,sum(v)/len(v) if v else -99))
me=sorted(y for _,y in L)[len(L)//2]; mal=0; print(f'\nusual pressure {me:.1f} LUFS; each sign is two bars: = usual, - a little under, v valley, + over'); q=''; s0=None
for c,y in L:
    s=nom(c)
    if s!=s0: q+=f' {s}:'; s0=s
    q+='v' if y<me-4 else '-' if y<me-2 else '+' if y>me+2 else '='
print(q.strip())
for c,y in L:
    if y<me-4:
        ok=any(b<c+2 and c<b+k for b,k in quiso); mal+=not ok; print(f'valley at bar {c} ({nom(c)}, {int(at4(c)//60)}:{int(at4(c)%60):02d}), {y-me:.0f} dB',"wanted" if ok else "NOBODY ASKED FOR IT")
if not mal: print('no valleys but the wanted ones')
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i',f,'-lavfi','showspectrumpic=s=1600x700:mode=combined:scale=log:fscale=log:legend=1:color=viridis',f'work/{n}.png'])
sys.exit(min(mal,100))
