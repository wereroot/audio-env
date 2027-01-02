"""calibra.py: each sound of the bank alone, the same phrase at velocity 38; sets its volume so that all are at one loudness. Says also how much of the pitch is right"""
import subprocess,array,math,re,os
F='yoshimi.%s.txt'%os.environ.get('BANCO','estudio')
L=[l.split() for l in open(F) if l[0]!='#']; BAJOS={'bajo','tronco','bajo_ola'}
N=[]
for i,(p,v,n,c) in enumerate(L):
    b=36 if n in BAJOS else 60
    N+=[f'{i*5+.4+k*.5:.3f} .4 {b+x} 38 {p}' for k,x in enumerate((0,3,7,0,5,7))]
s=5*len(L)+2; r=subprocess.run(['sh','yoshimi.sh',str(s)],input=('\n'.join(N)+'\n').encode(),capture_output=True)
a=array.array('f',r.stdout[:len(r.stdout)//8*8]); print(r.stderr.decode()[-300:]); out=['# program  volume  sound  channel of the desk']
for i,(p,v,n,c) in enumerate(L):
    x=a[i*5*96000:(i*5+4)*96000]; open('work/c.raw','wb').write(x.tobytes()); e=subprocess.run('ffmpeg -nostdin -hide_banner -f f32le -ar 48000 -ac 2 -i work/c.raw -af ebur128 -f null - 2>&1',shell=True,capture_output=True,text=True).stdout; l=float(re.findall(r'I:\s+(-?[\d.]+) LUFS',e)[-1])
    m=x[int(.45*96000):int(.75*96000):2]; f0=440*2**(((36 if n in BAJOS else 60)-69)/12); en=lambda f: math.hypot(sum(y*math.cos(2*math.pi*f*j/48000) for j,y in enumerate(m)),sum(y*math.sin(2*math.pi*f*j/48000) for j,y in enumerate(m)))
    h={k:en(f0*k) for k in(.5,1,2,3,4)}; t=max(h.values()) or 1
    w=max(20,min(127,round(int(v)+(-28-l)*2.4))) if l>-69 else 80; out.append(f'{p:<3}{w:>4} {n:10} {c}'); print(n,'LUFS',l,'-> vol',w,{k:round(z/t,2) for k,z in h.items()})
open(F,'w').write('\n'.join(out)+'\n')
