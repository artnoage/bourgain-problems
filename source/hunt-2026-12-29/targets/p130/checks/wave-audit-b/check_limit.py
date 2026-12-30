"""Independent look at Lemma 6.1 (limit N->infinity of the coefficients).  Quartic nonlinearity G=y^4/4, mu=1 (the degree-6 part is quadratic in mu).
For |gamma|=6 the equation (3.6) reads  P' = -1_fast |D| P + {P4(t),F4(t)}_gamma,  P4_g(t) = exp(-t |D_g| 1_fast) P4_g(0),  P_gamma(0)=0.
We compute the contribution of every single index l of the bracket to P_gamma(1), for a potential with V_1 = a step function (worst regularity allowed)
and polynomially decaying v_i, and the dependence on the truncation N (V^(N) and the first N modes, as in Section 2.1)."""
import numpy as np, itertools
from collections import Counter
def modes(N, tau=1/150, A=400, K=1.2, seed=1):
    r = np.random.default_rng(seed); i = np.arange(1, 301)
    vfull = r.uniform(-1,1,300)*i**-K
    nx = 4*A; x = (np.arange(nx)+.5)*np.pi/nx; h = np.pi/nx
    V1 = np.sign(np.sin(3*x+0.4))
    sc = tau/(1+2*np.sum(i**-K)); v = vfull*sc; V1 = V1*sc
    a = np.arange(1,A+1); S = a[:,None]+a[None,:]; D = abs(a[:,None]-a[None,:])
    vv = np.zeros(2*A+2); m = min(N,300); vv[1:m+1] = v[:m]
    phi = np.sqrt(2/np.pi)*np.sin(np.outer(x,a))
    H = np.diag(a.astype(float)**2) + (phi*V1[:,None]).T@phi*h + np.where(S%2==0,vv[S//2],0) - np.where((D%2==0)&(D>0),vv[D//2],0)
    l2,U = np.linalg.eigh(H); U *= np.sign(np.diag(U))[None,:]
    return np.sqrt(l2[:N]), (phi@U)[:,:N], h
def P4(lam, psi, h, g):
    """coefficient of q^al qbar^bl; g = tuple of (mode, type) with type 0 for q and 1 for qbar"""
    c = Counter(g); mult = 24
    for k in c.values(): mult //= [1,1,2,6,24][k]
    pr = np.ones(psi.shape[0]); f = 1.0
    for (j,_) in g: pr = pr*psi[:,j-1]; f /= np.sqrt(2*lam[j-1])
    return 0.25*mult*f*h*pr.sum()
def D(lam,g): return sum((1 if t else -1)*lam[j-1] for j,t in g)
def p(g): return sum((1 if t else -1)*j for j,t in g)
def fast(g): return abs(p(g)) >= len(g)/4
def contrib(lam, psi, h, gamma, l):
    """contribution of the index l to P_gamma(1)"""
    n = 6; Dg = abs(D(lam,gamma)) if fast(gamma) else 0.0; tot = 0.0; seen = set()
    for idx in itertools.combinations(range(6),3):
        a = tuple(sorted(gamma[i] for i in idx)); b = tuple(sorted(gamma[i] for i in range(6) if i not in idx))
        if (a,b) in seen: continue
        seen.add((a,b))
        g1 = tuple(sorted(a+((l,0),))); g2 = tuple(sorted(b+((l,1),)))       # d/dq_l of the first, d/dqbar_l of the second
        c1, c2 = P4(lam,psi,h,g1), P4(lam,psi,h,g2); m1 = g1.count((l,0)); m2 = g2.count((l,1))
        f1, f2 = fast(g1), fast(g2); r1 = abs(D(lam,g1)) if f1 else 0.0; r2 = abs(D(lam,g2)) if f2 else 0.0
        # {P,F} = -i (dP/dq_l dF/dqbar_l - dP/dqbar_l dF/dq_l), F_g = -i sgn(D_g) P_g (fast)
        s1 = np.sign(D(lam,g1)) if f1 else 0.0; s2 = np.sign(D(lam,g2)) if f2 else 0.0
        coef = -1j*m1*m2*c1*c2*(-1j*s2 - (-1j*s1))
        k = r1+r2-Dg
        tot += (coef*(np.exp(-Dg)*((1-np.exp(-k))/k if abs(k)>1e-9 else 1.0))).real
    return tot
gammas = {"q1^2 q2 qb1 qb2 qb2": ((1,0),(1,0),(2,0),(1,1),(2,1),(2,1)), "q1 q2 q3 qb1 qb2 qb4": ((1,0),(2,0),(3,0),(1,1),(2,1),(4,1)), "q2^3 qb1 qb2 qb3": ((2,0),)*3+((1,1),(2,1),(3,1))}
lam,psi,h = modes(300)
print("contribution of the index l to P_gamma(1), N=300; last column: least-squares slope of log|contribution| in log l over 12<=l<=150")
for name,g in gammas.items():
    c = np.array([contrib(lam,psi,h,g,l) for l in range(1,151)])
    ls = np.arange(12,151); sl = np.polyfit(np.log(ls), np.log(np.abs(c[11:])+1e-300), 1)[0]
    J = [5,10,20,40,80]; print(f" {name}: total={c.sum():.6e}  tails sum_(l>J)|.| J={J}: "+" ".join("%.1e"%np.abs(c[j:]).sum() for j in J)+f"   slope {sl:.1f}")
print("dependence on N of P_gamma^(N)(1), differences to N=300")
ref = {n: sum(contrib(lam,psi,h,g,l) for l in range(1,151)) for n,g in gammas.items()}
for N in (6,12,25,50,100):
    lm,ps,hh = modes(N)
    print(f" N={N}: "+"  ".join("%.1e"%abs(sum(contrib(lm,ps,hh,g,l) for l in range(1,N+1))-ref[n]) for n,g in gammas.items()))
