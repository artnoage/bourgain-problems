"""Exact (integer) test of (4.1) and Lemma 4.1 for D = 4 (kappa_4 = 8/25, D^{-1/2} = 1/2) and D = 1, 16 where possible.

For D = 4:  phi = kappa_4 Im prod(1 + (i/2) eps c) = (1/50) Im prod(2 + i eps c), so 50*phi is an integer valued function.
Density * 50^n is an integer valued function; its Walsh transform is computed exactly.
"""
import itertools, random
import numpy as np

random.seed(12345)


def rank(vs):
    vs = list(vs)
    r = 0
    basis = {}
    for v in vs:
        while v:
            h = v.bit_length() - 1
            if h in basis:
                v ^= basis[h]
            else:
                basis[h] = v
                r += 1
                break
    return r


def rand_indep(k, size, lo=0):
    """size independent vectors in F_2^k (as ints), none zero"""
    while True:
        c = [random.randrange(1, 2 ** k) for _ in range(size)]
        if rank(c) == size:
            return c


def par(a):
    a = a.copy()
    for s in (16, 8, 4, 2, 1):
        a ^= a >> s
    return a & 1


def fwht(a):
    a = a.copy()
    n = len(a)
    h = 1
    while h < n:
        a = a.reshape(-1, 2 * h)
        x = a[:, :h] + a[:, h:]
        y = a[:, :h] - a[:, h:]
        a = np.concatenate([x, y], axis=1).reshape(-1)
        h *= 2
    return a


def char(c, N):
    pts = np.arange(2 ** N, dtype=np.int64)
    return (1 - 2 * par(pts & c)).astype(np.int64)


def im_prod(C, eps, N):
    re = np.ones(2 ** N, dtype=np.int64)
    im = np.zeros(2 ** N, dtype=np.int64)
    for c, e in zip(C, eps):
        s = e * char(c, N)
        re, im = 2 * re - im * s, 2 * im + re * s
    return im  # = 50*phi


ok = True
maxabs = 0
for trial in range(60):
    k = random.choice([4, 5, 6])
    n = random.choice([1, 2, 3])
    N = k + n + 1  # one extra dimension so that Gamma != V + span(w)
    # V = span of e_0..e_{k-1};   w_j arbitrary, independent modulo V
    while True:
        w = [random.randrange(2 ** N) for _ in range(n)]
        if rank([x >> k for x in w]) == n:
            break
    Cs = [rand_indep(k, 4) for _ in range(n)]
    eps = [[random.choice([-1, 1]) for _ in range(4)] for _ in range(n)]
    ph = [im_prod(Cs[j], eps[j], N) for j in range(n)]
    for f in ph:
        maxabs = max(maxabs, int(np.abs(f).max()))
        ok &= int(np.abs(f).max()) <= 25
    # check (4.1) for each phi
    for j in range(n):
        t = fwht(ph[j])  # = 50 * 2^N * hat phi
        want = np.zeros(2 ** N, dtype=object)
        for m in (1, 3):
            for B in itertools.combinations(range(4), m):
                s = 0
                sg = 1
                for b in B:
                    s ^= Cs[j][b]
                    sg *= eps[j][b]
                # kappa_4 D^{-|B|/2} = 8/25 * 2^{-m};  times 50 = 16 * 2^{-m}
                want[s] += (-1) ** ((m - 1) // 2) * sg * (16 // 2 ** m)
        ok &= all(int(t[x]) == int(want[x]) * 2 ** N for x in range(2 ** N))
    # density * 50^n
    dens = np.ones(2 ** N, dtype=np.int64)
    for j in range(n):
        dens = dens * (50 + char(w[j], N) * ph[j])
    ok &= int(dens.min()) >= 25 ** n
    T = fwht(dens)  # 2^N 50^n hat nu
    ok &= int(T[0]) == 2 ** N * 50 ** n
    # formula of Lemma 4.1
    seen = np.zeros(2 ** N, dtype=bool)
    for J in itertools.chain.from_iterable(itertools.combinations(range(n), m) for m in range(n + 1)):
        pr = np.ones(2 ** N, dtype=np.int64)
        wJ = 0
        for j in J:
            pr = pr * ph[j]
            wJ ^= w[j]
        F = fwht(pr)  # 2^N 50^{|J|} E[T prod phi_j]
        for t in range(2 ** k):
            chi = t ^ wJ
            assert not seen[chi]
            seen[chi] = True
            ok &= int(T[chi]) == int(F[t]) * 50 ** (n - len(J))
            # |hat nu| <= 2^{-|J|}
            ok &= abs(int(T[chi])) * 2 ** len(J) <= 2 ** N * 50 ** n
            if len(J) == 1:
                # <= (1/2) D^{-1/2} = 1/4
                ok &= abs(int(T[chi])) * 4 <= 2 ** N * 50 ** n
            if len(J) == 0 and t:
                ok &= int(T[chi]) == 0
    ok &= all(int(T[x]) == 0 for x in range(2 ** N) if not seen[x])
print("Lemma 4.1 and (4.1), exact integer test, 60 random configurations:", ok, " max |50 phi| =", maxabs, "(bound 25)")
