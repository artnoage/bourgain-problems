"""Theorem E': check of the two identities behind (6.2) and of int min(|S|,|S|^2) >= 1/4 for random unimodular epsilon.

(1) int_G min(|S|,|S|^2) dg >= 1/4 for S = d^{-1/2} sum_h eps_h h, H independent letters of order q (q=2,3,4,5 exact by enumeration;
    q=inf by Monte Carlo), random eps and some extremal eps.
(2) for a small layered set in F_2^n resp. Z_3^n: the average over t of int p^t N^t dg equals (sqrt d/4) sum_x int min(|S_x|,|S_x|^2),
    int N^t = 1, N^t >= 0, for random eps; coefficients of N^t printed (max modulus) - for information only (d is small).
"""
import numpy as np
from itertools import product

rng = np.random.default_rng(5)


def mn(S):
    a = np.abs(S)
    return np.minimum(a, a * a)


low = {}
for q in (2, 3, 4, 5):
    for d in range(1, {2: 14, 3: 9, 4: 7, 5: 6}[q]):
        pts = np.array(list(product(range(q), repeat=d)))
        chars = np.exp(2j * np.pi * pts / q)
        best = 9
        for trial in range(60):
            if trial == 0:
                eps = np.ones(d)
            elif trial == 1:
                eps = 1j ** (np.arange(d) % 4)
            else:
                eps = np.exp(2j * np.pi * rng.random(d))
            S = chars @ eps / np.sqrt(d)
            assert abs(np.mean(np.abs(S) ** 2) - 1) < 1e-9
            v = mn(S).mean()
            assert v >= 0.25
            best = min(best, v)
        low[(q, d)] = round(float(best), 4)
print("min over the tried eps of int min(|S|,|S|^2):", {q: min(v for (a, d), v in low.items() if a == q) for q in (2, 3, 4, 5)})
for d in (1, 2, 5, 20):
    z = np.exp(2j * np.pi * rng.random((200000, d)))
    print("q=inf, d=%d: %.3f" % (d, mn(z.sum(1) / np.sqrt(d)).mean()))

# (2)
for q, nx, nh, d in ((2, 3, 4, 3), (2, 3, 5, 3), (3, 2, 4, 3), (3, 3, 3, 2)):
    n = nx + nh
    G = np.array(list(product(range(q), repeat=n)))
    w = np.exp(2j * np.pi / q)
    for rep in range(5):
        fib = [rng.choice(nh, d, replace=False) for _ in range(nx)]
        eps = [np.exp(2j * np.pi * rng.random(d)) for _ in range(nx)]
        X = [w ** G[:, i] for i in range(nx)]
        S = [sum(e * w ** G[:, nx + h] for e, h in zip(eps[i], fib[i])) / np.sqrt(d) for i in range(nx)]
        psi = [s / np.maximum(1, np.abs(s)) for s in S]
        L = 4  # t-average exact with the L-th roots of unity: trigonometric degree <= 2 in each t_x
        tot, cmax = 0, 0
        for tt in product(range(L), repeat=nx):
            t = [1j ** k for k in tt]
            p = np.sqrt(d) * sum(t[i] * X[i] * S[i] for i in range(nx))
            Nt = np.prod([1 + 0.5 * (t[i] * X[i] * psi[i]).real for i in range(nx)], axis=0)
            assert Nt.min() >= 0 and abs(Nt.mean() - 1) < 1e-9
            co = np.fft.fftn(Nt.reshape((q,) * n)) / q ** n
            co.flat[0] = 0
            cmax = max(cmax, np.abs(co).max())
            tot += (p * Nt).mean()
        tot /= L ** nx
        rhs = np.sqrt(d) / 4 * sum(mn(s).mean() for s in S)
        assert abs(tot - rhs) < 1e-9 and rhs >= np.sqrt(d) / 16 * nx
    print("q=%d nx=%d nh=%d d=%d: identity ok, max |coefficient| %.3f" % (q, nx, nh, d, cmax))
