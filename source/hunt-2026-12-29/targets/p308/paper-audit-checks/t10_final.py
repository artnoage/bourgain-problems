"""Second proof of Lemma 21 with the final constants of AUDIT.md, Section 3 (lambda >= 1e5, delta = (lambda-1)^(-1/2)).
Environments as in t7_square.py: true lattice systems in which the other neighbours of y1,y2 are nearly switched off."""
import numpy as np
import importlib.util, sys, io, contextlib
src = open('t7_square.py').read().split('ratioC, ratio3 = [], []')[0]
ns = {}
exec(src, ns)
env = ns['env']
rng = np.random.default_rng(10)
best = {}


def rec(name, lhs, rhs):
    a = best.get(name, [0., 0])
    best[name] = [max(a[0], float(np.max(lhs / rhs))), a[1] + np.size(lhs)]


rC, rA = [], []
hits = lines = 0
for trial in range(1500):
    size = 10 ** rng.uniform(2.5, 7)
    E, nu0, k, Xi, a, b, c = env(size)
    Bst = Xi + np.outer(k, k) / nu0
    q12 = -1 / nu0
    B12 = Bst[0, 1]
    rec('(5): 1/4 <= |q12|', .25, abs(q12))
    m = 6000
    w = 10 ** rng.uniform(-9, 0, size=(m, 2)) * rng.choice([-1, 1], (m, 2))
    T = np.clip(-np.diag(Xi).real + w, -1, 1)
    # add points on the resonance curve: for given t2 the real t1 closest to z_0
    t2 = T[: m // 2, 1]
    B22 = t2 + Bst[1, 1]
    z1 = -(Bst[0, 0] - B12 ** 2 / B22)
    b1 = b[0, 0] - b[0, 1] * B12 / B22
    q1 = q12 + b[0, 1] ** 2 / B22
    z0 = z1 - b1 ** 2 / q1
    T[: m // 2, 0] = np.clip(z0.real + 10 ** rng.uniform(-9, -2, m // 2) * rng.choice([-1, 1], m // 2), -1, 1)
    t1, t2 = T.T
    B11, B22 = t1 + Bst[0, 0], t2 + Bst[1, 1]
    det = B11 * B22 - B12 ** 2
    G11, G22, G12 = B22 / det, B11 / det, -B12 / det
    r1, r2 = (B22 * c[0] - B12 * c[1]) / det, (B11 * c[1] - B12 * c[0]) / det
    e1, e2 = b[0, 0] * G11 + b[0, 1] * G12, b[0, 0] * G12 + b[0, 1] * G22
    q = q12 + b[0, 0] * e1 + b[0, 1] * e2
    q1, q2 = q12 + b[0, 1] ** 2 / B22, q12 + b[0, 0] ** 2 / B11
    n = sum(abs(a[u] + b[u, 0] * r1 + b[u, 1] * r2) ** 2 for u in range(4))
    rec('(1)', abs(e1 + e2 - 1), 2 * abs(q) ** .5)
    rec('(2a)', np.r_[abs(G11 + G12) / abs(G11) ** .5, abs(G22 + G12) / abs(G22) ** .5], 2)
    rec('(2b)', np.r_[abs(e1) ** 2 / abs(G11), abs(e2) ** 2 / abs(G22)], 1)
    rec('(3)', abs(r1 + r2) ** 2, 4 * n)
    for lam in (1e5, 1e6, 1e7):
        dl = (lam - 1) ** -.5
        small = abs(q) < dl ** 2
        T1 = small & (abs(q1) >= dl) & (abs(G11) >= .2)
        T2 = small & (abs(q2) >= dl) & (abs(G22) >= .2)
        X = small & ~T1 & ~T2
        lines += T1.sum()
        if T1.any():
            z1 = -(Bst[0, 0] - B12 ** 2 / B22[T1])
            bb = b[0, 0] - b[0, 1] * B12 / B22[T1]
            D = abs(bb ** 2 / q1[T1])
            rec(f'Step A (lam={lam:.0e}): D <= 5.1', D, 5.1)
            rec(f'Step A (lam={lam:.0e}): |t1-z1| <= 1.01 D', abs(t1[T1] - z1), 1.01 * D)
            rec(f'Step A (lam={lam:.0e}): 0.99 D <= |t1-z1|', .99 * D, abs(t1[T1] - z1))
        if X.any():
            hits += X.sum()
            rec(f'Step B (lam={lam:.0e}): |q1|,|q2| < delta', np.maximum(abs(q1[X]), abs(q2[X])), dl)
            rec(f'Step B (lam={lam:.0e}): 1/(9 delta) <= max|Gkk|', 1 / (9 * dl), np.maximum(abs(G11[X]), abs(G22[X])))
            rec(f'Step C (lam={lam:.0e}): |Bkk(t0)| <= 2', np.maximum(abs(B11[X]), abs(B22[X])), 2)
            rec(f'Step C (lam={lam:.0e}): |det B(t0)| <= 18 delta', abs(det[X]), 18 * dl)
            rec(f'Step C (lam={lam:.0e}): |B12| <= 3', abs(B12), 3)

            def interval(B0, bb):
                # real t with |q12 + bb^2/(t+B0)| < delta: solve the quadratic inequality exactly
                # |q12 (t+B0) + bb^2|^2 < delta^2 |t+B0|^2
                p, s = q12, q12 * B0 + bb ** 2
                A2 = abs(p) ** 2 - dl ** 2
                A1 = 2 * (p.conjugate() * s).real - 2 * dl ** 2 * B0.real
                A0 = abs(s) ** 2 - dl ** 2 * abs(B0) ** 2
                disc = A1 ** 2 - 4 * A2 * A0
                if disc <= 0:
                    return None
                lo, hi = (-A1 - disc ** .5) / (2 * A2), (-A1 + disc ** .5) / (2 * A2)
                lo, hi = max(lo, -1), min(hi, 1)
                return (lo, hi) if hi > lo else None
            I2, I1 = interval(Bst[1, 1], b[0, 1]), interval(Bst[0, 0], b[0, 0])
            if I1 and I2:
                rec(f'Step B (lam={lam:.0e}): |S_k| <= 4 delta', max(I1[1] - I1[0], I2[1] - I2[0]), 4 * dl)
                g = (np.arange(200) + .5) / 200

                def nint(I1, I2):
                    X1, X2 = np.meshgrid(I1[0] + g * (I1[1] - I1[0]), I2[0] + g * (I2[1] - I2[0]), indexing='ij')
                    b11, b22 = X1 + Bst[0, 0], X2 + Bst[1, 1]
                    dd = b11 * b22 - B12 ** 2
                    s1, s2 = (b22 * c[0] - B12 * c[1]) / dd, (b11 * c[1] - B12 * c[0]) / dd
                    return sum(abs(a[u] + b[u, 0] * s1 + b[u, 1] * s2) ** 2 for u in range(4)).mean() * (I1[1] - I1[0]) * (I2[1] - I2[0])
                full = nint((-1, 1), (-1, 1))
                rC.append(nint(I1, I2) / full / dl)
                sz = np.sum(abs(a) ** 2) + np.sum(abs(c) ** 2)
                rec(f'(9) (lam={lam:.0e}): (|a|^2+|c|^2)/int n  [value]', sz / full, 1)
print('points in T1:', lines, ' points in X:', hits)
for k_, v_ in best.items():
    print(f'{k_:60s} max lhs/rhs = {v_[0]:9.4f}   cases {v_[1]}')
print('Step C: max of int_{S1xS2} n/(delta int n) =', max(rC, default=None))
