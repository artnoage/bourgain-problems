"""Attack on Lemma 4.1 / 4.3 (substitutions, brackets) and Lemma 4.5 (new dynamic modes) by random examples.
Toy systems: 2 close modes, 2 far modes, 2 spectators a,b.  All coefficients are chosen such that every product
is >= 0 (this is the extremal case of the triangle inequalities); coefficients are polynomials with nonnegative
coefficients in s_a, s_b, so their sup norms are attained at s = p; they are represented by their 2-jets there.
Numerical evidence only."""
import random, math, itertools, sys
from collections import defaultdict
s=0.1
cs=sum(math.exp(-s*math.lgamma(r+1)) for r in range(1,400))
# jets: (g, ga, gb, gaa, gab, gbb)
def jmul(x,y):
    g,a,b,aa,ab,bb=x; G,A,B,AA,AB,BB=y
    return (g*G, a*G+g*A, b*G+g*B, aa*G+2*a*A+g*AA, ab*G+a*B+b*A+g*AB, bb*G+2*b*B+g*BB)
def jadd(x,y): return tuple(p+q for p,q in zip(x,y))
def jscale(x,c): return tuple(c*p for p in x)
ONE=(1.0,0,0,0,0,0)
MODES=['c1','c2','f1','f2']           # c: letters e+,e-,y ; f: z, zb
# monomial = tuple of exponents: (kc1,yc1,kc2,yc2,z1,zb1,z2,zb2)
def deg(m): return abs(m[0])+m[1]+abs(m[2])+m[3]+m[4]+m[5]+m[6]+m[7]
def supp(m):
    r=[]
    if m[0] or m[1]: r.append(0)
    if m[2] or m[3]: r.append(1)
    if m[4] or m[5]: r.append(2)
    if m[6] or m[7]: r.append(3)
    return r
def kappa(m): return (m[0],m[2],m[5]-m[4],m[7]-m[6])
def mmul(m,n): return tuple(p+q for p,q in zip(m,n))
class Sys:
    def __init__(S,rng):
        S.u=[10**rng.uniform(-9,-2) for _ in range(4)]
        S.um=min(S.u)*10**(-rng.choice([0,0,1,3])); S.up=max(S.u)
        S.w=[rng.choice([1,2,5,10,100]) for _ in range(2)]      # <a>,<b>
        S.dab=max(S.w)
    def norm_terms(S,m,j,extra=None,scale=1.0):
        """list over iota of sum_e (||G_e||/omega)^s"""
        A=set(supp(m)); 
        if extra is not None: A.add(extra)
        uA=min([S.u[i] for i in A]) if A else S.up
        g,a,b,aa,ab,bb=[scale*x for x in j]
        base=(g/uA)**s
        ta=(a*S.w[0])**s; tb=(b*S.w[1])**s
        return (base+2*ta+(aa*S.um)**s, base+ta+tb+(ab*S.um*S.dab)**s, base+2*tb+(bb*S.um)**s)
    def qn(S,G,sig):
        D=defaultdict(lambda:[0,0,0])
        for m,j in G.items():
            t=S.norm_terms(m,j); e=math.exp(s*sig*deg(m)); d=D[kappa(m)]
            for i in range(3): d[i]+=t[i]*e
        return sum(max(d) for d in D.values())
def randjet(rng,S,A):
    uA=min([S.u[i] for i in A]) if A else S.up
    # sizes comparable to the weights, sometimes some components missing
    def r(): return 10**rng.uniform(-3,0)*rng.choice([0,1,1])
    return (uA*10**rng.uniform(-3,0), r()/S.w[0], r()/S.w[1], r()/S.um, r()/(S.um*S.dab), r()/S.um)
def randmon(rng,maxd):
    m=[0]*8
    for _ in range(rng.randint(0,maxd)):
        i=rng.randrange(8); m[i]+=1
    return tuple(m)
COMP=[(0,'t'),(0,'y'),(1,'t'),(1,'y'),(2,'z'),(2,'b'),(3,'z'),(3,'b')]
def rel(m,h,al):
    k=list(kappa(m))
    if al=='z': k[h]+=1
    if al=='b': k[h]-=1
    return tuple(k)
def wnorm(S,w,sig):
    D=defaultdict(float); T=defaultdict(lambda:[0,0,0])
    for (h,al),ser in w.items():
        for m,j in ser.items():
            t=S.norm_terms(m,jscale(j,S.u[h]),extra=h); e=math.exp(s*sig*deg(m))
            d=T[(rel(m,h,al),h,al)]
            for i in range(3): d[i]+=t[i]*e
    for (k,h,al),d in T.items(): D[k]=max(D[k],max(d))
    return sum(D.values())
def series_mul(A,B):
    R=defaultdict(lambda:(0,)*6)
    for m,j in A.items():
        for n,l in B.items(): R[mmul(m,n)]=jadd(R[mmul(m,n)],jmul(j,l))
    return R
UNIT=(0,)*8
def compose(G,w,order):
    """G o T_w up to 'order' displaced letters, terms sorted by number r of displaced letters; positive exponentials
    (letters e^{+i theta} only, w^theta = -i * (nonnegative series), so eta^+ = exp(w)-1)."""
    out=[defaultdict(lambda:(0,)*6) for _ in range(order+1)]
    for m,j in G.items():
        letters=[]
        for idx,e in enumerate(m):
            h=[0,0,1,1,2,2,3,3][idx]; al=['t','y','t','y','z','b','z','b'][idx]
            letters+=[(idx,h,al)]*e
        for r in range(0,min(order,len(letters))+1):
            for S_ in itertools.combinations(range(len(letters)),r):
                ser={UNIT:j}
                for q,(idx,h,al) in enumerate(letters):
                    unit=tuple(1 if i==idx else 0 for i in range(8))
                    if q in S_:
                        W=w.get((h,al),{})
                        if al=='t': W=series_mul({unit:ONE},W)      # first order of eta suffices as a lower bound
                        ser=series_mul(ser,W)
                    else: ser=series_mul(ser,{unit:ONE})
                for n,l in ser.items(): out[r][n]=jadd(out[r][n],l)
    return out
