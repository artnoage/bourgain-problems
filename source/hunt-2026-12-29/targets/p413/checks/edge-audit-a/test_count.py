"""Counting test of (28.8)/(28.9): for rational omega'=p/q, fixed t:
   int_0^1 #{eigenvalues s_i(zeta) <= s} d zeta   =  2 (T(-S1) - T(s)),   T = translation number of the lift of X^{(q)}
(both sides are computed independently: left from H_zeta, right from the exact cocycle)."""
import numpy as np
from math import pi
from exact_cocycle import *
rng = np.random.default_rng(1)

def make(v, f, om, lam, etaL):
    return Model(v, None, f, 0, om, etaL / lam ** 2, lam)

def run(name, mod, p, q, t, W=4, J=3, g0lam=None, sgrid=None, nz=4001):
    omp = p / q
    lam = mod.lam
    xs = [t + i * omp for i in range(q)]
    # band functions: eigenvalues for zeta in a grid of [0,1/2]
    # because D is monotone in each band, the band edges are zeta=0,1/2, and inside the band the measure is |zeta(s)-...|
    def eigs(z):
        ev = np.linalg.eigvalsh(H_zeta(mod, t, p, q, z, W))
        s = lam * (ev - lam * mod.f(0))
        return np.sort(s[np.argsort(np.abs(s))[:q]])
    e0, e5 = eigs(0.0), eigs(0.5)
    lo, hi = np.minimum(e0, e5), np.maximum(e0, e5)
    out = []
    ngap = nband = 0
    for s in sgrid:
        Nj = N_rows(mod, s, xs, omp, J, W=W, pad=2)
        u, w, X, it = fixed_point(mod, s, xs, omp, Nj)
        sl = np.array([mod.s_lam(s, x + omp) for x in xs])
        Tnum = translation_number(X, sl, u, w, nper=600)
        P = np.eye(2)
        for i in range(q):
            P = X[i] @ P
        D = np.trace(P)
        # exact value of T from the class of the matrix, branch from Tnum
        if abs(D) < 2:
            z = np.arccos(D / 2) / (2 * pi)
            cand = np.array([k + sg * z for k in range(-2 * q, 2 * q) for sg in (1, -1)])
            nband += 1
        else:
            cand = np.arange(-4 * q, 4 * q) / 2
            ngap += 1
        T = cand[np.argmin(np.abs(cand - Tnum))]
        dist = np.abs(T - Tnum)
        # left side: integrated number of eigenvalues below s, from H_zeta alone
        full = np.sum(hi <= s)
        L = float(full)
        for i in range(q):
            if lo[i] < s < hi[i]:
                # find zeta in (0,1/2) with s_i(zeta)=s by bisection on H_zeta
                a, b = 0.0, 0.5
                fa = eigs(a)[i] - s
                for _ in range(40):
                    c = (a + b) / 2
                    fc = eigs(c)[i] - s
                    if (fc > 0) == (fa > 0): a = c
                    else: b = c
                zc = (a + b) / 2
                L += (2 * zc) if e0[i] < s else (1 - 2 * zc)
        out.append((s, L, T, dist))
    s0, L0, T0, _ = out[0]
    err = max(abs((L - L0) - 2 * (T0 - T)) for s, L, T, d in out)
    mono = all(out[i + 1][2] <= out[i][2] + 1e-9 for i in range(len(out) - 1))
    print("%-34s q=%2d t=%.3f: s-grid %d points (%d in bands, %d in gaps), N(s_max)-N(s_min)=%.4f, T: %.4f -> %.4f, "
          "max |dN - 2(-dT)| = %.1e, T non-increasing: %s, max branch dist %.3f" % (
              name, q, t, len(out), nband, ngap, out[-1][1] - L0, T0, out[-1][2], err, mono, max(o[3] for o in out)))

if __name__ != "__main__":
    run = lambda *a, **k: None
golden = (np.sqrt(5) - 1) / 2
# (1) general v with three harmonics, f(k+1) != f(k-1), eta != 0
v1 = lambda x: 0.31 * np.cos(2 * pi * x) + 0.09 * np.sin(6 * pi * x + 0.4) + 0.04 * np.cos(10 * pi * x + 1.1)
f1 = lambda j: {0: 0.0, 1: -2.7, -1: -3.3, 2: 2.9, -2: -2.4, 3: 3.1}.get(j, 2.6)
grid = np.concatenate([np.linspace(-0.6, 3.2, 60)])
run("general v, eta=.4/lam^2, omega'~om", make(v1, f1, golden, 80., 0.4), 5, 8, 0.2137, sgrid=grid)
run("general v, eta=.4/lam^2, omega'~om", make(v1, f1, golden, 80., 0.4), 8, 13, 0.0541, sgrid=grid)
run("general v, eta=0", make(v1, f1, golden, 80., 0.0), 5, 8, 0.4, sgrid=grid)
# (2) q of the other sign (p>0): spectrum below f(k)
f2 = lambda j: {0: 0.0, 1: 2.7, -1: 3.3}.get(j, 2.6)
run("general v, p of other sign", make(v1, f2, golden, 80., 0.4), 5, 8, 0.2137, sgrid=-grid[::-1])
# (3) cosine with f = u lam delta_0, u=2.5, omega' away from omega
v3 = lambda x: np.cos(2 * pi * x)
f3 = lambda j: 2.5 if j == 0 else 0.0
run("cos, u=2.5, om=golden", make(v3, f3, golden, 80., 0.0), 5, 8, 0.11, sgrid=np.linspace(-0.5, 9.0, 60))
run("cos, u=2.5, eta=-.1/lam^2, om=.47", make(v3, f3, 0.47421, 80., -0.1), 9, 19, 0.11, sgrid=np.linspace(-1.5, 12.0, 50))
# (4) d_+ and d_- with opposite signs: f(k) between f(k+1) and f(k-1), p changes sign? (28.1) forbids zeros of d_+-, q != 0
f4 = lambda j: {0: 0.0, 1: 2.7, -1: -3.6}.get(j, 2.6)
run("f(k-1)<f(k)<f(k+1)", make(v1, f4, golden, 80., 0.2), 5, 8, 0.2137, sgrid=np.linspace(-0.9, 0.9, 60))
