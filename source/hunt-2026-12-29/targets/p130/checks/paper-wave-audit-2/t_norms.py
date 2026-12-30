"""Numerical tests of Lemma 4.1, Lemma 4.2(b), Lemma 4.3 with random nonnegative polynomials (floats).
Letters: index a in 0..2N-1, a<N : (a,+), a>=N : (a-N,-).   [a] = (a mod N)+1.
"""
import itertools, math, random
import numpy as np

random.seed(3)


def pder(p, idx):
    r = {}
    for k, v in p.items():
        if k[idx] > 0:
            l = list(k); l[idx] -= 1
            r[tuple(l)] = r.get(tuple(l), 0) + v * k[idx]
    return r


def pmul(p, q):
    r = {}
    for k, v in p.items():
        for l, w in q.items():
            m = tuple(a + b for a, b in zip(k, l))
            r[m] = r.get(m, 0) + v * w
    return r


def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        r[k] = r.get(k, 0) + v * s
    return r


def bracket_plus(A, B, N):
    r = {}
    for j in range(N):
        r = padd(r, pmul(pder(A, j), pder(B, N + j)))
        r = padd(r, pmul(pder(A, N + j), pder(B, j)))
    return r


def fourier(p, A, N):
    """Fourier coefficients of polynomial at z_0(theta): coefficient of e^{-ik theta}"""
    out = {}
    for e, v in p.items():
        k = tuple(e[j] - e[N + j] for j in range(N))
        a = v
        for j in range(N):
            a *= A[j] ** (e[j] + e[N + j])
        out[k] = out.get(k, 0) + a
    return out


def entries(p, A, N, maxp):
    """h_{p,k} = 1/p! sup_{a's} sum_b [b] B[b;a..]_k   (rho = 1)"""
    res = {}
    # derivative tree
    level = {(): p}
    for q in range(maxp + 1):
        for alist, poly in level.items():
            tot = {}
            for b in range(2 * N):
                w = (b % N) + 1
                for k, v in fourier(pder(poly, b), A, N).items():
                    tot[k] = tot.get(k, 0) + w * v
            for k, v in tot.items():
                key = (q, k)
                v = v / math.factorial(q)
                if v > res.get(key, 0):
                    res[key] = v
        new = {}
        for alist, poly in level.items():
            last = alist[-1] if alist else 0
            for a in range(last, 2 * N):
                d = pder(poly, a)
                if d:
                    new[alist + (a,)] = d
        level = new
        if not level:
            break
    return res


def qn(ent, rho, s, xi, N):
    t = 0
    for (p, k), v in ent.items():
        w = 1.0
        for j in range(N):
            w *= xi[j] ** (-s * abs(k[j]))
        t += w * (rho ** (p - 1) * v) ** s
    return t


def basis_poly(N, A, nterms, maxk, maxm):
    """random nonnegative combination of U_k J^m , expressed in monomials (may have negative monomial coefs)"""
    out = {}
    for _ in range(nterms):
        k = [random.randint(-maxk, maxk) for _ in range(N)]
        m = [0] * N
        for _ in range(random.randint(0, maxm)):
            m[random.randrange(N)] += 1
        if not any(k) and not any(m):
            continue
        e = [0] * (2 * N)
        for j in range(N):
            if k[j] > 0: e[j] = k[j]
            if k[j] < 0: e[N + j] = -k[j]
        p = {tuple(e): math.exp(random.uniform(-6, 3))}
        for j in range(N):
            for _ in range(m[j]):
                x = [0] * (2 * N); x[j] = 1; x[N + j] = 1
                p = pmul(p, {tuple(x): 1.0, tuple([0] * 2 * N): -A[j] ** 2})
        out = padd(out, p)
    return out


def clean(ent):
    # rounding: tiny negative/positive noise from cancellation
    mx = max(ent.values()) if ent else 1
    return {k: v for k, v in ent.items() if v > 1e-11 * mx}


