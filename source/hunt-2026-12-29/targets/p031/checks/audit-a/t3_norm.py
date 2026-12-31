"""Numerical test of (4.1), Lemma 8 and Lemma 9.
||phi||_* (truncated to test polynomials of degree <= N in each variable) computed by convex optimisation:
   sup { Re sum phi(k) ghat(k) : g analytic polynomial, |g| <= 1 on a grid }.
A grid of 6N points per variable: sup norm on T^D <= (1/cos(pi/12))^D * grid norm for degree <= N in each variable (after
centring the spectrum), so value*cos(pi/12)^D <= ||phi||_*.
For a 'free' monotone chain a_1..a_m in T={phi>=alpha} (no alternating sum with s>=3 in S) the text says ||phi||_* >= alpha sqrt(m/e)."""
import numpy as np, itertools, math, random, sys
random.seed(3); np.random.seed(3)

def normstar(phi, N, D, over=None, dirs=24):
    """LP version: Re(e^{-i t_j} g(x)) <= 1 for 'dirs' directions; polygon factor cos(pi/dirs)."""
    from scipy.optimize import linprog
    if over is None:
        over = 6 if D == 1 else 4
    L = over * N
    ks = list(itertools.product(range(N + 1), repeat=D))
    x = 2 * np.pi * np.arange(L) / L
    idx = list(itertools.product(range(L), repeat=D))
    half = [q for q in idx if q <= tuple((-a) % L for a in q)]
    pts = np.array([[x[a] for a in q] for q in half])
    E = np.exp(1j * pts @ np.array(ks).T)
    ph = np.array([phi.get(k, 0.0) for k in ks], float)
    A = np.vstack([(np.exp(-2j * np.pi * j / dirs) * E).real for j in range(dirs)])
    r = linprog(-ph, A_ub=A, b_ub=np.ones(A.shape[0]), bounds=(None, None), method="highs-ipm")
    assert r.status == 0, r.message
    v = -r.fun
    return v, v * math.cos(math.pi / dirs) * math.cos(math.pi / (2 * over)) ** D

def altsums_free(chain, S):
    """True if no alternating sum with odd s>=3 of the chain (in the given order) is in S; dynamic programming over positions"""
    D = len(chain[0])
    # states: (parity, sign state, count>=2?) keep sets of partial sums; 'cnt' saturates at 2
    f = {}   # (inside?, cnt) -> set of vectors;  outside: sum so far with even number of terms
    out = {0: {tuple([0] * D)}, 2: set()}
    ins = {1: set(), 3: set()}
    for a in chain:
        add = lambda v: tuple(x + y for x, y in zip(v, a))
        sub = lambda v: tuple(x - y for x, y in zip(v, a))
        ni1 = {add(v) for v in out[0]}
        ni3 = {add(v) for v in out[2]}
        no2 = {sub(v) for v in ins[1]} | {sub(v) for v in ins[3]}
        if ni3 & S:
            return False
        ins[1] |= ni1; ins[3] |= ni3; out[2] |= no2
    return True

def monotone(chain):
    D = len(chain[0])
    for i in range(D):
        c = [a[i] for a in chain]
        if not (all(x <= y for x, y in zip(c, c[1:])) or all(x >= y for x, y in zip(c, c[1:]))):
            return False
    return True

def greedy_free(T, S, D, tries=400):
    best = []
    T = list(T)
    for _ in range(tries):
        random.shuffle(T)
        if D == 1:
            dirs = [(1,)]
        else:
            dirs = [(1,) + d for d in itertools.product((1, -1), repeat=D - 1)]
        for d in dirs:
            ch = []
            for a in T:
                new = sorted(ch + [a], key=lambda v: tuple(d[i] * v[i] for i in range(D)))
                if monotone(new) and altsums_free(new, S):
                    ch = new
            if len(ch) > len(best):
                best = ch
    return best

def test(name, phi, N, D, alpha):
    S = {k for k, v in phi.items() if v != 0}
    T = {k for k, v in phi.items() if v >= alpha}
    ch = greedy_free(T, S, D, tries=60)
    m = len(ch)
    val, low = normstar(phi, N, D)
    # value given by the test function of Lemma 8 on this chain
    c = 1 / math.sqrt(m)
    tst = c * sum(phi[a] for a in ch) / (1 + c * c) ** (m / 2)
    print(f"{name:34s} D={D} N={N:3d} |S|={len(S):3d} |T|={len(T):3d} free chain m={m:2d}  lemma: {tst:6.3f} (>= alpha sqrt(m/e)={alpha*math.sqrt(m/math.e):6.3f})  computed ||phi||_*: grid {val:6.3f}, certified-type {low:6.3f}  {'ok' if tst <= val + 1e-6 else 'VIOLATION'}")
    return val

one = lambda A: {k: 1.0 for k in A}
# D=1
test("interval 0..20", one([(j,) for j in range(21)]), 40, 1, 1)
test("lacunary 2^j", one([(2 ** j,) for j in range(7)]), 64, 1, 1)
test("powers 3^j-ish", one([(x,) for x in (1, 3, 9, 27, 60)]), 60, 1, 1)
for r in range(3):
    A = random.sample(range(61), 12)
    test(f"random 12 of 0..60 #{r}", one([(a,) for a in A]), 60, 1, 1)
vp = {(j,): min(1.0, max(0.0, 2 - j / 16)) for j in range(33) if 2 - j / 16 > 0}
test("de la Vallee Poussin", vp, 48, 1, 0.5)
fejer = {(20 + j,): 1 - abs(j) / 12 for j in range(-11, 12)}
test("Fejer bump at 20", fejer, 48, 1, 0.5)
mix = dict(fejer); mix[(3,)] = -0.7; mix[(1,)] = -0.9; mix[(45,)] = 0.8
test("bump + negative values", mix, 48, 1, 0.5)
# D=2
test("line k1+k2=8", one([(j, 8 - j) for j in range(9)]), 10, 2, 1)
test("full square 0..4", one(list(itertools.product(range(5), repeat=2))), 10, 2, 1)
test("hyperbolic cross 9", one([(a, b) for a in range(10) for b in range(10) if (a + 1) * (b + 1) <= 10]), 10, 2, 1)
for r in range(3):
    A = random.sample(list(itertools.product(range(11), repeat=2)), 12)
    test(f"random 12 of 11x11 #{r}", one(A), 10, 2, 1)
test("antidiag lacunary", one([(1, 10), (2, 5), (4, 3), (8, 1), (10, 0)]), 10, 2, 1)
