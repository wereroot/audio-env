"""tiempo.py: the tempo of the whole ensemble. A list of (bar, how fast: 1 is the tempo of the piece), in straight lines from one to the next"""
import bisect
def mapa(P,bpm,paso=16):
    T=[0.]; fin=4*max(P[-1][0]+16,160); v=lambda c: P[-1][1] if c>=P[-1][0] else next(a[1]+(b[1]-a[1])*(c-a[0])/(b[0]-a[0]) for a,b in zip(P,P[1:]) if a[0]<=c<b[0])
    for i in range(fin*paso): T.append(T[-1]+60/bpm/paso/v((i+.5)/paso/4))
    def at(b):
        if b<=0: return b*60/bpm
        i=min(int(b*paso),len(T)-2); return T[i]+(T[i+1]-T[i])*(b*paso-i)
    return at
