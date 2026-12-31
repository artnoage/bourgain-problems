r"""Attempts to refute: non-Sidon sets for which the conclusion of Lemma 1 (with c = c0) might hold.

For A in W = F_2^m let  delta*(A) = the smallest delta for which I can exhibit an explicit probability density w on H and p in C_A,
||p||_oo <= 1, with |w^| <= delta on the test set S and int p w >= c0 = e^-2/(3 sqrt 2).
If delta* -> 0 along a sequence of sets with |A|/m -> oo, the conclusion of Lemma 1 fails for unions of such sets, as Theorem 1 predicts.
Densities: Gibbs measures w = exp(s P)/mean, P = sum eps_g g with signs eps_g (chosen at random).

(1) random A, |A| = D m; S = A (case (T), Psi = {0}) and S = W\{0} (case (S)).
(2) A = {e_i + e_j}, (3) A = {e_i+e_j+e_k} (for k<=.., not Sidon),
(4) A = blocks: union of W_i\{0} with W_i independent of dimension d  (|A| = (2^d-1) m/d).
(5) a Sidon set (basis) as a control: delta* must stay bounded below.
"""
import itertools
import numpy as np

rng = np.random.default_rng(5)
c0 = np.exp(-2) / (3 * np.sqrt(2))


def fwht(a):
    a = a.copy()
    h = 1
    n = len(a)
    while h < n:
        a = a.reshape(-1, 2, h)
        a = np.stack([a[:, 0] + a[:, 1], a[:, 0] - a[:, 1]], axis=1).reshape(-1)
        h *= 2
    return a


def delta_star(m, A, tries=3):
    N = 2 ** m
    best = (9.0, 9.0)
    for _ in range(tries):
        co = np.zeros(N)
        co[A] = rng.choice([-1.0, 1.0], size=len(A))
        P = fwht(co)
        M = np.max(np.abs(P))
        lo, hi = 0.0, 5.0 / np.sqrt(len(A) / m)
        # find the smallest s with int P w / M >= c0 (monotone in s)
        for _ in range(40):
            s = (lo + hi) / 2
            w = np.exp(s * (P - P.max()))
            w /= w.mean()
            val = np.mean(P * w) / M
            if val >= c0:
                hi = s
            else:
                lo = s
        w = np.exp(hi * (P - P.max()))
        w /= w.mean()
        wh = fwht(w) / N
        dA = np.max(np.abs(wh[A]))
        wh[0] = 0
        dW = np.max(np.abs(wh))
        best = (min(best[0], dA), min(best[1], dW))
    return best


print("c0 =", c0)
print("(1) random sets")
for m in (10, 12, 14, 16):
    for D in (1, 2, 4, 8, 16, 32, 64):
        n = D * m
        if n > 2 ** m // 4:
            continue
        A = rng.choice(np.arange(1, 2 ** m), size=n, replace=False)
        dA, dW = delta_star(m, A)
        print(f"  m={m:2d} |A|/m={D:3d}  delta*(S=A)={dA:.4f}  delta*(S=W\\0)={dW:.4f}   *sqrt(D): {dA*np.sqrt(D):.4f} {dW*np.sqrt(D):.4f}")
print("(2) words of length 2")
for m in (8, 12, 16, 18):
    A = np.array([(1 << i) | (1 << j) for i in range(m) for j in range(i)])
    dA, dW = delta_star(m, A)
    print(f"  m={m:2d} |A|/m={len(A)/m:.2f} delta*(S=A)={dA:.4f} delta*(S=W\\0)={dW:.4f}")
print("(3) words of length 3")
for m in (8, 12, 16, 18):
    A = np.array([(1 << i) | (1 << j) | (1 << k) for i in range(m) for j in range(i) for k in range(j)])
    dA, dW = delta_star(m, A)
    print(f"  m={m:2d} |A|/m={len(A)/m:.2f} delta*(S=A)={dA:.4f} delta*(S=W\\0)={dW:.4f}")
print("(4) blocks of full subspaces of dimension d")
for d in (1, 2, 3, 4, 5, 6):
    m = d * (18 // d)
    A = np.array([v << (d * i) for i in range(m // d) for v in range(1, 2 ** d)])
    dA, dW = delta_star(m, A)
    print(f"  d={d} m={m} |A|/m={len(A)/m:.2f} delta*(S=A)={dA:.4f} delta*(S=W\\0)={dW:.4f}")
print("(5) basis (Sidon): delta* cannot be smaller than c0 because |int p dw| <= max|w^| sum|p^| <= max|w^| ||p||")
for m in (8, 12, 16):
    A = np.array([1 << i for i in range(m)])
    dA, dW = delta_star(m, A)
    print(f"  m={m:2d} delta*(S=A)={dA:.4f} (>= c0 = {c0:.4f})")
