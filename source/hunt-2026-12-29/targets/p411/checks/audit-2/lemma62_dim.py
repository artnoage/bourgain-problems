"""Lemma 6.2, dimension step: dim(spectral subspace of T^T T on Q_L for [0,eta^2]) <= number of sites that are not good.
good := there is g supported in Q_{M0}(n), |(H-E)g-delta_n| <= eps, |g| <= G, with (2L+1) eps <= 1/4, (2L+1) G eta <= 1/4.
Both variants of the block decomposition (spectral subspace; bad sites) are then compared: min singular value of T on S and |det S|."""
import numpy as np
from model import T_matrix, pot, GOLD

rng = np.random.default_rng(5)
L, M0 = 8, 6
n = 2 * L + 1
eps = 1 / (4 * n)
G = 30.0
eta = 1 / (4 * n * G)
print("L=%d M0=%d eps=%.4f G=%g eta=%.2e" % (L, M0, eps, G, eta))
tight = []
for lam in ((3.0, 3.0), (2.0, 4.0)):
    for trial in range(12):
        th = rng.random(2)
        U = (lambda X, Y: 0.05 * (X == Y))
        VL = pot(L, (0, 0), GOLD, th, lam, U)
        # choose E as an eigenvalue of the box or random
        if trial % 2 == 0:
            T0 = T_matrix(L, VL).toarray()
            m = n + 2
            inner = np.arange(m * m).reshape(m, m)[1:-1, 1:-1].ravel()
            E = rng.choice(np.linalg.eigvalsh(T0[inner]))
        else:
            E = rng.uniform(-6, 6)
        T = T_matrix(L, VL - E).toarray()
        sv, vec = np.linalg.eigh(T.T @ T)
        d = int(np.sum(sv <= eta ** 2))
        bad = []
        k = 2 * M0 + 1
        mm = k + 2
        for a in range(-L, L + 1):
            for b in range(-L, L + 1):
                Tn = T_matrix(M0, pot(M0, (a, b), GOLD, th, lam, U) - E).toarray()
                kap = (eps / G) ** 2
                A = Tn.T @ Tn + kap * np.eye(k * k)
                rhs = Tn[(M0 + 1) * mm + (M0 + 1)]
                val = 1 - rhs @ np.linalg.solve(A, rhs)
                if val > eps ** 2:
                    bad.append((a + L) * n + (b + L))
        assert d <= len(bad), (d, len(bad))
        # sites variant: compression to the good sites is >= eta^2
        good = np.setdiff1d(np.arange(n * n), bad)
        Agg = (T.T @ T)[np.ix_(good, good)]
        mn = np.linalg.eigvalsh(Agg)[0]
        assert mn >= eta ** 2
        tight.append((d, len(bad), np.sqrt(max(sv[0], 0)), np.sqrt(mn)))
        print(lam, "E=%7.3f  d=%2d  #bad=%3d  smin(T)=%.2e  smin(T restricted to good sites)=%.2e (>= eta)" % (E, d, len(bad), np.sqrt(max(sv[0], 0)), np.sqrt(mn)), flush=True)
