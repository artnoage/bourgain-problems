# Is the window (u,v) "not good" possible?  Compare ||P_V P_{O_m[R]}|| for several positions of a p-sphere C (block of v) and a (p+1)-sphere Sig (block of u), p=2, d=6
import sys, random
base=open(sys.path[0]+'/group_model.py').read().split("for (kB,kA) in")[0]
sys.argv=[sys.argv[0],'2']
def model(P0s,P1s,label,seed):
    src=base.replace("random.seed(7)",f"random.seed({seed})").replace("P0=list(range(1,p+2)); P1=list(range(p+2,2*p+4)); assert len(P0)+len(P1)==d+1",f"P0={P0s}; P1={P1s}")
    g={}; exec(src,g)
    El,act,J,sub,orth,ov,incl,Oap,comp,redword,rnd,d,p,f,svd_r,matrix,nrm=[g[k] for k in ('El','act','J','sub','orth','ov','incl','Oap','comp','redword','rnd','d','p','f','svd_r','matrix','nrm')]
    def words(typ,k,after=None,before=None):
        while True:
            w=redword(typ,k)
            if after is not None and w[0][0]==after[0] and w[0][1]==after[1] and w[0][2]==-after[2]: continue
            if before is not None and w[-1][0]==before[0] and w[-1][1]==before[1] and w[-1][2]==-before[2]: continue
            return w
    mB=words('B',5); mA=words('A',5); m=El(mB+mA)
    lasts=[('B',i,s) for i in range(3) for s in (1,-1) if not (i==mB[0][1] and s==-mB[0][2])]; random.shuffle(lasts)
    firsts=[('A',i,s) for i in range(3) for s in (1,-1) if not (i==mA[-1][1] and s==-mA[-1][2])]; random.shuffle(firsts)
    yu=[act(El(words('B',2,before=x)+[x]).Mi,act(El(redword('A',2)).M,[rnd() for _ in range(d)])) for x in lasts[:5]]
    xv=[El([x]+words('A',2,after=x)+redword('B',1)).p for x in firsts[:4]]
    a=[sub(J(sub(z,m.p)),J(sub(yu[0],m.p))) for z in yu[1:]]; b=[sub(J(sub(z,m.q)),J(sub(xv[0],m.q))) for z in xv[1:]]
    V=orth(a[:p+1]); Rf=orth(b[:p]); OR=orth([Oap(m.O,h) for h in Rf])
    print(f'{label}, seed {seed}: ||P_V P_(O_m[R])||={f(ov(OR,V))}')
for s in (1,2,3):
    model([1,2,3],[4,5,6,7],'S^2 and S^3 orthogonally linked            ',s)
    model([1,2,3],[3,4,5,6],'S^2, S^3 orthogonal through two points     ',s)
    model([1,2,3],[2,3,4,5],'S^2, S^3 meeting in a circle               ',s)
