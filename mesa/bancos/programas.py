"""programas.py: the number that each sound has in the trees (`programas:`). 1 to 19 is the bank of Yoshimi, 20 to 59 the one of FluidSynth, 60 to 69 the drums"""
YOSHIMI=['bajo','teclas','pulsada','ranas','marciano','burbuja','boing','glitch','radio','ovni','estrellas']
# recorded instruments, four sounds each: as it is; rapida, read at double speed from an octave below; lenta, at half from an octave above; al_reves
GRABADOS=['marimba','arpa','pviola','pviolin','pbajo','clarinete','fagot','chelos','violas']; MODOS=['','_rapida','_lenta','_al_reves']
BATA=['manos','mano_madera','mano_parche']
N={n:i+1 for i,n in enumerate(YOSHIMI)}|{g+m:20+4*i+j for i,g in enumerate(GRABADOS) for j,m in enumerate(MODOS)}|{n:60+i for i,n in enumerate(BATA)}
if __name__=='__main__':
    for n,i in N.items(): print(i,n)
