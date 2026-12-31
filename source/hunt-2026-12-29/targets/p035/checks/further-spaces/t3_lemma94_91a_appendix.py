"""
Test 3 (floating point; no proof):  Lemma 9.4 (operators A,B,a,b), Theorem 9.1(a) (operators a_j,b_j), Appendix Step 4.
"""
import numpy as np, math, mpmath as mp
rng = np.random.default_rng(20261231)
nrm = lambda v: np.sqrt((v**2).sum(-1))

# ------------------------------------------------------------ Lemma 9.4
def random_lip(npts=25, scale=1.0, dim=2, L=1.0):
    P = rng.normal(size=(npts, dim))*scale; v = rng.uniform(-1, 1, npts)*L*scale
    # McShane-type: min_i (v_i' + L|x-p_i|) is L-Lipschitz for any v'
    return lambda X: (v[None, :] + L*np.sqrt(((X[:, None, :]-P[None])**2).sum(-1))).min(1)
def quot(f, X, Y):
    d = nrm(X-Y); ok = d > 1e-9
    return (np.abs(f(X)-f(Y))[ok]/d[ok]).max()
def pairs(R, n, eps):
    X = rng.uniform(-R, R, (n, 2)); Y1 = rng.uniform(-R, R, (n, 2)); Y2 = X+rng.normal(size=(n, 2))*eps
    return np.vstack([X, X]), np.vstack([Y1, Y2])
worst_bar = worst_A = worst_B = err_BA = 0
e1 = np.array([1., 0.])
for trial in range(40):
    hs = []
    for n in range(6):
        h = random_lip(); c = rng.uniform(-1, 1)
        h0 = h(np.zeros((1, 2)))[0]; hh = (lambda h, h0, c: (lambda X: h(X)-h0+c))(h, h0, c)     # Lip<=1, |hh(0)|<=1 : norm <= 1 in Lambda
        hs.append(hh)
    def bar(h):
        return lambda X: np.minimum(1, np.maximum(2-nrm(X), 0))*h(X/np.maximum(1, nrm(X))[:, None])
    X, Y = pairs(3, 4000, 0.01)
    worst_bar = max(worst_bar, max(quot(bar(h), X, Y) for h in hs))
    A = lambda X: sum(bar(h)(X-10*(n+1)*e1) for n, h in enumerate(hs))
    X = rng.uniform(-3, 3, (6000, 2)) + 10*rng.integers(1, 7, 6000)[:, None]*e1; Y = rng.uniform(-3, 3, (6000, 2)) + 10*rng.integers(0, 8, 6000)[:, None]*e1
    worst_A = max(worst_A, quot(A, X, Y))
    Z = rng.uniform(-1, 1, (500, 2)); Z = Z[nrm(Z) <= 1]
    for n, h in enumerate(hs):
        p = 10*(n+1)*e1
        err_BA = max(err_BA, np.abs(A(p+Z)-A((p+3*e1)[None])-h(Z)).max())
    g = random_lip(scale=20); worst_B = max(worst_B, abs(g((10*e1)[None])-g((13*e1)[None]))[0])
print(f"Lemma 9.4(1): sup Lip(h_bar) = {worst_bar:.3f} (claimed <= 3), sup Lip(A(h_n)) = {worst_A:.3f} (<= 3), |g(p)-g(p+3e1)| <= {worst_B:.3f} (<= 3), |BA-id| <= {err_BA:.1e}")

def sm(u):          # smooth step 0->1 on [0,1]
    u = np.clip(u, 0, 1); a = np.where(u > 0, np.exp(-1/np.maximum(u, 1e-300)), 0); b = np.where(u < 1, np.exp(-1/np.maximum(1-u, 1e-300)), 0)
    return a/(a+b)
lo, hi = -2.0, math.log2(0.75)          # support of theta in log2|x|
w = hi-lo-1                              # > 0 since the quotient of the radii is 3 > 2
def theta(X):
    r = nrm(X); L = np.log2(np.maximum(r, 1e-300))
    return np.where((L > lo) & (L < hi), sm((L-lo)/w)*(1-sm((L-lo-1)/w)), 0)
def theta_t(X):
    r = nrm(X); L = np.log2(np.maximum(r, 1e-300))
    return sm((L+3)/1.0)*(1-sm((L-hi)/(0-hi)))
