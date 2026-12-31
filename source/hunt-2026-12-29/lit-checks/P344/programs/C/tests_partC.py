# Tests for Sections 3.2.4, 3.2.5, 3.3 of arXiv:2612.48329v1.  Tests 1 and 2 are exact (rational arithmetic); 3-6 are numerical, no proof.
from fractions import Fraction as Fr
import random, numpy as np
random.seed(7); rng = np.random.default_rng(7)

def rnd(lo, hi, den=997):                       # rational number strictly between lo and hi
    k = random.randint(1, den - 1)
    return lo + (hi - lo) * Fr(k, den)

# ---------------------------------------------------------------- 1. exponents
cnt = 0
for _ in range(20000):
    d = random.randint(2, 9)
    top = min(Fr(2), 1 + Fr(2, d))
    a = rnd(Fr(1), top); q = random.choice([a, rnd(Fr(1), a)])
    A = rnd(a, min(top, a / (2 - a)))
    # beta_*, u  (3.2.5)
    beta_s = min(Fr(1), 1 / (d * (a - 1))); u = max(Fr(2), 2 * a * d / (d + 1))
    assert 1 / u == beta_s / 2 + (1 - beta_s) / (2 * a)
    assert 2 * a / ((d + 1) * u) <= Fr(1, d)
    assert 2 * beta_s > 1
    # Lemma 2.4 with r factors: total power of Z_i, and Hoelder exponents in E_i and in z
    for r in (2, d + 1):
        g = (q - 1) / (r - 1)
        assert 0 <= g <= 1 and r * g + 1 - g == q
        assert g * r / a + (1 - g) / a + (a - q) / a == 1
        assert g + r * (1 - g) / r == 1
    # (13)
    th = a * (A - a) / (2 * A * (a - 1))
    e1, e2, e3 = a / (2 * A), Fr(1, 2) - th / a, th
    assert min(e1, e2, e3) > 0 and e1 + e2 + e3 == 1
    assert 2 * A * e1 == a and 2 * a * e2 + 2 * e3 == a and -(A - a) * e1 + (a - 1) * e3 == 0
    # (32): |F_j|^{2a} = (|F_j|^{2A}/T_j^{A-a})^{a/A} (T_j^a)^{1-a/A}
    assert 2 * A * (a / A) == 2 * a and -(A - a) * a / A + a * (1 - a / A) == 0
    # (35): |UV|^a = prod (|U|^{2A}/T_U^{A-a})^{b/2} [ |UV| (T_U T_V)^{(a-1)/2} ]^{1-b}
    b = (a - 1) / (A - 1)
    assert 0 < b < 1 and 2 * A * b / 2 + (1 - b) == a and -(A - a) * b / 2 + (a - 1) * (1 - b) / 2 == 0
    # (20) into (35): K^b (D0^{q-1} K^{2-q})^{1-b} = K (D0/K)^{(q-1)(1-b)}
    assert b + (2 - q) * (1 - b) == 1 - (q - 1) * (1 - b)
    # 3.3.3: 8 a eta < alpha eta0 (q-1)(1-b) makes the mixed integral o(K)
    alpha = rnd(Fr(0), 2 * a - q); eta0 = rnd(Fr(0), Fr(1)); eta = rnd(Fr(0), alpha * eta0 * (q - 1) * (1 - b) / (8 * a))
    assert 2 * a * eta - alpha * eta0 * (q - 1) * (1 - b) / 4 < 0
    cnt += 1
print('1. exponent identities: %d random rational tuples (d,a,q,A), all exact identities hold' % cnt)
for d in range(2, 10):                          # at the end point 2 beta_* = 1
    assert 2 * min(Fr(1), 1 / (d * (1 + Fr(2, d) - 1))) == 1
print('   at a = 1+2/d: 2 beta_* = 1 for d=2..9 (the deduction of Lemma 3.3 stops there)')

# ---------------------------------------------------------------- 2. scales
for jst in (3, 10, 37):
    for d in (2, 3, 5):
        for Cd in (1, 5, 20):
            D = d * jst + Cd; k = 4 * D; logr = k
            for i in range(12):
                assert k == (3 * 2 ** i + 1) * D and k <= logr <= 2 * k
                k1 = 2 * k - D; logr1 = 2 * k
                assert logr1 == k1 + D
                k, logr = k1, logr1
print('2. k_i=(3*2^i+1)D, 2^{k_i}<=r_i<=2^{2k_i}, r_{i+1}=2^{k_{i+1}+D}: exact')

# ---------------------------------------------------------------- 3. Lemma 2.4 (19), discrete, constant 1
worst = 0
for _ in range(3000):
    d = rng.integers(2, 6); a = rng.uniform(1.01, min(2, 1 + 2 / d)); q = rng.uniform(1.001, a); r = int(rng.choice([2, d + 1]))
    nz = 40; na = 6
    e = [rng.exponential(size=na) for _ in range(r)]                               # measures E_i
    G = [np.exp(rng.normal(size=(na, nz)) * 3) for _ in range(r)]
    w = [np.exp(rng.normal(size=(na, nz)) * 3) for _ in range(r)]
    W = np.max([e[i] @ w[i] for i in range(r)], axis=0)
    Z = [(G[i] ** (2 * a) / w[i] ** (a - q)) ** (1 / r) for i in range(r)]
    K = max((e[i] @ Z[i] ** r).sum() for i in range(r)); g = (q - 1) / (r - 1)
    L = (np.prod([(e[i] @ G[i] ** 2) ** (a / r) for i in range(r)], axis=0) / W ** (a - q)).sum()
    R = K ** (1 - g) * np.prod([e[i] @ Z[i] for i in range(r)], axis=0).sum() ** g
    worst = max(worst, L / R)
