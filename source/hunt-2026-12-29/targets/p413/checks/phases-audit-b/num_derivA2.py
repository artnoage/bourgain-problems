"""Check of the inputs of the second derivation A (claim for zeta = i) in the small mode model of 25.6.
For the eigenfunctions at s1 and at s0 (both signs):
 (a) |psi_a^{[+-s1]} - sign psi_a^{[+-s0]}| / s1 for K0/2 <= |a-p/2| (Lemma 25.3 predicts <= C k^3);
 (b) the smallest |e_{a,p-a}(s1)| / s1 for the flat modes with |a-p/2| >= Mt/2;
 (c) the identity (e_ac(s1)-E) <Psi^1_ac,v> = <Psi^1_ac,z> + <Psi^1_ac,P(H^1-E)v>, z = (1-P)(H^1-H_0)v, |z| <= C s1, for random v in F."""
import numpy as np
from num_modes import Model

np.set_printoptions(linewidth=170, precision=2)
rng = np.random.default_rng(3)
lam = 10.0
for phi in (0.5, 0.5001, 0.501):
    for p in (0, 1):
        k, b0, K0 = 16, 9, 10.0
        for s1 in (0.7e-2, 0.7e-3, 0.7e-4, abs(phi - 0.5) if phi != 0.5 else 0.7e-5):
            M0 = Model(lam, phi, {0: 3.0}, p, k=k, b0=b0, Lc=3, K0=K0, s0=1e-7)
            M1 = Model(lam, phi, {0: 3.0}, p, k=k, b0=b0, Lc=3, K0=K0, s0=s1, drop_far_diag=False)
            far = np.array([i for i, a in enumerate(M0.a) if abs(a - p / 2) >= K0 / 2])
            d = lambda A, B: np.minimum(np.linalg.norm(A - B, axis=0), np.linalg.norm(A + B, axis=0))
            r = np.maximum(d(M0.psi, M1.psi), d(M0.ph, M1.ph))[far] / s1
            fl = np.array([abs(M1.eps[i] + M1.nu[M1.idx[p - a]]) for i, a in enumerate(M1.a) if abs(a - p / 2) >= 1.5]) / s1
            # full-space check of the identity with explicit two-particle functions on the box n x n
            m = M0.m
            G0 = np.einsum('ia,ja->ija', M0.psi[:, M0.ia], M0.ph[:, M0.ic]).reshape(m * m, -1)
            v = G0 @ rng.normal(size=G0.shape[1]); v /= np.linalg.norm(v)
            V = v.reshape(m, m)
            H1 = lambda W, s: M0.h1(s) @ W + W @ M0.h2(s).T
            E = s1 ** 2
            P = lambda w: G0 @ (G0.T @ w)
            res = (H1(V, s1) - E * V).ravel()
            z = ((H1(V, s1) - H1(V, 1e-7)).ravel()); z = z - P(z)
            Pr = P(res)
            G1 = np.einsum('ia,ja->ija', M1.psi[:, M1.ia], M1.ph[:, M1.ic]).reshape(m * m, -1)
            lhs = (M1.e - E) * (G1.T @ v)
            err = np.abs(lhs - G1.T @ z - G1.T @ Pr).max()
            reg = "" if phi == 0.5 or abs(s1 - abs(phi - 0.5)) > 1e-12 else "  [s1 = eta: NOT regular]"
            print(f"phi={phi} p={p} s1={s1:.0e}: (a) max/median |psi(s1)-psi(s0)|/s1 = {r.max():.2f}/{np.median(r):.2f} (k^3={k**3});  (b) min |e_flat(s1)|/s1 = {fl.min():.3f};  (c) identity error {err:.1e}, |z|/s1 = {np.linalg.norm(z)/s1:.2f}{reg}", flush=True)
