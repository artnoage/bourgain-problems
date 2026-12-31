"""[N, 6.4-6.5] for r = n-1 with the direction balls D_+/D_- of (7.1) of NOTE-BEYOND-THE-ENERGY-EXPONENT-3.md.

For random systems of rank n-1 (constant b) and a pair of points with z'-z = R d0, |d0 -+ e_n| <= b/8,
build P = R U Gamma, B_new, v_new and check (S1)-(S3), and measure
   b_low  = min of x^T B_new x / |x|^2 on v_new^perp ,   b_up = max.
120 digits, R down to 1e-20, C_k down to 1e-15.
"""
import mpmath as mp
import random

mp.mp.dps = 120
rnd = random.Random(5)


def U(a, b):
    return mp.mpf(rnd.uniform(a, b))


def dot(a, b):
    return mp.fsum(x * y for x, y in zip(a, b))


def norm(a):
    return mp.sqrt(dot(a, a))


def mv(M, v):
    n = len(v)
    return [mp.fsum(M[i, j] * v[j] for j in range(n)) for i in range(n)]


def gram_schmidt(vs):
    out = []
    for v in vs:
        w = list(v)
        for _ in range(2):
            for q in out:
                c = dot(q, w)
                w = [a - c * b for a, b in zip(w, q)]
        nn = norm(w)
        if nn > mp.mpf(10) ** (-30):
            out.append([a / nn for a in w])
    return out


def unit(n, j):
    return [mp.mpf(1) if k == j else mp.mpf(0) for k in range(n)]


def random_B(n, v, b):
    """symmetric, B v = 0, B e_n = e_n, eigenvalues on span(e_1..e_{n-1}) cap v^perp in [b, 1/b]"""
    basis = gram_schmidt([v, unit(n, n - 1)] + [[mp.mpf(rnd.gauss(0, 1)) for _ in range(n)] for _ in range(n)])
    basis = basis[2:n]
    B = mp.zeros(n)
    B[n - 1, n - 1] = 1
    for q in basis:
        lam = b if rnd.random() < 0.4 else (1 / b if rnd.random() < 0.5 else mp.mpf(10) ** U(float(mp.log10(b)), -float(mp.log10(b))))
        for i in range(n):
            for j in range(n):
                B[i, j] += lam * q[i] * q[j]
    return B


worst = {}


def run(n, b, kap, R):
    r = n - 1
    C = [mp.mpf(10) ** U(-15, 0) if rnd.random() < 0.5 else mp.mpf(1) for _ in range(r)]
    ones = rnd.sample(range(r), 2)
    for o in ones:
        C[o] = mp.mpf(1)
    i = rnd.choice([k for k in range(r) if C[k] == 1])
    v = C + [mp.mpf(0)]
    B = random_B(n, v, b)
    assert norm(mv(B, v)) < mp.mpf(10) ** (-100)

    def lab(size):
        x = [mp.mpf(rnd.gauss(0, 1)) for _ in range(n)]
        t = dot(x, v) / dot(v, v)
        x = [a - t * c for a, c in zip(x, v)]
        m = norm(x)
        fac = size * U(0, 1) / m          # one factor for the whole vector, so that x stays orthogonal to v
        return [a * fac for a in x]

    g = [lab(2 * kap) for _ in range(r)]
    # direction d0 = sign*(e_n + x), |x| <= b/8, with (e_i + 2 g_i + R B d0).d0 = 0 (w = w' = 0, C_i = 1)
    sign = rnd.choice([1, -1])
    while True:
        x = [mp.mpf(rnd.gauss(0, 1)) for _ in range(n)]
        m = norm(x)
        x = [a / m * (b / 8) * U(0.5, 1) for a in x]
        d0 = [sign * (a + c) for a, c in zip(x, unit(n, n - 1))]
        for _ in range(60):      # fixed point for the i-th component
            Bd = mv(B, d0)
            f = dot([a + 2 * gg + R * bb for a, gg, bb in zip(unit(n, i), g[i], Bd)], d0)
            d0[i] -= f
        if norm([a - sign * c for a, c in zip(d0, unit(n, n - 1))]) <= b / 8:
            break
    N0 = mp.eye(n)
    for k in range(r):
        for j in range(n):
            N0[k, j] = (1 if j == k else 0) + 2 * C[k] * g[k][j]
    Dg = mp.eye(n)
    Dg[i, i] = R
    Uc = N0 ** -1 * Dg
    Bp = Uc.T * B * Uc
    # H_{r+1} = e_i + 2 U^T B d0 ; r+1 = n so Z_0 = 0
    t = mv(Uc.T, mv(B, d0))
    Hlast = [(1 if j == i else 0) + 2 * t[j] for j in range(n)]
    Hm = mp.eye(n)
    for j in range(n):
        Hm[n - 1, j] = Hlast[j]
    Gam = Hm ** -1            # H_iota' . gamma_iota = delta
    P = R * Uc * Gam
    Bnew = Gam.T * Bp * Gam
    vnew = [C[k] * R if k != i else mp.mpf(1) for k in range(r)] + [mp.mpf(1)]
    k0 = norm(mv(Bnew, vnew))
    s3 = max(abs(dot(mv(P.T, lab(kap)), vnew)) / R ** 2 for _ in range(3))
    pv = norm([a - R ** 2 * c for a, c in zip(mv(P, vnew), v)]) / R ** 2
    ev = mp.eigsy(Bnew, eigvals_only=True)
    ev = sorted(ev[j] for j in range(n))
    key = (n, float(b))
    lo, up, e1, e2, e3, gn = worst.get(key, (mp.inf, 0, 0, 0, 0, 0))
    gn2 = max(mp.fsum(Gam[a, c] ** 2 for a in range(n) for c in range(n)), mp.fsum((Hm[a, c]) ** 2 for a in range(n) for c in range(n)))
    worst[key] = (min(lo, ev[1]), max(up, ev[-1]), max(e1, k0), max(e2, s3), max(e3, pv), max(gn, mp.sqrt(gn2)))
    return ev


for n in (4, 5, 6):
    for b in (mp.mpf(1), mp.mpf("0.3"), mp.mpf("0.05")):
        for trial in range(60):
            R = mp.mpf(10) ** U(-20, -3)
            run(n, b, mp.mpf("0.001") * b, R)
        lo, up, e1, e2, e3, gn = worst[(n, float(b))]
        print("n=%d b=%.2f : b_low=%.4g  b_up=%.4g  |B_new v_new|=%.1e  |P^T a . v_new|/R^2 (a perp v)=%.1e  |P v_new/R^2 - v|=%.1e  max(|Gamma|,|Gamma^-1|)=%.3g"
              % (n, b, lo, up, e1, e2, e3, gn))
# dependence on R: fixed b, separate R ranges
print()
for lgR in (-2.5, -5, -10, -20):
    worst.clear()
    for trial in range(60):
        run(4, mp.mpf("0.3"), mp.mpf("0.0003"), mp.mpf(10) ** mp.mpf(lgR))
    lo, up, *_ = worst[(4, 0.3)]
    print("n=4 b=0.3 R=1e%g: b_low=%.4g b_up=%.4g" % (lgR, lo, up))
