"""yoshimi.py: our own bank for Yoshimi, in bancos/yoshimi/. Each sound starts from one of the banks that come with it and is changed here:
(block of the instrument, parameter, new value). The number of the file is its program in the trees."""
import gzip,os,re,shutil
from programas import YOSHIMI,N
Y=os.path.expanduser(os.environ.get('YOSHIMI','/usr'))+'/share/yoshimi/banks/'; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'yoshimi')
A,FE,F,V='AMPLITUDE_ENVELOPE','FILTER_ENVELOPE','FILTER','AMPLITUDE_PARAMETERS'
B=dict(
 bajo=('Bass/0006-Analogue Bass.xiz',[(A,'D_dt',62),(A,'S_val',88),(A,'R_dt',14),(FE,'A_dt',8),(FE,'A_val',104),(FE,'D_dt',42),(F,'freq',50),(F,'q',46)]), # short, with a bite at the start: to dance
 teclas=('Rhodes/0041-Soft Rhodes.xiz',[(A,'R_dt',44)]),
 pulsada=('Plucked/0034-Plucked String2.xiz',[(A,'R_dt',50)]),
 ranas=('Noises/0097-Frogs.xiz',[]),marciano=('chip/0019-Alien_Chatter.xiz',[(A,'R_dt',60)]),burbuja=('chip/0034-Bubbly.xiz',[(A,'R_dt',64)]),
 boing=('chip/0024-Boink.xiz',[]),glitch=('chip/0048-Glitch_in_the_Machine.xiz',[(A,'R_dt',30)]),
 radio=('The_Mysterious_Bank/*radio.xiz',[]),ovni=('The_Mysterious_Bank/*ufo_invasion.xiz',[(A,'R_dt',70)]),estrellas=('The_Mysterious_Bank/*falling_stars.xiz',[]))
import glob
shutil.rmtree(D,ignore_errors=True); os.makedirs(D)
for n in YOSHIMI:
    f,cambios=B[n]; p=glob.glob(Y+glob.escape(f).replace('[*]','*'))[0]; b=open(p,'rb').read(); s=(gzip.decompress(b) if b[:2]==b'\x1f\x8b' else b).decode('utf-8','replace'); h=0
    for bloque,par,v in cambios: # only the first block of that name: the one of the whole instrument
        m=re.search(rf'<{bloque}>.*?</{bloque}>',s,re.S); 
        if not m: print(n,'has no',bloque); continue
        t,k=re.subn(rf'(<par name="{par}" value=")\d+"',rf'\g<1>{v}"',m[0],count=1); h+=k; s=s[:m.start()]+t+s[m.end():]
    s=re.sub(r'(<INFO>\s*<string name="name">)[^<]*',rf'\g<1>{n}',s,count=1)
    open(f'{D}/{N[n]:04d}-{n}.xiz','wb').write(gzip.compress(s.encode(),mtime=0)); print(f'{N[n]:2d} {n:10s} from {os.path.basename(p)}, {h} of {len(cambios)} changes')
