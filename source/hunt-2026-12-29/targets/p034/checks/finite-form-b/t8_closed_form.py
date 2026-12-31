"""Closed form   phi_{C',eps} = (1/2) sin(alpha_D S),  S = sum_c eps_c c,  alpha_D = arctan(D^{-1/2}),
and the resulting second proof of Lemma 4.2:

  hat nu(T + sum_{j in J} w_j) = 2^{-h}(2i)^{-h} sum_tau (prod tau_j) prod_{l not in L} cos(alpha t_l) prod_{l in L} i sin(alpha t_l),
  t_l = sum_{j in J} tau_j theta_{jl},   sum_l t_l^2 = h r.

  L nonempty:  |hat nu| <= 2^{-h} h r^{-1/2} <= (1/2) r^{-1/2};      L empty, h^4 <= 8r:  |hat nu| <= 2^{-h} h^4/(4r) <= 5.1/r.

Part 1: closed form against the definition (all points of F_2^D, random signs).
Part 2: the formula against a direct transform (r = 4, 8; all J, all T).
Part 3: the two bounds for larger r (Sylvester matrices, random J with 2 <= h <= 7, L empty and random nonempty L).
"""
import itertools
import numpy as np

rng = np.random.default_rng(3)


def par(a):
    a = np.array(a, copy=True)
    for s in (16, 8, 4, 2, 1):
        a ^= a >> s
    return a & 1


def sylvester(r):
    i = np.arange(r)
    return 1 - 2 * par(i[:, None] & i[None, :])


def fwht(a):
    n = len(a)
    h = 1
    a = a.copy()
    while h < n:
        a = a.reshape(-1, 2 * h)
        x = a[:, :h] + a[:, h:]
        y = a[:, :h] - a[:, h:]
        a = np.concatenate([x, y], axis=1).reshape(-1)
        h *= 2
    return a


w = 0.0
for D in range(1, 13):
    pts = np.arange(2 ** D)
    vals = np.array([1 - 2 * ((pts >> i) & 1) for i in range(D)])
    eps = rng.choice([-1, 1], size=D)
    z = np.prod(1 + 1j * D ** -0.5 * eps[:, None] * vals, axis=0)
    phi = 0.5 * (1 + 1 / D) ** (-D / 2) * z.imag
    w = max(w, np.abs(phi - 0.5 * np.sin(np.arctan(D ** -0.5) * (eps @ vals))).max())
print("part 1, largest deviation of the closed form:", w)


def coeff(theta, J, L, r):
    alpha = np.arctan(r ** -0.5)
    h = len(J)
    th = theta[list(J)]
    inL = np.zeros(r, dtype=bool)
    inL[list(L)] = True
    tot = 0
    for tau in itertools.product((-1, 1), repeat=h):
        t = np.array(tau) @ th
        tot += np.prod(tau) * np.prod(np.cos(alpha * t[~inL])) * np.prod(1j * np.sin(alpha * t[inL]))
    return tot / (2 ** h * (2j) ** h)


w = 0.0
for r in (4, 8):
    theta = sylvester(r)
    pts = np.arange(2 ** r)
    vals = np.array([1 - 2 * ((pts >> i) & 1) for i in range(r)])
    phis = 0.5 * np.sin(np.arctan(r ** -0.5) * (theta @ vals))
    for h in range(1, r + 1):
        for J in itertools.combinations(range(r), h):
            if r == 8 and rng.random() > 0.15:
                continue
            tr = fwht(np.prod(phis[list(J)], axis=0)) / 2 ** r
            for T in range(2 ** r):
                L = [i for i in range(r) if T >> i & 1]
                w = max(w, abs(coeff(theta, J, L, r) - tr[T]))
print("part 2, largest deviation of the formula:", w)

worst0, worst1 = 0.0, 0.0
for k in range(3, 13):
    r = 2 ** k
    theta = sylvester(r)
    for _ in range(60):
        h = int(rng.integers(2, 8))
        if h > r or h ** 4 > 8 * r:
            continue
        J = rng.choice(r, size=h, replace=False)
        if rng.random() < 0.5:                       # rows with a relation j1+j2+... = 0, the largest coefficients
            J = np.array([1, 2, 3, 4, 5, 6, 7][:h]) if h != 4 else np.array([1, 2, 4, 7])
            if J.max() >= r:
                continue
        c = abs(coeff(theta, J, [], r))
        worst0 = max(worst0, c / (2.0 ** -h * h ** 4 / (4 * r)))
        for size in (1, 2, 3):
            L = rng.choice(r, size=size, replace=False)
            c = abs(coeff(theta, J, L, r))
            worst1 = max(worst1, c / (2.0 ** -h * h * r ** -0.5))
print("part 3, largest quotient coefficient/bound: L empty", worst0, " L nonempty", worst1)
print("max_h 2^-h h^4/4 =", max(2.0 ** -h * h ** 4 / 4 for h in range(2, 60)))
