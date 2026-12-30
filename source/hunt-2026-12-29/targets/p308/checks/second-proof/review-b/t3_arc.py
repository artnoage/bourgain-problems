"""t3: claim (7.5): len_y >= theta/(K N^2) if y is not inert and |khat.phi|>=s_2.
Free parameters: zeta0=x+i*eta (|x|<=3, eta from 1e-13), beta=|k|^2 from its maximal value ~S0|D|^2/w down to 1e-9 of it,
khat complex unit vector in C^{0,b}, Xi_* with ||Xi_*||<=2S0 and Im Xi_* >= w kbar k^T/|D|^2.
b = indicator of a set which near a point v0 has only mass theta_k 2^-k in each dyadic annulus (sparse at every scale).
len_y is computed EXACTLY (arc length of a Moebius image).  Printed: min over trials of len_y*N^2/theta_eff, for several (S0,s1);
theta_eff = min over dyadic J containing v0, |J|>=s1/2, J in W, of int_J b/|J|.  A K independent of S0,s1 means: no decay of the min."""
import numpy as np
rng = np.random.default_rng(3)
w, h, c0, s2 = .05, 1., .05, .15
Zs = np.array([[.4, -1., .3], [-1., 0., -1.], [.3, -1., -.5]])
ph0 = np.array([1., .7, -.6])


def sparse_set(v0, kmax, dens):
    """union of intervals: in the annulus 2^-k-1<|v-v0|<2^-k one interval of length dens(k)*2^-k; full far away"""
    iv = []
    for k in range(1, kmax):
        L = dens(k) * 2. ** -k
        lo, hi = 2. ** -k / 2, 2. ** -k
        s = rng.choice([-1, 1])
        a = rng.uniform(lo, hi - L) if L < hi - lo else lo
        iv.append((v0 + a, v0 + a + L) if s > 0 else (v0 - a - L, v0 - a))
    d = 2. ** -kmax
    iv.append((v0 - d * dens(kmax), v0 + d * dens(kmax)))
    iv = [(max(a, -1.5), min(b, 1.5)) for a, b in iv]
    return np.array(sorted([(a, b) for a, b in iv if b > a]))


def mass(iv, a, b):
    return np.clip(np.minimum(iv[:, 1], b) - np.maximum(iv[:, 0], a), 0, None).sum()


for S0, s1 in ((1e-2, 1e-6), (1e-4, 1e-8), (1e-6, 1e-10), (1e-8, 1e-12), (1e-4, 1e-14)):
    sg = S0 / c0
    best = 9e9
    arg = None
    cnt = 0
    for t in range(40000):
        N = int(rng.integers(1, 40))
        v0 = rng.uniform(-.9, .9)
        x = v0 + rng.choice([-1, 1]) * 10 ** rng.uniform(np.log10(s1), .3)
        eta = 10 ** rng.uniform(-13, .5)
        zo = x + 1j * eta
        z = -1j * w
        D = z - zo
        kv = rng.normal(size=2) + 1j * rng.normal(size=2) * rng.choice([0, 1])
        kv /= np.linalg.norm(kv)
        khat = np.array([kv[0], 0, kv[1]])
        beta = S0 * abs(D) ** 2 / w * 10 ** rng.uniform(-9, 0)
        k = np.sqrt(beta) * khat
        # Xi_*: real part arbitrary, imaginary part >= w kbar k^T/|D|^2 (use real k for consistency of symmetry if complex: take hermitian part)
        Xi = np.zeros((3, 3), complex)
        Y = rng.normal(size=(2, 2))
        Y = (Y + Y.T) / 2
        Xi[np.ix_([0, 2], [0, 2])] = Y / np.linalg.norm(Y, 2) * S0 * rng.random()
        kk = w * np.outer(k.conj(), k) / abs(D) ** 2
        Xi += 1j * (kk.real + 0 * kk)
        if np.linalg.norm(Xi, 2) > 2 * S0:
            continue
        ph = ph0 + np.array([0, .05, .05]) * rng.uniform(-1, 1, 3)
        if abs(khat @ ph) < s2:
            continue
        # non-inert at v0?
        r = abs(v0 - zo)
        if r < s1 or beta * abs(v0 - z) / (r * abs(D)) < S0 / N:
            continue
        Mm = np.diag(Zs @ ph / ph) - Zs
        X = Mm - Xi
        Nn = np.zeros((3, 3), complex)
        Nn[1:, 1:] = np.linalg.inv(X[1:, 1:])
        XF = Xi @ ph
        pt = ph + Nn @ XF
        q = -1j * sg - ph @ XF - XF @ Nn @ XF
        p = (k @ pt) ** 2
        bb = k @ Nn @ k
        # sparse set around v0
        k1 = int(np.ceil(-np.log2(s1))) + 3
        th = 10 ** rng.uniform(-3, 0)
        mode = rng.integers(3)
        dens = [lambda kk: .4 * th, lambda kk: .4 / (kk + 1) ** 2, lambda kk: .4 * th / (kk + 1)][mode]
        iv = sparse_set(v0, k1, dens)
        # theta_eff
        te = 1.
        for kk_ in range(1, k1 - 1):
            L = 2. ** -kk_
            a = np.floor(v0 / L) * L
            te = min(te, mass(iv, a, a + L) / L)
        if te == 0:
            continue
        # exact arcs
        A1 = q * (D + bb) + p
        vp = (q * (zo * D + bb * z) + p * z) / A1
        R0 = lambda v: (z - v) / ((v - zo) * D)
        vt = 0.377
        gp = sg * abs(p) / (abs(vt - zo) ** 2 * abs(1 - bb * R0(vt)) ** 2 * abs(q - p * R0(vt) / (1 - bb * R0(vt))) ** 2)
        C = gp * abs(vt - vp) ** 2
        ip = abs(vp.imag)
        lo, hi = (iv[:, 0] - vp.real), (iv[:, 1] - vp.real)
        # stable difference of arctan
        ang = np.arctan2((hi - lo) * ip, ip * ip + lo * hi)
        ln = C / ip * np.sum(np.where(ang < 0, ang + np.pi, ang))
        cnt += 1
        val = ln * N ** 2 / te
        if val < best:
            best, arg = val, (N, v0, x - v0, eta, beta / (S0 * abs(D) ** 2 / w), te, ln)
    print("S0=%.0e s1=%.0e: %d cases, min len*N^2/theta_eff = %.3g   at N=%d v0=%.2f x-v0=%.1e eta=%.1e beta/max=%.1e theta=%.1e len=%.1e" % ((S0, s1, cnt, best) + arg), flush=True)
