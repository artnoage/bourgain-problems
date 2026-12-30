"""Check of Lemma 5.2: val_J (primal, max over controls) = min over lambda of sum(t-g)+sum A_J, random small trees, h'=2."""
import numpy as np, cvxpy as cp
rng=np.random.default_rng(0)
for trial in range(12):
    n=int(rng.integers(4,12)); par=[-1]+[int(rng.integers(0,i)) for i in range(1,n)]
    h=2; kappa=0.05; tau=0.2; B=float(rng.choice([1,5,30]))
    x=np.zeros((n,h)); 
    for P in range(1,n): v=rng.normal(size=h); x[P]=2*kappa*v/np.linalg.norm(v)*rng.random()
    # leaves of T hanging at P: 1-2 per node (arbitrary x(w), v(w)); t(P)=sum <x(w),v(w)>, nu(w)
    leaves=[]
    for P in range(n):
        for _ in range(int(rng.integers(1,3))): leaves.append(P)
    nu=rng.dirichlet(np.ones(len(leaves)))
    t=np.zeros(n)
    for w,P in enumerate(leaves): t[P]+=nu[w]*rng.uniform(-1,1)
    lost=rng.random(n)<0.3
    anc=[]
    for P in range(n):
        L=[P]
        while par[L[-1]]>=0: L.append(par[L[-1]])
        anc.append(L[::-1])
    psi=cp.Variable(n)
    V=[None]*n; V[0]=cp.Constant(np.zeros(h))
    for P in range(1,n): V[P]=V[par[P]]+psi[par[P]]*(x[P]-x[par[P]])
    mx=cp.Variable(len(leaves))
    cons=[psi<=1+tau]+[psi[P]>=(1-tau if lost[P] else -tau) for P in range(n)]
    for w,P in enumerate(leaves):
        for Q in anc[P]: cons.append(cp.norm(V[Q],2)<=mx[w])
    pr=cp.Problem(cp.Maximize(cp.sum(cp.multiply(1-psi,t))-B*cp.sum(cp.multiply(nu,mx))),cons); pr.solve(solver='CLARABEL')
    # dual
    lam={}; cons=[]
    for w,P in enumerate(leaves):
        ls=[cp.Variable(h) for _ in anc[P]]; lam[w]=ls
        cons.append(cp.sum(cp.hstack([cp.norm(l,2) for l in ls]))<=B*nu[w])
    N=[0]*n
    for w,P in enumerate(leaves):
        for i,Q in enumerate(anc[P]):
            for R in anc[P][:i+1]: N[R]=N[R]+lam[w][i]
    obj=0
    for P in range(n):
        g=t[P]
        for Q in range(1,n):
            if par[Q]==P: g=g+(x[Q]-x[P])@N[Q]
        g=cp.reshape(g,(1,),order='C') if not isinstance(g,float) else cp.Constant([g])
        A=tau*cp.abs(g) if lost[P] else (1+tau)*cp.pos(g)+tau*cp.neg(g)
        obj=obj+cp.sum(t[P]-g+A)
    du=cp.Problem(cp.Minimize(obj),cons); du.solve(solver='CLARABEL')
    print(trial,n,'val_J=%.8f'%pr.value,'dual=%.8f'%du.value,'diff=%.1e'%(pr.value-du.value))
