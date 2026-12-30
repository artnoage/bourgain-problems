"""
Attack on Lemma 11.

Part A.  Constants in part (2): d = 1, chains with 3..41 sites, matrices E with ||E-1||_rho = e_* exactly, phases of
         E and q chosen adversarially (aligned), B extremal for (T), l arbitrary.  Checks
             |d_j - 1| <= 3 e_*,  |d_m| <= 1.5 (1+|m-j|)^{M/2}|E_mj|,  sum_m |d_m - delta_mj| <= 5 e_*,
             |sum_m l'_m d_m| >= (3/4) b_0 |l_j|.
Part B.  Part (1): |q'_x - q_x| <= C tau_x a_x^{-1/2} with C independent of the number of sites.
Part C.  Uniformity in N of  R_j = |saturation of U_N along v_j| / |U_N|  (second derivation: fibres in the dependent
         variable v_j = B_jj |u_j|^2).  R_j = E[ |hull| / |fibre(u) cap U_N| ] by Monte Carlo.
"""
import numpy as np

rng = np.random.default_rng(12345)


def rho(dist, gam, M):
    return np.exp(gam * dist / 2) * (1 + dist) ** (M / 2)


def make_E(n, gam, M, estar, mode, rng):
    x = np.arange(n) - n // 2
    D = np.abs(x[:, None] - x[None, :]).astype(float)
    R = rho(D, gam, M)
    if mode == "exp":
        X = np.exp(-gam * D) * np.exp(2j * np.pi * rng.random((n, n)))
    elif mode == "heavy":
        X = 1 / R * np.exp(2j * np.pi * rng.random((n, n)))
    elif mode == "sparse":
        X = np.where(rng.random((n, n)) < 0.2, 1 / R, 0) * np.exp(2j * np.pi * rng.random((n, n)))
    nr = max((R * abs(X)).sum(0).max(), (R * abs(X)).sum(1).max())
    X *= estar / max(nr, 1e-300)
    return x, D, R, X


def make_B(n, b0, bs, rng, D):
    # |B_jj| in {b0, bs} with random signs, off-diagonal part with row sums <= b0/8 (tight)
    dg = np.where(rng.random(n) < 0.7, b0, bs) * np.where(rng.random(n) < 0.5, 1, -1)
    O = rng.choice([-1, 1], (n, n)) * np.exp(-0.7 * D)
    O = (O + O.T) / 2
    np.fill_diagonal(O, 0)
    O *= (b0 / 8) / max(abs(O).sum(1).max(), 1e-300)
    return np.diag(dg) + O


worst = dict(dj=0, dm=0, ds=0, low=9e9)
for trial in range(6000):
    n = int(rng.integers(2, 25))
    d_ = 1
    M = float(rng.uniform(0.5, 12))
    gam = float(rng.uniform(0.05, 1))
    b0 = float(rng.uniform(0.05, 1))
    bs = float(rng.uniform(1, 6))
    es = b0 / (100 * bs)
    x, D, R, X = make_E(n, gam, M, es, rng.choice(["exp", "heavy", "sparse"]), rng)
    a = np.maximum(1, abs(x)).astype(float) ** (-M)
    jj = int(rng.integers(0, n))
    q = np.sqrt(a) * np.sqrt(rng.choice([0.5, 1.0, 0.75], n)) * np.exp(2j * np.pi * rng.random(n))
    q[jj] = np.sqrt(a[jj] * 0.5) * np.exp(2j * np.pi * rng.random())
    if trial % 2:
        # adversarial phases: all contributions to d_m aligned
        mod = abs(X)
        X = mod * np.exp(1j * (np.angle(q)[:, None] - np.angle(q)[None, :])) * rng.choice([-1, 1], (n, n))
    E = np.eye(n) + X
    u = E @ q
    s = abs(q[jj]) ** 2
    dd = (np.conj(u) * E[:, jj] * q[jj]).real / s
    B = make_B(n, b0, bs, rng, D)
    l = rng.integers(-3, 4, n)
    L = int(max(abs(l).max(), 1))
    l[jj] = L * rng.choice([-1, 1])
    if trial % 4 == 1:                      # adversarial l: opposite to the diagonal, aligned with d_m
        l = np.sign(-l[jj] * np.sign(B[jj, jj]) * np.sign(B[:, jj]) + 0.0).astype(int) * L
        l[jj] = L
    lp = B @ l
    dl = np.eye(n)[jj]
    worst["dj"] = max(worst["dj"], abs(dd[jj] - 1) / es)
    off = [m for m in range(n) if m != jj]
    den = (1 + D[off, jj]) ** (M / 2) * abs(E[off, jj])
    ok = den > 0
    if ok.any():
        worst["dm"] = max(worst["dm"], (abs(dd[off])[ok] / den[ok]).max())
    worst["ds"] = max(worst["ds"], abs(dd - dl).sum() / es)
    worst["low"] = min(worst["low"], abs(lp @ dd) / (b0 * L))
