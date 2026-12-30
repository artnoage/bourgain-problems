"""t3_explicit: claim (7.5) with the explicit constants of its proof.  usage: t3_explicit.py S0 s1 seconds seed
Following the proof with H=max_W|v-z|, kap=|khat.phit|^2, K1=2 sigma||N||+|phit|^2, rho=beta/(S0|D|), a=max(1,HN):
   len_y >= LB := theta_J * |J| * kap*|D| / ( c0*rho*(4a/c0+K1*H)^2 ),   J = dyadic interval chosen in the proof.
Objective A: minimise len_y/LB               (must stay >= 1).
Objective B: minimise len_y*N^2/theta_eff    (random starts and starts near the analytic worst case |D|~w, r~1, beta minimal);
             compare with the provable constant  c* = (1/2) min(1,1/(2|C|...)) s2^2 w/(c0 (4H/c0+K1H)^2)  and look for a dependence on S0, s1."""
import sys, time
import numpy as np
S0, s1, tmax, seed = float(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
rng = np.random.default_rng(seed)
w, c0, s2, h = .05, .05, .15, 1.
sg = S0 / c0
z = -1j * w
H = np.sqrt(1 + w * w)
Zs = np.array([[.4, -1., .3], [-1., 0., -1.], [.3, -1., -.5]])
ph0 = np.array([1., .7, -.6])
K1 = int(np.ceil(-np.log2(s1))) + 3
ks = np.arange(1, K1)
n = 14


def value(p, dens, sgn, pos):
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
    kk = w * np.outer(k.conj(), k) / abs(D) ** 2
    Xi += 1j * (kk.real + np.linalg.norm(kk.imag, 2) * np.diag([1, 0, 1]))
    if np.linalg.norm(Xi, 2) > 2 * S0:
        return None
    ph = ph0 + np.array([0, p[10], p[11]])
    if abs(kh @ ph) < s2:
        return None
    r = abs(v0 - zo)
    if r < s1 or beta * abs(v0 - z) / (r * abs(D)) < S0 / N:
        return None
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
    iv = np.clip(iv, -1, 1)
    frac = np.zeros(K1 - 1)
    for j in range(K1 - 1):
        LL = 2. ** -j
        aa = np.floor(v0 / LL) * LL
        frac[j] = np.clip(np.minimum(iv[:, 1], aa + LL) - np.maximum(iv[:, 0], aa), 0, None).sum() / LL
    if frac.min() <= 0:
        return None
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
    rho = beta / (S0 * abs(D))
    top = min(h, max(r, rho))
    j = int(np.ceil(-np.log2(top) - 1e-12))          # 2^-j <= top < 2^-j+1
    kap = abs(kh @ pt) ** 2
    KK = 2 * sg * np.linalg.norm(Nn, 2) + np.linalg.norm(pt) ** 2
    assert abs(q) <= 2 * sg and r <= H * N * rho * (1 + 1e-9)
    LB = frac[j] * 2. ** -j * kap * abs(D) / (c0 * rho * (4 * max(1, H * N) / c0 + KK * H) ** 2)
    return ln / LB, ln * N ** 2 / frac.min(), frac.min(), ln, abs(D), r, beta


step = np.array([.1, .6, .6, .6, .3, .5, .3, .3, .3, .2, .02, .02, .2, 0])


def start(worst):
    p = np.array([rng.uniform(-.9, .9), rng.uniform(np.log10(s1), .3), rng.uniform(-13, .5), rng.uniform(-9, 0), rng.uniform(0, 2 * np.pi),
                  rng.choice([0, rng.uniform(0, np.pi)]), *rng.normal(size=3), rng.random(), *rng.uniform(-.05, .05, 2), rng.uniform(0, 1.6), rng.choice([-1, 1])])
    dens = np.full(len(ks), .4 * 10 ** rng.uniform(-3, 0)) if rng.random() < .5 else .4 / (ks + 1.) ** 2
    if worst:
        s = rng.choice([-1, 1])
        p[0], p[13], p[1] = s * rng.uniform(.6, .9), -s, 0
        p[1] = np.log10(abs(p[0]) * rng.uniform(.9, 1.1))
        p[2], p[12] = rng.uniform(-13, -2), rng.uniform(0, .1)
        x = p[0] + p[13] * 10 ** p[1]
        D = abs(z - x)
        p[3] = np.log10(min(1, w / D * abs(p[0] - x) / abs(p[0] - z) * 1.05))
        # direction with |khat.phi| slightly above s2
        t = np.linspace(0, 2 * np.pi, 4001)
        val = np.abs(np.cos(t) + np.sin(t) * (ph0[2] + p[11]))
        p[4], p[5] = t[np.argmin(np.where(val > s2 * 1.01, val, 9))], 0
        dens = np.full(len(ks), .3 * 10 ** rng.uniform(-3, 0))
    return p, dens, rng.choice([-1, 1], len(ks)), rng.random(len(ks))


res = {}
for obj, label in ((0, 'A'), (1, 'B')):
    t0 = time.time()
    best, starts, evals = (np.inf,), 0, 0
    while time.time() - t0 < tmax / 2:
        p, dens, sgn, pos = start(obj == 1 and rng.random() < .5)
        cur = value(p, dens, sgn, pos)
        if cur is None:
            continue
        starts += 1
        for it in range(300):
            p2 = p + rng.normal(size=n) * step * 10 ** rng.uniform(-2, 0) * (rng.random(n) < .4)
            p2[12] = np.clip(p2[12], 0, 1.6)
            p2[9] = np.clip(p2[9], 0, 1)
            p2[10:12] = np.clip(p2[10:12], -.05, .05)
            p2[3] = min(p2[3], 0)
            p2[0] = np.clip(p2[0], -.9, .9)
            p2[1] = min(p2[1], .3)
            p2[2] = min(p2[2], .5)
            new = value(p2, dens, sgn, pos)
            evals += 1
            if new is not None and new[obj] < cur[obj]:
                p, cur = p2, new
        if cur[obj] < best[0]:
            best = (cur[obj], cur, 10 ** p[12])
    res[label] = (best, starts, evals)
KK = np.linalg.norm(np.abs(ph0) + .05) ** 2
cstar = .5 * min(1., w / 2) * s2 ** 2 / (c0 * (4 * H / c0 + KK * H) ** 2)
b = res['A']
print("S0=%.0e s1=%.0e  A: min len/LB = %.2f (%d starts, %d evaluations)" % (S0, s1, b[0][0], b[1], b[2]))
b = res['B']
print("S0=%.0e s1=%.0e  B: min len*N^2/theta_eff = %.2e at N=%.2f |D|=%.3f r=%.2f beta/sigma=%.1e (%d starts, %d evaluations); order of the provable constant %.1e"
      % (S0, s1, b[0][0], b[0][2], b[0][1][4], b[0][1][5], b[0][1][6] / sg, b[1], b[2], cstar))
