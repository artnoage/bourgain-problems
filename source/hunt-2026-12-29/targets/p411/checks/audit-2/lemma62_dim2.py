"""Lemma 6.2, dimension step, in cases where the spectral subspace H_0 is NOT trivial (in lemma62_dim.py always d = 0).
d = dim of the spectral subspace of T^T T on Q_L for [0, eta^2]; claim: d <= number of sites that are not good, where
good := there is g supported in Q_{M0}(n) with |(H-E)g-delta_n| <= eps, |g| <= G, (2L+1) eps = 1/4, (2L+1) G eta = 1/4.
Cases: E = an eigenvalue of the box with eigenvector centred near 0; equal phases (double eigenvalues);
opposite potentials th2 = th1+1/2 (a whole diagonal of states with almost the same energy)."""
import numpy as np
from model import T_matrix, pot, GOLD

rng = np.random.default_rng(11)
L, M0 = 8, 6
n = 2 * L + 1
eps = 1 / (4 * n)
G = 30.0
eta = 1 / (4 * n * G)
inner = np.arange((n + 2) ** 2).reshape(n + 2, n + 2)[1:-1, 1:-1].ravel()
r = np.arange(-L, L + 1)
X, Y = np.meshgrid(r, r, indexing="ij")
DIST = np.maximum(abs(X), abs(Y)).ravel()


def run(name, lam, th, u, pick):
    U = (lambda x, y: u * (x == y))
    VL = pot(L, (0, 0), GOLD, th, lam, U)
    if pick is None:
        T0 = T_matrix(L, VL).toarray()
        w, v = np.linalg.eigh(T0[inner])
        centre = DIST[np.argmax(v ** 2, axis=0)]
        E = rng.choice(w[centre <= 3])
    else:
        E = pick
    T = T_matrix(L, VL - E).toarray()
    sv = np.linalg.eigvalsh(T.T @ T)
    d = int(np.sum(sv <= eta ** 2))
    k = 2 * M0 + 1
    mm = k + 2
    kap = (eps / G) ** 2
    bad = []
    for a in r:
        for b in r:
            Tn = T_matrix(M0, pot(M0, (a, b), GOLD, th, lam, U) - E).toarray()
            rhs = Tn[(M0 + 1) * mm + (M0 + 1)]
            val = 1 - rhs @ np.linalg.solve(Tn.T @ Tn + kap * np.eye(k * k), rhs)
            if val > eps ** 2:
                bad.append((a + L) * n + (b + L))
    good = np.setdiff1d(np.arange(n * n), bad)
    mn = np.linalg.eigvalsh((T.T @ T)[np.ix_(good, good)])[0]
    ok = d <= len(bad) and mn >= eta ** 2
    print("%-34s lam=%s E=%8.4f  d=%2d  #bad=%3d  smin(good)=%.2e  eta=%.2e  %s" % (name, lam, E, d, len(bad), np.sqrt(mn), eta, "OK" if ok else "VIOLATED"), flush=True)
    return ok


res = []
for lam in ((6.0, 6.0), (6.0, 9.0)):
    for _ in range(5):
        res.append(run("random phases, E eigenvalue", lam, rng.random(2), 0.05, None))
for _ in range(5):
    t = rng.random()
    res.append(run("equal phases, E eigenvalue", (6.0, 6.0), (t, t), 0.05, None))
for _ in range(4):
    t = rng.random()
    res.append(run("th2=th1+1/2, U=0, E=0", (6.0, 6.0), (t, t + 0.5), 0.0, 0.0))
for _ in range(4):
    t = rng.random()
    res.append(run("th2=th1+1/2, u=0.001, E=0.001", (6.0, 6.0), (t, t + 0.5), 0.001, 0.001))
print("all OK" if all(res) else "VIOLATION", len(res), "cases")
