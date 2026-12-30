"""Numerical sanity tests for Lemmas 2.1, 2.2, 2.3, 3.1, 3.2 (no proof, only a search for errors)."""
import numpy as np, itertools, math
rng = np.random.default_rng(1)

def H(diag):
    n = len(diag)
    M = np.diag(np.array(diag, dtype=complex))
    for i in range(n-1):
        M[i, i+1] = 1; M[i+1, i] = 1
    return M

def comps(S):
    S = sorted(S); out = []
    for s in S:
        if out and s == out[-1][-1]+1: out[-1].append(s)
        else: out.append([s])
    return out

# ---------- Lemma 2.3 ----------
worst = dict(a=0, inv=0, b=0, c=np.inf, d=0)
for trial in range(4000):
    n = rng.integers(2, 9)
    lam = np.exp(rng.uniform(1, 3))
    diag = lam*(rng.normal(size=n)+1j*rng.normal(size=n)*rng.integers(0, 2))
    k = rng.integers(1, n+1)
    V = sorted(rng.choice(n, size=k, replace=False).tolist()); W = [i for i in range(n) if i not in V]
    A = H(diag)
    if W:
        G1 = np.linalg.inv(A[np.ix_(W, W)]); g = max(1, np.linalg.norm(G1, 2))
        S = A[np.ix_(V, V)] - A[np.ix_(V, W)] @ G1 @ A[np.ix_(W, V)]
        dW = np.linalg.det(A[np.ix_(W, W)])
    else:
        G1 = None; g = 1; S = A[np.ix_(V, V)]; dW = 1
    # make E nearly an eigenvalue sometimes
    if rng.random() < .5:
        ev = np.linalg.eigvals(A); A = A-(ev[0]+1e-6*rng.normal())*np.eye(n)
        if W:
            G1 = np.linalg.inv(A[np.ix_(W, W)]); g = max(1, np.linalg.norm(G1, 2))
            S = A[np.ix_(V, V)] - A[np.ix_(V, W)] @ G1 @ A[np.ix_(W, V)]
            dW = np.linalg.det(A[np.ix_(W, W)])
        else:
            S = A[np.ix_(V, V)]
    phi = np.linalg.det(S); d = np.linalg.det(A)
    worst['a'] = max(worst['a'], abs(d-dW*phi)/(abs(d)+abs(dW*phi)+1e-9*np.linalg.norm(A)**n))
    G = np.linalg.inv(A); nG = np.linalg.norm(G, 2)
    dmax = np.max(np.abs(np.diag(A)[V]))
    Theta = dmax+2+4*g          # replaces lambda(C_v+mu_0)+2+4g
    worst['b'] = max(worst['b'], np.linalg.norm(S, 2)/Theta)
    worst['c'] = min(worst['c'], abs(phi)*nG**len(V))
    if nG >= 18*g*g:
        worst['d'] = max(worst['d'], abs(phi)*nG/(18*g*g*len(V)*Theta**(len(V)-1)))
print("Lemma 2.3: rel.error (a) %.2e, (b) max ||S||/Theta %.3f<=1, (c) min |phi| ||G||^|V| %.4f>=1, (d) max ratio %.4f<=1" % (worst['a'], worst['b'], worst['c'], worst['d']))

# ---------- Lemma 2.2 with D=1 (free sites) ----------
def check_decay(n, lam, V, diag, ell, eta=None):
    A = H(diag); L = list(range(n))
    try: G = np.linalg.inv(A)
    except Exception: return None
    Vp = [m for m in L if V and min(abs(m-v) for v in V) <= ell]
    norms = [np.linalg.norm(G, 2)]+[np.linalg.norm(np.linalg.inv(A[np.ix_(U, U)]), 2) for U in comps(Vp)]
    eta = max(1, max(math.log(x)/math.log(lam) for x in norms))
    D = 1
    free = [m for m in L if m not in V]
    # gamma' : 2|G_{m}(m,m)| <= lam^{-gamma'}
    gp = min([1.0]+[-math.log(2/abs(diag[m]))/math.log(lam) for m in free])
    if gp <= 0: return None
    if ell-D <= 0: return None
    gpp = gp-(eta+1)/(ell-D)
    if gpp <= 0: return None
    nV = len(comps(V))
    M = np.log(np.abs(G)+1e-300)/math.log(lam)
    R = np.array([[-gpp*abs(i-j)+2*len(Vp)+D+nV+2*eta+1 for j in L] for i in L])
    return np.max(M-R), eta, gpp
bad = -np.inf; cnt = 0
for trial in range(3000):
    n = int(rng.integers(20, 120)); lam = float(np.exp(rng.uniform(2, 5)))
    diag = lam*np.where(rng.random(n) < .5, 1, -1)*rng.uniform(.5, 1.5, size=n)
    k = int(rng.integers(0, 3)); V = sorted(rng.choice(n, size=k, replace=False).tolist())
    for v in V: diag[v] = rng.normal()*10.0**(-rng.integers(0, 3))
    ell = int(rng.integers(3, 25))
    r = check_decay(n, lam, V, diag, ell)
    if r is None: continue
    cnt += 1; bad = max(bad, r[0])
print("Lemma 2.2: %d instances, max of (log|G| - bound) = %.3f (must be <= 0)" % (cnt, bad))

