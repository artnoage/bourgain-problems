"""Numerical illustration of (7.2): how many sites of Q_L are resonant at energy E, for ONE phase, at the worst energy.

Part 1 (U = 0): all sums E1_a + E2_c with localization centres |a|,|c| <= L; number of sums in a window [E-eps,E+eps]
at E = 0 and the maximum over all E with |E| >= delta.  In (7.2) the window is exp(-gamma M) with L <= exp(M^sigma/4),
that is, smaller than every power of 1/L; here eps = L^-2 / 10 and L^-3.

Part 2 (U = 0 and small U): number of sites of Q_L that are not M-good (same realistic rate as in ldt.py) at the worst
energy found with windows exp(-gam M) in part 1, and at E = 0.
Numerical evidence only.
"""
import sys
import numpy as np
from multiprocessing import Pool
from model import pot, GOLD
from ldt import Jr


def one_particle(lam, th, om, L, pad=40):
    R = L + pad
    n = np.arange(-R, R + 1)
    A = np.diag(2 * lam * np.cos(2 * np.pi * (th + n * om))) + np.diag(np.ones(2 * R), 1) + np.diag(np.ones(2 * R), -1)
    w, v = np.linalg.eigh(A)
    c = (np.abs(v) ** 2 * n[:, None]).sum(0)
    top = n[np.argmax(np.abs(v), 0)]
    keep = np.abs(top) <= L
    return w[keep], top[keep], c[keep]


def window_max(s, eps, delta):
    """max over E with |E|>=delta of #{i: |s_i-E|<=eps}; returns (max, E)"""
    s = np.sort(s)
    best, at = 0, None
    j = np.searchsorted(s, s + 2 * eps, side="right")
    cnt = j - np.arange(len(s))
    E = s + eps
    ok = np.abs(E) >= delta
    k = np.argmax(np.where(ok, cnt, 0))
    return int(cnt[k]), float(E[k])


def sums(lam, th, om, L):
    a, _, _ = one_particle(lam[0], th[0], om, L)
    b, _, _ = one_particle(lam[1], th[1], om, L)
    return (a[:, None] + b[None, :]).ravel()


def bad(a):
    M, lam, th, om, u, E, x = a
    gam = 0.4 * np.log(min(lam))
    U = (lambda X, Y: u * ((X == Y) * 1.0 + 0.5 * (np.abs(X - Y) == 1))) if u else None
    return Jr(M, gam, pot(M, x, om, th, lam, U), E) > np.exp(-2 * gam * M)


CASES = [("th2=th1+1/2", (0.123, 0.623)), ("th1+th2=1/2", (0.123, 0.377)), ("th1=th2", (0.21, 0.21)),
         ("th=(0,0)", (0.0, 0.0)), ("generic", (0.2137, 0.7193))]

def main2():
    om = GOLD
    print("\nPart 2. number of not M-good sites in Q_L; lam=4 (and 4,5), M=12; the window exp(-gam M) = %.1e" % np.exp(-0.4 * np.log(4) * 12))
    M = 12
    pool = Pool(8)
    for lam in ((4.0, 4.0), (4.0, 5.0)):
        for name, th in CASES[:4]:
            eps = np.exp(-0.4 * np.log(min(lam)) * M)
            for tag in ("E=0", "worst |E|>=0.5"):
                out = []
                E = 0.0
                if tag != "E=0":
                    cnt, E = window_max(sums(lam, th, om, 60), eps, 0.5)
                for u in (0.0, 1e-3):
                    sites = [(i, j) for i in range(-60, 61) for j in range(-60, 61)]
                    r = np.array(pool.map(bad, [(M, lam, th, om, u, E, x) for x in sites], chunksize=50))
                    d = np.max(np.abs(np.array(sites)), 1)
                    out.append([int(np.sum(r[d <= L])) for L in (15, 30, 60)])
                print(lam, "%-12s" % name, "%-15s E=%8.4f" % (tag, E), "L=15,30,60:  u=0:", out[0], "  u=0.001:", out[1], flush=True)


if __name__ == "__main__":
    om = GOLD
    if len(sys.argv) > 1 and sys.argv[1] == "2":
        main2()
        sys.exit()
    print("Part 1. number of sums E1_a+E2_c in a window: at E=0 | max over |E|>=0.05 | max over |E|>=0.5 ; compare L^(3/4)")
    for lam in ((1.5, 1.5), (2.0, 2.0), (2.0, 3.0)):
        for name, th in CASES:
            for L in (50, 100, 200, 400):
                s = sums(lam, th, om, L)
                row = []
                for eps in (0.1 * L ** -2.0, L ** -3.0):
                    row.append("%4d |%3d |%3d" % (np.sum(np.abs(s) <= eps), window_max(s, eps, 0.05)[0], window_max(s, eps, 0.5)[0]))
                print(lam, "%-12s" % name, "L=%3d" % L, "  eps=L^-2/10: ", row[0], "   eps=L^-3: ", row[1], "   L^.75=%.0f" % L ** 0.75, flush=True)
    if len(sys.argv) > 1 and sys.argv[1] == "1":
        sys.exit()
    main2()
