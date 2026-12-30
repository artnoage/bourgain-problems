"""
Test C (group (g) of the report): the criterion (G) in cases where the answer for (K) is known.  Floating point, no proof.

For a strictly monotone beta on E = [e0,e1] and S = union of [c_i,d_i):
   P_t = {y in E : beta(y) + t in S},   m_S(z,s) = |P_z  cap  (P_0 + z - s)|.
Intersections are evaluated through the piecewise linear distribution function of a union of intervals (np.interp), so
the values are exact up to rounding.

Cases
  LIN(a):  alpha = a y,  E = [0,1/2]           (K) false (characters e(xi x), e(-a xi x)), so (G) must fail
  EXP   :  alpha = log(1+e^y), E = [0,1/2]     (K) false: e^{x+alpha(y)} - e^{x+y} = e^x, f = e(lam e^u), g = e(-lam e^u)
                                               give T(f,g) = |E| e(lam e^x);  so (G) must fail
  SQ    :  alpha = y^2,  E = [1/4,1/3]         (K) true (Bourgain)
Test sets: S = {u in window : frac(phi(u)/p) < 1/2}, phi(u) = u or e^u.
Output: |{z : |m_S(z,s)-m_S(z,0)| > c|E|}| / |E|, maximised over s in a grid in (0, 2p].
"""
import numpy as np


def periodic_set(p, lo, hi, phi=None, inv=None):
    if phi is None:
        k = np.arange(np.floor(lo / p) - 1, np.ceil(hi / p) + 1)
        c, d = k * p, k * p + p / 2
    else:
        k = np.arange(max(1, np.floor(phi(lo) / p) - 1), np.ceil(phi(hi) / p) + 1)
        c, d = inv(k * p), inv(k * p + p / 2)
    c, d = np.clip(c, lo, hi), np.clip(d, lo, hi)
    keep = d > c
    return c[keep], d[keep]


class Case:
    def __init__(self, name, beta, betainv, e0, e1):
        self.name, self.beta, self.inv, self.e0, self.e1 = name, beta, betainv, e0, e1
        b0, b1 = beta(e0), beta(e1)
        self.bmin, self.bmax = min(b0, b1), max(b0, b1)
        self.dec = b1 < b0

    def P(self, S, t):
        c, d = S
        c, d = np.clip(c - t, self.bmin, self.bmax), np.clip(d - t, self.bmin, self.bmax)
        k = d > c
        c, d = c[k], d[k]
        y1, y2 = self.inv(c), self.inv(d)
        if self.dec:
            y1, y2 = y2[::-1], y1[::-1]
        return y1, y2

    def m(self, S, z, s, P0=None):
        a, b = self.P(S, z)
        if P0 is None:
            P0 = self.P(S, 0.0)
        c, d = P0
        if len(a) == 0 or len(c) == 0:
            return 0.0
        nodes = np.empty(2 * len(a))
        nodes[0::2], nodes[1::2] = a, b
        L = np.cumsum(b - a)
        vals = np.empty(2 * len(a))
        vals[1::2] = L
        vals[0::2] = L - (b - a)
        t = z - s
        return float(np.sum(np.interp(d + t, nodes, vals) - np.interp(c + t, nodes, vals)))


def lin(a, e0=0.0, e1=0.5):
    return Case(f"LIN a={a}", lambda y: (a - 1) * y, lambda u: u / (a - 1), e0, e1)


exp_case = Case("EXP", lambda y: np.log1p(np.exp(-y)), lambda u: -np.log(np.expm1(u)), 0.0, 0.5)
sq = Case("SQ", lambda y: y * y - y, lambda u: 0.5 - np.sqrt(0.25 + u), 0.25, 1 / 3)


def measure(case, S, s, c, nz=1501):
    le = case.e1 - case.e0
    zs = np.linspace(-le - abs(s), le + abs(s), nz)
    zs = zs + (zs[1] - zs[0]) * 0.31830988            # avoid special positions
    P0 = case.P(S, 0.0)
    D = np.array([case.m(S, z, s, P0) - case.m(S, z, 0.0, P0) for z in zs])
    return np.mean(np.abs(D) > c * le) * (zs[-1] - zs[0]) / le, np.max(np.abs(D)) / le


def brute_check(case, S, rng):
    """compare with a direct Riemann sum of the definition"""
    le = case.e1 - case.e0
    N = 400000
    y = case.e0 + (np.arange(N) + 0.5) * le / N
    for _ in range(3):
        z, s = rng.uniform(-le, le), rng.uniform(-0.05, 0.05)
        yp = y - z + s

        def inS(u):
            j = np.searchsorted(S[0], u, side="right") - 1
            return (j >= 0) & (u < S[1][np.maximum(j, 0)])
        val = np.mean(((yp >= case.e0) & (yp < case.e1)) & inS(case.beta(y) + z) & inS(case.beta(yp))) * le
        assert abs(val - case.m(S, z, s)) < 2e-3 * le + 4 * len(S[0]) * le / N, (val, case.m(S, z, s))


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    cases = [lin(2.0), lin(-1.0), lin(0.5), lin(3.0), exp_case, sq]
    for case in cases:
        brute_check(case, periodic_set(0.05, -3.0, 3.0), rng)
    print("direct Riemann sums agree with the interval formula\n")
    c = 0.1
    print(f"c = {c}|E|;  entries: max over s in (0,2p] of |{{z: |m(z,s)-m(z,0)|>c|E|}}| / |E|")
    ps = [0.1, 0.03, 0.01, 0.003, 0.001]
    print("case".ljust(12), "phi".ljust(6), *[f"p={p}".rjust(10) for p in ps])
    for case in cases:
        for nm, phi, inv in (("u", None, None), ("e^u", np.exp, np.log)):
            row = []
            for p in ps:
                S = periodic_set(p, -2.5, 2.5, phi, inv)
                best = 0
                for q in (0.125, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0):
                    best = max(best, measure(case, S, q * p, c, nz=1201 if p > 0.002 else 601)[0])
                row.append(best)
            print(case.name.ljust(12), nm.ljust(6), *[f"{r:10.4f}" for r in row], flush=True)
