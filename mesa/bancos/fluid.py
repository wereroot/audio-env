"""fluid.py OUT.sf2: a SoundFont for FluidSynth with the recorded instruments of VSCO 2 CE (CC0), in the four ways of programas.py. Each recording is
tuned, brought to one loudness and cut; the soft ones answer to low velocities, which are the only ones we play"""
import glob,re,os,sys,array,struct,subprocess,math
from multiprocessing import Pool
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from programas import GRABADOS,MODOS,N
V=os.path.expanduser(os.environ.get('MUESTRAS','~/samples'))+'/vsco2/'; PC=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11); R=48000; REV=1.2
# instrument: (folder, semitones to add to what the file says, seconds kept, release, attenuation dB, pan -500..500)
I=dict(marimba=('Percussion/Marimba',0,2.2,.5,0,-125),arpa=('Strings/Harp',-12,4,.7,0,175),pviola=('Strings/Viola Section/pizz',0,1.6,.3,0,100),pviolin=('Strings/Solo Violin/Pizz',0,1.6,.3,1,-175),
 pbajo=('Strings/Solo Contrabass/Pizz',0,2,.12,0,0),clarinete=('Woodwinds/Clarinet/susLong',0,5,.12,4,-100),fagot=('Woodwinds/Bassoon/vib',0,5,.12,3,75),chelos=('Strings/Cello Section/susvib',0,5,.2,4,125),violas=('Strings/Viola Section/susvib',0,5,.25,6,-50))
# No recording goes as it was made: each instrument has a small change of its own, and each key a little more or less of it. It is not to be noticed, it
# is to be missed. k: the key. [0:a] in, no name out. The dry sound is always the greater part, so pitch and attack stay
def cambia(g,k):
    v=k*7%5; doble=lambda lado,w: f"asplit[a][b];[b]{lado}[c];[a][c]amix=inputs=2:weights='1 {w}':normalize=0"
    return dict(
     marimba=lambda: doble(f'highpass=f=700,afreqshift=shift={2+v}',.55),                     # the wood beats against a shifted self, like a bell not quite there
     arpa=lambda: f'vibrato=f={.5+v*.11:.2f}:d=.22,'+doble('aphaser=speed=.35:decay=.6',.5),   # a record with the hole off centre
     pviola=lambda: doble(f'highpass=f=250,tremolo=f={61+v*9}:d=.95,afreqshift=shift={3+v}',.6),   # the string buzzes against something loose
     pviolin=lambda: f"aecho=.9:.8:{'|'.join(f'{1500*m/(440*2**((k-69)/12)):.3f}' for m in(1,2,3))}:.4|.28|.2,vibrato=f=6:d=.03", # a tube tuned a fifth below
     pbajo=lambda: 'volume=8dB,asoftclip=type=atan:param=1.4,'+doble(f'highpass=f=120,afreqshift=shift={.6+v*.2:.1f}',.5), # wood, a little hot, that turns slowly
     clarinete=lambda: doble(f'tremolo=f={9+v}:d=.8,bandpass=f=1500:t=h:w=1800',.7),              # the tongue flutters far inside
     fagot=lambda: doble(f'tremolo=f={27+v*2}:d=.9,lowpass=f=1800',.55),                      # a growl under the breath
     chelos=lambda: f'vibrato=f={.4+v*.07:.2f}:d=.4,'+doble('acrusher=mode=log:bits=7:samples=5:mix=1,bandpass=f=900:t=h:w=900',.3), # tape that drags
     violas=lambda: doble(f'afreqshift=shift=-{1.2+v*.4:.1f},highpass=f=900,tremolo=f={5+v*.5}:d=.6',.6))[g]()  # a second bow, a hair flat, that trembles
