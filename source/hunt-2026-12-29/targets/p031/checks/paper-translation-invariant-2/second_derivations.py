"""
Tests of the second derivations (evidence only; the integer part of I is exact).
I.   Proposition 7.2: closed sets of moduli, inclusion-exclusion, and the walk with a gap (exact integer/rational arithmetic).
II.  Lemma 2.2: rounding with at most m+1 fractional coordinates, the involution V and the explicit isomorphism
     U = (1-R) V (1-p) : ker P -> l_inf^{N-m} with inverse (1-P) V (1-q).
III. Lemma 5.5(a) in one step: norm of the multiplier chi(j) Phi(j,v)/Phi(j,u), uniformly in v.
"""
import numpy as np, itertools, math, random
from fractions import Fraction as Fr
from math import gcd
rng = np.random.default_rng(7); random.seed(7)
def lcm(a, b): return a*b//gcd(a, b)
# ---------- I
def closure(S, q, B):
    S = set(S)
    while True:
        Q = 1
        for a in S: Q = lcm(Q, q[a])
        add = [b for b in range(len(q)) if b not in S and q[b]//gcd(q[b], Q) < B]
        if not add: return frozenset(S), Q
        S.add(add[0])
cnt = 0
for _ in range(3000):
    n = random.randint(1, 7); B = random.randint(2, 6); base = [random.choice([1, 2, 3, 4, 5, 7, 30, 101]) for _ in range(3)]
    q = [max(1, random.choice(base)*random.choice(base)*random.choice([1, 1, 2, 3, 6, 37])) for _ in range(n)]
    cl = [closure([a], q, B) for a in range(n)]
    for a in range(n): assert cl[a][1] <= B**n*q[a]
    for (S, QS), (T, QT) in itertools.combinations(cl, 2):
        I = S & T; C, QI = closure(I, q, B); assert C == I and QS % QI == 0 and QT % QI == 0       # intersections are closed
    # inclusion-exclusion for the union of a family of closed sets, as an identity of coefficient vectors
    fam = [S for S, _ in cl]; U = frozenset().union(*fam); v = [0]*n
    for r in range(1, len(fam)+1):
        for I in itertools.combinations(fam, r):
            for b in frozenset.intersection(*I): v[b] += (-1)**(r+1)
    assert v == [int(b in U) for b in range(n)]; cnt += 1
print("I: closed sets, bound for Q, inclusion-exclusion:", cnt, "random systems")
def RL(L, lo=Fr(1, 4), hi=Fr(3, 4)):
    """a point xi in (lo,hi) and an exact lower bound delta for its distance from R_L (branch and bound over sums of unit fractions)"""
    def dist(x, l):          # distance of x from R_l, exact:  R_l = union over t of (R_{l-1} +- 1/t), t = inf included
        if l == 0: return abs(x)
        best = dist(x, l-1)
        t = 1
        while True:
            # for t > t0 the point +-1/t is within 1/t of R_{l-1}: distance >= dist(x,l-1) - 1/t
            if dist(x, l-1)-Fr(1, t) >= best or t > 4000: break
            for s in (1, -1): best = min(best, dist(x-Fr(s, t), l-1))
            t += 1
        return best
    return dist
d2 = None
def dist1(x):
    x = Fr(x)
    if x == 0: return Fr(0)
    a = abs(x); best = a
    t = int(1/a) if a <= 1 else 1
    for s in (t, t+1):
        if s >= 1: best = min(best, abs(a-Fr(1, s)))
    return best
def dist2(x, T=400):
    """lower bound for the distance from R_2: terms +-1/t, t <= T exactly, t > T by |1/t| < 1/T"""
    best = dist1(x)
    for t in range(1, T+1):
        for s in (1, -1): best = min(best, dist1(x-Fr(s, t)))
    return min(best, dist1(x)-Fr(1, T))
xi1 = Fr(5, 12); de1 = dist1(xi1); cand = [Fr(a, 1009) for a in range(253, 756)]
xi2 = max(cand, key=lambda x: dist2(x)); de2 = dist2(xi2)
print(f"   gaps: L=1: xi={xi1}, delta={de1}; L=2: xi={xi2}, delta >= {float(de2):.5f}")
# walk: Lambda locally (in every window of length W) a union/difference of <= 2 classes with changing classes; the density avoids xi
def density_walk(L, xi, de, trials=400):
    N = int(max(8*L, (L+1)/de))+1; bad = 0
    for _ in range(trials):
        Q = random.choice([1, 2, 3, 4, 6]); r = random.randrange(Q); ts = [random.choice([1, 2, 3, 5, 9, 50, 10**6]) for _ in range(L)]; eps = [random.choice([1, -1]) for _ in range(L)]
        cls = [(random.randrange(10**7), t*random.choice([1, Q])) for t in ts]
        A = Fr(sum(sum(e for e, (p, q) in zip(eps, cls) if (r+h*Q-p) % q == 0) for h in range(N)), N)
        S = Fr(0)
        for e, (p, q) in zip(eps, cls):
            if (r-p) % gcd(q, Q) == 0: S += Fr(e, q//gcd(q, Q))
        assert abs(A-S) <= Fr(L, N) and abs(A-xi) > Fr(1, N)
    return N
print("   (7.3) and |A - xi| > 1/N, exact: L=1, N =", density_walk(1, xi1, de1), "; L=2, N =", density_walk(2, xi2, de2, 60))
# ---------- II
def linf(A): return np.abs(A).sum(1).max()
worst = 0; nt = 0
for _ in range(120):
    m = int(rng.integers(1, 7)); mu0 = rng.uniform(1.0, 1.6)
    N = int(6*4*m*4+rng.integers(0, 60))
    # Y = range of a block embedding + perturbation; P = J T with T J = 1
    J = np.zeros((N, m)); own = rng.integers(0, m, N); J[np.arange(N), own] = rng.choice([1, -1], N); J[:m] = np.eye(m)
    J = J+.15*rng.normal(size=(N, m))/m; T0 = np.zeros((m, N)); T0[:, :m] = np.eye(m); T0 += rng.normal(size=(m, N))*.3/N
    T = np.linalg.solve(T0@J, T0); P = J@T; s = np.abs(J).sum(1).max(); J1, T1 = J/s, T*s        # T1: Y -> l_inf^m, ||J1|| <= 1
    lamT = 1/min(1.0, 1/ max(1e-9, 1)); Tn = T/np.linalg.norm(T, np.inf)
    # normalise: t = restriction of T to Y; ||T|_Y|| <= 1 after scaling, ||T|_Y^{-1}|| = ||J||*scale
    scale = 1/max(linf(T), 1e-9); t = T*scale; muY = linf(J)/scale; mu = max(linf(P), muY, 1)
    if m > N/(6*mu*mu): continue
    a = np.abs(t); th = 1/(2*mu*mu); x = np.full(N, th)
    while True:                                                   # rounding: keep sum x and all row sums
        fr = np.where((x > 1e-12) & (x < 1-1e-12))[0]
        if len(fr) <= m+1: break
        M = np.vstack([np.ones(len(fr)), a[:, fr]]); h = np.linalg.svd(M)[2][-1]
        up = np.where(h > 1e-14, (1-x[fr])/np.where(h > 1e-14, h, 1), np.where(h < -1e-14, x[fr]/np.where(h < -1e-14, -h, 1), np.inf))
        i = np.argmin(up); x[fr] += up[i]*h; x[fr[i]] = round(x[fr[i]]); x = np.clip(x, 0, 1)
    ones = np.where(x > 1-1e-12)[0]; assert len(ones) >= m and np.all(a@x <= th*linf(t)+1e-8)
    sig = ones[:m]; assert linf(P[:, sig]) <= .5+1e-8
    R = np.zeros((N, N)); R[sig, sig] = 1; Id = np.eye(N); v = R@(Id-P); inv = np.zeros((N, N)); inv[np.ix_(sig, sig)] = np.linalg.inv(v[np.ix_(sig, sig)])
    q = inv@v; p = P@(Id-q); E = np.zeros((N, m)); E[sig, np.arange(m)] = 1
    w = E@t; wi = J/scale@E.T                                     # w: Y -> l_inf^sigma,  wi its inverse
    V = Id-p-q+w@p+wi@q; assert np.abs(V@V-Id).max() < 1e-7
    U = (Id-R)@V@(Id-p)@(Id-P); W = (Id-P)@V@(Id-q)@(Id-R)
    assert np.abs(W@U-(Id-P)).max() < 1e-6 and np.abs(U@W-(Id-R)).max() < 1e-6 and np.abs(U@P).max() < 1e-7
    worst = max(worst, linf(U)*linf(W)); nt += 1
print(f"II: {nt} random projections: the explicit isomorphism ker P -> l_inf^(N-m) is correct; largest constant {worst:.1f}")
# ---------- III
from sec8_basis import tau, omega, logPhi
def smooth(s):                                                    # C^2 cut-off, 1 on [-1,1], 0 outside [-2,2]
    y = np.clip(2-np.abs(s), 0, 1); return y**3*(10-15*y+6*y*y)
mx = 0
for k in (64, 100, 257, 1000, 5000, 40000):
    T = math.pi/2*math.sqrt(k); t0 = .5*math.sqrt(k)*math.asin(min(1, 8/math.sqrt(k)))
    # the text needs omega(u) >= 16; the test also takes omega(u) >= 8
    for tu in np.linspace(t0+1e-9, T/2, 6):
        u = k*math.sin(tu/math.sqrt(k))**2; w = float(omega(u, k)); j = np.arange(max(0, math.ceil(u-2*w)), min(k, math.floor(u+2*w))+1)
        for tv in np.linspace(.01, T-.01, 80):
            if abs(tv-tu) > 9: continue
            vv = k*math.sin(tv/math.sqrt(k))**2; b = smooth((j-u)/w)*np.exp(logPhi(j, vv, k)-logPhi(j, u, k))
            L = 1 << int(math.ceil(math.log2(8*len(j)+64))); mx = max(mx, np.abs(np.fft.fft(b, L)).mean())
print(f"III: norm of the multiplier chi(j) Phi(j,v)/Phi(j,u) <= {mx:.2f} for all tested k, u, v  (so mu^ = 1_Lambda on J_1(u) with ||mu|| <= {mx:.2f} M)")
