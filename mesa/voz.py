"""voz.py VOICE.f32 FOLDER FROM TO: cuts a dry voice (mono, 48000, from canta.sh) at its silences, a file for each word. The recordings stay out of the repository"""
import sys,array,math,wave,os
V,W,p,q=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]); os.makedirs(W,exist_ok=True); a=array.array('f'); f=open(V,'rb'); f.seek(int(p*48000)*4); a.frombytes(f.read(int((q-p)*48000)*4)); H=480
E=[10*math.log10(sum(v*v for v in a[i:i+960:3])/320+1e-12) for i in range(0,len(a)-960,H)]; i=n=0
while i<len(E): # a word: from -44 dB until it stays 50 ms 20 dB under its own top
    if E[i]<=-44: i+=1; continue
    j=i; t=E[i]; bajo=0
    while j<len(E) and bajo<5: t=max(t,E[j]); bajo=bajo+1 if E[j]<max(-50,t-20) else 0; j+=1
    if j-i>14:
        x=a[max(0,i-3)*H:(j-2)*H]; m=max(map(abs,x)); w=wave.open(f'{W}/{n:02d}.wav','wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(48000)
        w.writeframes(array.array('h',(int(v/m*29000*min(1,k/150,(len(x)-k)/900)) for k,v in enumerate(x))).tobytes()); w.close(); print(f'{n:02d} {p+i/100:.2f} {(j-i)/100:.2f} {t:.0f}'); n+=1
    i=j