worst = 0
for trial in range(400):
    N = random.choice([1, 2, 2, 3])
    A = [math.exp(random.uniform(-4, 0)) for _ in range(N)]
    s = random.choice([0.01, 0.005, 0.1, 0.3, 1.0])
    xi = [math.exp(random.uniform(-5, 0)) for _ in range(N)]
    f = basis_poly(N, A, random.randint(1, 4), 2, 2)
    g = basis_poly(N, A, random.randint(1, 4), 2, 2)
    if not f or not g:
        continue
    b = bracket_plus(f, g, N)
    rho = math.exp(random.uniform(-3, 1))
    rp = rho * random.uniform(0.05, 0.95)
    ef, eg, eb = clean(entries(f, A, N, 9)), clean(entries(g, A, N, 9)), clean(entries(b, A, N, 12))
    lhs = qn(eb, rp, s, xi, N)
    rhs = 2 * (rho ** 2 / (rp * (rho - rp))) ** s * qn(ef, rho, s, xi, N) * qn(eg, rho, s, xi, N)
    worst = max(worst, lhs / rhs)
    assert lhs <= rhs * (1 + 1e-9), (lhs, rhs)
print("Lemma 4.2(b): max ratio lhs/rhs over random trials", worst)

# Lemma 4.1(d): |X_G(zeta)|_1 <= rho f^{1/s} on T_rho ; ||DX||_{0->1} <= f^{1/s} on T_{rho/2}; here complex coefs
worst1 = worst2 = 0
for trial in range(300):
    N = random.choice([1, 2, 3])
    A = [math.exp(random.uniform(-3, 0)) for _ in range(N)]
    s = random.choice([0.05, 0.3, 1.0])
    # series with complex coefficients in basis, and its majorant
    terms = []
    for _ in range(random.randint(1, 5)):
        k = [random.randint(-2, 2) for _ in range(N)]
        m = [random.randint(0, 1) for _ in range(N)]
        if not any(k) and not any(m):
            continue
        terms.append((k, m, complex(random.gauss(0, 1), random.gauss(0, 1))))
    if not terms:
        continue
    def build(maj):
        out = {}
        for k, m, co in terms:
            e = [0] * (2 * N)
            for j in range(N):
                if k[j] > 0: e[j] = k[j]
                if k[j] < 0: e[N + j] = -k[j]
            p = {tuple(e): abs(co) if maj else co}
            for j in range(N):
                for _ in range(m[j]):
                    x = [0] * (2 * N); x[j] = 1; x[N + j] = 1
                    p = pmul(p, {tuple(x): 1.0, tuple([0] * 2 * N): -A[j] ** 2})
            out = padd(out, p)
        return out
    G, Gm = build(False), build(True)
    ent = clean(entries(Gm, A, N, 10))
    rho = math.exp(random.uniform(-3, 0.5))
    f = qn(ent, rho, s, [1.0] * N, N)
    for _ in range(5):
        th = np.random.rand(N) * 2 * math.pi
        h = np.random.randn(2 * N) + 1j * np.random.randn(2 * N)
        if random.random() < .5:
            h *= (np.random.rand(2 * N) < .4)
        nh = np.abs(h).sum()
        if nh == 0: continue
        h1 = h / nh * rho * random.uniform(0.3, 0.9999)
        z = np.concatenate([np.array(A) * np.exp(-1j * th), np.array(A) * np.exp(1j * th)])
        def ev(p, zz):
            return sum(v * np.prod([zz[i] ** k[i] for i in range(2 * N)]) for k, v in p.items())
        XG = sum(((b % N) + 1) * abs(ev(pder(G, b), z + h1)) for b in range(2 * N))
        worst1 = max(worst1, XG / (rho * f ** (1 / s)))
        h2 = h / nh * rho / 2 * random.uniform(0.3, 0.9999)
        D = max(sum(((b % N) + 1) * abs(ev(pder(pder(G, b), a), z + h2)) for b in range(2 * N)) for a in range(2 * N))
        worst2 = max(worst2, D / f ** (1 / s))
print("Lemma 4.1(d): max ratios", worst1, worst2)
assert worst1 <= 1 + 1e-9 and worst2 <= 1 + 1e-9
