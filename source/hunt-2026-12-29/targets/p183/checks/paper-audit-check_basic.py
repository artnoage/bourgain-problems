"""Numerical sanity checks of elementary identities/inequalities in the paper (not proofs)."""
import numpy as np
rng = np.random.default_rng(1)
norm = lambda A: np.linalg.norm(A, 2)

def Av(E, l, v): return np.array([[E - l*v, -1.0], [1.0, 0.0]])
X = np.array([[0, 1.], [0, 0]]); Y = X.T; D = np.diag([1., -1.]); S = X + Y; J = Y - X

def randSL2(maxu=8):
    a, b = rng.uniform(0, 2*np.pi, 2); t = np.exp(rng.uniform(0, maxu)/2)
    R = lambda p: np.array([[np.cos(p), -np.sin(p)], [np.sin(p), np.cos(p)]])
    return R(a) @ np.diag([t, 1/t]) @ R(b)
e = lambda x: np.array([np.cos(x), np.sin(x)])
def act(g, x):
    w = g @ e(x); return np.arctan2(w[1], w[0]) % np.pi
d = lambda x, y: abs(np.sin(x - y))
def xy(g):
    U, s, Vt = np.linalg.svd(g)
    xg = np.arctan2(Vt[1, 1], Vt[1, 0]) % np.pi      # most contracted direction
    yg = np.arctan2(U[1, 0], U[0, 0]) % np.pi
    return xg, yg

# eq:unip, eq:sym
for _ in range(100):
    E, l = rng.uniform(-3, 3), rng.uniform(0, 1)
    Ap, Am = Av(E, l, 1), Av(E, l, -1)
    assert np.allclose(Am @ np.linalg.inv(Ap), np.array([[1, 2*l], [0, 1]]))
    assert np.allclose(np.linalg.inv(Am) @ Ap, np.array([[1, 0], [2*l, 1]]))
    assert np.allclose(np.linalg.inv(Ap), S @ Ap @ S) and np.allclose(Ap.T, D @ Ap @ D)
    assert np.allclose(Av(-E, l, 1), -D @ Av(E, l, -1) @ D)

# Prop coord (a): sup over E in [-2-l,2+l] of ||g A g^-1 - R|| / l^{1/3} and ||g|| l^{1/3}
for l in [1e-2, 1e-3, 1e-4, 1e-6, 1e-8]:
    mx = 0; mg = 0
    Es = np.concatenate([np.linspace(0, 2 + l, 4001), 2 - np.logspace(-12, 0, 2000), 2 + l*np.linspace(-3, 1, 2001),
                         2 - l**(4/3)*np.linspace(0, 5, 2001)])
    for E in Es:
        if E > 2 + l: continue
        c = E/2; kap = max(abs(1 - c*c)**.5, l**(2/3))
        g = kap**-.5*np.array([[1, -c], [0, kap]]); gi = np.linalg.inv(g)
        if 1 - c*c >= l**(4/3): R = np.array([[c, -kap], [kap, c]])
        else: R = np.eye(2)
        for v in (1, -1):
            mx = max(mx, norm(g @ Av(E, l, v) @ gi - R))
        mg = max(mg, norm(g))
    print(f"coord: la={l:.0e}  sup||gAg^-1-R||/la^(1/3) = {mx/l**(1/3):.3f}   sup||g||*la^(1/3) = {mg*l**(1/3):.3f}")

# eq:directions, eq:contr, eq:logder
for _ in range(2000):
    g = randSL2(); xg, yg = xy(g); gi = np.linalg.inv(g)
    xi, yi = xy(gi); xt, yt = xy(g.T)
    if norm(g) < 1.05: continue
    assert d(xi, yg) < 1e-6 and d(yi, xg) < 1e-6 and d(yt, xg + np.pi/2) < 1e-6 and d(xt, yg + np.pi/2) < 1e-6
    x = rng.uniform(0, np.pi); n = norm(g); ge = np.linalg.norm(g @ e(x))
    assert n*d(x, xg) <= ge*(1 + 1e-9) and ge <= n*d(x, xg) + 1/n + 1e-9
    assert d(act(g, x), yg) <= n**-2/max(d(x, xg), 1e-300) + 1e-9

