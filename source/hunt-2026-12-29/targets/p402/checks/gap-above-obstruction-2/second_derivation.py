"""Numerical test of the second derivation of Proposition 4.3 (audit, Section 6):
Step A: for A=Ad(g), g loxodromic with multiplier t, and ANY subspace U with
   dist(A w,U) <= e1 |w| on U, the spectral projections satisfy
   dist(Pi_- w,U) <= 2 rho R^2 e1 |w| with rho=t^(1/2), and
   dist(Pi_+ w,U) <= 2 rho R^2 e1 |w| with rho=t^(-1/2), R=max |(z-A)^-1| on |z|=rho;
   and ad(v(P)^v(Q)) = |P-Q|^2 (Pi_+ - Pi_-).
Step B+C: iota of v(P_j)^v(P_k) and of B' computed directly, compared with the defect.
U is random, or a perturbation of an invariant subspace.  Floating point, no proof.
Written by an AI agent; no human has checked it.
"""
import numpy as np
import itertools
from rigidity import gram, v_, setup, wedge_vec, ext2, ad_matrix, lox, orth

rng = np.random.default_rng(2026)


def dist_to(U, M):
    """max over unit w in span U of dist(M w, span U)"""
    MU = M @ U
    return np.linalg.norm(MU - U @ (U.conj().T @ MU), 2)


viol = 0; tests = 0; tight = 0
rows = {}
for (d, p) in ((5, 2), (7, 2), (8, 3), (10, 3)):
    G = gram(d); pairs, _ = setup(d); n2 = len(pairs)
    for rep in range(6):
        n = p + 2
        while True:
            pts = rng.normal(size=(2 * n, d)); pts *= rng.uniform(0.3, 1, size=(2 * n, 1)) / np.linalg.norm(pts, axis=1, keepdims=True)
            if rep % 2:                            # all fixed points on one round p-sphere
                w = rng.normal(size=(2 * n, p + 1)); w /= np.linalg.norm(w, axis=1, keepdims=True)
                pts = np.zeros((2 * n, d)); pts[:, :p + 1] = 0.8 * w
            if min(np.linalg.norm(x - y) for x, y in itertools.combinations(pts, 2)) > 0.1: break
        P, Q = pts[:n], pts[n:]
        ts = rng.uniform(0.03, 0.5, size=n)
        As, Xs = [], []
        for k in range(n):
            if rep % 2:                            # rotation part trivial: many invariant subspaces
                g = lox(P[k], Q[k], ts[k], np.eye(d), d)
            else:
                g = lox(P[k], Q[k], ts[k], orth(d), d)
            assert np.allclose(g @ v_(P[k]), v_(P[k]) / ts[k], atol=1e-7 / ts[k])
            As.append(ext2(g, pairs))
            Xs.append(ad_matrix(v_(P[k]), v_(Q[k]), G, pairs))
        PiPM = []
        for k in range(n):
            tau = np.sum((P[k] - Q[k]) ** 2); X = Xs[k]
            Pp = X @ (X + tau * np.eye(n2)) / (2 * tau ** 2); Pm = X @ (X - tau * np.eye(n2)) / (2 * tau ** 2)
            # they are the spectral projections of A
            assert np.allclose(Pp @ As[k], As[k] @ Pp, atol=1e-6) and np.allclose(tau * (Pp - Pm), X, atol=1e-7)
            Rr = {}
            for sgn, rho in (('+', ts[k] ** -0.5), ('-', ts[k] ** 0.5)):
                zs = rho * np.exp(2j * np.pi * np.arange(256) / 256)
                Rr[sgn] = (rho, max(1 / np.linalg.svd(z * np.eye(n2) - As[k], compute_uv=False)[-1] for z in zs))
                Pi = sum(z * np.linalg.inv(z * np.eye(n2) - As[k]) for z in zs) / len(zs)
                assert np.allclose(Pi.real, Pm if sgn == '-' else np.eye(n2) - Pp, atol=1e-5)
            PiPM.append((Pp, Pm, Rr))
        Bq, _ = np.linalg.qr(np.array([v_(x) for x in P]).T)
        iB = [ad_matrix(Bq[:, i], Bq[:, j], G, pairs) for i, j in itertools.combinations(range(n), 2)]
        Bfull = np.linalg.svd(np.array([v_(x) for x in pts]).T)
        rank = int(np.sum(Bfull[1] > 1e-9)); BB = Bfull[0][:, :rank]
        lam = np.array([wedge_vec(BB[:, i], BB[:, j], pairs) for i, j in itertools.combinations(range(rank), 2)]).T
        for eps in (None, 1e-2, 1e-4, 1e-6, 1e-8):
            for _ in range(6):
                if eps is None:
                    U = np.linalg.qr(rng.normal(size=(n2, rng.integers(1, n2))))[0]
                else:
                    U0 = np.linalg.qr(lam)[0]
                    if U0.shape[1] == n2: continue
                    U = np.linalg.qr(U0 + eps * rng.normal(size=U0.shape) / np.sqrt(n2))[0]
                defect = 0
                for k in range(n):
                    e1 = dist_to(U, As[k]); defect = max(defect, e1)
                    Pp, Pm, Rr = PiPM[k]
                    for M, sgn in ((np.eye(n2) - Pp, '+'), (Pm, '-')):
                        rho, R = Rr[sgn]
                        lhs, rhs = dist_to(U, M), 2 * rho * R ** 2 * e1
                        tests += 1; viol += lhs > rhs * (1 + 1e-9) + 1e-12
                        tight = max(tight, lhs / rhs)
                io = max(dist_to(U, M) for M in iB)
                key = (d, 'random' if eps is None else f"{eps:.0e}")
                rows[key] = max(rows.get(key, 0), io / defect)
print(f"Step A: {tests} inequalities, violations: {viol}, largest lhs/rhs = {tight:.3f}")
for d in (5, 7, 8, 10):
    print(f"d={d}: largest iota(B',U)/defect:", ', '.join(f"{k[1]}: {v:.2f}" for k, v in rows.items() if k[0] == d))
