"""Numerical checks (evidence only, not proof).

A. Two-constants inequality used in the auditor's second derivation of (7.5) and of the
   end of the base lemma:
     Q holomorphic in |y|<r, |Q|<=M0 there, |Q|<=m on a compact K in [-r/(4L), r/(4L)]
     =>  |Q(y)| <= M0*(m/M0)^{log L/log(8r/|K|)}   for |y|<=r/(4L).
   Q runs through random polynomials (zeros random, partly on K, partly Leja points of K).

B. Lemma 9.2: det(f_i(t_j)) = O(rho^{w_iota(n0)}), exponent estimated from two scales with
   high precision arithmetic, iota=1,2.
"""
import random, math
import numpy as np
import mpmath as mp

random.seed(5); np.random.seed(5)

def leja(points, n):
    pts = [points[np.argmax(np.abs(points))]]
    logd = np.log(np.abs(points - pts[0]) + 1e-300)
    for _ in range(n - 1):
        i = int(np.argmax(logd)); pts.append(points[i])
        logd = logd + np.log(np.abs(points - points[i]) + 1e-300)
    return np.array(pts)

worst = -1e9; cnt = 0
for trial in range(4000):
    r = 1.0
    L = math.exp(random.uniform(0.7, 5))          # lambda (or lambda^{c_0})
    half = r / (4 * L)
    # K: union of a few intervals in [-half, half]
    k = random.randint(1, 4)
    ends = np.sort(np.random.uniform(-half, half, 2 * k))
    if random.random() < .3:                       # very short K
        c = random.uniform(-half, half) * .9; w = half * 10 ** random.uniform(-6, -1)
        ends = np.array([c - w / 2, c + w / 2]); k = 1
    lens = ends[1::2] - ends[0::2]
    meas = lens.sum()
    if meas <= 0: continue
    gridK = np.concatenate([np.linspace(ends[2 * i], ends[2 * i + 1], 400) for i in range(k)])
    n = random.randint(1, 25)
    mode = random.randint(0, 2)
    if mode == 0: z = leja(gridK, n)
    elif mode == 1: z = np.random.choice(gridK, n)
    else: z = (np.random.uniform(-1, 1, n) + 1j * np.random.uniform(-1, 1, n)) * half * 3
    logQ = lambda y: np.sum(np.log(np.abs(y[:, None] - z[None, :]) + 1e-300), axis=1)
    circ = r * np.exp(2j * np.pi * np.arange(2000) / 2000)
    logM0 = logQ(circ).max()
    logm = logQ(gridK.astype(complex)).max()
    # y in |y|<=half : maximum on the circle (max. principle)
    test = half * np.exp(2j * np.pi * np.arange(720) / 720)
    lhs = logQ(test).max()
    rhs = logM0 + math.log(L) / math.log(8 * r / meas) * (logm - logM0)
    worst = max(worst, lhs - rhs); cnt += 1
print("A: instances", cnt, " max(log|Q| - bound) =", worst, " (must be <= 0)")

# B
mp.mp.dps = 400
def monos(iota, n0):
    out = []
    deg = 0
    while len(out) < n0:
        if iota == 1: new = [(deg,)]
        else: new = [(i, deg - i) for i in range(deg + 1)]
        for a in new:
            if len(out) < n0: out.append(a)
        deg += 1
    return out
def w(iota, n0): return sum(sum(a) for a in monos(iota, n0))

def functions(iota, n0):
    fs = []
    for i in range(n0):
        a = [mp.mpf(random.uniform(-2, 2)) for _ in range(iota)]
        b = mp.mpf(random.uniform(0, 6)); c = mp.mpf(random.uniform(-1, 1))
        fs.append((a, b, c))
    def ev(f, t):
        a, b, c = f
        s = sum(a[k] * t[k] for k in range(iota))
        return mp.sin(s + b) + c * mp.exp(s * s / 3)
    return fs, ev

for iota, n0list in ((1, (3, 5, 8)), (2, (3, 6, 10))):
    for n0 in n0list:
        fs, ev = functions(iota, n0)
        base = [[mp.mpf(random.uniform(0, 1)) for _ in range(iota)] for _ in range(n0)]
        vals = []
        for e in (20, 24):
            rho = mp.mpf(10) ** (-e)
            M = mp.matrix(n0, n0)
            for i in range(n0):
                for j in range(n0):
                    M[i, j] = ev(fs[i], [rho * x for x in base[j]])
            vals.append(mp.log10(abs(mp.det(M))))
        slope = (vals[0] - vals[1]) / 4
        print("B: iota", iota, "n0", n0, "exponent measured", mp.nstr(slope, 8), " w =", w(iota, n0))
