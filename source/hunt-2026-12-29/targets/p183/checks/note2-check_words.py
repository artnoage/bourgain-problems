"""Numerical sanity check (not part of the proof): balanced commutator words.
X_k, Y_k (k odd), H_k (k even) from u^n = exp(sX n), v^n = exp(s n Y).
Checks  || log Xi_k / (c_k sigma^k) - Xi || <= C k^3 sigma  and  length <= 10 n k^2."""
from mpmath import mp, matrix, mpf, eye, logm, norm, log
from functools import lru_cache

mp.dps = 400

def mul(a, b): return a * b
def inv(a):
    return matrix([[a[1, 1], -a[0, 1]], [-a[1, 0], a[0, 0]]])

def log_near_1(g):
    # log of a matrix close to 1 with determinant 1:  log g = (acosh-type factor) * (g - tr/2)
    t = (g[0, 0] + g[1, 1]) / 2
    z = t - 1                         # small
    # x = log g has x^2 = d*1, tr g/2 = cosh(sqrt d); log g = (sqrt d / sinh sqrt d) (g - t)
    # series:  sqrt d/sinh sqrt d as function of z = cosh(sqrt d)-1
    d = mp.acosh(mp.mpc(t)) ** 2
    r = mp.sqrt(d)
    f = r / mp.sinh(r) if abs(r) > mpf(10) ** (-150) else 1 - d / 6
    f = f.real if hasattr(f, 'real') else f
    return matrix([[f * (g[0, 0] - t), f * g[0, 1]], [f * g[1, 0], f * (g[1, 1] - t)]])

def run(s, n, ks):
    s = mpf(s); sigma = n * s
    X1 = matrix([[1, sigma], [0, 1]]); Y1 = matrix([[1, 0], [sigma, 1]])
    @lru_cache(None)
    def W(kind, k):
        """returns (matrix, coefficient c_k, length)"""
        if k == 1:
            return (X1, 1, n) if kind == 'X' else (Y1, 1, n)
        if k % 2 == 0:
            i = k // 2 if (k // 2) % 2 == 1 else k // 2 - 1
            j = k - i
            a, ca, la = W('X', i); b, cb, lb = W('Y', j); c = ca * cb
        else:
            i, j = (k - 1) // 2, (k + 1) // 2
            if i % 2 == 1: i, j = j, i
            h, ch, lh = W('H', i)
            z, cz, lz = W(kind, j)
            c = 2 * ch * cz
            (a, la, b, lb) = (h, lh, z, lz) if kind == 'X' else (z, lz, h, lh)
        return (a * b * inv(a) * inv(b), c, 2 * (la + lb))
    base = {'X': matrix([[0, 1], [0, 0]]), 'Y': matrix([[0, 0], [1, 0]]), 'H': matrix([[1, 0], [0, -1]])}
    for k in ks:
        for kind in (['H'] if k % 2 == 0 else ['X', 'Y']):
            g, c, L = W(kind, k)
            d = c * sigma ** k
            E = log_near_1(g) / d - base[kind]
            err = max(abs(E[i, j]) for i in range(2) for j in range(2))
            print(f"s={mp.nstr(s,3)} n={n} k={k:3d} {kind} c_k=2^{int(round(float(log(c,2))))} log10 d={mp.nstr(mp.log10(d),6)}"
                  f" rel.err/(k sigma)={mp.nstr(err/(k*sigma),4)} rel.err/(k^3 sigma)={mp.nstr(err/(k**3*sigma),4)} len/(n k^2)={L/(n*k*k):.3f}")

run('1e-6', 30, [1, 2, 3, 4, 5, 6, 7, 8, 9, 13, 16, 21, 33, 34, 35])
run('1e-4', 10, [2, 3, 5, 8, 13, 21, 34, 41, 55])
