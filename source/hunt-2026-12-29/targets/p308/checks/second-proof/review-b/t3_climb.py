"""t3_climb: claim (7.5) again, now minimising len_y*N^2/theta_eff by hill climbing (t3_arc.py only samples at random).
usage: t3_climb.py S0 s1 seconds seed.   Same exact arc length formula and same constraints as t3_arc.py:
||Xi_*||<=2S0, Im Xi_* >= w kbar k^T/|D|^2, |khat.phi|>=s2, r>=s1, y not inert at v0."""
import sys, time
import numpy as np
S0, s1, tmax, seed = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
rng = np.random.default_rng(seed)
w, c0, s2 = .05, .05, .15
sg = S0 / c0
z = -1j * w
Zs = np.array([[.4, -1., .3], [-1., 0., -1.], [.3, -1., -.5]])
ph0 = np.array([1., .7, -.6])
K1 = int(np.ceil(-np.log2(s1))) + 3
ks = np.arange(1, K1)


def value(p, dens, sgn, pos):
    """p = (v0, sign*log10|x-v0|, log10 eta, log10 beta/betamax, angle, phase, y11, y12, y22, scale, dphi_e, dphi_b, log10 N)"""
    v0 = p[0]
    N = 10 ** p[12]
    x = v0 + p[13] * 10 ** p[1]
    zo = x + 1j * 10 ** p[2]
    D = z - zo
    beta = S0 * abs(D) ** 2 / w * 10 ** p[3]
    kh = np.array([np.cos(p[4]), 0, np.sin(p[4]) * np.exp(1j * p[5])])
    k = np.sqrt(beta) * kh
    Y = np.array([[p[6], p[7]], [p[7], p[8]]])
    Xi = np.zeros((3, 3), complex)
    Xi[np.ix_([0, 2], [0, 2])] = Y / max(np.linalg.norm(Y, 2), 1e-9) * S0 * p[9]
    # smallest real symmetric majorant used: real part of the rank one form plus its imaginary part's norm on the support
    kk = w * np.outer(k.conj(), k) / abs(D) ** 2
    pad = np.linalg.norm(kk.imag, 2)
    Xi += 1j * (kk.real + pad * np.diag([1, 0, 1]))
    if np.linalg.norm(Xi, 2) > 2 * S0:
        return np.inf, None
    ph = ph0 + np.array([0, p[10], p[11]])
    if abs(kh @ ph) < s2:
        return np.inf, None
    r = abs(v0 - zo)
    if r < s1 or beta * abs(v0 - z) / (r * abs(D)) < S0 / N:
        return np.inf, None
    X = np.diag(Zs @ ph / ph) - Zs - Xi
    Nn = np.zeros((3, 3), complex)
    Nn[1:, 1:] = np.linalg.inv(X[1:, 1:])
    XF = Xi @ ph
    pt = ph + Nn @ XF
    q = -1j * sg - ph @ XF - XF @ Nn @ XF
    pp = (k @ pt) ** 2
    bb = k @ Nn @ k
    L = 2. ** -ks
    a = v0 + np.where(sgn > 0, L / 2 + pos * (L / 2 - dens * L), -L / 2 - pos * (L / 2 - dens * L) - dens * L)
    iv = np.stack([a, a + dens * L], 1)
    d = 2. ** -K1
    iv = np.vstack([iv, [v0 - d * dens[-1], v0 + d * dens[-1]]])
    te = 1.
    for kk_ in range(1, K1 - 1):
        LL = 2. ** -kk_
        aa = np.floor(v0 / LL) * LL
        te = min(te, np.clip(np.minimum(iv[:, 1], aa + LL) - np.maximum(iv[:, 0], aa), 0, None).sum() / LL)
    if te <= 0:
        return np.inf, None
    A1 = q * (D + bb) + pp
    vp = (q * (zo * D + bb * z) + pp * z) / A1
    R0 = lambda v: (z - v) / ((v - zo) * D)
    vt = .377
    gp = sg * abs(pp) / (abs(vt - zo) ** 2 * abs(1 - bb * R0(vt)) ** 2 * abs(q - pp * R0(vt) / (1 - bb * R0(vt))) ** 2)
    C = gp * abs(vt - vp) ** 2
    ip = abs(vp.imag)
    lo, hi = iv[:, 0] - vp.real, iv[:, 1] - vp.real
    ang = np.arctan2((hi - lo) * ip, ip * ip + lo * hi)
    ln = C / ip * np.sum(np.where(ang < 0, ang + np.pi, ang))
    return ln * N ** 2 / te, (te, ln)


t0 = time.time()
best = (np.inf, None)
starts = evals = 0
step = np.array([.1, .6, .6, .6, .3, .5, .3, .3, .3, .2, .02, .02, .2, 0])
while time.time() - t0 < tmax:
    p = np.array([rng.uniform(-.9, .9), rng.uniform(np.log10(s1), .3), rng.uniform(-13, .5), rng.uniform(-9, 0), rng.uniform(0, 2 * np.pi),
                  rng.choice([0, rng.uniform(0, np.pi)]), *rng.normal(size=3), rng.random(), *rng.uniform(-.05, .05, 2), rng.uniform(0, 1.6), rng.choice([-1, 1])])
    dens = np.full(len(ks), .4 * 10 ** rng.uniform(-3, 0)) if rng.random() < .5 else .4 / (ks + 1.) ** 2
    sgn, pos = rng.choice([-1, 1], len(ks)), rng.random(len(ks))
    cur, info = value(p, dens, sgn, pos)
    if not np.isfinite(cur):
        continue
    starts += 1
    for it in range(400):
        p2 = p + rng.normal(size=14) * step * 10 ** rng.uniform(-2, 0) * (rng.random(14) < .4)
        p2[12] = np.clip(p2[12], 0, 1.6)
        p2[9] = np.clip(p2[9], 0, 1)
        p2[10:12] = np.clip(p2[10:12], -.05, .05)
        p2[3] = min(p2[3], 0)
        p2[0] = np.clip(p2[0], -.9, .9)
        p2[1] = min(p2[1], .3)
        p2[2] = min(p2[2], .5)
        new, i2 = value(p2, dens, sgn, pos)
        evals += 1
        if new < cur:
            p, cur, info = p2, new, i2
    if cur < best[0]:
        best = (cur, p, info)
print("S0=%.0e s1=%.0e: %d starts, %d evaluations, min len*N^2/theta_eff = %.4f  (N=%.1f log10|x-v0|=%.1f log10 eta=%.1f log10 beta/max=%.1f theta=%.1e len=%.1e)"
      % (S0, s1, starts, evals, best[0], 10 ** best[1][12], best[1][1], best[1][2], best[1][3], best[2][0], best[2][1]))
