#!/bin/sh
# director.sh BPM...: the players of `dirige`, each one apart and in a loop that closes, at each tempo: work/dir/BPM/CHANNEL.s16
set -eu; cd "$(dirname "$0")"; mkdir -p work/dir
for t; do SEMILLA=0 SUELTOS=1 BOMBEO=0 sh suena.sh dirige "$t" > "work/dir.$t.log" 2>&1; rm -rf "work/dir/n.$t"; mkdir "work/dir/n.$t"
python3 - "$t" <<'P'
import sys,array
t=sys.argv[1]; G=dict(chapa=3,manos=3,cuerdas=2,efectos=2,caja=1.4); L=round(64*240/float(t)*48000); o=round(.4*48000)
for c in 'bombo caja chapa manos bajo teclas cuerdas figura efectos'.split():
    a=array.array('f',open(f'work/dirige.{c}.solo.raw','rb').read())[2*o:]; a.extend([0.]*max(0,2*L-len(a))); b=a[:2*L]; z=a[2*L:]
    for i,v in enumerate(z[:2*48000*6]): b[i]+=v # what rang after the end rings over the beginning
    array.array('h',(max(-32767,min(32767,int(x*24000*G.get(c,1)))) for x in b)).tofile(open(f'work/dir/n.{t}/{c}.s16','wb'))
P
rm -rf "work/dir/$t"; mv "work/dir/n.$t" "work/dir/$t"; echo "$t ready"; done
