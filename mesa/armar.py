"""armar.py NAME < "start length pitch force track": the notes of a session to the drum machines (work/NAME.kit)"""
import sys,random
n=sys.argv[1]; r=random.Random(7)
# machines: (key of the bank, or c, t, m to choose it by pitch; gain)
D=dict(manos=('c',.8),mano_madera=('m',.7),mano_parche=('t',.8),can_bombo=(36,.95),can_caja=(41,.8),can_chapa=(46,.6),tropi_bombo=(37,.95),tropi_caja=(44,.75),tropi_raspa=(65,.55),indie_bombo=(36,1.),indie_caja=(41,.8),indie_chapa=(46,.6),ch_perc=(None,.75),acid_bombo=(36,1.),acid_chapa=(48,.55),acid_palma=(43,.55),acid_aro=(44,.6),
 moto_bombo=(37,1.),moto_caja=(41,.75),moto_chapa=(48,.6),moto_mano=('c',.8),golpe=(38,1.),chapa=(46,.55),palma=(43,.6),tambor=('t',.85),ebm_bombo=(36,1.),ebm_caja=(42,.8),ebm_chapa=(46,.55),
 mortero=(38,1.),cuero=('c',.9),p_bombo=(None,1.),p_caja=(None,.8),p_chapa=(None,.5),p_mano=(None,.75),p_otra=(None,.7))
K=open(f'work/{n}.kit','w'); N=[]; falta=set()
for l in sys.stdin:
    s,d,p,v,t,*c=l.split(); s,d,p,v=float(s)+.4,float(d),int(p),float(v)
    if v<4: continue
    if t in D:
        q,g=D[t]; q=p if q is None else (60,61,62)[p%3] if q=='c' else (63,65,64)[p%3] if q=='m' else (66 if p<59 else 67) if q=='t' else q
        if t in('indie_caja','can_caja') and v<50: q=44
        v=max(5,min(124,int(v*g))); K.write(f'{s:.4f} 0.4 {q} {v}\n'); N.append((s,.2,p,v))
    else: falta.add(t)
K.close(); open(f'work/{n}.n4','w').writelines('%.4f %.4f %d %d\n'%x for x in sorted(N)); print(n,len(N),'notes',round(max(x[0] for x in N)),'s','without a sound:',falta or 'none')
