"""Test of the inequalities behind 'for sets with (S) the condition |A| <= d^2 is automatic': level sets and exponential integral for a disjoint union of t quasi-independent sets with s elements each (here: graphs on independent letters, quasi-independent = matchings/forests), exact in F_2^m."""
import numpy as np, math
rng=np.random.default_rng(7)
def wht(v):
    v=v.astype(np.float64).copy(); n=v.size; h=1
    while h<n:
        v=v.reshape(-1,2*h); a=v[:,:h].copy(); b=v[:,h:].copy(); v[:,:h]=a+b; v[:,h:]=a-b; v=v.reshape(-1); h*=2
    return v
def oneblock(m):          # complete graph on m letters (m even) = union of m-1 perfect matchings, each of them an independent set with m/2 elements
    B=[]
    for r in range(m-1):
        M=[(1<<(m-1))|(1<<r)]
        for i in range(1,m//2):
            a=(r+i)%(m-1); b=(r-i)%(m-1); M.append((1<<a)|(1<<b))
        B.append(M)
    return B
for m in (8,10,12,14,16,18):
    B=oneblock(m); A=[x for b in B for x in b]; assert len(set(A))==m*(m-1)//2
    v=np.zeros(2**m); v[A]=1; S=wht(v); M=len(A); t=len(B); s=m//2; ok=True
    for e in np.linspace(0.05,1,40):
        ok&= np.mean(S>=e*M-1e-9)<=t*math.exp(-e*e*s/2)*(1+1e-12)
    # sampled entropy dimension with Steinhaus variables (real part), lower estimate of the maximum over the group
    X=[]
    for _ in range(3):
        w=np.zeros(2**m); w2=np.zeros(2**m); ph=rng.random(M)*2*np.pi; w[A]=np.cos(ph); w2[A]=np.sin(ph); X.append(np.abs(wht(w)+1j*wht(w2)).max())
    d=np.mean(X)**2/M
    print(f'complete graph on {m} letters: |A|={M}, t={t}, s={s}; level sets <= t exp(-e^2 s/2): {ok}; d(A) about {d:.2f}, d(A)/s = {d/s:.2f}, |A|/d(A)^2 = {M/d**2:.2f}')
