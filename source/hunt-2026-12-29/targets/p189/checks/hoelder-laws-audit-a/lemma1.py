"""Lemma 1: average over V_x of <delta_x, 1_[e-d,e+d](H) delta_x> compared with (2+pi)S(2d);
the points e are the eigenvalues of the minor (as in the proof of Prop. 2) and random points.
Also: whenever two eigenvalues have distance <= d, the number X in the proof of Prop. 2 is >= 2.
Numerical evidence only."""
import numpy as np
from laws import CANTOR3, CANTOR8, GAUSS, CAUCHY, SQUARE, ATOM, lattice

rng = np.random.default_rng(7)


def weights(H, x, e, d):
    ev, U = np.linalg.eigh(H)
    w = U[:, x, :] ** 2
    return np.sum(w * (np.abs(ev - e) <= d), axis=1)


print("law | box | eps | delta | max over x, e of average / S(2 delta)   (bound 2+pi=5.142)")
glob = 0
for law in (CANTOR3, CANTOR8, GAUSS, CAUCHY, SQUARE, ATOM):
    for shape in ((1,), (3,), (7,), (3, 3)):
        A, _ = lattice(shape)
        n = A.shape[0]
        for eps in (0.3, 1.0, 5.0):
            for d in (0.2, 0.02):
                best = 0
                for rep in range(3):
                    V0 = law.sample(rng, (n,))
                    x = rng.integers(n)
                    keep = [i for i in range(n) if i != x]
                    cand = list(rng.normal(0, 1 + eps, 3))
                    if n > 1:
                        cand += list(np.linalg.eigvalsh((eps * A + np.diag(V0))[np.ix_(keep, keep)])[:4])
                    M = 20000
                    H = np.repeat((eps * A + np.diag(V0))[None], M, axis=0)
                    H[:, x, x] = law.sample(rng, (M,))
                    ev, U = np.linalg.eigh(H)
                    w = U[:, x, :] ** 2
                    for e in cand:
                        av = np.sum(w * (np.abs(ev - e) <= d), axis=1).mean()
                        best = max(best, av / law.S(2 * d))
                glob = max(glob, best)
                print(f"{law.name} | {shape} | {eps} | {d} | {best:.3f}")
print("largest value:", glob)

# deterministic inequality X >= 2
bad = 0
cnt = 0
mn = 9
EX = {}
for law in (CANTOR3, CANTOR8, GAUSS, CAUCHY, SQUARE):
    for shape in ((4,), (3, 3)):
        A, _ = lattice(shape)
        n = A.shape[0]
        for eps in (0.05, 1.0):
            d = 0.05 if eps == 1.0 else 0.01
            M = 4000
            V = law.sample(rng, (M, n))
            H = np.repeat(eps * A[None], M, axis=0)
            H[:, np.arange(n), np.arange(n)] += V
            ev, U = np.linalg.eigh(H)
            X = np.zeros(M)
            for x in range(n):
                keep = [i for i in range(n) if i != x]
                mu = np.linalg.eigvalsh(H[:, keep][:, :, keep])
                w = U[:, x, :] ** 2
                for k in range(n - 1):
                    X += np.sum(w * (np.abs(ev - mu[:, k:k + 1]) <= d * (1 + 1e-9) + 1e-13), axis=1)
            close = np.diff(ev, axis=1).min(axis=1) <= d
            cnt += close.sum()
            if close.any():
                mn = min(mn, X[close].min())
                bad += np.count_nonzero(X[close] < 2 - 1e-9)
            print(f"EX: {law.name} {shape} eps={eps} d={d}: E X={X.mean():.4f}, bound (2+pi)N(N-1)S(2d)={(2+np.pi)*n*(n-1)*law.S(2*d):.4f}, P(gap<=d)={close.mean():.4f}")
print("samples with a gap <= d:", cnt, " smallest X there:", mn, " violations of X>=2:", bad)
