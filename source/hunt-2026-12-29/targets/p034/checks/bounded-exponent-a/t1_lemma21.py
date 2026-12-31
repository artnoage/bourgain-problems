# Lemma 2.1 of [M]: V(M+xi) >= V(M) + int H_xi dnu^M + 1/2 ||H_xi - E_M(H_xi)||^2 - 8|xi|_1^3.
# Also: (a) of 2.1, the certificate of the solver, and the comparison with the exact second derivative.
import numpy as np
from solver import Group, solve, cond_exp

rng = np.random.default_rng(1)
groups = [(2, 2, 2), (2, 2, 2, 2), (3, 3), (3, 3, 3), (4, 2), (4, 4), (5,), (6,), (6, 2), (12,), (9,), (8,)]
tot = bad = nact = 0
worst_gap = 0.0
min_excess = np.inf
max_excess = 0
ratio_min = np.inf
for ords in groups:
    G = Group(*ords)
    for trial in range(12):
        nonzero = [i for i in range(G.n) if i != G.zero]
        kA = rng.integers(1, len(nonzero) + 1)
        A = rng.choice(nonzero, size=kA, replace=False)
        delta = rng.choice([0.05, 0.15, 0.3, 0.5, 0.8])
        scale = rng.choice([0.3, 1.0, 2.0])
        M = scale * (rng.normal(size=kA) + 1j * rng.normal(size=kA)) * np.sqrt(6.0 / kA)
        H = np.real(M @ G.C[A])
        s = solve(G, H, delta)
        assert s['maxcoef'] <= delta * (1 + 1e-10), (ords, delta, s['maxcoef'])
        worst_gap = max(worst_gap, abs(s['V'] - s['dual']))
        if s['gap_inactive'] < 1e-6:
            continue
        nact += len(s['active']) > 0
        U = G.generated(s['active'])
        w = s['w']
        rM = min(0.25, 0.5 * s['gap_inactive'])
        for _ in range(6):
            xi = rng.normal(size=kA) + 1j * rng.normal(size=kA)
            xi *= rng.choice([1.0, 0.3, 0.05]) * rM / np.sum(np.abs(xi))
            Hx = np.real(xi @ G.C[A])
            s2 = solve(G, H + Hx, delta)
            Ef, cos = cond_exp(G, w, U, Hx.astype(complex))
            f = Hx - Ef.real
            n1 = np.sum(np.abs(xi))
            q = 0.5 * w @ f ** 2
            lin = w @ Hx
            exc = s2['V'] - s['V'] - lin - q + 8 * n1 ** 3
            tot += 1
            if exc < -1e-11:
                bad += 1
                print('VIOLATION', ords, delta, n1, exc)
            min_excess = min(min_excess, exc / n1 ** 2)
            if s2['V'] - s['V'] - lin < -1e-12:
                print('(a) violated', s2['V'] - s['V'] - lin)
                bad += 1
            # admissibility of (1+f)nu, exactly unchanged active coefficients
            c0 = np.conj(G.C) @ w
            c1 = np.conj(G.C) @ ((1 + f) * w)
            assert np.all(1 + f > 0)
            for chi in s['active']:
                assert abs(c0[chi] - c1[chi]) < 1e-12
            assert np.max(np.abs(np.delete(c1, G.zero))) <= delta + 1e-10
            if n1 <= 0.06 * rM and q > 1e-9:
                ratio_min = min(ratio_min, (s2['V'] - s['V'] - lin) / q)
print('Lemma 2.1: cases', tot, 'violations', bad, '; measures with active characters', nact)
print('max |primal-dual|', worst_gap, '; min excess/|xi|^2', min_excess)
print('small xi: min (V(M+xi)-V(M)-lin)/(1/2||f||^2) =', ratio_min, '(must be >= 1 up to O(|xi|))')
