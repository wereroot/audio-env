"""viena: free atonality, after the second Viennese school. The gestures are written by hand, as intervals; what is chosen for each one is the height, so that the
twelve notes go round, nothing doubles at the octave and no common chord is left standing. No series, no key, no beat. Times in sixteenths at 120"""
import os,random,json
D=os.path.dirname(os.path.abspath(__file__)); r=random.Random('viena'+os.environ.get('SEMILLA','0'))
PROG=dict(piano=1,marimba=20,arpa=24,pviola=28,pviolin=32,pbajo=36,clarinete=40,fagot=44,chelos=48,violas=52)
AMB=dict(piano=(28,96),marimba=(50,84),arpa=(40,86),pviola=(50,72),pviolin=(58,86),pbajo=(30,48),clarinete=(53,82),fagot=(36,60),chelos=(38,62),violas=(51,74))
# gesture: (when, interval, length, force)
G=dict(pregunta=[(0,0,3,.50),(3,11,2,.42),(5,8,9,.56)],cae=[(0,0,2,.58),(2,-11,2,.5),(4,-8,2,.46),(6,-21,12,.52)],sube=[(0,0,2,.4),(2,3,2,.46),(4,14,2,.54),(6,20,10,.64)],
 suspiro=[(0,0,6,.44),(6,-1,12,.34)],punto=[(0,0,1,.36)],dos=[(0,0,1,.34),(3,13,1,.42)],tres=[(0,0,1,.32),(5,-11,1,.38),(7,4,2,.3)],rayo=[(0,0,1,.6),(1,6,1,.64),(2,13,1,.68),(3,19,1,.72),(4,23,8,.8)],
 golpe=[(0,0,3,.74),(0,6,3,.66),(0,11,3,.72),(0,-13,3,.78)],campana=[(0,0,22,.3),(0,6,22,.26),(0,13,22,.34)],cuarta=[(0,0,18,.34),(0,5,18,.3),(0,11,18,.38),(0,16,18,.3)],ancho=[(0,0,20,.32),(0,11,20,.3),(0,15,20,.36)],
 canto1=[(0,0,6,.5),(6,11,3,.56),(9,10,3,.5),(12,4,8,.54),(20,5,2,.42),(22,-3,2,.44),(24,8,14,.56)],canto2=[(0,0,4,.44),(4,-1,4,.48),(8,7,2,.52),(10,13,10,.62),(20,12,2,.5),(22,6,4,.48),(26,3,4,.42),(30,2,14,.36)],
 canto3=[(0,0,8,.4),(8,4,2,.44),(10,3,2,.46),(12,9,6,.54),(18,15,4,.62),(22,10,2,.5),(24,11,18,.44)],canto4=[(0,0,3,.56),(3,-4,3,.5),(6,7,6,.6),(12,6,2,.5),(14,-5,2,.46),(16,-6,14,.42)],
 velo=[(0,0,30,.3)],velo2=[(0,0,40,.28),(4,11,36,.26)],nudo=[(0,0,1,.5),(1,1,1,.52),(2,-10,1,.56),(3,3,1,.58),(4,14,1,.64),(5,8,3,.66)])
N=[]; gasto=[-99]*12; vez=0
def pon(ins,t,g,zona=None,f=1.,rep=1.):
    global vez
    lo,hi=zona or AMB[ins]; E=G[g]; best=None
    for b in range(lo,hi+1):
        H=[b+i for _,i,_,_ in E]
        if min(H)<AMB[ins][0] or max(H)>AMB[ins][1]: continue
        p=r.random()*2
        for (dt,i,l,_),h in zip(E,H):
            p+=max(0,11-(vez-gasto[h%12]))*.5 # what has just sounded waits
            viv=[q for _,s,d,q,_ in N[-60:] if s<t+dt+l*rep and s+d>t+dt]
            p+=sum(9 for q in viv if (q-h)%12==0 and q!=h)+sum(5 for q in viv if q==h)
            pc={q%12 for q in viv}|{h%12}|{z%12 for (a,_,m,_),z in zip(E,H) if a<=dt<a+m}
            p+=sum(4 for x in pc if {(x+7)%12}<=pc and ({(x+4)%12}<=pc or {(x+3)%12}<=pc))
        if best is None or p<best[0]: best=(p,H)
    for (dt,i,l,v),h in zip(E,best[1]): N.append((ins,t+int(dt*rep),max(1,int(l*rep)),h,min(.92,v*f*r.uniform(.94,1.06)))); gasto[h%12]=vez; vez+=1
