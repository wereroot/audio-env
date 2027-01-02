# banco.py: a SoundFont with the machines of kit.BANCO.txt (KEY CHOKE SET FILE PAN), one whole hit to a key, for FluidSynth. The recordings are not in this repository (see README)
import struct,subprocess,array,os
BANCO=os.environ.get('BANCO','estudio')
H=os.path.expanduser(os.environ.get('MUESTRAS','~/samples')); P={'tr909':H+'/tr909/package/TR909all/','maq':H+'/maquinas/'}; K=[l.split() for l in open(f'bata/kit.{BANCO}.txt')]
# no hit goes as it was recorded: each family has a small change. KEY: filter of ffmpeg
D=lambda f,w: f"asplit[a][b];[b]{f}[c];[a][c]amix=inputs=2:weights='1 {w}':normalize=0"
CAMBIA={36:'volume=4dB,asoftclip=type=tanh',37:'volume=4dB,asoftclip=type=tanh',38:'volume=3dB,asoftclip=type=atan',40:D('afreqshift=shift=37,highpass=f=600',.4),41:D('afreqshift=shift=-23,highpass=f=500',.45),42:D('acrusher=bits=5:samples=6:mix=1,highpass=f=900',.3),
 43:D('aecho=.8:.7:11|23:.5|.35,highpass=f=900',.5),44:D('afreqshift=shift=61',.5),46:D('afreqshift=shift=-240',.5),47:D('afreqshift=shift=-240',.5),48:D('acrusher=bits=6:samples=3:mix=1',.4),49:D('aphaser=speed=1.5',.6),
 60:D('afreqshift=shift=9,bandpass=f=900:t=h:w=900',.7),61:D('afreqshift=shift=13,bandpass=f=1100:t=h:w=900',.7),62:D('afreqshift=shift=17,bandpass=f=1400:t=h:w=1000',.7),63:D('afreqshift=shift=-41',.55),64:D('aphaser=speed=1.9',.6),65:D('afreqshift=shift=180',.5),66:D('tremolo=f=31:d=.8',.5),67:D('tremolo=f=43:d=.8',.5)}
if BANCO=='baile': del CAMBIA[42] # there it is a wood block, and it goes as it is
smp=b''; shdr=b''; inst=[]; pos=0
for key,ch,s,f,pan in K:
    a=array.array('f'); a.frombytes(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',P[s]+f,'-ac','1','-ar','48000',*(['-filter_complex','[0:a]aresample=48000,aformat=channel_layouts=mono,'+CAMBIA[int(key)]] if int(key) in CAMBIA and not os.environ.get('CRUDO') else []),'-f','f32le','-'],capture_output=True,check=True).stdout)
    a=a[:48000*2]; m=max(map(abs,a)) or 1; n=len(a); d=array.array('h',(int(x/m*31000*min(1,(n-i)/400)) for i,x in enumerate(a)))
    smp+=d.tobytes()+bytes(92); shdr+=struct.pack('<20sIIIIIBbHH',f.split('/')[-1][:19].encode(),pos,pos+n,pos,pos+n,48000,60,0,0,1); pos+=n+46; inst.append((int(key),int(ch),int(pan)))
shdr+=struct.pack('<20sIIIIIBbHH',b'EOS',0,0,0,0,0,0,0,0,0)
g=lambda o,v: struct.pack('<Hh',o,v); ig=b''; ib=b''; n=0
for i,(k,c,p) in enumerate(inst):
    z=[struct.pack('<HBB',43,k,k),g(17,p),g(38,1200),g(54,0)]+([g(57,c)] if c else [])+[g(58,k),g(53,i)]; ib+=struct.pack('<HH',n,0); ig+=b''.join(z); n+=len(z)
ib+=struct.pack('<HH',n,0); ig+=bytes(4)
ck=lambda t,d: t+struct.pack('<I',len(d))+d+(b'\0' if len(d)%2 else b''); L=lambda t,d: ck(b'LIST',t+d)
pd=ck(b'phdr',struct.pack('<20sHHHIII',b'bata',0,0,0,0,0,0)+struct.pack('<20sHHHIII',b'EOP',0,0,1,0,0,0))+ck(b'pbag',struct.pack('<HHHH',0,0,1,0))+ck(b'pmod',bytes(10))+ck(b'pgen',struct.pack('<HH',41,0)+bytes(4))+ck(b'inst',struct.pack('<20sH',b'bata',0)+struct.pack('<20sH',b'EOI',len(inst)))+ck(b'ibag',ib)+ck(b'imod',bytes(10))+ck(b'igen',ig)+ck(b'shdr',shdr)
open(f'bata/bata-{BANCO}.sf2','wb').write(ck(b'RIFF',b'sfbk'+L(b'INFO',ck(b'ifil',struct.pack('<HH',2,1))+ck(b'isng',b'EMU8000\0')+ck(b'INAM',b'bata\0\0'))+L(b'sdta',ck(b'smpl',smp))+L(b'pdta',pd)))
print(len(inst),'golpes',os.path.getsize(f'bata/bata-{BANCO}.sf2')//1024,'KB')
