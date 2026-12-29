"""grabaciones.py: the recorded instruments of VSCO 2 CE (CC0) that orquesta.py uses: "instrument length pitch layer file", for grabados.c"""
import glob,re,os
V=os.path.expanduser(os.environ.get('MUESTRAS','~/samples'))+'/vsco2/'; pc=dict(C=0,D=2,E=4,F=5,G=7,A=9,B=11)
# instrument: (folder, semitones to add to what the name of the file says)
I=dict(marimba=('Percussion/Marimba',0),arpa=('Strings/Harp',-12),pviola=('Strings/Viola Section/pizz',0),pviolin=('Strings/Solo Violin/Pizz',0),pbajo=('Strings/Solo Contrabass/Pizz',0),
 clarinete=('Woodwinds/Clarinet/susLong',0),fagot=('Woodwinds/Bassoon/vib',0),chelos=('Strings/Cello Section/susvib',0),violas=('Strings/Viola Section/susvib',0))
if __name__=='__main__':
    for n,(d,m) in I.items():
        for p in sorted(glob.glob(V+d+'/*.wav')):
            b=os.path.basename(p); x=re.search(r'_([A-G])(#?)(\d)(?=[_.])',b); y=re.search(r'_v(\d)',b)
            if x: print(n,0,12*(int(x[3])+2)+pc[x[1]]+(x[2]=='#')+m,int(y[1]) if y else 2 if re.search(r'_f[_.]',b) else 1,p)
