"""Independent tests for Section 1 of NOTE-GAP-DIMENSION-FOUR.md (written by the auditor, not taken from checks/gap-dimension-four/check_d4.py).
Part 1: exact rational arithmetic (identities).  Part 2: floating point search for violations of inequalities.
Numerical evidence is not proof."""
import random, sys
from fractions import Fraction as Fr
import numpy as np

random.seed(1); rng = np.random.default_rng(1)
d = 4

# ---------------------------------------------------------------- exact part
def fr(): return Fr(random.randint(-9, 9), random.randint(1, 7))
def fvec(n=d):
    while True:
        v = [fr() for _ in range(n)]
        if any(v): return v
def dot(a, b): return sum(x*y for x, y in zip(a, b))
def sub(a, b): return [x-y for x, y in zip(a, b)]
def add(a, b): return [x+y for x, y in zip(a, b)]
def sc(t, a): return [t*x for x in a]
def J(v): return sc(1/dot(v, v), v)
def refl(v, h): return sub(h, sc(2*dot(v, h)/dot(v, v), v))
def V(x): return list(x)+[dot(x, x), Fr(1)]
def D(x, h): return list(h)+[2*dot(x, h), Fr(0)]
O = [Fr(0)]*d+[Fr(1), Fr(0)]
def rank(rows):
    M = [r[:] for r in rows]; r = 0
    if not M: return 0
    for c in range(len(M[0])):
        p = next((i for i in range(r, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]
        for i in range(r+1, len(M)):
            if M[i][c] != 0:
                f = M[i][c]/M[r][c]
                M[i] = [a-f*b for a, b in zip(M[i], M[r])]
        r += 1
        if r == len(M): break
    return r
def same_span(A, B): return rank(A) == rank(B) == rank(A+B)
def sph(y, x, U): return [V(y)]+[D(y, u) for u in U]+[V(x)]
def rot():
    """random rational orthogonal matrix as a product of reflections, returned as function"""
    vs = [fvec() for _ in range(random.randint(1, 4))]
    def f(h):
        for v in vs: h = refl(v, h)
        return h
    return f

bad = 0
for trial in range(300):
    x, y, yp, p, q = (fvec() for _ in range(5))
    if x == y or x == yp or y == yp or x == q or y == q: continue
    lam = Fr(random.randint(1, 9), random.randint(1, 9)); Om = rot()
    g = lambda t: add(p, sc(lam, Om(J(sub(t, q)))))
    for j in (1, 2, 3):
        U = [fvec() for _ in range(j)]
        if rank(U) < j: continue
        S = sph(y, x, U)
        ok = rank(S) == j+2
        # (1.2) first half
        ok &= same_span(S, sph(x, y, [refl(sub(x, y), u) for u in U]))
        # "Hence": R_{gx-gy} o(g,y) U = o(g,x) R_{x-y} U ; in fact as matrices
        gx, gy = g(x), g(y)
        for u in U:
            lhs = refl(sub(gx, gy), Om(refl(sub(y, q), u)))
            rhs = Om(refl(sub(x, q), refl(sub(x, y), u)))
            ok &= lhs == rhs
        # (1.2) second half: gamma~ is determined (up to scalars on each v) by v(t) -> |t-q|^2/lam v(gt); test on six points
        # gamma~ D_y h = |g'(y)|^{-1} D_{gy}(g'(y)h) + multiple of v(gy)
        pts = [fvec() for _ in range(6)]
        if rank([V(t) for t in pts]) == 6 and all(t != q for t in pts):
            # solve for the images of the spanning vectors of S
            import itertools
            def solve(vecs, target):
                n = 6; M = [[vecs[c][r] for c in range(n)]+[target[r]] for r in range(n)]
                for c in range(n):
                    pi = next(i for i in range(c, n) if M[i][c] != 0); M[c], M[pi] = M[pi], M[c]
                    M[c] = [a/M[c][c] for a in M[c]]
                    for i in range(n):
                        if i != c and M[i][c] != 0:
                            f = M[i][c]; M[i] = [a-f*b for a, b in zip(M[i], M[c])]
                return [M[i][n] for i in range(n)]
            basis = [V(t) for t in pts]
            img = [sc(dot(sub(t, q), sub(t, q))/lam, V(g(t))) for t in pts]
            def tilde(w):
                co = solve(basis, w); r = [Fr(0)]*6
                for c, i in zip(co, img): r = add(r, sc(c, i))
                return r
            ok &= same_span([tilde(w) for w in S], sph(gy, gx, [Om(refl(sub(y, q), u)) for u in U]))
        # reflection identity of Lemma 1.2
        z, z2 = J(sub(x, y)), J(sub(yp, y)); e = sub(z, z2)
        for u in U:
            ok &= refl(sub(x, yp), refl(sub(x, y), u)) == refl(sub(yp, y), refl(e, u))
        # (1.5)
        zz, zz2 = dot(z, z), dot(z2, z2)
        lhs = sub(sc(zz, V(x)), sc(zz2, V(yp)))
        rhs = add(sc(zz-zz2, V(y)), D(y, e))
        ok &= lhs == rhs
        # |z-z2| = |x-y'|/(|x-y||y-y'|)
        ok &= dot(e, e)*dot(sub(x, y), sub(x, y))*dot(sub(y, yp), sub(y, yp)) == dot(sub(x, yp), sub(x, yp))
        bad += (not ok)
print("exact identities (1.2), 'Hence', (1.5), reflections: violations =", bad)

# ---------------------------------------------------------------- floating part
def orth(A): return np.linalg.qr(A)[0]
def P(A): return A @ A.T
def dd(A, B): return np.linalg.norm(P(A)-P(B), 2)
def Rm(v): v = v/np.linalg.norm(v); return np.eye(len(v))-2*np.outer(v, v)
def gg(N, N2):
    """the four subspaces of [O, Lemma 4]; top singular vectors, chosen as numpy chooses them"""
    n = N.shape[0]; I = np.eye(n)
    A = (I-P(N)) @ P(N2); B = (I-P(N2)) @ P(N)
    ua, sa, vat = np.linalg.svd(A); ub, sb, vbt = np.linalg.svd(B)
    u2, v2, u1, v1 = ua[:, 0], vat[0], ub[:, 0], vbt[0]
    return [v1+v2, v1-v2, u1+u2, u1-u2]
def distline(e, w):
    n = np.linalg.norm(w)
    if n < 1e-13: return 1.0
    w = w/n; return np.linalg.norm(e-(e @ w)*w)

worst_i = 0; worst_ii = 0; worst_fact = 0
for trial in range(60000):
    n = 4 if trial % 3 else rng.integers(2, 7); l = rng.integers(1, n)
    N = orth(rng.normal(size=(n, l)))
    kind = trial % 5
    e = rng.normal(size=n)
    if kind == 1:   # e nearly in N or nearly orthogonal to N: g small
        t = 10**rng.uniform(-6, 0); w = N @ rng.normal(size=l); v = rng.normal(size=n); v -= N @ (N.T @ v)
        e = w/np.linalg.norm(w)+t*v/np.linalg.norm(v) if rng.random() < .5 else t*w/np.linalg.norm(w)+v/np.linalg.norm(v)
    if kind == 2:   # g=1: a=b
        w = N @ rng.normal(size=l); v = rng.normal(size=n); v -= N @ (N.T @ v); e = w/np.linalg.norm(w)+v/np.linalg.norm(v)
    e /= np.linalg.norm(e)
    N1 = orth(Rm(e) @ N)
    eps0 = 10**rng.uniform(-8, 0)
    N2 = orth(N1+eps0*rng.normal(size=(n, l)))
    eps = dd(N1, N2); g = dd(N, N2)
    a = np.linalg.norm(N.T @ e); b = np.sqrt(max(0, 1-a*a))
    worst_fact = max(worst_fact, abs(dd(N, N1)-2*a*b))
    if g > 1e-12 and eps > 1e-12:
        m = min(distline(e, w) for w in gg(N, N2))
        worst_i = max(worst_i, m*g/(2*eps))
    worst_ii = max(worst_ii, min(a, b)/(g+eps+1e-15))
print("[O, Lemma 4]: |d(N,R_eN)-2ab| <= %.1e; max dist(e,G)*g/(2 eps) = %.4f (must be <=1); max min(a,b)/(g+eps) = %.4f (<= 0.7072)"
      % (worst_fact, worst_i, worst_ii))

def v_(x): return np.concatenate([x, [x @ x, 1.0]])
def D_(x, h): return np.concatenate([h, [2*x @ h, 0.0]])
def S_(y, x, U): return orth(np.column_stack([v_(y)]+[D_(y, U[:, i]) for i in range(U.shape[1])]+[v_(x)]))
def dsub(w, L): return np.linalg.norm(w-L @ (L.T @ w))
def ball():
    while True:
        x = rng.uniform(-1, 1, 4)
        if x @ x <= 1: return x
def two(c1=0.2):
    while True:
        x, y = ball(), ball()
        if np.linalg.norm(x-y) >= c1: return x, y
def perturb(L, eps):
    return orth(L+eps*rng.normal(size=L.shape))
def dirL(L, y, x):
    """dir(L,y) for a subspace L near v(y),v(x): via the construction L° of the text"""
    P1 = L @ L.T; lx, ly = P1 @ v_(x), P1 @ v_(y)
    Q = orth(np.column_stack([lx, ly])); R = L-Q @ (Q.T @ L)
    u, s, _ = np.linalg.svd(R); k = L.shape[1]-2
    L0 = np.column_stack([v_(x), v_(y)]+[u[:, i] for i in range(k)])
    # kernel of B(v(y),.) in span L0, modulo v(y)
    def B(a, b): return a[4]*b[5]+b[4]*a[5]-2*a[:4] @ b[:4]
    cols = []
    for i in range(k):
        w = u[:, i]; w = w-B(v_(y), w)/B(v_(y), v_(x))*v_(x)
        w = w-w[5]*v_(y); cols.append(w[:4])
    return orth(np.column_stack(cols)), orth(L0)

# Lemma 1.1 (a),(b),(c),(d)
mA = mA2 = mU = mC = mD = m13 = 0
for trial in range(40000):
    x, y = two(); j = rng.integers(1, 4); U = orth(rng.normal(size=(4, j)))
    S = S_(y, x, U); h = rng.normal(size=4)
    m13 = max(m13, np.linalg.norm(h-U @ (U.T @ h))/max(dsub(D_(y, h), S), 1e-300))
    eps = 10**rng.uniform(-7, -3)
    L = perturb(S, eps)
    e1 = max(dsub(v_(x), L), dsub(v_(y), L))
    U1, L0 = dirL(L, y, x)
    mA = max(mA, dd(L, L0)/max(e1, 1e-300))
    mU = max(mU, dd(U1, U)/max(dd(L, S), 1e-300))
    Ux, _ = dirL(L, x, y)
    mA2 = max(mA2, dd(Ux, orth(Rm(x-y) @ U1))/max(e1, 1e-300))
print("(1.3): |P h|/dist <= %.1f; (a): d(L,L0)/eps <= %.1f, dir(L,x) vs R dir(L,y): %.1f eps; (b) d(U,U')/d(S,S') <= %.1f" % (m13, mA, mA2, mU))

for trial in range(60000):
    x, y = two(); j = rng.integers(1, 4)
    eps = 10**rng.uniform(-8, -3); sig = 10**rng.uniform(np.log10(eps)+1, 0)
    U = orth(rng.normal(size=(4, j))); u = U @ rng.normal(size=j); u /= np.linalg.norm(u)
    n = rng.normal(size=4); n -= U @ (U.T @ n); n /= np.linalg.norm(n)
    t = np.sqrt(1-sig**2)*u+sig*n
    L = perturb(S_(y, x, t[:, None]), eps); B = perturb(S_(y, x, U), eps)
    e1 = max(dsub(v_(x), L), dsub(v_(y), L), dsub(v_(x), B), dsub(v_(y), B))
    T = L-B @ (B.T @ L); uu, s, vt = np.linalg.svd(T, full_matrices=False)
    f = vt[0]; w = L @ vt[1:].T   # S1 = L cap f^perp
    if sig < 20*e1: continue
    mC = max(mC, max(dsub(v_(x), w), dsub(v_(y), w))*sig/e1)
for trial in range(40000):
    x, y = two(); eps = 10**rng.uniform(-8, -3)
    Q = np.linalg.qr(rng.normal(size=(4, 4)))[0]; al, be = np.arcsin(rng.uniform(0, .5)), np.arcsin(rng.uniform(0, .5))
    U = Q[:, :2]; W = np.column_stack([np.cos(al)*Q[:, 2]+np.sin(al)*Q[:, 0], np.cos(be)*Q[:, 3]+np.sin(be)*Q[:, 1]])
    A = perturb(S_(y, x, U), eps); B = perturb(S_(y, x, W), eps)
    e1 = max(dsub(v_(z), M) for z in (x, y) for M in (A, B))
    T = A-B @ (B.T @ A); uu, s, vt = np.linalg.svd(T, full_matrices=False)
    w = A @ vt[2:].T
    mD = max(mD, max(dsub(v_(x), w), dsub(v_(y), w))/e1)
print("Lemma 1.1(c): dist*sigma/eps <= %.1f (|x-y|>=0.2);  (d): dist/eps <= %.1f" % (mC, mD))

# Lemma 1.2: all three cases
stat = {}
C0needed = 0; C0sphere = 0; C0y = 0
for trial in range(200000):
    l = rng.integers(1, 3)
    x, y = two(); sg = 10**rng.uniform(-3, 0)
    for _ in range(100):
        w = rng.normal(size=4); yp = y+sg*w/np.linalg.norm(w)*rng.uniform(1, 2)
        if np.linalg.norm(yp) <= 1 and np.linalg.norm(x-yp) >= .2: break
    else: continue
    vs = min(np.linalg.norm(y-yp), 1.0)
    eps = min(10**rng.uniform(-10, -1)*vs, vs)
    z = (x-y)/((x-y) @ (x-y)); z2 = (yp-y)/((yp-y) @ (yp-y)); e = z-z2; e /= np.linalg.norm(e)
    k = trial % 4
    N = orth(rng.normal(size=(4, l)))
    if k in (1, 2):       # e close to N or to N^perp with an error around eps^{1/2}
        t = eps**.5*10**rng.uniform(-1.5, 1.5); v = rng.normal(size=4); v -= (v @ e)*e; v /= np.linalg.norm(v)
        e2 = e+t*v; e2 /= np.linalg.norm(e2)
        oth = rng.normal(size=(4, 3)); Q = orth(np.column_stack([e2, oth]))
        N = Q[:, :l] if k == 1 else Q[:, 1:1+l]
    # N' such that d(R_{x-y}N, R_{x-y'}N') <= eps
    T = orth(Rm(x-y) @ N); T2 = orth(T+rng.uniform(0, .5)*eps*rng.normal(size=T.shape))
    ep = max(dd(T, T2), 1e-14)
    if ep > vs: continue
    Np = orth(Rm(x-yp) @ T2)
    N2 = orth(Rm(yp-y) @ Np); g = dd(N, N2)
    scale = ep**.5/vs
    if g >= ep**.5:
        best = 9e9
        for w in gg(N, N2):
            nw = np.linalg.norm(w)
            cols = [v_(y), v_(yp)]+([D_(y, w/nw)] if nw > 1e-9 else [])
            best = min(best, dsub(v_(x), orth(np.column_stack(cols))))
        C0needed = max(C0needed, best/scale); stat['i'] = stat.get('i', 0)+1
    else:
        Nperp = np.linalg.svd(N)[0][:, l:]
        res = []
        for NN in (N, Nperp):
            Sig = S_(y, yp, NN); dist = dsub(v_(x), Sig)
            res.append((dist/scale, NN, Sig))
        res.sort(key=lambda r: r[0]); r = res[0]
        C0needed = max(C0needed, r[0]); stat['ii/iii'] = stat.get('ii/iii', 0)+1
        if r[0]*scale < 1e-2:
            Sx = S_(y, x, r[1]); C0sphere = max(C0sphere, dd(r[2], Sx)/max(scale, 1e-300)); C0y = max(C0y, dsub(v_(yp), Sx)/scale)
print("Lemma 1.2:", stat, " needed C0 = %.1f; d(Sigma,S(y,x;N))/scale <= %.1f; dist(v(y'),S)/scale <= %.1f  (|x-y|,|x-y'|>=0.2)" % (C0needed, C0sphere, C0y))