def lee(x):
    g,p,key,lay=x; sec=I[g][2]
    a=array.array('f',subprocess.run(['ffmpeg','-nostdin','-v','error','-i',p,'-ac','1','-ar',str(R),*([] if os.environ.get('CRUDO') else ['-filter_complex',f'[0:a]aresample={R},aformat=channel_layouts=mono,'+cambia(g,key)]),'-f','f32le','-'],capture_output=True,check=True).stdout)
    pk=max(map(abs,a)); st=max(0,next(i for i,v in enumerate(a) if abs(v)>pk*.06)-240); a=a[st:st+int(sec*R)]
    w=min(R//4,len(a)//2); niv=max(sum(v*v for v in a[i:i+w])/w for i in range(0,max(1,len(a)-w),w//2))**.5
    # tuning: the period that repeats best within a semitone and a bit of the written one
    t=int(R*.12) if len(a)>R else 0; L=2400; x=a[t:t+L*3]; best=(9,0)
    if len(x)>L*2:
        for c in range(-130,131,5):
            T=R/(440*2**((key+c/100-69)/12)); i=int(T); f=T-i
            if T>L: continue
            d=e=1e-9
            for j in range(0,L,6): y=x[j+i]*(1-f)+x[j+i+1]*f; z=x[j]-y; d+=z*z; e+=x[j]*x[j]+y*y
            best=min(best,(d/e+.0001*abs(c),c))
    cents=best[1] if best[0]<.25 else 0; g1=min(.09/niv,.97/max(map(abs,a))); n=len(a); q=min(n,R//5)
    return g,key,lay,cents,array.array('h',[int(v*g1*32000*min(1,(n-i)/q)) for i,v in enumerate(a)]).tobytes()
def lista():
    for g in GRABADOS:
        vis=set()
        for p in sorted(glob.glob(V+I[g][0]+'/*.wav')):
            b=os.path.basename(p); x=re.search(r'_([A-G])(#?)(\d)(?=[_.])',b); y=re.search(r'_v(\d)',b)
            if not x: continue
            k=12*(int(x[3])+2)+PC[x[1]]+(x[2]=='#')+I[g][1]; l=int(y[1]) if y else 2 if re.search(r'_f[_.]',b) else 1
            if (k,l) not in vis: vis.add((k,l)); yield g,p,k,l
if __name__=='__main__':
    with Pool(4) as P: S=P.map(lee,list(lista()),4)
    data=bytearray(); shdr=b''; Z={}; k=0
    def pon(nom,pcm,key,cents):
        global shdr,k
        a=len(data)//2; data.extend(pcm); b=len(data)//2; data.extend(bytes(92)); shdr+=struct.pack('<20sIIIIIBbHH',nom[:19].encode(),a,b,a,b,R,key,0,0,1); k+=1; return k-1,key,cents
    for g,key,lay,c,pcm in S:
        Z.setdefault((g,0),[]).append((lay,)+pon(f'{g}{key}v{lay}',pcm,key,-c)); r=array.array('h',pcm[:int(REV*R)*2])
        m=min(len(r),R//50); r=array.array('h',[int(v*min(1,(len(r)-i)/m)) for i,v in enumerate(r)]); r.reverse(); Z.setdefault((g,3),[]).append((lay,)+pon(f'{g}{key}v{lay}r',r.tobytes(),key,-c))
    for z in Z.values(): # a layer that covers only a few keys goes with the others
        c={l:sum(x[0]==l for x in z) for l in {x[0] for x in z}}; b=max(c,key=lambda l:(c[l],-l)); k0={x[2] for x in z if x[0]==b}
        for i,x in reversed(list(enumerate(z))):
            if c[x[0]]<c[b]/2:
                if x[2] in k0: z.pop(i)
                else: z[i]=(b,)+x[1:]
    s16=lambda o,v: struct.pack('<Hh',o,v); par=lambda o,a,b: struct.pack('<HBB',o,a,b); tc=lambda s: round(1200*math.log2(s))
    ph=pb=pg=ih=ib=ig=b''; npb=npg=nib=nig=0; ni=0
    for g in GRABADOS:
        for j,modo in enumerate(MODOS):
            z=Z[g,3 if j==3 else 0]; des={1:-12,2:12}.get(j,0); lays=sorted({x[0] for x in z}); ih+=struct.pack('<20sH',(g+modo)[:19].encode(),nib)
            for li,l in enumerate(lays):
                # the layers share the velocities up to 50; the last one goes on to the end
                v0=1 if not li else 50*li//len(lays)+1; v1=127 if li==len(lays)-1 else 50*(li+1)//len(lays); q=sorted((x for x in z if x[0]==l),key=lambda x:x[2]); lo=0
                for i,(_,sid,key,c) in enumerate(q):
                    hi=127 if i==len(q)-1 else max(lo,min(127,(key+q[i+1][2])//2-des)); 
                    if lo>127 or (hi<lo): continue
                    e=[par(43,lo,hi),par(44,v0,v1),s16(17,I[g][5]),s16(48,round(I[g][4]*10/.4)),s16(38,tc(I[g][3] if j!=3 else .05)),s16(52,max(-99,min(99,c))),s16(51,-1 if c<-99 else 1 if c>99 else 0),s16(54,0),s16(58,key),s16(53,sid)]
                    ib+=struct.pack('<HH',nig,0); nib+=1; ig+=b''.join(e); nig+=len(e); lo=hi+1
            ph+=struct.pack('<20sHHHIII',(g+modo)[:19].encode(),N[g+modo],0,npb,0,0,0); pb+=struct.pack('<HH',npg,0); npb+=1; pg+=struct.pack('<HH',41,ni); npg+=1; ni+=1
    ph+=struct.pack('<20sHHHIII',b'EOP',0,0,npb,0,0,0); pb+=struct.pack('<HH',npg,0); pg+=bytes(4); ih+=struct.pack('<20sH',b'EOI',nib); ib+=struct.pack('<HH',nig,0); ig+=bytes(4); shdr+=struct.pack('<20sIIIIIBbHH',b'EOS',0,0,0,0,0,0,0,0,0)
    ck=lambda t,d: t+struct.pack('<I',len(d))+bytes(d)+(b'\0' if len(d)%2 else b''); L=lambda t,d: ck(b'LIST',t+d)
    open(sys.argv[1],'wb').write(ck(b'RIFF',b'sfbk'+L(b'INFO',ck(b'ifil',struct.pack('<HH',2,1))+ck(b'isng',b'EMU8000\0')+ck(b'INAM',b'mesa: VSCO 2 CE, CC0\0\0'))+L(b'sdta',ck(b'smpl',data))
        +L(b'pdta',ck(b'phdr',ph)+ck(b'pbag',pb)+ck(b'pmod',bytes(10))+ck(b'pgen',pg)+ck(b'inst',ih)+ck(b'ibag',ib)+ck(b'imod',bytes(10))+ck(b'igen',ig)+ck(b'shdr',shdr))))
    print(len(GRABADOS)*4,'sounds,',k,'recordings,',os.path.getsize(sys.argv[1])>>20,'MB; the most out of tune:',sorted(((abs(c),g,key) for g,key,_,c,_ in S),reverse=True)[:4])