P=pon
# 1. from far away: veils and questions
P('violas',0,'velo2'); P('piano',10,'pregunta',(62,80)); P('arpa',40,'punto',(70,84)); P('chelos',52,'velo'); P('piano',66,'campana',(56,70)); P('clarinete',92,'suspiro',(64,76)); P('pviolin',118,'dos'); P('piano',132,'cae',(74,88),.9)
P('violas',150,'velo',(56,70)); P('fagot',172,'suspiro',(46,58)); P('piano',196,'ancho',(38,52)); P('marimba',222,'tres',(62,76)); P('clarinete',238,'canto1',(56,68),.9); P('piano',262,'pregunta',(40,54)); P('arpa',288,'dos',(56,70))
# 2. the clarinet sings, the piano holds it, the cellos answer
P('chelos',318,'velo2',(40,48)); P('clarinete',330,'canto2',(58,68)); P('piano',346,'cuarta',(50,62),.9); P('chelos',384,'canto3',(40,46),1.1); P('piano',394,'tres',(70,84)); P('piano',420,'ancho',(44,58)); P('pviola',436,'dos',(52,58)); P('clarinete',448,'canto4',(66,74),1.05)
P('fagot',470,'canto1',(42,48)); P('piano',488,'sube',(44,56)); P('violas',500,'velo2',(52,62)); P('arpa',514,'tres',(66,80)); P('clarinete',528,'canto3',(56,66),1.1); P('chelos',556,'canto4',(46,52),1.1); P('piano',566,'campana',(60,74)); P('piano',600,'cae',(70,86)); P('violas',622,'canto2',(54,60),.95); P('piano',650,'pregunta',(36,48)); P('clarinete',668,'suspiro',(66,78),.8)
# 3. points: the colour passes from hand to hand, and the silence between them
t=712
for ins,g,z,w in [('pviolin','punto',(74,86),9),('arpa','dos',(54,66),15),('clarinete','punto',(76,82),7),('piano','tres',(64,82),22),('pbajo','punto',(32,44),12),('marimba','dos',(56,70),10),('violas','suspiro',(66,74),26),('piano','punto',(88,96),8),('pviola','tres',(62,68),17),('fagot','punto',(38,46),20),('arpa','tres',(70,82),13),
 ('piano','campana',(70,82),30),('pviolin','dos',(60,72),12),('chelos','suspiro',(54,62),24),('marimba','punto',(78,84),6),('piano','dos',(34,46),19),('clarinete','dos',(54,64),16),('arpa','punto',(40,48),9),('pviola','dos',(52,58),21),('piano','tres',(76,92),14),('violas','suspiro',(54,62),22),('pbajo','dos',(30,35),18)]: P(ins,t,g,z,.95); t+=w
