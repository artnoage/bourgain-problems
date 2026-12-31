"""Monte Carlo attack on Lemma 10 (evidence only, not a proof).
Two or three strongly overlapping (resonant) sites, constant profile a_x = a, no cut-off (all sites within logarithmic range).
u = U^T q, q_x uniform in the disc |q_x|^2 <= a (alpha0 = 0) or in the annulus, h_x uniform in an interval of length w = a^{33/32}.
omega^B is replaced by its leading part lambda + S h + B xi; the corrections are O(a^2) << nu.

(1)  P( |u_j|^2 < a^{1+kappa} )                         claim: <= C a^kappa
(2)  P( (1) holds, box B x {(g,theta0)} not in U )      claim: <= 8 sum_x a_x^{1/4}
(3)  sup_c P( (1) holds, |l.(S h + B xi) - c| < 2 nu )  claim: <= 16 nu / t = 16 a^{7/32}   (for EVERY value c of -l.lambda)
In (3) the supremum over c is taken with a histogram of width 4 nu (at most a factor 2 is lost).
"""
import numpy as np, itertools, sys
rng = np.random.default_rng(1)
kap = 1/32

def setup(Vsites, b):
    n = len(Vsites)
    H = np.diag(np.array(Vsites, float)) + np.diag(np.ones(n-1), 1) + np.diag(np.ones(n-1), -1)
    lam, U = np.linalg.eigh(H)          # columns = eigenvectors
    S = (U**2).T                        # S[j,x]
    b = np.array(b, float)
    G = (S**2) @ b
    B = 2 * S @ np.diag(b) @ S.T - np.diag(G)
    return lam, U, S, G, B, b

def run(name, Vsites, b, ls, a_list, alpha0=0.0, M=4_000_000, reps=5):
    lam, U, S, G, B, b = setup(Vsites, b)
    n = len(Vsites)
    print(f"--- {name}:  det B = {np.linalg.det(B):+.4f}, G = {np.round(G,3)}, alpha0 = {alpha0}")
    print("   identity  B - 2 S b S^T + diag(G) = 0 :", np.abs(B - 2*S@np.diag(b)@S.T + np.diag(G)).max())
    for l in ls:
        l = np.array(l)
        print("   l =", l, " |B l| =", round(float(np.abs(B@l).max()), 4), " |S^T l| =", round(float(np.abs(S.T@l).max()), 4))
    for a in a_list:
        nu, tau, t, w = a**(41/32), a**(42/32), a**(34/32), a**(33/32)
        f1 = f2 = tot = 0
        hist = {tuple(l): None for l in ls}
        for _ in range(reps):
            r2 = a * (alpha0 + (1-alpha0) * rng.random((M, n)))
            q = np.sqrt(r2) * np.exp(2j*np.pi*rng.random((M, n)))
            pos = rng.random((M, n))                      # V position in the interval Q_x (0..1)
            h = w * (pos - 0.3)                           # V^0 at relative position 0.3
            u = q @ U
            xi = np.abs(u)**2
            ok1 = (xi >= a**(1+kap)).all(axis=1)
            f1 += (~ok1).sum(); tot += M
            # (2)
            v = np.abs(G) * xi
            k = np.floor(v / (2*tau))
            lo, hi = 2*tau*k/np.abs(G), 2*tau*(k+1)/np.abs(G)
            sg = np.sign(b)
            bad = np.zeros(M, bool)
            ph = u / np.abs(u)
            for corner in itertools.product([0, 1], repeat=n):
                c = np.array(corner)
                xt = np.where(c == 0, lo, hi)
                ht = h - 2 * ((xt - xi) @ S) * b
                p = ht / w + 0.3
                bad |= ((p < 0) | (p > 1)).any(axis=1)
                qt = (np.sqrt(np.maximum(xt, 0)) * ph) @ U.T
                r = np.abs(qt)**2
                bad |= ((r > a) | (r < alpha0*a)).any(axis=1)
            f2 += (bad & ok1).sum()
            # (3)
            om = h @ S.T + xi @ B.T
            for l in ls:
                val = (om @ np.array(l))[ok1]
                R = np.abs(np.array(l)).sum() * 4 * a * np.abs(b).max()
                nb = int(np.ceil(2*R/(4*nu)))
                nb = min(nb, 20_000_000)
                hh, _ = np.histogram(val, bins=nb, range=(-R, R))
                hist[tuple(l)] = hh if hist[tuple(l)] is None else hist[tuple(l)] + hh
        s = f"  a=1e{int(round(np.log10(a)))}: (1) {f1/tot:.4f} [n a^kap = {n*a**kap:.4f}];  (2) {f2/tot:.2e} [8 n a^(1/4) = {8*n*a**.25:.2e}];  (3) "
        for l in ls:
            s += f"l={list(l)}: {hist[tuple(l)].max()/tot:.2e}  "
        s += f"[16 nu/t = {16*nu/t:.2e}]"
        print(s, flush=True)

A = [1e-4, 1e-6, 1e-8, 1e-10]
# two sites: V1 - V2 = sqrt 2: det B = 0 and B(1,-1) = 0
run("two sites, B singular", [np.sqrt(2), 0.0], [1, 1], [(1, -1), (3, -2), (1, 1)], A)
# two sites, exact degeneracy of the potential (complete overlap, S(1,-1) = 0)
run("two sites, equal potentials", [0.0, 0.0], [1, 1], [(1, -1), (3, -2)], A)
run("two sites, equal potentials, annulus", [0.0, 0.0], [1, 1.7], [(1, -1), (3, -2)], A, alpha0=0.5)
# three sites, nearly symmetric trimer
run("three sites, trimer", [0.02, 0.0, 0.05], [1, 1, 1], [(1, -2, 1), (1, 0, -1), (2, -1, 0)], A)
