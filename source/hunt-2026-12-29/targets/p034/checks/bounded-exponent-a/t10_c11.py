# V is C^{1,1}:  0 <= V(M+xi) - V(M) - int H_xi dnu^M <= log int exp(H_xi) dnu^M - int H_xi dnu^M <= |xi|_1^2/2,
# and the inequality behind it: V(M) - (int H_M drho - D(rho||dx)) >= D(rho||nu^M) for all rho in P_delta.
# Also: E log|U_M| <= (L_delta - 1)(4y+beta)d is integrated in the report; here only log|U_M| <= n log N <= (2.6) is used (t2).
import numpy as np
from solver import Group, solve, entropy
rng = np.random.default_rng(10)
lo = hi1 = hi2 = pyth = np.inf
n = 0
for ords in [(2, 2, 2), (2, 2, 2, 2), (3, 3), (4, 2), (6,), (4, 4), (12,), (5,)]:
    G = Group(*ords)
    nz = [i for i in range(G.n) if i != G.zero]
    for _ in range(40):
        kA = rng.integers(1, len(nz) + 1)
        A = rng.choice(nz, size=kA, replace=False)
        delta = rng.choice([0.05, 0.2, 0.5])
        sc = rng.choice([0.5, 2.0]) * np.sqrt(5.0 / kA)
        M = sc * (rng.normal(size=kA) + 1j * rng.normal(size=kA))
        H = np.real(M @ G.C[A])
        s = solve(G, H, delta)
        for size in (0.01, 0.3, 3.0):
            xi = rng.normal(size=kA) + 1j * rng.normal(size=kA)
            xi *= size / np.sum(np.abs(xi))
            Hx = np.real(xi @ G.C[A])
            s2 = solve(G, H + Hx, delta)
            inc = s2['V'] - s['V'] - s['w'] @ Hx
            up = np.log(s['w'] @ np.exp(Hx)) - s['w'] @ Hx
            lo, hi1, hi2 = min(lo, inc), min(hi1, up - inc), min(hi2, size ** 2 / 2 - up)
            rho = s2['w']                                  # an element of P_delta
            pyth = min(pyth, s['V'] - (H @ rho - entropy(rho, G.n)) - float(np.sum(rho * np.log(rho / s['w']))))
            n += 1
print('cases', n, ': min increment %.2e, min(log-Laplace bound - increment) %.2e, min(|xi|^2/2 - bound) %.2e, min Pythagorean slack %.2e' % (lo, hi1, hi2, pyth))
