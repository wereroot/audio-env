"""yoshimi.py: our own bank for Yoshimi, in bancos/yoshimi-BANCO/. Each sound starts from one of the banks that come with it and is changed here:
(block of the instrument, parameter, new value). The number of the file is its program in the trees."""
import gzip,os,re,shutil
from programas import YOSHIMI,N,BANCO
Y=os.path.expanduser(os.environ.get('YOSHIMI','/usr'))+'/share/yoshimi/banks/'; D=os.path.join(os.path.dirname(os.path.abspath(__file__)),'yoshimi-'+BANCO)
A,FE,F,V='AMPLITUDE_ENVELOPE','FILTER_ENVELOPE','FILTER','AMPLITUDE_PARAMETERS'
B=dict(estudio=dict(
 bajo=('Bass/0006-Analogue Bass.xiz',[(A,'D_dt',62),(A,'S_val',88),(A,'R_dt',14),(FE,'A_dt',8),(FE,'A_val',104),(FE,'D_dt',42),(F,'freq',50),(F,'q',46)]), # short, with a bite at the start: to dance
 teclas=('Rhodes/0041-Soft Rhodes.xiz',[(A,'R_dt',44)]),
 pulsada=('Plucked/0034-Plucked String2.xiz',[(A,'R_dt',50)]),
 ranas=('Noises/0097-Frogs.xiz',[]),marciano=('chip/0019-Alien_Chatter.xiz',[(A,'R_dt',60)]),burbuja=('chip/0034-Bubbly.xiz',[(A,'R_dt',64)]),
 boing=('chip/0024-Boink.xiz',[]),glitch=('chip/0048-Glitch_in_the_Machine.xiz',[(A,'R_dt',30)]),
 radio=('The_Mysterious_Bank/*radio.xiz',[]),ovni=('The_Mysterious_Bank/*ufo_invasion.xiz',[(A,'R_dt',70)]),estrellas=('The_Mysterious_Bank/*falling_stars.xiz',[])),
 baile=dict(
 bajo=('Bass/0067-electric bass.xiz',[(A,'R_dt',18)]),organo=('Organ/0065-Nice Organ 1.xiz',[(A,'R_dt',20)]),sierras=('Strings/0014-Strings Pad5.xiz',[]),
 guitarra=('Guitar/0065-Clean Guitar1.xiz',[(A,'R_dt',46)]),twang=('Guitar/0103-Twang.xiz',[(A,'R_dt',46)]),solo=('Synth/0070-Solo Synth 1.xiz',[(A,'R_dt',40)]),
 bronce=('Brass/0033-Analog Brass 1.xiz',[(A,'R_dt',30)]),tronco=('Bass/0035-FM Bass 1.xiz',[(A,'R_dt',30)]),rhodes=('Rhodes/0001-DX Rhodes 1.xiz',[(A,'R_dt',44)]),
 campana=('Pads/0097-Bell Pad.xiz',[(A,'R_dt',50)]),bajo_ola=('Bass/0005-Bass 5.xiz',[(A,'R_dt',18)]),acordeon=('Organ/0101-Accordion 1.xiz',[(A,'R_dt',26)]),
 estrellas=('The_Mysterious_Bank/*falling_stars.xiz',[]),burbuja=('chip/0034-Bubbly.xiz',[(A,'R_dt',64)]),
 muteada=('Guitar/0065-Clean Guitar1.xiz',[(A,'D_dt',44),(A,'PS_val',0),(A,'R_dt',8),(V,'volume',100)]),
 acida=('Bass/0003-Bass 3 _analog_.xiz',[(F,'freq',36),(F,'q',96),(F,'stages',1),(FE,'A_dt',0),(FE,'D_dt',38),(FE,'A_val',112),(FE,'D_val',74),(FE,'S_val',58),(A,'D_dt',70),(A,'S_val',70),(A,'R_dt',12)])))[BANCO]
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
