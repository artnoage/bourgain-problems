"""Step 3 of Section 3: the kernel T_w and its influences on cyclic groups, exact arithmetic.

G = Gamma = Z_N, chi_k(g) = zeta_N^(k g).  Everything is computed on G: the density of T_w at each point g is a product of
real numbers in Q(zeta_m), m = lcm(4, N); then the transform is computed by summation over G, and the influence by the
average of w_x T_w^(chi) over w in {1, i, -1, -i}^X (exact, because every frequency in w lies between -1 and 2).
The result is compared with the formula of the note.  Elements of Q(zeta_m) are integer vectors modulo x^m - 1 with a common
denominator; equality is tested modulo the cyclotomic polynomial Phi_m.  No floating point number is used for the identities.
"""
import itertools, math, random
import numpy as np

random.seed(20261231)


def polydiv_exact(a, b):
    a = a[:]
    q = [0] * (len(a) - len(b) + 1)
    for i in range(len(q) - 1, -1, -1):
        c = a[i + len(b) - 1] // b[-1]
        q[i] = c
        if c:
            for j, bj in enumerate(b):
                a[i + j] -= c * bj
    assert not any(a)
    return q


_phi = {}


def cyclotomic(m):
    if m in _phi:
        return _phi[m]
    p = [-1] + [0] * (m - 1) + [1]
    for d in range(1, m):
        if m % d == 0:
            p = polydiv_exact(p, cyclotomic(d))
    _phi[m] = p
    return p


def is_zero(vec, m):
    """vec: integer coefficients of 1, zeta, ..., zeta^(m-1)"""
    phi = cyclotomic(m)
    a = [int(c) for c in vec]
    dphi = len(phi) - 1
    for i in range(m - 1, dphi - 1, -1):
        c = a[i]
        if c:
            for j in range(dphi + 1):
                a[i - dphi + j] -= c * phi[j]
    return not any(a[:dphi])


def quasi_independent(B, V, N):
    for n in itertools.product((-1, 0, 1), repeat=len(B)):
        if any(n) and sum(a * b for a, b in zip(n, B)) % N in V:
            return False
    return True


def random_instance():
    while True:
        N = random.choice([9, 13, 16, 20, 21, 25, 27, 32, 36, 40, 45, 63])
        e = random.choice([1, 1, 2, 2, 3])
        E = random.sample(range(N), e) if random.random() < 0.5 else [(5 + i) % N for i in range(e)]
        auto = {}
        for a in E:
            for b in E:
                auto[(a - b) % N] = auto.get((a - b) % N, 0) + 1
        V = set(auto)
        size = random.choice([2, 3, 3, 4])
        B = random.sample(range(1, N), size)
        if quasi_independent(B, V, N):
            nx = random.randint(1, size)
            return N, E, auto, V, B[:nx], B[nx:]


def test_one(N, E, auto, V, X, Y):
    m = 4 * N // math.gcd(4, N)
    s, q4 = m // N, m // 4                 # zeta_N = zeta^s, i = zeta^q4
    B = X + Y
    den = 2 ** len(B) * len(E)             # common denominator of the density
    Jg = []
    for g in range(N):
        v = np.zeros(m, dtype=np.int64)
        for c, mult in auto.items():
            v[(c * g * s) % m] += mult
        Jg.append(v)
    acc = {(chi, i): np.zeros(m, dtype=np.int64) for chi in range(N) for i in range(len(X))}
    minimum = 1e9
    root = np.exp(2j * np.pi * np.arange(m) / m)
    count = 0
    for w in itertools.product(range(4), repeat=len(X)):
        dens = []
        for g in range(N):
            v = Jg[g]
            for x, wx in zip(X, w):
                a = (x * g * s - wx * q4) % m     # conj(w_x) x(g)
                v = 2 * v + np.roll(v, a) + np.roll(v, -a)
            for y in Y:
                a = (y * g * s) % m
                v = 2 * v + np.roll(v, a) + np.roll(v, -a)
            dens.append(v)
            minimum = min(minimum, (v @ root).real / den)
        for chi in range(N):
            tr = np.zeros(m, dtype=np.int64)      # N * den * T_w^(chi)
            for g in range(N):
                tr += np.roll(dens[g], (-chi * g * s) % m)
            # the formula for T_w^(chi)
            f = np.zeros(m, dtype=np.int64)
            for n in itertools.product((-1, 0, 1), repeat=len(B)):
                c = auto.get((chi - sum(a * b for a, b in zip(n, B))) % N, 0)
                if c:
                    e = -sum(nx * wx for nx, wx in zip(n, w)) * q4
                    f[e % m] += c * 2 ** (len(B) - sum(map(abs, n)))
            assert is_zero(tr - N * f, m)
            count += 1
            if chi == 0:
                t = tr.copy(); t[0] -= N * den
                assert is_zero(t, m)              # total mass 1
            for i in range(len(X)):
                acc[(chi, i)] += np.roll(tr, w[i] * q4)
    # influences
    big = 0
    for (chi, i), v in acc.items():
        num = 0
        for n in itertools.product((-1, 0, 1), repeat=len(B)):
            if n[i] == 1 and all(n[j] == 0 for j in range(len(X)) if j != i):
                num += auto.get((chi - sum(a * b for a, b in zip(n, B))) % N, 0) * 2 ** (len(B) - sum(map(abs, n)))
        t = v.copy(); t[0] -= 4 ** len(X) * N * num
        assert is_zero(t, m)
        count += 1
    # lower bound 2^(-|n|) J^(h) for chi = x + sum n_y y + h
    for i, x in enumerate(X):
        for ny in itertools.product((-1, 0, 1), repeat=len(Y)):
            for h, mult in auto.items():
                chi = (x + sum(a * b for a, b in zip(ny, Y)) + h) % N
                lhs = sum(auto.get((chi - x - sum(a * b for a, b in zip(n, Y))) % N, 0) * 2.0 ** (-1 - sum(map(abs, n)))
                          for n in itertools.product((-1, 0, 1), repeat=len(Y)))
                assert lhs >= mult * 2.0 ** (-1 - sum(map(abs, ny))) - 1e-12
                big += 1
    assert minimum > -1e-9
    return count, big


tot = [0, 0, 0]
order2 = 0
for _ in range(60):
    inst = random_instance()
    N, E, auto, V, X, Y = inst
    if any((2 * b) % N == 0 for b in X + Y):
        order2 += 1
    c, b = test_one(*inst)
    tot[0] += 1; tot[1] += c; tot[2] += b
print("instances %d (with a letter of order 2: %d), identities checked exactly %d, lower bounds %d" % (tot[0], order2, tot[1], tot[2]))
print("T_w >= 0, T_w^(0) = 1, the formula for T_w^ and the formula for a(chi,x) hold in all cases")
