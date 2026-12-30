"""Sanity checks (floating point, NOT part of the proof) of the deterministic lemmas and of the
product inequality P(N>=2) <= 2 P(max l_k >= pi/2) P(max l_k^+ >= pi/2)."""
import numpy as np, itertools, math
pi = math.pi
rng = np.random.default_rng(1)

def tau_lift(phi, s):
    """lift of t -> t+s, t = tan(phi); fixes pi/2 + pi Z"""
    # phi = m*pi + r, r in (-pi/2, pi/2]
    m = math.floor((phi + pi/2)/pi)
    r = phi - m*pi
    if abs(abs(r) - pi/2) < 1e-15:
        return phi
    return m*pi + math.atan(math.tan(r) + s)

def A_lift(phi, s):           # s = e - lambda v ;  t -> s - 1/t
    return tau_lift(phi + pi/2, s)

def Ainv_lift(phi, s):        # inverse
    return tau_lift(phi, -s) - pi/2

def H(V, lam):
    n = len(V)
    return np.diag(lam*np.array(V, float)) + np.diag(np.ones(n-1), 1) + np.diag(np.ones(n-1), -1)

def left_phases(V, lam, e, phi0=pi/2):
    out = [phi0]
    for v in V:
        out.append(A_lift(out[-1], e - lam*v))
    return out

def right_phases(V, lam, e, psi=0.0):
    out = [psi]
    for v in reversed(V):
        out.append(Ainv_lift(out[-1], e - lam*v))
    return out[::-1]

def count_points(lo, hi, x):       # number of points of x+pi Z in (lo, hi]
    return math.floor((hi - x)/pi) - math.floor((lo - x)/pi)

bad = 0
for trial in range(4000):
    n = int(rng.integers(1, 15)); lam = float(rng.uniform(0.05, 0.5)) * (1 if rng.random() < .5 else -1)
    V = [int(x) for x in rng.choice([-1, 1], size=n)]
    E1 = float(rng.uniform(-2.6, 2.6)); E2 = E1 + float(10**rng.uniform(-3, 0))
    ev = np.linalg.eigvalsh(H(V, lam))
    cnt = int(np.sum((ev > E1) & (ev <= E2)))
    P1 = left_phases(V, lam, E1); P2 = left_phases(V, lam, E2)
    # eigenvalue count through phases
    c2 = count_points(P1[n], P2[n], 0.0)
    if min(abs(ev-E1).min(), abs(ev-E2).min()) < 1e-9: continue
    if cnt != c2: bad += 1; print("count mismatch", cnt, c2)
    # telescoping with random right boundary condition
    for xi in (0.0, float(rng.uniform(0, pi))):
        full = count_points(P1[n], P2[n], xi)
        x = xi; s = 0
        for j in range(n, 0, -1):
            lo = A_lift(P2[j-1], E1 - lam*V[j-1]); hi = P2[j]
            assert -1e-12 <= hi - lo <= (E2 - E1) + 1e-12
            s += count_points(lo, hi, x)
            x = Ainv_lift(x, E1 - lam*V[j-1])
        if s != full: bad += 1; print("telescoping mismatch", s, full)
    # two eigenvalues => l_k + l_k^+ >= pi
    Q1 = right_phases(V, lam, E1); Q2 = right_phases(V, lam, E2)
    l = [P2[k]-P1[k] for k in range(n+1)]; lp = [Q1[k]-Q2[k] for k in range(n+1)]
    if min(l) < -1e-12 or min(lp) < -1e-12: bad += 1; print("monotonicity")
    if cnt >= 2 and min(a+b for a, b in zip(l, lp)) < pi - 1e-9:
        bad += 1; print("D2 violated")
    # general m
    if cnt >= 1 and min(a+b for a, b in zip(l, lp)) < (cnt-1)*pi - 1e-9:
        bad += 1; print("D2 (m) violated")
    # enlargement lemma
    c1 = pi/2; delta = float(rng.uniform(0.05, 1.5)); C1 = 1 + 19/ math.tan(delta/2)/c1
    m = (E1+E2)/2; h = E2-E1
    L1 = left_phases(V, lam, m-C1*h); L2 = left_phases(V, lam, m+C1*h)
    for k in range(n+1):
        if l[k] >= c1 and L2[k]-L1[k] < pi - delta - 1e-9:
            bad += 1; print("enlargement violated", l[k], L2[k]-L1[k], delta)
print("deterministic checks done, bad =", bad)

# exhaustive check of the product inequality
worst = 0
for n in (6, 9, 11):
    confs = list(itertools.product([-1, 1], repeat=n))
    for trial in range(12 if n < 11 else 5):
        lam = float(rng.uniform(0.1, 0.5)); h = float(10**rng.uniform(-2.5, -0.05))
        a = float(rng.uniform(-2.5, 2.5)); b = a+h
        c2 = 0; ml = 0; mlp = 0
        for V in confs:
            P1 = left_phases(V, lam, a); P2 = left_phases(V, lam, b)
            Q1 = right_phases(V, lam, a); Q2 = right_phases(V, lam, b)
            c2 += (count_points(P1[n], P2[n], 0.0) >= 2)
            ml += (max(P2[k]-P1[k] for k in range(n+1)) >= pi/2)
            mlp += (max(Q1[k]-Q2[k] for k in range(n+1)) >= pi/2)
        N = len(confs)
        lhs = c2/N; rhs = 2*(ml/N)*(mlp/N)
        if rhs > 0: worst = max(worst, lhs/rhs)
        if lhs > rhs + 1e-12: print("PRODUCT INEQUALITY VIOLATED", n, lam, a, h, lhs, rhs)
print("exhaustive product check done, worst ratio lhs/rhs =", worst)
