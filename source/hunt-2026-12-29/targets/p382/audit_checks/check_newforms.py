"""Sanity checks (NOT part of the proof) for Section 4 of RESULT.md, for small q.
 (a) P_d P_d' = P_gcd, sum_d e_d = 1, rank e_d ;
 (b) eigenvalue multiplicities of T_mu^* T_mu on the new space E_q^q are >= D_q = prod p^(r-1)(p-1)/2 ;
 (c) operator norm bound ||T_mu|E_q^q|| <= (|G|/D_q)^(1/2) ||mu||_2 .
Run: python3 check_newforms.py
"""
import itertools, math, numpy as np
def factor(n):
    f={};p=2
    while n>1:
        while n%p==0: f[p]=f.get(p,0)+1; n//=p
        p+=1
    return f
def sl2(q):
    return [(a,b,c,d) for a in range(q) for b in range(q) for c in range(q) for d in range(q) if (a*d-b*c-1)%q==0]
def divs(q): return [d for d in range(1,q+1) if q%d==0]
rng=np.random.default_rng(1)
for q in (5,7,9,15):
    G=sl2(q); n=len(G); idx={g:i for i,g in enumerate(G)}
    A=np.array(G)
    lut=np.full(q**4,-1); lut[A[:,0]*q**3+A[:,1]*q**2+A[:,2]*q+A[:,3]]=np.arange(n)
    P={}
    for d in divs(q):
        key=[tuple(int(x)%d for x in g) for g in G]
        cl={}
        for i,k in enumerate(key): cl.setdefault(k,[]).append(i)
        M=np.zeros((n,n))
        for v in cl.values():
            M[np.ix_(v,v)]=1.0/len(v)
        P[d]=M
    I=np.eye(n)
    err=max(np.abs(P[d]@P[e]-P[math.gcd(d,e)]).max() for d in divs(q) for e in divs(q))
    E={}
    for d in divs(q):
        M=P[d].copy()
        for p in factor(d): M=M@(I-P[d//p])
        E[d]=M
    err2=np.abs(sum(E.values())-I).max()
    ranks={d:int(round(np.trace(E[d]))) for d in divs(q)}
    D=1
    for p,r in factor(q).items(): D*=p**(r-1)*(p-1)/2
    # T_mu for a random positive measure: T_mu phi(g)=sum_h mu(h) phi(g h^{-1})
    mu=rng.random(n)
    T=np.zeros((n,n))
    # entry (g,k): mu(k^{-1} g)
    for j,k in enumerate(G):
        a,b,c,d=k
        inv=np.array([[d,-b],[-c,a]])
        pr=((inv@A.reshape(n,2,2))%q).reshape(n,4)
        T[:,j]=mu[lut[pr[:,0]*q**3+pr[:,1]*q**2+pr[:,2]*q+pr[:,3]]]
    S=E[q]@T.T@T@E[q]
    w=np.linalg.eigvalsh((S+S.T)/2); w=np.sort(w)[::-1][:ranks[q]]
    mult=[];last=None
    for x in w:
        if last is not None and abs(x-last)<=1e-7*max(1,abs(last)): mult[-1]+=1
        else: mult.append(1); last=x
    top=math.sqrt(max(w[0],0)); bound=math.sqrt(n/D)*np.linalg.norm(mu)
    print(f"q={q} |G|={n} errP={err:.1e} errSum={err2:.1e} rank e_d={ranks} D_q={D} min multiplicity={min(mult)} top={top:.3f} <= bound={bound:.3f}")
