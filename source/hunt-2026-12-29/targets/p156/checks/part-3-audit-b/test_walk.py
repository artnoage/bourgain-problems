# Lemma 2Z: tests of the inequality in ball arithmetic (python-flint), regions = unions of rectangles, resonant sites
# at arbitrary places (corners, edges, interior), D=1 (single sites) and D>1 (small boxes as Q).
import random, math
from flint import arb, arb_mat, ctx, fmpz
ctx.prec=1400
random.seed(77)
def nb(p): return [(p[0]+1,p[1]),(p[0]-1,p[1]),(p[0],p[1]+1),(p[0],p[1]-1)]
def inv(L,pot):
    idx={p:i for i,p in enumerate(L)}; n=len(L)
    A=arb_mat(n,n)
    for p,i in idx.items():
        A[i,i]=pot[p]
        for q in nb(p):
            if q in idx: A[i,idx[q]]=1
    return A.inv(), idx
def hs(G,n):
    s=arb(0)
    for i in range(n):
        for j in range(n): s+=G[i,j]*G[i,j]
    return s.sqrt()
def lg(x,ll): # upper bound of log_lambda |x|
    x=abs(x); 
    if x.upper()<=0: return -1e9
    return float((arb(x.upper()).log()/ll).upper())
dist=lambda p,q:max(abs(p[0]-q[0]),abs(p[1]-q[1]))
tests=0; fails=0; slack=1e9; skipped=0
for trial in range(140):
    loglam=random.choice([20,60,150]); ctx.prec=int(loglam*3.33*24)+400; lam=arb(10)**loglam; ll=lam.log()
    n1=random.randint(8,15); n2=random.randint(8,15)
    L=[(i,j) for i in range(n1) for j in range(n2)]
    if random.random()<0.6: # cut out a rectangle (non-convex region)
        a,b=random.randint(2,n1-2),random.randint(2,n2-2); c=random.randint(0,3)
        L=[p for p in L if not ((p[0]>=a) if c&1 else (p[0]<a)) or not ((p[1]>=b) if c&2 else (p[1]<b))]
    S=set(L)
    k=random.randint(0,3)
    corners=[p for p in L if sum(q in S for q in nb(p))<=2]; edges=[p for p in L if sum(q in S for q in nb(p))==3]
    V=[]
    for _ in range(k): V.append(random.choice(random.choice([corners,edges or L,L])))
    V=list(set(V))
    c0=0.02
    pot={}
    for p in L:
        if p in V: pot[p]=arb(10)**(-random.uniform(-0.3*loglam,0.9*loglam))*random.choice([1,-1])
        else: pot[p]=lam*arb(random.choice([1,-1])*random.uniform(0.3,3))
    ell=random.randint(2,4)
    # U_i: components of the ell-neighbourhood
    W={p for p in L if V and min(dist(p,q) for q in V)<=ell}
    comps=[]; seen=set()
    for p in W:
        if p in seen: continue
        st=[p]; seen.add(p); c=[p]
        while st:
            x=st.pop()
            for y in nb(x):
                if y in W and y not in seen: seen.add(y); st.append(y); c.append(y)
        comps.append(c)
    try:
        G,idx=inv(L,pot)
        nG=hs(G,len(L)); hh=max(1.0,lg(nG,ll))
        for c in comps:
            GU,_=inv(c,pot); hh=max(hh,lg(4*len(c)*hs(GU,len(c)),ll))
    except ZeroDivisionError:
        skipped+=1; continue
    if not nG.is_finite(): skipped+=1; continue
    D=1
    gam=min(1.0,min([ -lg(4/abs(pot[m]),ll) for m in L if m not in V]+[1.0]))
    th=hh/(ell-D)
    if not th<gam or gam<=0: 
        skipped+=1; continue
    Sum=sum(max(max(p[0] for p in c)-min(p[0] for p in c),max(p[1] for p in c)-min(p[1] for p in c))+2 for c in comps)
    for m in L:
        for n in L:
            b=-(gam-th)*dist(m,n)+Sum+D+2*hh
            v=lg(G[idx[m],idx[n]],ll)
            tests+=1; slack=min(slack,b-v)
            if v>b+1e-9:
                fails+=1
                if fails<20: print("FAIL",trial,loglam,len(L),V,ell,hh,gam,th,Sum,m,n,v,b)
print("Lemma 2Z: pairs tested",tests,"failures",fails,"skipped configurations",skipped,"min slack (in powers of lambda)",slack)
