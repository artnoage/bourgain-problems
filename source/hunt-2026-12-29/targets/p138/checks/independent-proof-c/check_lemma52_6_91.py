"""Numerical tests of Lemma 5.2 (Lie series), Lemma 6.1, Lemma 6.2 and the core inequality of Lemma 9.1."""
import random, math, itertools
from math import comb
random.seed(99)
import numpy as np

# ---------- frame algebra with floats (coefficients real; bracket divided by -i, moduli are unaffected) ----------
def add(A, k, v):
    if v != 0: A[k] = A.get(k, 0.0) + v
def u_poly(k, m, xi, d):
    z = (0,)*d; A = {(tuple(max(x,0) for x in k), tuple(max(-x,0) for x in k)): 1.0}
    for n in range(d):
        e = tuple(1 if j == n else 0 for j in range(d))
        for _ in range(m[n]):
            B = {}
            for (a,b), v in A.items():
                add(B, (tuple(p+q for p,q in zip(a,e)), tuple(p+q for p,q in zip(b,e))), v); add(B, (a,b), -xi[n]*v)
            A = B
    return A
def der(A, n, bar):
    R = {}
    for (a,b), x in A.items():
        t = b if bar else a
        if t[n]:
            t2 = list(t); t2[n] -= 1; add(R, (a, tuple(t2)) if bar else (tuple(t2), b), x*t[n])
    return R
def mul(A, B):
    R = {}
    for (a,b), x in A.items():
        for (c,e), y in B.items(): add(R, (tuple(p+q for p,q in zip(a,c)), tuple(p+q for p,q in zip(b,e))), x*y)
    return R
def brk(G, F, d):
    R = {}
    for n in range(d):
        for k, v in mul(der(G,n,0), der(F,n,1)).items(): add(R, k, v)
        for k, v in mul(der(G,n,1), der(F,n,0)).items(): add(R, k, -v)
    return R
def to_frame(A, xi, d):
    R = {}
    for (a,b), x in A.items():
        k = tuple(p-q for p,q in zip(a,b)); mi = [min(p,q) for p,q in zip(a,b)]
        for js in itertools.product(*[range(q+1) for q in mi]):
            c = x
            for n in range(d): c *= comb(mi[n], js[n])*xi[n]**(mi[n]-js[n])
            add(R, (k, js), c)
    return R
def W(nu, k, m, w, tilde):
    if nu is None: return 1.0
    if (k[nu] == 0 and m[nu] == 1) or (tilde and k[nu] != 0): return w[nu]
    return 1.0
def prep(P, tilde, q, R, w, d):
    M=[]
    for (k,m),c in P.items():
        S=[abs(k[n])+2*m[n] for n in range(d)]
        M.append((S, abs(c)*math.prod(q[n]**m[n] for n in range(d)), [W(nu,k,m,w,tilde) for nu in range(d)]))
    return M
def grid(d, zeta, R, delta):
    """points of {sum y/R = 1-delta, y>=zeta} (majorants are nondecreasing, so the sup is attained on this face)"""
    base=np.array([zeta[n]/R[n] for n in range(d)]); rest=1-delta-base.sum()
    if d==1: L=np.array([[1.0]])
    elif d==2: t=np.linspace(0,1,401); L=np.stack([t,1-t],1)
    else:
        t=np.linspace(0,1,61); L=np.array([[a,b,1-a-b] for a in t for b in t if a+b<=1+1e-12])
    return (base+rest*L)*np.array(R)
def sup_D(P, tilde, delta, zeta, q, R, w, d):
    Y=grid(d,zeta,R,delta); M=prep(P,tilde,q,R,w,d); tot=np.zeros((d,len(Y)))
    pw=[[np.ones(len(Y))] for _ in range(d)]
    for n in range(d):
        for j in range(1,40): pw[n].append(pw[n][-1]*Y[:,n])
    for S,b,WW in M:
        v=np.zeros(len(Y))
        for n in range(d):
            if S[n]:
                x=S[n]*R[n]*pw[n][S[n]-1]
                for l in range(d):
                    if l!=n: x=x*pw[l][S[l]]
                v+=x
        for nu in range(d): tot[nu]+=b*WW[nu]*v
    return tot.max() if len(M) else 0.0

