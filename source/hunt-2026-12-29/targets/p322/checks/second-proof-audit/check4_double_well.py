"""Supplement S2 of the audit: potential (+)^k (-)^(2L) (+)^k, two eigenvalues at distance ~ exp(-2 kappa L) of E_k."""
import mpmath as mp
mp.mp.dps = 80


def u_end(V, lam, E):
    a, b = mp.mpf(0), mp.mpf(1)
    for v in V:
        a, b = b, (E - lam * v) * b - a
    return a, b     # u_n, u_{n+1}


def root(f, lo, hi):
    fl = f(lo)
    for _ in range(260):
        m = (lo + hi) / 2
        fm = f(m)
        if fl * fm <= 0:
            hi = m
        else:
            lo, fl = m, fm
    return (lo + hi) / 2


for lam, k in ((mp.mpf('0.109'), 200), (mp.mpf('0.12'), 40), (mp.mpf('0.3'), 10), (mp.mpf('1'), 3)):
    # half-line eigenvalue E_k: u_{k+1} = e^{-kappa} u_k with 2 cosh kappa = E + lam; top eigenvalue
    def g(E):
        kap = mp.acosh((E + lam) / 2)
        uk, uk1 = u_end([1] * k, lam, E)
        return uk1 - mp.exp(-kap) * uk
    hi = 2 + lam - mp.mpf(10) ** (-30)
    lo = lam + 2 * mp.cos(mp.pi / (k + 1))       # test function bound; top eigenvalue is above it
    Ek = root(g, lo, hi)
    kap = mp.acosh((Ek + lam) / 2)
    expo = mp.log(2) / kap
    out = []
    for L in (10, 20, 40):
        half = [1] * k + [-1] * L
        fs = []
        for sgn in (1, -1):
            f = lambda E: (lambda t: t[1] - sgn * t[0])(u_end(half, lam, E))
            w = 200 * mp.exp(-2 * kap * L)
            w = min(w, (hi - Ek) / 2, (Ek - lo) / 2)
            assert f(Ek - w) * f(Ek + w) < 0
            fs.append(root(f, Ek - w, Ek + w))
        dist = max(abs(x - Ek) for x in fs)
        out.append((L, mp.nstr(abs(fs[0] - fs[1]), 5), mp.nstr(dist * mp.exp(2 * kap * L), 6)))
    print("lambda=%s k=%d E_k=%s kappa=%s  2/3 log 2=%s  exponent log2/kappa=%s (<3/2: %s)" % (
        mp.nstr(lam, 4), k, mp.nstr(Ek, 10), mp.nstr(kap, 8), mp.nstr(mp.log(2) * 2 / 3, 8), mp.nstr(expo, 7), expo < 1.5))
    print("   (L, |E_even-E_odd|, max|E-E_k| e^{2 kappa L}):", out)
print("2cosh(2/3 log 2) =", mp.nstr(mp.mpf(2) ** (mp.mpf(2) / 3) + mp.mpf(2) ** (-mp.mpf(2) / 3), 12))
