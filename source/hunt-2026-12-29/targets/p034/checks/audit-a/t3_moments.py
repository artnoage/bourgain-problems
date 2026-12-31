# Exact test of Step 3 of Lemma 5: formula (4.10), bound (4.9), matching term with error O(1/d').
# signs in {1,i,-1,-i}: all coefficients are exact Gaussian integers (python complex with integer parts, small).
import random, itertools, math
random.seed(3)
def pmul(P,Q):
    R={}
    for a,u in P.items():
        for b,v in Q.items():
            k=tuple(x+y for x,y in zip(a,b)); R[k]=R.get(k,0)+u*v
    return {k:v for k,v in R.items() if v!=0}
def conjp(P): return {tuple(-x for x in k):v.conjugate() for k,v in P.items()}
def system(nx,ny,d,smax):
    # for each x: d pairwise disjoint nonempty subsets of range(ny) of size <= smax ; sharing of petals between different x is encouraged
    pool=None; Ps=[]
    base=None
    for x in range(nx):
        for attempt in range(1000):
            perm=list(range(ny)); random.shuffle(perm); P=[]; i=0
            if base is not None and random.random()<.7:
                keep=[p for p in base if random.random()<.6]; P=list(keep)
                used=set().union(*P) if P else set(); perm=[v for v in perm if v not in used]
            while len(P)<d and i<len(perm):
                s=random.randint(1,smax); q=perm[i:i+s]; i+=s
                if q: P.append(frozenset(q))
            if len(P)>=d: P=P[:d]; break
        else: return None
        if base is None: base=P
        Ps.append(P)
    eps=[{p:random.choice((1,1j,-1,-1j)) for p in P} for P in Ps]
    return Ps,eps
def poly(P,e,ny):
    return {tuple(1 if v in p else 0 for v in range(ny)):e[p] for p in P}
def test(nx,ny,d,smax,alpha,beta):
    s=system(nx,ny,d,smax)
    if s is None: return None
    Ps,eps=s
    m=sum(alpha)+sum(beta)
    Q={tuple([0]*ny):1}
    for x in range(nx):
        S=poly(Ps[x],eps[x],ny); Sb=conjp(S)
        for _ in range(alpha[x]): Q=pmul(Q,S)
        for _ in range(beta[x]): Q=pmul(Q,Sb)
    # delta1
    c={}
    for x in range(nx):
        for z in range(nx):
            c[x,z]=sum(eps[x][p]*eps[z][p].conjugate() for p in Ps[x] if p in eps[z])/d
    d1=max([abs(c[x,z]) for x in range(nx) for z in range(nx) if x!=z] or [0])
    # matching sum
    plus=[x for x in range(nx) for _ in range(alpha[x])]; minus=[x for x in range(nx) for _ in range(beta[x])]
    match=0
    if len(plus)==len(minus):
        for perm in itertools.permutations(range(len(minus))):
            t=1
            for i,k in enumerate(perm): t*=c[plus[i],minus[k]]
            match+=t
    zero=tuple([0]*ny)
    main=Q.get(zero,0)/d**(m/2)
    mx=max(abs(v) for v in Q.values())/d**(m/2)
    mxb=max([abs(v) for k,v in Q.items() if k!=zero] or [0])/d**(m/2)
    return d1,abs(main-match)*d,mx/(d1+d**-.5),mxb*d**.5,abs(main),abs(match)
configs=[((1,),(0,)),((2,),(1,)),((1,0),(0,1)),((1,1),(0,0)),((2,0),(1,1)),((1,1),(0,2)) ,((2,1),(1,2)),((1,0,1),(0,1,0)),((1,1,0),(0,0,1)),((1,0,2),(0,1,1))]
for alpha,beta in configs:
    if any(abs(a-b)!=1 for a,b in zip(alpha,beta)): continue
    nx=len(alpha); m=sum(alpha)+sum(beta)
    for d in ((2,4,8,16) if m<=3 else (2,4,8) if m<=4 else (2,3,4,5)):
        rows=[]
        for smax in (1,2,3):
            for _ in range(12 if m<=4 else 6):
                ny=int(d*(smax+1)/2*1.6)+2
                r=test(nx,ny,d,smax,alpha,beta)
                if r: rows.append(r)
        print("alpha",alpha,"beta",beta,"m=",m,"d'=%2d"%d,"systems",len(rows),
              "| max |I0-match|*d' = %.3f"%max(r[1] for r in rows),
              "| max over b of |I_b|/(delta1+d'^-1/2) = %.3f"%max(r[2] for r in rows),
              "| max_{b!=0}|I_b|*sqrt(d') = %.3f"%max(r[3] for r in rows))
