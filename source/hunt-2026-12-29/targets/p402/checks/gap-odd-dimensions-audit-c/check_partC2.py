"""Second set of tests: (a) transport of directions along a long word, (6.4)=>(6.5): additive errors although the
condition number of e~ is r^{-2};  (b) the phase of the iterated kernel on neighbourhoods of p-spheres and its reduction
to R^p, (6.10).  mpmath is used for (b)."""
import numpy as np
from numpy.linalg import norm, qr, svd
import mpmath as mp
from check_partC import Moeb, J, Rm, rand_O, rand_plane, vv, Fsp, tilde, direction, dist, P, rng


def transport(d, p, N, r, w1):
    """random word e_1..e_N; subspaces L_i with d(L_i, e~_{i+1} L_{i+1}) <= w1, chosen as subspaces (not via directions)."""
    es = []
    while len(es) < N:
        q = rng.normal(size=d); q = q / norm(q) * rng.uniform(.5, 1)
        pp = rng.normal(size=d); pp = pp / norm(pp) * rng.uniform(.5, 1)
        if es and norm(pp - es[-1].q) < .5:
            continue
        es.append(Moeb(pp, q, r, rand_O(d)))
    # points of the path
    while True:
        xN = rng.normal(size=d); xN /= norm(xN)
        if norm(xN - es[-1].q) > .5:
            break
    while True:
        y0 = rng.normal(size=d); y0 /= norm(y0)
        if norm(y0 - es[0].p) > .5:
            break
    X = [None] * (N + 1); Y = [None] * (N + 1)
    X[N] = xN
    for i in range(N - 1, -1, -1):
        X[i] = es[i](X[i + 1])
    Y[0] = y0
    for i in range(1, N + 1):
        Y[i] = es[i - 1].inv()(Y[i - 1])
    U = rand_plane(p, d)
    L = np.column_stack([Fsp(X[N], U), vv(Y[N])])
    UN = U
    worst = 0
    for i in range(N - 1, -1, -1):
        t = tilde(es[i], d)
        L2 = t @ L
        L2, _ = qr(L2)
        E = rng.normal(size=(d + 2, d + 2)); E /= norm(E, 2)
        Lnew, _ = qr((np.eye(d + 2) + w1 / 2 * E) @ L2)
        # re-anchoring (Lemma 3(c)): replace L by L° containing v(X_i), v(Y_i)
        a, b = Lnew @ Lnew.T @ vv(X[i]), Lnew @ Lnew.T @ vv(Y[i])
        q2, _ = qr(np.column_stack([a, b, Lnew]))
        # orthogonal complement of span(a,b) in Lnew
        pr = Lnew - q2[:, :2] @ (q2[:, :2].T @ Lnew)
        u, s, _ = svd(pr, full_matrices=False)
        Lo = np.column_stack([vv(X[i]), vv(Y[i]), u[:, :p]])
        worst = max(worst, dist(Lo, L2))
        L = Lo
    U0 = direction(L, X[0])
    g = es[0]
    for e in es[1:]:
        g = g * e
    err = dist(U0, g.O @ Rm(X[N] - g.q) @ UN)
    return worst, err


def phase_test(d, p, k, tau, s, w1, s1size, trials=5):
    """second difference of T log|y'-m(x)|^2 against 2 T lam-type main term in R^p"""
    mp.mp.dps = 80
    out = []
    for _ in range(trials):
        Vs = [rand_O(d) for _ in range(k + 1)]           # V_h = first p columns
        # matrices X_h = |X_h| V_{h-1} exp(Z) H V_h^T ;   total O_m = X_1..X_k/|..| O_{a_k}
        O = np.eye(d); Oh = np.eye(p)
        for h in range(1, k + 1):
            H = np.zeros((d, d)); H[:p, :p] = rand_O(p); H[p:, p:] = rand_O(d - p)
            B = rng.normal(size=(d - p, p)); B *= w1 / norm(B, 2)
            Z = np.zeros((d, d)); Z[p:, :p] = B; Z[:p, p:] = -B.T
            lamb, W = np.linalg.eig(Z)
            ez = np.real(W @ np.diag(np.exp(lamb)) @ np.linalg.inv(W))
            O = O @ Vs[h - 1] @ ez @ H @ Vs[h].T
            Oh = Oh @ H[:p, :p]
        lam = tau ** (2 * k + 1)
        pm = np.zeros(d); qm = np.zeros(d); qm[0] = 3.0
        V0, Vk = Vs[0], Vs[k]
        # points: xi = J(y'-pm) in xi0 + s1 + eta1, u = J(x-qm) in u0 + s2 + eta2
        xi0 = rng.normal(size=d); xi0 /= norm(xi0)
        u0 = rng.normal(size=d); u0 /= norm(u0)
        s1 = rng.normal(size=p); s1 *= s1size / norm(s1)
        eta1 = rng.normal(size=d - p); eta1 *= s * s1size / norm(eta1)
        s2 = rng.normal(size=p); s2 *= .5 / norm(s2)
        eta2 = rng.normal(size=d - p); eta2 *= w1 / norm(eta2)
        xi = xi0 + V0[:, :p] @ s1 + V0[:, p:] @ eta1
        u = u0 + Vk[:, :p] @ s2 + Vk[:, p:] @ eta2
        mv = lambda a: [mp.mpf(float(t)) for t in a]
        OO = [[mp.mpf(float(O[i, j])) for j in range(d)] for i in range(d)]
        lamm = mp.mpf(lam)

        def jj(v):
            n = sum(t * t for t in v)
            return [t / n for t in v]

        def logq(xiv, uv):
            y = jj(xiv)                        # y' - pm
            mx = [lamm * sum(OO[i][j] * uv[j] for j in range(d)) for i in range(d)]   # m(x)-pm
            return mp.log(sum((y[i] - mx[i]) ** 2 for i in range(d)))

        xi_, xi0_, u_, u0_ = mv(xi), mv(xi0), mv(u), mv(u0)
        D2 = logq(xi_, u_) - logq(xi0_, u_) - logq(xi_, u0_) + logq(xi0_, u0_)
        main = -2 * lamm * mp.mpf(float(s1 @ Oh @ s2))
        out.append(float(abs(D2 - main) / lamm / (s1size * w1 ** 2)))
    return max(out)


if __name__ == '__main__':
    for d, p in ((5, 2), (7, 3)):
        for r in (1e-2, 1e-3):
            for N in (5, 20):
                w1 = 1e-7 if r == 1e-2 else 1e-8
                res = [transport(d, p, N, r, w1) for _ in range(20)]
                print('transport d=%d p=%d r=%.0e N=%2d w1=%.0e: max step d(L_i°,e~L)/w1=%.2f, direction error/(N w1)=%.2f'
                      % (d, p, r, N, w1, max(a for a, b in res) / w1, max(b for a, b in res) / (N * w1)))
    for d, p in ((5, 2), (7, 3)):
        for w1 in (1e-2, 1e-3, 1e-4):
            print('phase d=%d p=%d k=3 w1=%.0e: |second difference - main term|/(lam |s1| w1^2) = %.2f'
                  % (d, p, w1, phase_test(d, p, 3, 1e-4, w1 / 3, w1, 0.05)))
