"""oreja.py MODEL: listens to the voice that canta.sh is keeping (work/voz.donde) and writes each phrase as text, a few seconds after it is said. Everything stays
on this machine: whisper.cpp with MODEL. A phrase ends with 0.8 s of silence, or at 10 s"""
import sys,os,array,math,time,wave,subprocess,tempfile
import re,unicodedata
# what the voice orders, for dirige.c and canta.c. A verb holds for all the names that come after it
VERBO={1:'necesito quiero dame necesitamos queremos entra entran entren entre mete metele metan pone ponele poneme pon suma sumale suman arranca arranquen dale vuelve vuelvan veni venga vengan'.split(),0:'sale salen salga salgan saca sacale sacame saquen fuera calla callate callen apaga apagar apagame para paren pare sin silencio'.split(),
 '+3':'subi subile sube subir subime mas fuerte'.split(),'-3':'baja bajale bajar bajame menos'.split(),'solo':['solo','sola','solamente','unicamente']}
QUIEN=dict(bombo='bombo bombos kick',caja='caja snare esnare esner snear redoblantes tacho pah redoblante tambor clap',chapa='chapa hija hijas jija jiha jihad hijat hihat jihat hi-hat hat jat hats platillo platillos platos',manos='manos conga congas percusion percusiones tumbadora',bajo='bajo contrabajo bass',teclas='teclas tecla teclado teclados pad pads acorde acordes piano',
 cuerdas='cuerda cuerdas chelo chelos violin violines',figura='figura melodia melo marimba arpa',efectos='efecto efectos ruido ruidos',todo='todo todos todas',bateria='bateria ritmo'); Q={w:k for k,v in QUIEN.items() for w in v.split()}; V={w:k for k,v in VERBO.items() for w in v}
def manda(t):
    t=''.join(c for c in unicodedata.normalize('NFD',t.lower()) if unicodedata.category(c)!='Mn'); t=t.replace('es nada','snare').replace('es ner','snare'); t=re.sub(r'(hi|jai|ji|high)[ -]?(hat|jat)s?','hihat',t); t=re.sub(r'\bno (lo |la |me )?(quiero|necesito|va|pongas|metas|queremos)( mas)?\b','saca',t); w=re.findall(r'[a-z]+|\d+',t); o=[]; p=[]; v=None; voz=None
    for i,x in enumerate(w):
        n=w[i+1] if i+1<len(w) else ''
        if x=='mas' and n in('rapido','rapida','ligero','arriba'): o.append('tempo +4')
        elif x=='mas' and n in('lento','lenta','tranquilo','despacio') or x=='despacio' and w[i-1:i]!=['mas']: o.append('tempo -4')
        elif x=='mas' and n in('grave','graves'): p.append(('TONO',-3))
        elif x=='mas' and n in('agudo','aguda'): p.append(('TONO',3))
        elif x.isdigit() and 100<=int(x)<=140: o.append('tempo '+x)
        elif x=='voz' and v in('+3','-3'): p.append(('VOZ',int(v)))
        elif x=='musica' and v is not None: o+= ['todo %s'%v] if v!='solo' else []
        elif x in('delay','eco') and v in('+3','-3'): p.append(('ECO',int(v)))
        elif x in('reverb','sala') and v in('+3','-3'): p.append(('SALA',int(v)))
        elif x=='bajo' and w[i-1:i]==['mas']: v='-3'
        elif x in Q and v is not None:
            for c in ['bombo','caja','chapa','manos'] if Q[x]=='bateria' else [Q[x]]: o.append(f'{c} {v}' if v!='solo' else f'solo {c}'); 
            if v=='solo': v=1
        elif x in V: v=V[x]
    if v in(0,1) and not o and not p and len(w)<=2: o=['todo %d'%v] if v==0 else []
    if o: open('work/dir/orden','a').write(''.join(x+'\n' for x in o))
    if p:
        l=open('voz.txt').read()
        for k,d in p: l=re.sub(rf'(?m)^{k} (-?\d+)',lambda m:f'{k} {max(-24,min(15,int(m[1])+d))}',l)
        open('voz.txt','w').write(l)
    return ', '.join(o+[f'{k} {d:+d}' for k,d in p])
if M:=(sys.argv[1] if len(sys.argv)>1 else ''): pass
if M=='prueba': print(manda(' '.join(sys.argv[2:]))); sys.exit()
H=4800; d=lambda: open('work/voz.donde').read().strip(); w=tempfile.mkdtemp()+'/f.wav'; act=None
while True:
    v=d()
    if v!=act: act=v; f=open(v,'rb'); f.seek(max(0,os.path.getsize(v)//4*4-(int(sys.argv[2]) if len(sys.argv)>2 else 0)*192000)); fr=array.array('f'); q=habla=0
    b=f.read(H*4)
    if len(b)<H*4: f.seek(-len(b),1); time.sleep(.1); continue
    x=array.array('f'); x.frombytes(b); e=10*math.log10(sum(s*s for s in x[::4])/(H//4)+1e-12); alto=e>-46
    if alto: q=0; habla+=1
    else: q+=1
    fr.extend(x)
    if not habla: fr=fr[-2*H:]; continue
    if q<6 and len(fr)<100*H: continue
    if habla>=4:
        m=max(map(abs,fr)); s=[sum(fr[i:i+3])/3 for i in range(0,len(fr)-2,3)]; o=wave.open(w,'wb'); o.setnchannels(1); o.setsampwidth(2); o.setframerate(16000); o.writeframes(array.array('h',(int(y/m*26000) for y in s)).tobytes()); o.close()
        try: t=subprocess.run([os.path.expanduser('~/.local/bin/whisper-cli'),'-m',M,'-l','es','-t','3','-nt','-bo','1','-bs','1','-ac','768','-nf','--prompt','Entra el bombo. Dale snare. Sale la caja. Necesito un hihat. Entra el bajo. Hihat, congas, teclas, cuerdas, melodía, batería, todos. Solo el bajo. Más rápido, más lento.','-f',w],capture_output=True,text=True,timeout=40).stdout
        except subprocess.TimeoutExpired: t='(did not get it)'
        t=' '.join(t.split())
        if t and t[0] not in '[(' : h=manda(t); print(time.strftime('%H:%M:%S'),t,'=> '+h if h else '',flush=True); open('work/oido.txt','a').write(time.strftime('%F %T ')+t+'\n')
    fr=array.array('f'); q=habla=0