# eq:depthproduct  e^{-u(g h^-1)} <= 10 e^{-u(g)-u(h)} / (delta^2 + e^{-2u(g)} + e^{-2u(h)})
worst = 0
for _ in range(200000):
    g, h = randSL2(rng.uniform(0, 14)), randSL2(rng.uniform(0, 14))
    if rng.random() < .7:   # make z_g and z_h close
        xg, _ = xy(g); xh, _ = xy(h); p = xh - xg + rng.normal()*10**rng.uniform(-6, 0)
        # rotate g on the right so that x_g -> close to x_h : g R(-p)
        R = np.array([[np.cos(p), -np.sin(p)], [np.sin(p), np.cos(p)]]); g = g @ R.T
    P, Q = norm(g)**2, norm(h)**2
    xg, _ = xy(g); xh, _ = xy(h); de = d(xg, xh)
    lhs = norm(g @ np.linalg.inv(h))**-2
    rhs = 1/(P*Q)/(de**2 + P**-2 + Q**-2)
    worst = max(worst, lhs/rhs)
print("depthproduct: sup lhs/(rhs without the factor 10) =", worst, "(paper allows 10)")

# Lemma twostep on random unitaries
worst = 1e9
for _ in range(3000):
    n = rng.integers(2, 5)
    def U(sc):
        H = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); H = H + H.conj().T
        w, V = np.linalg.eigh(H*sc); return V @ np.diag(np.exp(1j*w)) @ V.conj().T
    base = U(1); a = base @ U(10**rng.uniform(-3, 0)); b = base @ U(10**rng.uniform(-3, 0))
    T = (a + b)/2; f = rng.normal(size=n) + 1j*rng.normal(size=n); f /= np.linalg.norm(f)
    h = a @ f; ai = a.conj().T
    De = np.linalg.norm(h - b @ ai @ h) + np.linalg.norm(h - ai @ b @ h)
    gain = 1 - np.linalg.norm(T @ T @ f)**2
    if De > 1e-6: worst = min(worst, gain/De**2)
print("twostep: inf gain/D^2 =", worst, " paper: 1/36 =", 1/36)

# Lemma sublevel
bad = 0
for _ in range(20000):
    a, b, c = rng.normal(size=3)
    if rng.random() < .5:       # near-parabolic elements (double zero)
        th = rng.uniform(0, np.pi); v = e(th); w = np.outer(v, np.array([-v[1], v[0]])) + 10**rng.uniform(-6, 0)*np.array([[a, b], [c, -a]])
    else: w = np.array([[a, b], [c, -a]])
    w = w/norm(w)
    al = (w[1, 0] - w[0, 1])/2; be = np.hypot(w[0, 0], (w[0, 1] + w[1, 0])/2)
    assert abs(al) + be - 1 < 1e-9 and abs(al) + be > 1 - 1e-9
    tau = 10**rng.uniform(-5, 0)
    # measure of {|al + be cos phi| <= tau} in phi in [0,pi]
    lo, hi = (-tau - al)/be, (tau - al)/be
    lo, hi = np.clip([lo, hi], -1, 1); ell = np.arccos(lo) - np.arccos(hi)   # phi-length on [0,pi]; y-length = ell/2
    if ell > 2*np.pi*tau**.5 + 1e-9: bad += 1
print("sublevel violations:", bad)

# vectors: repeated check of p_w formulas
for _ in range(100):
    a, b, c, th = rng.normal(size=4); w = np.array([[a, b], [c, -a]])
    pw = np.linalg.det(np.array([e(th), w @ e(th)]).T)
    assert abs(pw - ((c - b)/2 + (c + b)/2*np.cos(2*th) - a*np.sin(2*th))) < 1e-9
print("all assertions passed")