X = rng.normal(size=(20000, 2))*np.exp(rng.uniform(-12, 12, 20000))[:, None]
S = sum(theta(X*2.0**-m) for m in range(-30, 31)); nz = sum((theta(X*2.0**-m) != 0).astype(int) for m in range(-30, 31))
mx = max((2.0**m/nrm(X[theta(X*2.0**-m) != 0])).max() for m in range(-10, 11))
print(f"Lemma 9.4(2): sum theta(2^-m x) = 1 up to {np.abs(S-1).max():.1e}; at most {nz.max()} summands non-zero; max 2^m/|x| on supp = {mx:.3f} (<= 4); "
      f"theta~ = 1 on supp theta: {np.abs(theta_t(X)[theta(X) > 0]-1).max() if (theta(X)>0).any() else 0:.1e}")
for Mmax in (3, 14, 40):                 # scales |m| <= Mmax; they cover 2^(-Mmax-1) <= |x| <= 2^(Mmax-1) completely; the constants must not depend on Mmax
    worst_a = worst_b = err_ba = 0
    for trial in range(25):
        g0 = random_lip(scale=np.exp(rng.uniform(-min(4, Mmax/2), min(4, Mmax/2)))); z = g0(np.zeros((1, 2)))[0]; g = lambda X: g0(X)-z
        ms = range(-Mmax, Mmax+1)
        am = lambda m: (lambda X: theta_t(X)*2.0**-m*g(2.0**m*X))
        Xp, Yp = pairs(0.75, 3000, 0.01)
        worst_a = max(worst_a, max(quot(am(m), Xp, Yp) for m in ms if abs(m) <= 14))
        X = rng.normal(size=(4000, 2)); X = X/nrm(X)[:, None]*(2.0**rng.uniform(-min(Mmax, 14)+1, min(Mmax, 14)-1, 4000))[:, None]
        ba = sum(theta(2.0**-m*X)*2.0**m*am(m)(2.0**-m*X) for m in ms)
        err_ba = max(err_ba, (np.abs(ba-g(X))/nrm(X)).max())
        # b on arbitrary bounded sequences h_m in Lambda (norm <= 1)
        hs = {m: random_lip() for m in ms}; cs = {m: rng.uniform(-1, 1)-hs[m](np.zeros((1, 2)))[0] for m in ms}
        b = lambda X: sum(theta(2.0**-m*X)*2.0**m*(hs[m](2.0**-m*X)+cs[m]) for m in ms)
        X = rng.normal(size=(5000, 2)); X = X/nrm(X)[:, None]*(2.0**rng.uniform(-Mmax+2, Mmax-3, 5000))[:, None]
        Y = np.where(rng.random((5000, 1)) < .5, X*(1+0.02*rng.normal(size=(5000, 1)))+0.02*nrm(X)[:, None]*rng.normal(size=(5000, 2)), X[rng.permutation(5000)])
        worst_b = max(worst_b, quot(b, X, Y), (np.abs(b(X))/nrm(X)).max())
    print(f"              |m| <= {Mmax}: sup_m Lip((a g)_m) = {worst_a:.2f} Lip g, Lip(b(h)) <= {worst_b:.2f} sup||h_m||; |ba g - g|/|x| <= {err_ba:.1e}")

# ------------------------------------------------------------ Theorem 9.1(a)
def test_M(name, D, charts):
    """D = distance matrix of a finite sample of M;  charts = list of (mask, coords (translated so that |iota|>=1))"""
    N = len(D); chi = []
    for mask, io in charts:
        out = ~mask
        chi.append(np.where(mask, np.minimum(1, D[:, out].min(1) if out.any() else 1), 0))
    chi2 = sum(c**2 for c in chi); w1 = w2 = err = 0
    off = ~np.eye(N, dtype=bool)
    for trial in range(30):
        v = rng.uniform(-1, 1, N)*rng.uniform(0, 1)*D.max(); f = (v[None]+D).min(1); f -= rng.uniform(f.min(), f.max())
        nf = max(np.abs(f).max(), (np.abs(f[:, None]-f[None])[off]/D[off]).max())
        rec = np.zeros(N)
        for (mask, io), c in zip(charts, chi):
            F = (c*f)[mask]; Q = np.vstack([io[mask], np.zeros((1, 2))]); F0 = np.append(F, 0)
            dd = np.sqrt(((Q[:, None]-Q[None])**2).sum(-1)); o = ~np.eye(len(Q), dtype=bool)
            w1 = max(w1, (np.abs(F0[:, None]-F0[None])[o]/dd[o]).max()/nf)
            tmp = np.zeros(N); tmp[mask] = c[mask]*F/chi2[mask]; rec += tmp
            # b_j on a random Lipschitz g on R^2, g(0)=0
            g0 = random_lip(scale=3); g = g0(io)-g0(np.zeros((1, 2)))[0]
            bg = np.where(mask, c*g/chi2, 0); w2 = max(w2, np.abs(bg).max(), (np.abs(bg[:, None]-bg[None])[off]/D[off]).max())
        err = max(err, np.abs(rec-f).max())
    print(f"Theorem 9.1(a), {name}: N={N}, min chi={chi2.min():.3f}, Lip of (chi_j f)o iota_j^-1 with 0 at 0: <= {w1:.2f}||f||, ||b_j g|| <= {w2:.2f} Lip g, |sum b_j a_j f - f| <= {err:.1e}")
