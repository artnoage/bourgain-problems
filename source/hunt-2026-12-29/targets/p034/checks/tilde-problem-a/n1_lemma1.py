"""Lemma 1, one step of the construction, exact rational arithmetic is not needed: all groups finite, double precision, errors ~1e-15.
Group Gamma = Z_q^n.  R = -Lambda u {0}.  G_J random nonnegative polynomial, g >= 0 with small coefficients ONLY on (R - spec G_J) minus 0
and free (large) coefficients elsewhere.  Checks: difference formula, (2.1) on R, and that off R the change may be large."""
import numpy as np, itertools, random
rng=np.random.default_rng(1)
def setup(q,n):
    X=np.array(list(itertools.product(range(q),repeat=n)))
    F=np.exp(2j*np.pi*(X@X.T)/q)          # F[gamma,x]=gamma(x)
    return X,F
def idx(q,v): 
    r=0
    for a in v: r=r*q+int(a)%q
    return r
def run(q,n,trials):
    X,F=setup(q,n); N=q**n
    hat=lambda f:(np.conj(F)@f)/N         # \hat f(gamma) = mean conj(gamma) f
    worst=0;wdiff=0;big=0;avg=0
    for _ in range(trials):
        L=[v for v in range(1,N) if rng.random()<rng.uniform(.05,.4)]
        if not L: continue
        neg=[idx(q,-X[l]) for l in L]
        R=sorted(set(neg)|{0})
        # G_J >= 0 with small spectrum: square of a short polynomial
        m=rng.integers(1,4); S=rng.integers(0,N,m)
        h=sum((rng.normal()+1j*rng.normal())*F[s] for s in S); G=np.abs(h)**2+0.2; G=G/G.mean()
        Gh=hat(G); spec=[k for k in range(N) if abs(Gh[k])>1e-12]
        T={idx(q,X[r]-X[s]) for r in R for s in spec}-{0}
        # g: random positive function whose coefficients on T (made symmetric) are damped by factor d
        g=rng.exponential(size=N)**2; g/=g.mean(); gh=hat(g)
        d=rng.choice([0.,.01,.1])
        T2=T|{idx(q,-X[t]) for t in T}
        gh2=np.array([gh[k]*(d if k in T2 else 1) for k in range(N)])
        g=(F.T@gh2).real; mn=g.min()
        if mn<0: g=(g-mn)/(1-mn)          # stays a density, coefficients off 0 shrink
        gh=hat(g); delta=max([abs(gh[t]) for t in T],default=0)
        t=rng.integers(0,N); gt=np.array([g[idx(q,X[x]-X[t])] for x in range(N)]); gth=hat(gt)
        new=hat(G*gt)
        l1=np.abs(Gh).sum()
        for r in range(N):
            s=sum(Gh[p]*gth[idx(q,X[r]-X[p])] for p in spec if p!=r)
            worst=max(worst,abs(new[r]-Gh[r]-s))
            if r in R: wdiff=max(wdiff,abs(new[r]-Gh[r])-delta*l1)
        off=[abs(new[r]-Gh[r]) for r in range(N) if r not in R]
        if off and delta>1e-6: big=max(big,max(off)/(delta*l1))     # trials with delta=0 (rounding only) are left out
        # mean over t of int G p_t g_t = int G * int p g
        p=sum((rng.normal()+1j*rng.normal())*F[l] for l in L)
        M=np.mean([np.mean(G*np.array([(p*g)[idx(q,X[x]-X[t])] for x in range(N)])) for t in range(N)])
        avg=max(avg,abs(M-G.mean()*np.mean(p*g)))
    print(f"q={q} n={n}: formula error {worst:.1e}; max(|change on R| - delta*l1) = {wdiff:.1e} (must be <= 0 up to rounding); largest change off R / bound on R = {big:.1f}; mean-over-t error {avg:.1e}")
run(2,4,60); run(3,2,60); run(5,2,25); run(7,1,60); run(12,1,60)
