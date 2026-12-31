"""Theorem R and Lemma 3.
(i) coefficients of K_b;  (ii) the identity and bound for lambda_b with a RANDOM measure phi made invariant (exact finite model: Omega = U_n^A);
(iii) Sidon constants of small sets against 4 (pi D/2)^4;  (iv) greedy basis;  (v) integral of m(omega z)."""
import numpy as np, itertools, math
rng=np.random.default_rng(4)
# (i)
for nA in (1,2,3):
    Q=8; om=np.exp(2j*np.pi*np.arange(Q)/Q); tau=.37; b=np.exp(2j*np.pi*rng.random(nA))
    W=np.array(list(itertools.product(range(Q),repeat=nA)))
    Rb=lambda b:np.prod(1+2*tau*(b*om[W]).real,axis=1)
    K=.5*(Rb(b)-1j*Rb(1j*b)); worst=0; other=0
    for m in itertools.product(range(-3,4),repeat=nA):
        m=np.array(m); c=np.mean(K*np.exp(-2j*np.pi*(W@m)/Q))
        if np.all(abs(m)<=1): e=.5*tau**abs(m).sum()*np.prod(b**m)*(1-1j*1j**m.sum())
        else: e=0
        worst=max(worst,abs(c-e))
        if abs(m).sum()>=2: other=max(other,abs(c)/tau**2)
    print(f"(i) |A|={nA}: coefficient formula error {worst:.1e}, ||K_b||_1={np.mean(abs(K)):.4f} (<=1), max|k_b(m)|/tau^2 for |m|>=2: {other:.3f}")
# (ii) finite model.  G=dual of Gamma=Z_q^n, Omega=U_Q^A with Q multiple of q (so that g(t) in U_Q); m in {-1,0,1} is seen exactly if Q>=5
def modelR(q,n,A,Q,trials=3):
    X=np.array(list(itertools.product(range(q),repeat=n))); N=q**n; ch=lambda g:np.exp(2j*np.pi*(X@np.array(g))/q)
    nA=len(A); W=np.array(list(itertools.product(range(Q),repeat=nA))); om=np.exp(2j*np.pi*np.arange(Q)/Q)
    worst=0;wb=0;wsup=0
    kapmax=[]
    for _ in range(trials):
        # invariant phi of norm <=1 with L(F_g)=kappa: average of random masses; add the "good" part delta-like on {omega_g=g(x)}
        phi=np.zeros((len(W),N),complex)
        th=rng.uniform(.2,1)
        base=rng.normal(size=(len(W),N))+1j*rng.normal(size=(len(W),N))
        # invariance under tau_t: average
        idx={tuple(w):i for i,w in enumerate(W)}; xi={tuple(x):i for i,x in enumerate(X)}
        step=Q//q
        gA=np.array(A)
        inv=np.zeros_like(phi)
        for t in X:
            sh=(step*(gA@t))%Q
            pi=np.array([idx[tuple((w+sh)%Q)] for w in W]); px=np.array([xi[tuple((x+t)%q)] for x in X])
            inv+=base[np.ix_(pi,px)]
        # L must satisfy |L(F)| <= int sup_x |F|: densities  phi(omega,x) = dP(omega) * mu_omega(dx) with ||mu_omega||<=1
        inv/=np.abs(inv).sum(axis=1,keepdims=True)
        good=np.zeros_like(phi)
        for i,w in enumerate(W):
            # mu_omega = sum over x of weights favouring g(x)=omega_g
            val=np.array([sum((np.conj(om[w[a]])*ch(A[a])[k]).real for a in range(nA)) for k in range(N)])
            p=np.exp(3*val); good[i]=p/p.sum()
        phi=(th*good+(1-th)*inv)/len(W)
        L=lambda F:(phi*F).sum()
        kap=np.array([L(np.conj(om[W[:,a]])[:,None]*ch(A[a])[None,:]) for a in range(nA)])
        tau=.4; b=np.exp(2j*np.pi*rng.random(nA))
        Kf=lambda z:.5*(np.prod(1+2*tau*(b*z).real,axis=1)-1j*np.prod(1+2*tau*(1j*b*z).real,axis=1))
        for a in range(nA):
            g=ch(A[a])
            # u(omega)=sum_x g(x)phi(omega,x);  lambda_b(g)=sum_{w,w'} K(conj(w w')) u(w)u(w')
            u=phi@g; lam=0
            for i,w in enumerate(W): lam+=u[i]*(Kf(np.conj(om[(W+w)%Q]))*u).sum()
            # expansion
            s=0
            for m in itertools.product((-1,0,1),repeat=nA):
                m=np.array(m); f=(u*np.exp(-2j*np.pi*(W@m)/Q)).sum(); k=.5*tau**abs(m).sum()*np.prod(b**m)*(1-1j*1j**m.sum())
                if tuple((gA.T@m)%q)!=tuple(np.array(A[a])%q): worst=max(worst,abs(f))
                s+=k*f*f
            wb=max(wb,abs(lam-s)); wsup=max(wsup,abs(lam-tau*kap[a]**2*b[a])/tau**2)
        kapmax.append(abs(kap).min())
    print(f"(ii) Gamma=Z_{q}^{n}, A={A}, Omega=U_{Q}^{nA}: phi_g(m) off relation {worst:.1e}, expansion error {wb:.1e}, |lambda_b(g)-tau kappa^2 b_g|/tau^2 <= {wsup:.3f} (claim <=1), kappa from {min(kapmax):.2f} to {max(kapmax):.2f}")
modelR(2,2,[(1,0),(0,1),(1,1)],6); modelR(3,1,[(1,),(2,)],6); modelR(5,1,[(1,),(4,),(2,)],5); modelR(2,1,[(1,)],8)
# (v)
for p in (2,3,5,7,101):
    th=(np.arange(200000)+.5)/200000*2*np.pi; v=np.max(np.cos(th[:,None]+2*np.pi*np.arange(p)/p) if p<20 else np.cos((th+np.pi/p)%(2*np.pi/p)-np.pi/p)[:,None],axis=1).mean()
    print(f"(v) p={p}: mean of m(omega) = {v:.8f}, sin(pi/p)/(pi/p) = {math.sin(math.pi/p)/(math.pi/p):.8f}, 2/pi = {2/math.pi:.8f}")