def main(seed,trials):
    rng=random.Random(seed); worst1=worst2=0; viol=0
    for t in range(trials):
        S=Sys(rng); sig=rng.uniform(0,0.8); delta=10**rng.uniform(-2,0)
        G={}
        for _ in range(rng.randint(1,3)):
            m=randmon(rng,6); G[m]=randjet(rng,S,supp(m))
        w={}
        for c in rng.sample(COMP,rng.randint(1,4)):
            ser={}
            for _ in range(rng.randint(1,2)):
                m=randmon(rng,3); A=set(supp(m))|{c[0]}
                ser[m]=jscale(randjet(rng,S,A),1/S.u[c[0]])
            w[c]=ser
        eta=0.5*s*delta/cs
        # scale w such that |w|_sigma = eta (s-homogeneous)
        n0=wnorm(S,w,sig); f=(eta/n0)**(1/s)
        w={c:{m:jscale(j,f) for m,j in ser.items()} for c,ser in w.items()}
        out=compose(G,w,2)
        g1=S.qn(G,sig+delta)
        diff=defaultdict(lambda:(0,)*6)
        for r in (1,2):
            for n,l in out[r].items(): diff[n]=jadd(diff[n],l)
        d=S.qn(diff,sig) if diff else 0
        # inequality of the proof: sum_{r=1,2} (U/(s delta))^r [[G]]_{sigma+delta} with U=|w| (first order of eta)
        U=eta; b=(U/(s*delta)+(U/(s*delta))**2)*g1
        r1=d/b; worst1=max(worst1,r1)
        r2=d/((2*cs*eta/(s*delta))*g1); worst2=max(worst2,r2)
        if r1>1+1e-9 or r2>1: viol+=1
    print('Lemma 4.1: trials',trials,'largest ratio against the bound of the proof',round(worst1,4),
          'against the statement',round(worst2,5),'violations',viol)
def bracket(seed,trials):
    """first order of (4.6): |X_F|_sigma <= (4/delta)[[F]]_{sigma+delta}"""
    rng=random.Random(seed); worst=0;viol=0
    for t in range(trials):
        S=Sys(rng); sig=rng.uniform(0,0.8); delta=10**rng.uniform(-2,0)
        F={}
        for _ in range(rng.randint(1,5)):
            m=randmon(rng,rng.choice([3,6,40])); F[m]=randjet(rng,S,supp(m))
        w=defaultdict(dict)
        for m,j in F.items():
            for h,(ik,iy) in ((0,(0,1)),(1,(2,3))):
                if m[iy]:
                    n=list(m); n[iy]-=1; w[(h,'t')][tuple(n)]=jscale(j,m[iy]/S.u[h])
                if m[ik]: w[(h,'y')][m]=jscale(j,m[ik]/S.u[h])
            for h,(iz,ib) in ((2,(4,5)),(3,(6,7))):
                if m[ib]:
                    n=list(m); n[ib]-=1; w[(h,'z')][tuple(n)]=jscale(j,m[ib]/S.u[h])
                if m[iz]:
                    n=list(m); n[iz]-=1; w[(h,'b')][tuple(n)]=jscale(j,m[iz]/S.u[h])
        if not w: continue
        r=wnorm(S,w,sig)/((4/delta)*S.qn(F,sig+delta)); worst=max(worst,r); viol+= r>1
    print('Lemma 4.3, |X_F|: trials',trials,'largest ratio',round(worst,4),'violations',viol)
def newmode(seed,trials):
    """Lemma 4.5 with N={a}: s_a = ut*z*zb.  Compare [[G]]~ with (1+#N) L^s [[G]]; new weight min(uA/L.., ut)."""
    rng=random.Random(seed); worst=0
    for t in range(trials):
        uA=10**rng.uniform(-9,-2); wa=rng.choice([1,3,10,1000]); um=uA*10**(-rng.uniform(0,3))
        L=10**rng.uniform(0,3); p=10**rng.uniform(-9,0)
        ut=p*(0.125)**(1/s)/math.exp(2)*10**(-rng.uniform(0,4))       # (ii): 2(e^2 ut/p)^s <= 1/4
        c=[10**rng.uniform(-12,0)*rng.choice([0,1,1]) for _ in range(5)]
        val=sum(c[a]*p**a for a in range(5)); d1=sum(a*c[a]*p**(a-1) for a in range(1,5)); d2=sum(a*(a-1)*c[a]*p**(a-2) for a in range(2,5))
        old=(val/uA)**s+2*(d1*wa)**s+(d2*um)**s
        if old==0: continue
        new=0
        for a in range(5):
            wgt=uA/L if a==0 else min(uA/L,ut)
            new+=(c[a]*ut**a/wgt)**s*math.exp(2*a*s)
        worst=max(worst,new/(2*L**s*old))
    print('Lemma 4.5, new mode: trials',trials,'largest quotient [[G]]~/((1+#N)L^s[[G]])',round(worst,3))
seed=int(sys.argv[1]) if len(sys.argv)>1 else 1
print('c_s =',cs)
main(seed,20000); bracket(seed,60000); newmode(seed,400000)