print("A: max |d_j-1|/e_* = %.3f (claimed <= 3);  max |d_m|/((1+|m-j|)^{M/2}|E_mj|) = %.3f (<= 1.5);"
      "  max sum|d_m-delta|/e_* = %.3f (<= 5);  min |sum l'd|/(b_0|l_j|) = %.4f (>= 0.75)"
      % (worst["dj"], worst["dm"], worst["ds"], worst["low"]))

# ---------------------------------------------------------------- Part B
print("B: max over x of |q'_x-q_x| / (tau_x a_x^{-1/2}) for |u'_j-u_j| = tau_j a_j^{-1/2}, phases aligned")
for n in (5, 11, 21, 41, 81, 161):
    best = 0
    for M, ns in ((5.0, 1.4), (2.0, 2.0), (12.0, 1.2)):
        gam, es, k2 = 0.5, 0.01, 0.02
        for mode in ("exp", "heavy"):
            x, D, R, X = make_E(n, gam, M, es, mode, rng)
            a = 1e-2 * np.maximum(1, abs(x)).astype(float) ** (-M)
            tau = a ** (ns - k2)
            Ei = np.linalg.inv(np.eye(n) + X)
            best = max(best, ((abs(Ei) @ (tau / np.sqrt(a))) / (tau / np.sqrt(a))).max())
    print("   sites %4d : %.4f" % (n, best))

# ---------------------------------------------------------------- Part C
def fibre(q, Ei_j, uj, a):
    """set of t with (1+t) in the hull and |q_x + t uj Ei_xj|^2 in [a_x/2,a_x] for all x; returns measure in (1+t)^2|uj|^2"""
    r0 = abs(uj)
    lo, hi = np.sqrt(0.48 * a["j"]) / r0 - 1, np.sqrt(1.03 * a["j"]) / r0 - 1
    b = uj * Ei_j
    av = a["all"]
    A2, B1, C0 = abs(b) ** 2, (np.conj(q) * b).real, abs(q) ** 2
    pts = [lo, hi]
    for lev in (0.5, 1.0):
        cc = C0 - lev * av
        disc = B1 ** 2 - A2 * cc
        good = (disc > 0) & (A2 > 0)
        sq = np.sqrt(disc[good])
        pts += list((-B1[good] + sq) / A2[good]) + list((-B1[good] - sq) / A2[good])
    pts = np.array(sorted(p for p in pts if lo <= p <= hi))
    mid = 0.5 * (pts[1:] + pts[:-1])
    val = abs(q[None, :] + mid[:, None] * b[None, :]) ** 2
    ins = ((val >= 0.5 * av - 0) & (val <= av)).all(1)
    seg = ((1 + pts[1:]) ** 2 - (1 + pts[:-1]) ** 2) * r0 ** 2
    return seg[ins].sum(), ((1 + hi) ** 2 - (1 + lo) ** 2) * r0 ** 2


print("C: R_j = E[|hull|/|fibre|] (the product case would give 0.55/0.5 = 1.1), max over j in {center, 1, edge}")
for n in (3, 5, 9, 17, 33, 65):
    out = []
    for mode in ("exp", "heavy"):
        M, gam, es = 5.0, 0.5, 0.01
        x, D, R, X = make_E(n, gam, M, es, mode, rng)
        E = np.eye(n) + X
        Ei = np.linalg.inv(E)
        a = np.maximum(1, abs(x)).astype(float) ** (-M)
        for jj in {n // 2, n // 2 + 1, n - 1}:
            ns = 1500
            rat = np.empty(ns)
            for i in range(ns):
                q = np.sqrt(a * (0.5 + 0.5 * rng.random(n))) * np.exp(2j * np.pi * rng.random(n))
                u = E @ q
                f, h = fibre(q, Ei[:, jj], u[jj], dict(j=a[jj], all=a))
                rat[i] = h / f
            out.append((rat.mean(), rat.std() / ns ** 0.5))
    b = max(out)
    print("   sites %3d : max R_j = %.4f +- %.4f" % (n, b[0], b[1]))
