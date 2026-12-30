# Test H2: as test H (ii), but with the exact root e_j(v) of (4.3) of [G] instead of its leading term, and with the number of admissible examples.
# D=1, eps=1, j=0 (lowest eigenvalue of H').  For v>v_j the root is negative and increases with v, so v=v_j+sigma_1 is the worst point of D_J
# (|J|=1) with v>v_j; it is counted only if it lies below the support, v<2+c_0.  The value leaves [c_0,B_1] iff ratio>1.
import mpmath as mp, random
mp.mp.dps=60
def setup(vals,a):
    n=len(vals); A=mp.matrix(n+1,n+1)
    for i in range(n):
        A[i,i]=vals[i]
        if i+1<n: A[i,i+1]=1; A[i+1,i]=1
    A[n,n]=a
    lam,Q=mp.eigsy(A); c=[(Q[n-1,l]+Q[n,l])**2 for l in range(n+1)]
    return lam,c
random.seed(11)
admissible=0; best=None; viol=0
for t in range(20000):
    c0=random.choice([mp.mpf('0.05'),mp.mpf('0.5'),mp.mpf(3)])
    n=random.randint(1,10); B=2+c0+random.choice([1,5,20,100,1000])
    k=random.randint(1,n); vals=[2+c0]*k+[2+c0+mp.mpf(random.random())*(B-2-c0) for _ in range(n-k)]
    a=2+c0+mp.mpf(random.random())*(B-2-c0)
    lam,c=setup(vals,a); L=len(lam)
    gam=min(mp.mpf(1),min(lam[i+1]-lam[i] for i in range(L-1)))
    # smallest admissible sigma_1 for this example (it gives the largest |e_j|)
    s1=mp.sqrt(40*c[0])/gam*(1+mp.mpf(10)**-20)
    if s1>mp.sqrt(2)/4 or s1*gam**2>c0: continue      # sigma=2 sqrt(m) sigma_1<=1, m>=2
    vj=lam[0]-mp.fsum(c[l]/(lam[0]-lam[l]) for l in range(1,L)); v=vj+s1
    if not (-B<=v<2+c0): continue
    admissible+=1
    tau=lambda e: e+mp.fsum(c[l]*e/((lam[0]-lam[l])*(lam[0]-lam[l]+e)) for l in range(1,L))
    es=s1*gam**2/20; lo,hi=-es,mp.mpf(0)
    f=lambda e: e*(vj-v+tau(e))-c[0]
    assert f(lo)>0>f(hi)
    for _ in range(170):
        mid=(lo+hi)/2
        if f(mid)>0: lo=mid
        else: hi=mid
    e=(lo+hi)/2; r=-e/(lam[0]-c0)
    if r>1: viol+=1
    if best is None or r>best[0]: best=(r,n,k,B,gam,c[0],lam[0]-c0,vj,s1)
print("examples tried 20000, admissible (hypotheses of Lemma 2, v_j+sigma_1<2+c_0):",admissible,"; outside of [c_0,B_1]:",viol)
print("largest |e_j(v)|/(lambda_0-c_0), exact root:",[mp.nstr(x,5) if isinstance(x,mp.mpf) else x for x in best])