# ---------- Lemma 2.2 with blocks of length D (greedy choice of Gamma, gamma' measured) ----------
def check_blocks(n, lam, V, diag, D, ell):
    A = H(diag); L = list(range(n))
    G = np.linalg.inv(A)
    gp = 1.0
    for m in L:
        if V and min(abs(m-v) for v in V) < D: continue
        a = min(max(0, m-D//2), n-D); Gam = list(range(a, a+D))
        GG = np.linalg.inv(A[np.ix_(Gam, Gam)])
        for l, lp in ((a, a-1), (a+D-1, a+D)):
            if 0 <= lp < n:
                val = 2*abs(GG[m-a, l-a]); gp = min(gp, -math.log(val)/math.log(lam)/abs(m-lp))
    if gp <= 0: return None
    Vp = [m for m in L if V and min(abs(m-v) for v in V) <= ell]
    norms = [np.linalg.norm(G, 2)]+[np.linalg.norm(np.linalg.inv(A[np.ix_(U, U)]), 2) for U in comps(Vp)]
    eta = max(1, max(math.log(x)/math.log(lam) for x in norms))
    gpp = gp-(eta+1)/(ell-D)
    if gpp <= 0: return None
    nV = len(comps(V))
    M = np.log(np.abs(G)+1e-300)/math.log(lam)
    I, J = np.indices((n, n))
    R = -gpp*np.abs(I-J)+2*len(Vp)+D+nV+2*eta+1
    return np.max(M-R)
bad = -np.inf; cnt = 0
for trial in range(1500):
    n = int(rng.integers(40, 150)); lam = float(np.exp(rng.uniform(1.5, 4)))
    diag = lam*np.where(rng.random(n) < .5, 1, -1)*rng.uniform(.6, 1.5, size=n)
    k = int(rng.integers(0, 3)); V = []
    for _ in range(k):
        a = int(rng.integers(0, n-3)); V += list(range(a, a+int(rng.integers(1, 4))))
    V = sorted(set(V))
    for v in V: diag[v] = rng.normal()*10.0**(-rng.integers(0, 3))
    D = int(rng.integers(4, 9)); ell = int(rng.integers(D+1, 30))
    r = check_blocks(n, lam, V, diag, D, ell)
    if r is None: continue
    cnt += 1; bad = max(bad, r)
print("Lemma 2.2 (blocks): %d instances, max of (log|G| - bound) = %.3f (must be <= 0)" % (cnt, bad))

# ---------- Lemma 3.1 : Blaschke lower bound and number of zeros, random polynomials ----------
viol = 0; cnt = 0; mx = -np.inf
for trial in range(3000):
    lam = float(np.exp(rng.uniform(2, 6))); theta = max(math.log(100)/math.log(lam), rng.uniform(.3, 3))
    nz = int(rng.integers(0, 7)); rho = 1.0
    z = []
    for _ in range(nz):
        r = lam**(-rng.uniform(0, 1.5*theta)); z.append(r*np.exp(2j*np.pi*rng.random()))
    z = np.array(z)
    c = np.exp(rng.normal())*np.exp(2j*np.pi*rng.random())
    f = lambda w: c*np.prod(w-z) if nz else c
    sup = max(abs(f(np.exp(1j*t))) for t in np.linspace(0, 2*np.pi, 400))*1.02
    # base point
    w1 = 0
    if abs(f(w1)) == 0: continue
    eta = max(math.log(sup), -math.log(abs(f(w1))))/math.log(lam)
    if eta <= 1e-3: eta = 1e-3
    nin = int(np.sum(np.abs(z) < lam**(-theta/2))) if nz else 0
    if nin > 4*eta/theta+1e-9: viol += 1
    # lower bound |f(w)| >= lam^{-2eta} prod |w-zeta_i|/rho  for |w|<=rho lam^{-theta}
    zi = z[np.abs(z) < lam**(-theta/2)] if nz else np.array([])
    for _ in range(30):
        w = lam**(-theta)*np.sqrt(rng.random())*np.exp(2j*np.pi*rng.random())
        if nz and rng.random() < .5: 
            w0 = z[rng.integers(nz)]*(1+1e-3*rng.normal())
            if abs(w0) <= lam**(-theta): w = w0
        lhs = abs(f(w)); rhs = lam**(-2*eta)*np.prod(np.abs(w-zi)) if nz else lam**(-2*eta)
        cnt += 1
        if lhs < rhs*(1-1e-9): viol += 1
        mx = max(mx, rhs/lhs if lhs > 0 else 0)
print("Lemma 3.1: %d points, violations %d, max rhs/lhs %.3f (<=1)" % (cnt, viol, mx))

# ---------- Lemma 3.2 with explicit constants ----------
viol = 0; cnt = 0
for trial in range(4000):
    r0 = int(rng.integers(1, 5)); deg = r0+int(rng.integers(0, 3))
    co = rng.normal(size=deg+1)+1j*rng.normal(size=deg+1)*rng.integers(0, 2)
    co[:r0] *= 10.0**(-rng.uniform(0, 6, size=r0)) if rng.random() < .7 else 1
    import numpy.polynomial.polynomial as P
    ders = [co]
    for r in range(1, r0+2): ders.append(P.polyder(co, r) if r <= deg else np.array([0.0]))
    cp = max(abs(P.polyval(0, d)) for d in ders[:r0+1])
    xs = np.linspace(-.5, .5, 801); Cp = max(1.0, max(np.max(np.abs(P.polyval(xs, d))) for d in ders))
    vr0 = min(.5, cp/(4*Cp)); vr = vr0*rng.uniform(.1, 1)
    C2 = (2*math.factorial(r0)*(r0+1)**(r0+1)/cp)**(1/r0)
    t = np.linspace(-vr, vr, 4001); ft = np.abs(P.polyval(t, co))
    for de in 10.0**(-rng.uniform(0, 12, size=6)):
        me = np.sum(ft <= de)*(t[1]-t[0]) - 2*(t[1]-t[0])
        cnt += 1
        if me > C2*de**(1/r0)*(1+1e-9): viol += 1
print("Lemma 3.2: %d instances, violations %d" % (cnt, viol))