# 4. it breaks open
P('piano',1090,'nudo',(50,62),.9); P('chelos',1096,'canto3',(40,46),1.2); P('piano',1112,'rayo',(44,60),.85); P('fagot',1120,'canto4',(44,52),1.2); P('piano',1138,'golpe',(44,56),.85); P('clarinete',1146,'canto1',(62,70),1.25); P('piano',1156,'nudo',(62,76)); P('piano',1172,'cae',(80,94),1.2); P('violas',1180,'canto2',(54,60),1.35); P('piano',1194,'golpe',(42,54),.95)
P('chelos',1204,'canto1',(44,50),1.35); P('piano',1210,'nudo',(46,58),1.1); P('piano',1220,'rayo',(56,70),1.05); P('clarinete',1232,'canto4',(72,74),1.3); P('pbajo',1238,'dos',(30,35),1.5); P('piano',1240,'golpe',(50,62),1.05); P('piano',1252,'nudo',(70,80),1.15); P('piano',1262,'rayo',(40,52),1.1); P('violas',1270,'canto3',(54,58),1.4); P('fagot',1274,'canto1',(40,48),1.35)
P('piano',1284,'golpe',(42,50),1.15); P('piano',1294,'nudo',(54,66),1.2); P('piano',1302,'rayo',(62,72),1.15); P('piano',1314,'golpe',(46,58),1.2); P('piano',1326,'cae',(84,96),1.25); P('chelos',1330,'canto4',(50,54),1.3); P('piano',1350,'golpe',(41,46),1.2)
# 5. silence, and what is left of it
P('piano',1404,'campana',(66,80),.85); P('piano',1446,'ancho',(36,48),.9); P('violas',1476,'velo2',(56,62),.9); P('arpa',1498,'pregunta',(60,74),.9); P('piano',1524,'campana',(74,82),.75); P('clarinete',1556,'suspiro',(60,70),.8); P('marimba',1590,'punto',(70,80)); P('piano',1606,'cuarta',(46,60),.75); P('chelos',1640,'velo',(44,56),.9); P('pviolin',1668,'tres',(76,80),.85); P('piano',1694,'suspiro',(78,92),.8); P('fagot',1722,'velo',(40,50),.8); P('piano',1748,'campana',(58,70),.7); P('arpa',1786,'dos',(44,58),.9)
# 6. two alone, and the last chord
P('chelos',1826,'canto3',(42,47)); P('clarinete',1858,'canto2',(60,68),.95); P('chelos',1898,'canto2',(44,48),.95); P('clarinete',1936,'canto3',(56,64),.9); P('piano',1960,'pregunta',(74,84),.8); P('chelos',1976,'canto4',(46,52),.9); P('clarinete',2006,'canto1',(56,66),.8); P('piano',2040,'ancho',(38,50),.8); P('violas',2060,'velo2',(54,62),.9); P('piano',2092,'tres',(72,86),.8); P('chelos',2114,'suspiro',(44,56),.85); P('arpa',2146,'pregunta',(48,62),.8); P('piano',2176,'cuarta',(40,54),.75); P('violas',2206,'velo2',(52,60),.8,1.6); P('chelos',2212,'velo2',(38,46),.8,1.5); P('piano',2236,'campana',(68,80),.65,2); P('piano',2300,'punto',(86,96),.7); P('piano',2330,'ancho',(36,46),.6,2)
# to trees: each instrument in as many voices as it needs, one note at a time
V={}
for ins,s,l,h,v in sorted(N,key=lambda n:(n[1],n[3])):
    k=1
    while V.get((ins,k)) and V[ins,k][-1][0]+V[ins,k][-1][1]>s: k+=1
    V.setdefault((ins,k),[]).append((s,l,h,v))
for f in os.listdir(D):
    if f.endswith('.yml'): os.remove(f'{D}/{f}')
for (ins,k),E in V.items():
    a=[];d=[];y=[];t=0
    for s,l,h,v in E:
        if s>t: a.append(1);d.append((s-t)/4);y.append(0)
        a.append(h-23);d.append(l/4);y.append(round(v,3)); t=s+l
    o=[f"# {ins}{k}.yml: written by viena/escribe.py",f"nombre: '{ins}{k}'","complementos: 'enchufes.py'","base: &base","  BPMs: [ 120 ]",f"  programas: [ {PROG[ins]} ]","  metro: 4/4","  letras: [ '-' ]",f"  registro: {list(range(24,109))}","  alturas: [1]","  duraciones: [1]","  dinamicas: [0]","  fluctuar: { dinamicas: 0.03 }","unidades:",f"  u0: {{ <<: *base, alturas: {a}, duraciones: {d}, dinamicas: {y} }}","  todo: { forma: [u0] }","forma: [ todo ]"]
    open(f'{D}/{ins}{k}.yml','w').write('\n'.join(o)+'\n')
json.dump(dict(tonos=[0,0],cinta=[],envio=[],secciones=[[0,'A:velos'],[20,'B:canto'],[44,'C:puntos'],[68,'D:rompe'],[87,'E:resto'],[114,'F:dos']],valles=[[0,152]]),open(D+'/plan.json','w'))
c={}; [c.__setitem__(h%12,c.get(h%12,0)+1) for *_,h,_ in N]; print(len(N),'notes; how often each of the twelve:',[c.get(i,0) for i in range(12)],'; voices',len(V),'; ends bar',max(s+l for _,s,l,_,_ in N)/16)
