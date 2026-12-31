"""Consistency checks (NOT proofs) for the auxiliary facts used in Prop. 4.5 (ii).

(1) splitting lemma: if a_nj = -log rho(z_n,z_j) (symmetric, >= 0), a partition that
    minimises the total inner sum satisfies inner(n) <= outer(n) for every n, hence
    delta(S_i) >= sqrt(delta(S)).  Checked by exhaustive minimisation on small random sets.

(2) the operator a(p) = sum_n (p o kappa_{z_n}^{-1}) F_n:  b a -> id as delta -> 1, where
    F_n is built by Varopoulos' averaging from Nevanlinna-Pick interpolants f_j of the data
    omega^{jn}, ||f_j|| <= M:  F_n = ( N^{-1} sum_j omega^{-jn} f_j )^2, so that
    F_n(z_m) = delta_nm and sum_n |F_n| = N^{-1} sum_j |f_j|^2 <= M^2 on the closed disc.

(3) CONTROL: with F_n = B_n/B_n(z_n) one also has F_n(z_m) = delta_nm, but sum_n |F_n| is
    about N on T, i.e. the hypothesis "sum |F_n| <= M(delta) -> 1" is violated.  The error
    must then NOT tend to 0.  (A first version of this file used only this wrong choice.)
"""
import itertools
import random

import mpmath as mp

mp.mp.dps = 60
random.seed(7)


def bl(w, z):
    return (z - w) / (1 - mp.conj(w) * z)


def rho(z, w):
    return abs(bl(w, z))


def delta(S):
    if len(S) < 2:
        return mp.mpf(1)
    return min(mp.fprod(rho(S[n], S[j]) for j in range(len(S)) if j != n)
               for n in range(len(S)))


def splitting(trials=60):
    worst = mp.inf
    for _ in range(trials):
        N = random.randint(3, 9)
        S = []
        while len(S) < N:
            r = mp.sqrt(mp.mpf(random.random()))
            t = 2 * mp.pi * mp.mpf(random.random())
            S.append(r * mp.expj(t) * mp.mpf('0.999'))
        a = [[mp.mpf(0) if i == j else -mp.log(rho(S[i], S[j])) for j in range(N)] for i in range(N)]
        best = None
        for col in itertools.product((0, 1), repeat=N - 1):
            c = (0,) + col
            inner = mp.fsum(a[i][j] for i in range(N) for j in range(N) if i != j and c[i] == c[j])
            if best is None or inner < best[0]:
                best = (inner, c)
        c = best[1]
        d1 = delta([S[i] for i in range(N) if c[i] == 0])
        d2 = delta([S[i] for i in range(N) if c[i] == 1])
        worst = min(worst, min(d1, d2) / mp.sqrt(delta(S)))
    return worst


def schur_parameters(z, w):
    """Nevanlinna algorithm; returns parameters or None if the data are not strictly solvable."""
    w = list(w)
    g = []
    for k in range(len(z)):
        if abs(w[k]) >= 1:
            return None
        g.append(w[k])
        for i in range(k + 1, len(z)):
            w[i] = (w[i] - g[k]) / (1 - mp.conj(g[k]) * w[i]) / bl(z[k], z[i])
    return g


def evaluate(z, g, x):
    f = mp.mpf(0)
    for k in reversed(range(len(z))):
        t = bl(z[k], x) * f
        f = (g[k] + t) / (1 + mp.conj(g[k]) * t)
    return f


def interpolant(z, w, M):
    g = schur_parameters(z, [v / M for v in w])
    assert g is not None, "M too small"
    return lambda x: M * evaluate(z, g, x)


def error_at_middle(k, z, F):
    """sum over i<=k, l<=2k of |coefficient errors| of V_k(a(z^i) o kappa_{z_m}) - z^i, m = middle."""
    N = len(z)
    m = N // 2
    J = 4 * k + 28
    err = mp.mpf(0)
    pts = [mp.mpf('0.5') * mp.expj(2 * mp.pi * s / J) for s in range(J)]
    xs = [(u + z[m]) / (1 + mp.conj(z[m]) * u) for u in pts]
    Fx = [F(x) for x in xs]
    for i in range(k + 1):
        vals = [mp.fsum(bl(z[n], xs[s]) ** i * Fx[s][n] for n in range(N)) for s in range(J)]
        for l in range(2 * k + 1):
            c = mp.fsum(vals[s] * mp.expj(-2 * mp.pi * s * l / J) for s in range(J)) / J * mp.mpf(2) ** l
            v = mp.mpf(1) if l <= k else 2 - mp.mpf(l) / k
            err += abs(v * (c - (1 if l == i else 0)))
    return err


if __name__ == "__main__":
    print("(1) min of min(delta(S_1),delta(S_2))/sqrt(delta(S)) over 60 random sets:",
          mp.nstr(splitting(), 8), " (lemma: >= 1)")
    k, N = 3, 7
    om = mp.expj(2 * mp.pi / N)
    print("(2),(3): k = 3, z_n = 1 - gap^(n+1), n < 7")
    for gap in ('0.1', '0.01', '0.001', '0.0001', '0.000001', '0.00000001'):
        z = [1 - mp.mpf(gap) ** (n + 1) for n in range(N)]
        d = delta(z)
        M = ((1 + mp.sqrt(1 - d ** 2)) / d) ** 2            # Earl's bound
        fs = [interpolant(z, [om ** (j * n) for n in range(N)], M) for j in range(N)]

        def F_good(x):
            v = [f(x) for f in fs]
            return [(mp.fsum(om ** (-j * n) * v[j] for j in range(N)) / N) ** 2 for n in range(N)]

        def F_bad(x):
            out = []
            for n in range(N):
                num = mp.fprod(bl(z[j], x) for j in range(N) if j != n)
                den = mp.fprod(bl(z[j], z[n]) for j in range(N) if j != n)
                out.append(num / den)
            return out

        inter = max(abs(F_good(z[m])[n] - (1 if n == m else 0)) for n in range(N) for m in range(N))
        supsum = max(mp.fsum(abs(v) for v in F_good(mp.expj(2 * mp.pi * mp.mpf(t) / 97 + mp.mpf('1e-9'))))
                     for t in range(97))
        print(" 1-delta = %-10s Earl M = %-9s M^2 = %-9s max sum|F_n| on 97 pts of T = %-9s interp.err = %-8s"
              " error(good F_n) = %-10s error(control) = %s"
              % (mp.nstr(1 - d, 3), mp.nstr(M, 6), mp.nstr(M ** 2, 6), mp.nstr(supsum, 6), mp.nstr(inter, 2),
                 mp.nstr(error_at_middle(k, z, F_good), 4), mp.nstr(error_at_middle(k, z, F_bad), 4)))
