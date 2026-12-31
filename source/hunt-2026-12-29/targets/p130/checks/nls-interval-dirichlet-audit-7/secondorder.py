"""Numerical checks of constants in AUDIT-NLS-INTERVAL-DIRICHLET-7.md: Section 10 (second derivation), F4 (k=2) and the square (Section 8).
The low part has the modes 1, 2, 5; shift(h) is the plain second order sum over all Fourier coefficients of 2b|U|^2 and bU^2."""
import itertools
import numpy as np

rng = np.random.default_rng(1)
b = 1.0
I = {1: 0.3, 2: 0.2, 5: 0.1}
U = {}
for l, v in I.items():
    U[l] = np.sqrt(v / 2) * np.exp(1j * rng.random() * 6)
    U[-l] = -U[l]


def shift(h):
    V, W = {}, {}
    for l in U:
        for lp in U:
            if l != lp:
                key = (l - lp, l * l - lp * lp)
                V[key] = V.get(key, 0) + 2 * b * U[l] * np.conj(U[lp])
            key = (l + lp, l * l + lp * lp)
            W[key] = W.get(key, 0) + b * U[l] * U[lp]
    first = sum(abs(v) ** 2 / (nu - 2 * h * k - k * k) for (k, nu), v in V.items())
    second = -sum(abs(w) ** 2 / (h * h + (k - h) ** 2 - nu) for (k, nu), w in W.items())
    return first + second


print('h, shift / leading term -(b^2/4) sum I_l^2/h^2, shift / formula (3.19), odd part')
for h in (50, 200, 1000):
    lead = -(b * b / 4) * sum(v * v for v in I.values()) / h ** 2
    full = -(b * b / 8) * sum(v * v * (1 / (h - l) ** 2 + 1 / (h + l) ** 2) for l, v in I.items())
    print(h, shift(h) / lead, shift(h) / full, (shift(h) - shift(-h)) / lead)

n = 64
x = np.arange(n) * 2 * np.pi / n
S = np.sqrt(2) * np.array([np.sin(j * x) for j in range(1, 9)])
r = {1: 0.7, 8: 0.5, 4: 0.4, 7: 0.3}
M = 8
tot = 0
for p1, p8, p4, p7 in itertools.product(range(M), repeat=4):
    q = np.zeros(8, complex)
    for j, p in ((1, p1), (8, p8), (4, p4), (7, p7)):
        q[j - 1] = r[j] * np.exp(2j * np.pi * p / M)
    u = (q[:, None] * S).sum(0)
    tot += np.mean(np.abs(u) ** 6) / 3 * np.exp(-2j * np.pi * (p1 + p8 - p4 - p7) / M)
tot /= M ** 4
print('F4, k=2: coefficient of |q_1|^2 q_1 q_8 conj(q_4 q_7) in <|u|^6>/3 =', (tot / (r[1] ** 3 * r[8] * r[4] * r[7])).real)

s = lambda k: np.sin(k * x)
f = lambda i, j: 2 * np.outer(s(i), s(j))
print('square: coefficient of q_11 q_33 conj(q_13 q_31) in <|u|^4>/2 =', 0.5 * 4 * np.mean(f(1, 1) * f(3, 3) * f(1, 3) * f(3, 1)))
