# Lemma 2 (decay): parameters are read off from the matrix; high precision with mpmath for the inverses
import mpmath as mp, random, math
mp.mp.dps=40
random.seed(7)
def tri(d):
    n=len(d); M=mp.zeros(n)
    for i in range(n):
        M[i,i]=d[i]
        if i+1<n: M[i,i+1]=1; M[i+1,i]=1
    return M
def nrm(G): # HS norm as an upper bound for the operator norm
    return mp.sqrt(sum(abs(G[i,j])**2 for i in range(G.rows) for j in range(G.cols)))
def comps(S):
    out=[]
    for s in sorted(S):
        if out and s==out[-1][-1]+1: out[-1].append(s)
        else: out.append([s])
    return out
viol=0;cnt=0;best=-10**9; triv=0
import time
T0=time.time()
for it in range(100000):
    if time.time()-T0>900: break
    L=random.randint(8,26); lam=mp.mpf(10)**random.uniform(0.5,4)
    e=0
    v=[mp.mpf(random.uniform(0.3,1))*random.choice([-1,1]) for _ in range(L)]
    if random.random()<0.5: v=[t*mp.expjpi(2*random.random()) for t in v]
    nres=random.randint(0,3)
    res=random.sample(range(L),min(nres,L))
    for r in res: v[r]=mp.mpf(10)**(-random.uniform(1,12))*random.choice([-1,1])
    d=[lam*t for t in v]
    D=random.randint(1,4); 
    V=set()
    for r in res:
        w=random.randint(0,2)
        for s in range(max(0,r-w),min(L,r+w+1)): V.add(s)
    p=len(comps(V)); 
    dist=lambda m: min((abs(m-u) for u in V),default=10**9)
    A=tri(d)
    # (i): best gamma'
    gam=mp.mpf(1); ok=True
    for m in range(L):
        if dist(m)>=D:
            bestg=-mp.inf
            for a in range(max(0,m-D+1),m+1):
                for b in range(m,min(L-1,a+D-1)+1):
                    Q=A[a:b+1,a:b+1]
                    try: G=Q**-1
                    except ZeroDivisionError: continue
                    gg=mp.inf
                    if a>0: 
                        t=2*abs(G[m-a,0]); gg=min(gg, -mp.log(t,lam)/(m-a+1) if t>0 else mp.inf)
                    if b<L-1:
                        t=2*abs(G[m-a,b-a]); gg=min(gg,-mp.log(t,lam)/(b+1-m) if t>0 else mp.inf)
                    bestg=max(bestg,gg)
            gam=min(gam,bestg)
    if gam<=0: continue
    try: GL=A**-1
    except ZeroDivisionError: continue
    for ell in sorted(set(random.randint(D+1,D+30) for _ in range(4))):
        Vp=[m for m in range(L) if dist(m)<=ell]
        h=max(mp.mpf(1),mp.log(nrm(GL),lam))
        for U in comps(Vp):
            try: h=max(h,mp.log(nrm(A[U[0]:U[-1]+1,U[0]:U[-1]+1]**-1),lam))
            except ZeroDivisionError: h=mp.inf
        if h==mp.inf: continue
        th=(h+1)/(ell-D)
        if th>=gam: continue
        cnt+=1
        for m in range(L):
            for n in range(L):
                lhs=mp.log(abs(GL[m,n]),lam) if GL[m,n]!=0 else -mp.inf
                rhs=-(gam-th)*abs(m-n)+2*len(Vp)+D+p+2*h+1
                best=max(best,lhs-rhs)
                if lhs>rhs+mp.mpf(10)**-20: viol+=1
print("Lemma 2: parameter sets",cnt,"violations",viol,"largest lhs-rhs (exponent)",mp.nstr(best,5))
