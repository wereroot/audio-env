# banco.py: a SoundFont with the machines of kit.txt (KEY CHOKE SET FILE PAN), one whole hit to a key, for FluidSynth. The recordings are not in this repository (see README)
import struct,subprocess,array,os
H=os.path.expanduser(os.environ.get('MUESTRAS','~/samples')); P={'tr909':H+'/tr909/package/TR909all/','maq':H+'/maquinas/'}; K=[l.split() for l in open('bata/kit.txt')]
smp=b''; shdr=b''; inst=[]; pos=0
for key,ch,s,f,pan in K:
    a=array.array('f'); a.frombytes(subprocess.run(['ffmpeg','-nostdin','-v','error','-i',P[s]+f,'-ac','1','-ar','48000','-f','f32le','-'],capture_output=True,check=True).stdout)
    a=a[:48000*2]; m=max(map(abs,a)) or 1; n=len(a); d=array.array('h',(int(x/m*31000*min(1,(n-i)/400)) for i,x in enumerate(a)))
    smp+=d.tobytes()+bytes(92); shdr+=struct.pack('<20sIIIIIBbHH',f.split('/')[-1][:19].encode(),pos,pos+n,pos,pos+n,48000,60,0,0,1); pos+=n+46; inst.append((int(key),int(ch),int(pan)))
shdr+=struct.pack('<20sIIIIIBbHH',b'EOS',0,0,0,0,0,0,0,0,0)
g=lambda o,v: struct.pack('<Hh',o,v); ig=b''; ib=b''; n=0
for i,(k,c,p) in enumerate(inst):
    z=[struct.pack('<HBB',43,k,k),g(17,p),g(38,1200),g(54,0)]+([g(57,c)] if c else [])+[g(58,k),g(53,i)]; ib+=struct.pack('<HH',n,0); ig+=b''.join(z); n+=len(z)
ib+=struct.pack('<HH',n,0); ig+=bytes(4)
ck=lambda t,d: t+struct.pack('<I',len(d))+d+(b'\0' if len(d)%2 else b''); L=lambda t,d: ck(b'LIST',t+d)
pd=ck(b'phdr',struct.pack('<20sHHHIII',b'bata',0,0,0,0,0,0)+struct.pack('<20sHHHIII',b'EOP',0,0,1,0,0,0))+ck(b'pbag',struct.pack('<HHHH',0,0,1,0))+ck(b'pmod',bytes(10))+ck(b'pgen',struct.pack('<HH',41,0)+bytes(4))+ck(b'inst',struct.pack('<20sH',b'bata',0)+struct.pack('<20sH',b'EOI',len(inst)))+ck(b'ibag',ib)+ck(b'imod',bytes(10))+ck(b'igen',ig)+ck(b'shdr',shdr)
open('bata/bata.sf2','wb').write(ck(b'RIFF',b'sfbk'+L(b'INFO',ck(b'ifil',struct.pack('<HH',2,1))+ck(b'isng',b'EMU8000\0')+ck(b'INAM',b'bata\0\0'))+L(b'sdta',ck(b'smpl',smp))+L(b'pdta',pd)))
print(len(inst),'golpes',os.path.getsize('bata/bata.sf2')//1024,'KB')