worst_b = worst_l = 0.0; n_ok = 0
for trial in range(260):
    d = random.choice([1,2,2,3]); inner = [random.random() < .6 for _ in range(d)]
    R = [10**random.uniform(-2,0) for _ in range(d)]; w = [random.choice([1.,2.,5.,30.]) for _ in range(d)]
    zeta = [R[n]*10**random.uniform(-3,-1.5) if inner[n] else 0.0 for n in range(d)]
    xi = [zeta[n]**2/4/w[n]*random.random() if inner[n] else 0.0 for n in range(d)]
    q = [random.uniform(.01,.25) if inner[n] else 1.0 for n in range(d)]
    def rp(mx, terms):
        P = {}
        for _ in range(terms):
            k = [random.randint(-2,2) if random.random()<.6 else 0 for _ in range(d)]; m = [random.randint(0,1) if random.random()<.5 else 0 for _ in range(d)]
            if sum(map(abs,k))+2*sum(m) == 0 or sum(map(abs,k))+2*sum(m) > mx: continue
            P[(tuple(k),tuple(m))] = random.uniform(-1,1)*math.prod(R[n]**-(abs(k[n])+2*m[n])*q[n]**-m[n] for n in range(d))
        return P
    G = rp(5, 3); F = rp(4, 2)
    if not G or not F: continue
    dp = random.choice([0.0, .1]); dl = random.choice([.1,.3,.5])
    mx = max(1/(q[n]*R[n]**2) for n in range(d))
    Fn = sup_D(F, True, dp, zeta, q, R, w, d)
    if Fn==0: continue
    chi_target = dl/4*random.choice([1.0,1.0,.3]); sc = chi_target/(mx*Fn); F = {k:v*sc for k,v in F.items()}; chi = chi_target
    GU, FU = {}, {}
    for (k,m),c in G.items():
        for e,v in u_poly(k,m,xi,d).items(): add(GU,e,c*v)
    for (k,m),c in F.items():
        for e,v in u_poly(k,m,xi,d).items(): add(FU,e,c*v)
    Gn = sup_D(G, False, dp, zeta, q, R, w, d)
    B = brk(GU, FU, d); Bn = sup_D(to_frame(B,xi,d), False, dp+dl, zeta, q, R, w, d)
    worst_b = max(worst_b, Bn/(2*chi/dl*Gn))
    # Lie series with absolute values of each order (t^r real, no cancellation used)
    tot = dict(G); cur = GU; fact = 1.0
    comb_abs = {k: v for k, v in to_frame(GU,xi,d).items()}
    for r in range(1, 6):
        cur = brk(cur, FU, d); fact *= r
        if len(cur) > 4000: break
        for k, v in to_frame(cur,xi,d).items(): comb_abs[k] = abs(comb_abs.get(k,0.0)) + abs(v)/fact
    Ln = sup_D(comb_abs, False, dp+dl, zeta, q, R, w, d)
    worst_l = max(worst_l, Ln/((1+4*chi/dl)*Gn)); n_ok += 1
print(f"Lemma 5.2 (d<=3, sup on grids of the maximal face): {n_ok} random cases; max ratio lhs/bound: bracket {worst_b:.3f}, Lie series (5 orders, absolute values) {worst_l:.3f}  (must be <=1)")