for N in (100, 400, 1200):
    X = rng.normal(size=(N, 3)); X /= nrm(X)[:, None]
    D = np.arccos(np.clip(X@X.T, -1, 1)); np.fill_diagonal(D, 0)
    ch = []
    for sg in (1, -1):
        mask = sg*X[:, 2] > -0.5
        io = np.zeros((N, 2)); io[mask] = X[mask][:, :2]/(1+sg*X[mask][:, 2:3])+np.array([4., 0]); ch.append((mask, io))
    test_M("sphere, geodesic metric", D, ch)
# graph K5 (locally planar, not planar), path metric, edges of length 1, charts = open stars of radius 0.7 of the vertices
from itertools import combinations
edges = list(combinations(range(5), 2)); pts = [(e, s) for e in edges for s in np.linspace(0, 1, 13)[1:-1]] + [((v, v), 0.) for v in range(5)]
def dist_v(p, v):
    (a, b), s = p
    if a == b: return 0. if a == v else 1.
    return min(s+(0 if a == v else 1), 1-s+(0 if b == v else 1))
def dist(p, q):
    if p[0] == q[0] and p[0][0] != p[0][1]: base = abs(p[1]-q[1])
    else: base = 9
    return min([base]+[dist_v(p, v)+dist_v(q, v) for v in range(5)])
D = np.array([[dist(p, q) for q in pts] for p in pts]); ch = []
for v in range(5):
    r = np.array([dist_v(p, v) for p in pts]); mask = r < 0.7; io = np.zeros((len(pts), 2))
    for i, p in enumerate(pts):
        if mask[i]:
            (a, b), s = p
            o = 0 if a == b else (b if a == v else a)
            k = [u for u in range(5) if u != v].index(o) if a != b else 0
            io[i] = r[i]*np.array([math.cos(math.pi/2*k), math.sin(math.pi/2*k)])+np.array([3., 0])
    ch.append((mask, io))
test_M("graph K5 (locally planar, not planar)", D, ch)

# ------------------------------------------------------------ Appendix, Step 4
mp.mp.dps = 20
print("Appendix: int_0^inf J_n(r) dr/r * n:", [mp.nstr(n*mp.quadosc(lambda r: mp.besselj(n, r)/r, [0, mp.inf], omega=1), 10) for n in (1, 2, 3, 5)], "(claimed 1; gives the transform 2 pi (-i)^|n| /|n| e^{in theta})")
th = np.linspace(0, 2*np.pi, 40001)[:-1]; dth = th[1]-th[0]
def Omega(c, th): return sum((1j**abs(n)*abs(n)/(2*np.pi)*cn*np.exp(1j*n*th)) for n, cn in c.items() if n != 0)
cases = {"k=2: q = xi_1^2/|xi|^2": {0: .5, 2: .25, -2: .25}, "k=3: q = xi_1^4/|xi|^4": {0: 3/8, 2: .25, -2: .25, 4: 1/16, -4: 1/16},
         "odd part: q = cos th + cos 2th": {1: .5, -1: .5, 2: .5, -2: .5}}
for name, c in cases.items():
    Om_minus = Omega(c, th+np.pi).real; best = None
    for l in range(0, 8):
        for fn, dfn, lab in ((lambda t: np.cos(l*t), lambda t: -l*np.sin(l*t), "cos"), (lambda t: np.sin(l*t), lambda t: l*np.cos(l*t), "sin")):
            for j in (1, 2):
                h = fn(th)*np.cos(th)-dfn(th)*np.sin(th) if j == 1 else fn(th)*np.sin(th)+dfn(th)*np.cos(th)
                a = (Om_minus*h).sum()*dth
                if best is None or abs(a) > abs(best[0])+1e-9: best = (a, lab, l, j, h)
    a, lab, l, j, h = best
    # d/dlogR of the integral over |z|<R of K(e-z)h(z)dz = int R^2 K(e-R w) h(w) dw -> a
    vals = []
    for R in (5., 50., 500.):
        dx, dy = 1-R*np.cos(th), -R*np.sin(th); r2 = dx**2+dy**2
        vals.append((R*R*Omega(c, np.arctan2(dy, dx)).real/r2*h).sum()*dth)
    print(f"   {name}: g = {lab}({l} th), j={j}: a = {a:.6f};  d/dlogR of p.v. integral at R=5,50,500: " + ", ".join(f"{v:.6f}" for v in vals))
