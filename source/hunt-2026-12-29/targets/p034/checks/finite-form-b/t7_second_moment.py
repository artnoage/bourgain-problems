"""Section 6.2.  Exact second moment for the measures nu_eps = Z^{-1} exp(beta sum eps_a a) dx, t = tanh(beta):

   E_eps |Z_eps hat nu_eps(chi)|^2 / (E_eps Z_eps)^2  =  sum_{B subset A, sigma(B)=chi} t^{2|B|}  =  E[chi prod_{a in A}(1+t^2 a)].

Checked by complete enumeration of all signs for small sets A in F_2^n (all characters chi).
Then the right side is printed for A_1 = {a_i, a_i+chi} (N pairs), t = tanh(K^{-1/2}).
"""
import itertools
import numpy as np

rng = np.random.default_rng(5)


def par(a):
    a = a.copy()
    for s in (16, 8, 4, 2, 1):
        a ^= a >> s
    return a & 1


worst = 0.0
for trial in range(40):
    n = int(rng.integers(2, 6))
    size = int(rng.integers(1, min(11, 2 ** n)))
    A = rng.choice(2 ** n - 1, size=size, replace=False) + 1
    beta = float(rng.uniform(0.1, 1.2))
    t = np.tanh(beta)
    pts = np.arange(2 ** n)
    ch = np.array([1 - 2 * par(pts & int(a)) for a in A])            # |A| x 2^n
    allch = np.array([1 - 2 * par(pts & int(c)) for c in range(2 ** n)])  # characters
    m2 = np.zeros(2 ** n)
    m1 = 0.0
    for eps in itertools.product((-1, 1), repeat=size):
        dens = np.exp(beta * (np.array(eps) @ ch))
        co = allch @ dens / 2 ** n
        m2 += co ** 2
        m1 += co[0]
    m2 /= 2 ** size
    m1 /= 2 ** size
    lhs = m2 / m1 ** 2
    rhs = np.zeros(2 ** n)
    for B in itertools.product((0, 1), repeat=size):
        s = 0
        for b, a in zip(B, A):
            if b:
                s ^= int(a)
        rhs[s] += t ** (2 * sum(B))
    rhs2 = allch @ np.prod(1 + t ** 2 * ch, axis=0) / 2 ** n
    worst = max(worst, np.abs(lhs / rhs - 1)[rhs > 0].max(), np.abs(rhs - rhs2).max(), np.abs(lhs[rhs == 0]).max(initial=0))
print("largest deviation of the two sides:", worst)

for K, N in ((10, 10 ** 2), (10, 10 ** 3), (10, 10 ** 4), (100, 10 ** 4), (100, 10 ** 6)):
    t2 = np.tanh(K ** -0.5) ** 2
    # prod over i of E_{a_i}(1+t2 a_i)(1+t2 a_i chi) = prod (1+t2^2 chi)
    a = N * np.log1p(t2 ** 2)
    b = N * np.log1p(-t2 ** 2)
    print(f"K={K}, N={N}: log of the second-moment ratio at chi = {np.log(0.5) + a + np.log1p(-np.exp(b - a)):.3f}, at 0 = {np.log(0.5) + a + np.log1p(np.exp(b - a)):.3f}")