# ---------- Lemma 6.1 -------------
w1 = w2 = w3 = 0.0
for trial in range(20000):
    d = random.choice([1,2,3]); X = np.array([10**random.uniform(-6,0) for _ in range(d)]); br = np.array([random.choice([1.,2.,10.,1000.]) for _ in range(d)])
    f = {}
    for _ in range(random.randint(1,6)):
        m = tuple(random.choice([0,1,1,2,3,8]) for _ in range(d))
        if sum(m): f[m] = random.uniform(-1,1)*np.prod(X**(-np.array(m)))*10**random.uniform(-2,3)
    if not f: continue
    def hat(nu, x): return sum(abs(c)*(br[nu] if m[nu]==1 else 1.0)*np.prod(x**np.array(m)) for m,c in f.items())
    # sup over {sum (X_n/Xhat)^{1/2} <= 3/4}: convex in s=sqrt? take it by sampling + vertices, then enlarge eps by sup found
    eps = 0.0
    for nu in range(d):
        for _ in range(60):
            s = np.random.dirichlet(np.ones(d)*random.choice([.2,1,5]))*0.75; eps = max(eps, hat(nu, X*s**2))
        for v in range(d): s = np.zeros(d); s[v] = .75; eps = max(eps, hat(nu, X*s**2))
    ww = np.array([1/64*random.choice([1,.5,.01]) for _ in range(d)]); 
    if np.sum(np.sqrt(ww)) > 1/8: ww = ww/ (8*np.sum(np.sqrt(ww)))**2
    xs = np.array([random.choice([-1,1])*random.choice([1,1,random.random()]) for _ in range(d)])*ww*X/br
    def dv(m, x, idx):
        c = 1.0; m = list(m)
        for l in idx:
            c *= m[l]; m[l] -= 1
            if m[l] < 0: return 0.0
        return c*np.prod([x[j]**m[j] if m[j] else 1.0 for j in range(d)])
    for l in range(d):
        v = abs(sum(c*dv(m,xs,[l]) for m,c in f.items())); w1 = max(w1, v*br[l]*X[l]/eps/2**7)
        for n in range(d):
            v = abs(sum(c*dv(m,xs,[l,n]) for m,c in f.items()))
            if l != n: w2 = max(w2, v*X[l]*X[n]*max(br[l],br[n])/eps/2**9)
            else: w3 = max(w3, v*X[l]**2/eps/2**9)
print(f"Lemma 6.1: max ratios to the bounds (6.1) {w1:.3f}, (6.2) l!=n {w2:.3f}, l=n {w3:.3f}")

# ---------- Lemma 9.1: varpi_{n'} prod_rest varpi_l^{1/2} <= 2 p^{1/2} varpi_n, in logarithms; |l|=e^{x_l}, x up to 10^4 ---------
theta = 0.01
def log_lam(x, lam0): return lam0 + (math.exp(theta*x) if x is not None else 0.0)   # x = ln|l|, None for l=0
sig = 1e-5
def eta(i, l, lam): return l*min(.4*lam/l, 11/30+lam/l/30, .55)+sig*(2-1/(i+1))*min(lam, 5.5*l)
worst = -1e18; worst2 = -1e18; cnt = 0
for lam0 in (2000., 5000., 1e5):
    for i in (0, 3, 50, 300, 700):
        l = lam0*1.01**i
        ncount = 2*(4.6*l-lam0)            # (number of inner modes)^{theta}-scale;  ln #_i ~ ln(4.6 l)/theta
        lnp = math.log(4.6*l)/theta + math.log(3)
        def lnv(x):
            lam = log_lam(x, lam0); br = x if x is not None and x > 0 else 0.0; lnbr = math.log1p(math.exp(x)) if (x is not None and x < 700) else (x if x is not None else 0.0)
            inner = lam <= 4.6*l
            c = .5*(math.log(40*lam)+lnbr) if inner else .5*math.log(11*lam)
            return c-lam+2*eta(i, l, lam), lam
        for _ in range(4000):
            nr = random.choice([2,2,3,4,8,20])
            xp = random.uniform(0, random.choice([5., 50., 500., 1500., 3000.]))
            rest = [None if random.random()<.1 else xp-random.choice([0.0, 0.0, random.uniform(0,3), random.uniform(0,xp)]) for _ in range(nr)]
            tot = 1+sum(math.exp(r-xp) for r in rest if r is not None)
            xn = xp+math.log(tot)*random.choice([1,1,random.random()]) if random.random()<.8 else random.uniform(0,xp)
            vn, _ = lnv(xn); vp, _ = lnv(xp); s = vp+sum(.5*lnv(r)[0] for r in rest)
            worst = max(worst, s-vn-math.log(2)-.5*lnp); cnt += 1
            # the sub-additivity used
            lhs = log_lam(xn, lam0); rhs = log_lam(xp, lam0)+.007*sum(log_lam(r, lam0) for r in rest)
            worst2 = max(worst2, lhs-rhs)
print(f"Lemma 9.1: {cnt} configurations, max of ln(lhs/rhs) = {worst:.3f} (<=0 needed); lambda_n - lambda_n' - .007 sum lambda_l max = {worst2:.3f}")
