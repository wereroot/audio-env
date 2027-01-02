"""pasa.py: shuffle without end. Chooses among all that cinta has at that moment: never the style that sounds, not one of the last ones, better with a near tempo; joins them beat on beat
(engancha.py). What sounds and since when: suena.txt. `touch para` stops, `touch ya` goes to the next one now, at the end of a bar of 8. SALIDA=- writes to stdout instead of the headphones"""
import os,subprocess,random,time,sys,math
D=os.path.dirname(os.path.abspath(__file__)); os.chdir(D); C='cinta/'; R=48000; W=4800
out=sys.stdout.buffer if os.environ.get('SALIDA')=='-' else (T:=subprocess.Popen(['../work/toca'],stdin=subprocess.PIPE)).stdin
def datos(f): n,i,b=f[:-4].rsplit('-',2); return n,float(b),144 if n=='brindis' else 152
def lista(): return [f for f in os.listdir(C) if f.endswith('.s16') and f[0]!='.']
try: H=open('historia.txt').read().split()
except OSError: H=[]
def elige(f):
    L=lista(); n,b,_=datos(f) if f else ('',114,0); q=[x for x in L if x!=f and datos(x)[0]!=n] or [x for x in L if x!=f] or L
    k=min(len(L)*2//3,40); u=set(H[-k:]) if k else set(); q=[x for x in q if x not in u] or sorted(q,key=lambda x:-H[::-1].index(x) if x in H else -999)[:2]
    return random.choices(q,[1/(1+((datos(x)[1]-b)/3)**2) for x in q])[0]
def anota(f,s):
    H.append(f); open('historia.txt','a').write(f+'\n'); open('suena.txt.n','w').write(f'{f} {time.time()-s/R:.3f}\n'); os.replace('suena.txt.n','suena.txt'); print(time.strftime("%F %T"),f,file=open("pasa.log","a"))
# the notes of what sounds, for who draws: LINEAS (environment) is the file; in seconds of the output, whose first sample is second 0
SAL=[0]; LN=os.environ.get('LINEAS'); PZ=[0]; MESA=.492 # the silence before the first beat, and the 92 ms that the desk takes: measured
PISTA=dict(p_bombo=0,ebm_bombo=0,ebm_bajo=1,p_caja=2,ebm_caja=2,p_chapa=3,ebm_chapa=3,moto_acorde=4,ebm_canto=4,can_pua=5,arpegio=5,p_mano=6,p_otra=6,moto_mano=6,ruido=7)
def lineas(f,mapa,desde):
    # mapa: second of the file -> second of the output
    if not LN: return
    n,b,c=datos(f); PZ[0]+=1; z='z%d'%PZ[0]; o=['%.3f\tpieza %s %.3f'%(mapa(desde),f[:-4],mapa(desde))]; k=0
    try: L=open('textos/'+f[:-4]+'/notas.txt').read().split('\n')
    except OSError: L=[]
    for l in L:
        x=l.split()
        if len(x)<5 or float(x[0])+MESA<desde: continue
        a=mapa(float(x[0])+MESA); d=mapa(float(x[0])+MESA+float(x[1]))-a; k+=1
        o.append('%.3f\tnota %s_%d %.3f %.3f %s %d %d - 0'%(a,z,k,a,max(.03,d),x[2],min(120,round(float(x[3])*2.2)),6 if len(x)>5 and x[5]=='8' and x[4]=='ebm_bajo' else PISTA.get(x[4],7)))
    with open(LN,'a') as h: h.write('\n'.join(o)+'\n')
    return z
def une(b,bb,s):
    # what engancha.py does with time: 8 bars at the tempo of the one before, 16 more that go back to its own
    n1=int(8*240/b*R); k=b/bb; n2=int(16*240/((b+bb)/2)*R); y1=n1*k; y2=y1+n2*(k+1)/2
    def m(t):
        y=t*R-int(.4*R)
        if y<=y1: i=y/k
        elif y>=y2: i=n1+n2+(y-y2)
        else: q=(1-k)/(2*n2); d=y-y1; i=n1+(d/k if abs(q)<1e-12 else (-k+math.sqrt(k*k+4*q*d))/(2*q))
        return (s+i)/R
    return m
def saca(h,n):
    while n>0:
        b=h.read(min(W,n)*4)
        if not b: return
        out.write(b); n-=len(b)//4; SAL[0]+=len(b)//4
f=sys.argv[1] if len(sys.argv)>1 else elige(None); pos=int(float(os.environ.get('DESDE','0'))*R); anota(f,pos); z0=lineas(f,lambda t,p=pos: t-p/R,pos/R)
while not os.path.exists('para'):
    n,b,c=datos(f); compas=240/b*R; fin=c; h=open(C+f,'rb'); h.seek(pos*4); sig=None; p=None
    while True:
        lim=int(.4*R+(fin-8)*compas); lim=int((.4+(fin-8)*240/b)*R)
        if pos>=lim: break
        if fin==c and os.path.exists('ya'): # the next multiple of 8 bars that leaves 20 s to get the joint ready
            os.remove('ya'); fin=min(c,math.ceil((pos/R+20-.4)*b/240/8)*8+8); continue
        if p is None and lim-pos<40*R:
            sig=elige(f); g=datos(sig); j0=SAL[0]+lim-pos; z1=lineas(sig,une(b,g[1],j0),.4)
            if LN and fin<c: open(LN,'a').write('corta %.3f %s\n'%((j0+8*compas)/R,z0))
            p=subprocess.Popen(['nice','-n','5','python3','engancha.py',C+f,str(b),str(fin),C+sig,str(g[1])],stdout=open('junta.s16','wb'),stderr=subprocess.PIPE,text=True)
        k=min(W,lim-pos); saca(h,k); pos+=k
        if os.path.exists('para'): break
    if os.path.exists('para'): break
    h.close(); e=p.communicate()[1].split()
    if p.returncode or not e: pos=0; f=sig; anota(f,0); LN and open(LN,'a').write('corta 0 %s\n'%z1); z0=lineas(f,lambda t,s=SAL[0]: t+s/R,0); print('no joint',file=sys.stderr); continue
    anota(sig,0); z0=z1; j=open('junta.s16','rb'); saca(j,1<<40); j.close(); f=sig; pos=int(e[-1])
if out is not sys.stdout.buffer: out.close(); T.wait()
os.remove('para')