print('3. Lemma 2.4: max LHS/RHS over 3000 random discrete examples: %.4f (must be <= 1)' % worst)

# ---------------------------------------------------------------- 4. selection step in Prop. 3.6
worst = np.inf
for _ in range(20000):
    a = rng.uniform(1.05, 2); n = rng.integers(2, 60)
    m = np.exp(rng.normal(size=n) * rng.uniform(0, 6)); m /= m.sum()
    T = np.exp(rng.normal(size=n) * rng.uniform(0, 6)) * m ** rng.uniform(0, 1.2)
    Ts = T.sum(); L0 = (m ** (1 - a) * T ** a).sum() / Ts ** a
    I = rng.random(n) < rng.uniform(.05, 1)
    if not I.any(): continue
    sig = T[I].sum() / Ts
    G = I & (T >= sig * m * Ts / 2)
    worst = min(worst, m[G].sum() / ((sig / 2) ** (a / (a - 1)) * L0 ** (-1 / (a - 1))))
print('4. selection: min of mu(G(B)) / ((sigma/2)^{a/(a-1)} L0^{-1/(a-1)}) = %.3f (must be >= 1)' % worst)

# ---------------------------------------------------------------- 5. determinant and inverse of the matrix B
for d in (2, 3, 4):
    wd = np.inf; wi = 0
    for _ in range(20000):
        s = 2. ** (-rng.uniform(0, 8)); V = [rng.uniform(-1, 1, d)]
        while len(V) < d + 1:
            # new point at distance >= s (often close to s) from the affine span of the old ones
            base = V[0]; M = np.array([v - base for v in V[1:]]).T if len(V) > 1 else np.zeros((d, 0))
            Q = np.linalg.qr(M)[0] if M.shape[1] else np.zeros((d, 0))
            x = rng.normal(size=d); x -= Q @ (Q.T @ x); x /= np.linalg.norm(x)
            p = base + Q @ rng.uniform(-1, 1, Q.shape[1]) + x * s * (1 + rng.exponential() * (rng.random() < .5))
            V.append(p)
        B = np.vstack([-np.array(V).T, np.ones(d + 1)])
        wd = min(wd, abs(np.linalg.det(B)) / s ** d); wi = max(wi, np.linalg.norm(np.linalg.inv(B), 2) * s ** d / np.linalg.norm(B, 2) ** d)
    print('5. d=%d: min |det B|/s^d = %.3f (>=1), max ||B^-1|| s^d/||B||^d = %.3f' % (d, wd, wi))

# ---------------------------------------------------------------- 6. ball inflation (34) in the tube model, d=2 (R^3), r=1
# F_omega(B.) is modelled by sum of c * 1_tube (radius 1, direction v_omega near e_i, length rho); one ball of radius rho, periodised box
def ratio(rho, a, nom, ntub, npts=60000, conc=False):
    d = 2; u = max(2, 2 * a * d / (d + 1)); L = rho
    y = rng.uniform(-L, L, (npts, 3)); val = np.ones(npts); rhs = 1.
    if conc:                                       # tubes concentrated near the centre: sample the centre more densely
        R0 = rng.uniform(0, 1, npts) ** (1.) ; y = y * (R0[:, None])
        # density of y: product structure is lost, so use importance weights from radial variable
    wgt = np.ones(npts)
    if conc:
        nrm = np.max(np.abs(y), axis=1) / L        # P(|y|_inf <= t) = int_0^1 min(1,(t/R))^3 dR
        t = np.clip(nrm, 1e-9, 1)
        dens = 1.5 * (t ** 2 - 0) * (1 / t ** 2 - 1) / 1.        # derivative of t + t^3(1/t^2-1)/2 = 1.5 t - .5 t^3
        dens = 1.5 - 1.5 * t ** 2                  # d/dt(1.5 t - .5 t^3)
        wgt = 3 * t ** 2 / np.maximum(dens, 1e-12)
    for i in range(3):
        lhs_i = np.zeros(npts); r_i = 0.
        for _ in range(nom):
            v = rng.normal(size=3) * .02; v[i] = 1.
            c = np.exp(rng.normal(size=ntub)); p = rng.uniform(-L, L, (ntub, 3)) * (0.02 if conc else 1.)
            H = np.zeros(npts)
            for k in range(ntub):
                z = y - p[k]; z = z - np.outer(z[:, i], v)
                H += c[k] * (np.abs(np.delete(z, i, axis=1)).max(axis=1) <= 1.)
            lhs_i += H ** (2 / u)
            A = c.sum() * 4 * 2 * L / (2 * L) ** 3      # mean over the ball (upper bound for the mass of the tubes)
            r_i += A ** (2 / u)
        val *= lhs_i ** (a / 3); rhs *= r_i ** (a / 3)
    return np.mean(val * wgt) / rhs
for a in (1.3, 1.6, 1.9):
    out = []
    for rho in (4, 8, 16, 32, 64):
        gen = max(ratio(rho, a, 6, 5) for _ in range(6)); bush = max(ratio(rho, a, 4, 2, npts=300000, conc=True) for _ in range(4))
        out.append('%d: %.2f/%.2f' % (rho, gen, bush))
    print('6. a=%.1f, max LHS/RHS of (34) for rho/r = ' % a, ', '.join(out), ' (random tubes / tubes near the centre)')
