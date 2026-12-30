"""Tests of (4.12), Lemma 4.3, 4.4 and (4.17) in the true geometry (k_i, Y_a, J^0) with (W3) satisfied RIGOROUSLY for all p.
The truncation is narrower than in the note: Upsilon(r) = 1 + 0.1 tanh((r-1)/0.1), range (0.9,1.1), 0 < Upsilon' <= 1, |Upsilon''| <= 7.7.
The lemmas use only (W1)-(W4), so this is an admissible variant.  With J0 >= kappa and w_i <= lock*1.1^|k_i|:
|d_p^2 W_L| <= (number of locks)*lock*1.1^|k|*[ (|k|/(0.9 kappa))^2 + 7.7|k|/(0.9 kappa^2) ]; this bound is printed and must be < 0.45.
Then H(.,x) is convex, D_x is convex and the point with p = M^{-1}(t v + dW), H = E, t > 0 is the unique maximizer.
Every sample whose iteration does not converge to 1e-14 is counted."""
import sys, runpy
import numpy as np
import true_geometry as tg


class Model3(tg.Model):
    count = [0, 0]  # calls, not converged

    @staticmethod
    def ups(r):
        r = np.asarray(r, float)
        return 1 + 0.1 * np.tanh((r - 1) / 0.1)

    def parts(s, c, varpi, x):
        # pendulum factor without truncation (|varpi| <= 1/6 is all that matters; m_P as in (4.13)), clipped smoothly far away
        J = s.J0 * s.ups(1 + (s.C @ c) / s.J0)
        u2 = min(varpi * varpi, 1 / 36)
        mP = (1 - u2) * (1 - 9 * u2) ** 3
        A = np.exp(s.absY @ np.log(J / s.kap))
        w = s.lock * np.exp(s.absk @ np.log(J) - s.logref)
        y = s.C @ x[:-1]
        psi = s.Y @ y
        WP = s.mu * mP * (1 + s.eps0 * (A * np.cos(2 * psi)).sum()) * np.sin(x[-1]) ** 2
        WL = (w * np.sin(s.k @ y) ** 2).sum()
        return WP, WL, A, w, mP, psi

    def WG(s, P, x, only_locks):
        """W and its gradient in the pairing coordinates (analytic)"""
        r = 1 + (s.C @ P[:-1]) / s.J0
        th = np.tanh((r - 1) / 0.1)
        ups, dups = 1 + 0.1 * th, 1 - th * th
        dlog = dups / (s.J0 * ups)                      # d log J_nu / d p_nu
        lJ = np.log(s.J0 * ups)
        y = s.C @ x[:-1]
        w = s.lock * np.exp(s.absk @ lJ - s.logref) * np.sin(s.k @ y) ** 2
        WL = w.sum(); gJ = (w @ s.absk) * dlog
        g = np.zeros(len(P))
        W = WL
        if not only_locks:
            vp = P[-1]; u2 = vp * vp
            assert u2 < 1 / 36
            mP = (1 - u2) * (1 - 9 * u2) ** 3
            dm = -2 * vp * (1 - 9 * u2) ** 3 - 54 * vp * (1 - u2) * (1 - 9 * u2) ** 2
            Ac = np.exp(s.absY @ (lJ - np.log(s.kap))) * np.cos(2 * (s.Y @ y))
            s2 = np.sin(x[-1]) ** 2
            W += s.mu * mP * (1 + s.eps0 * Ac.sum()) * s2
            gJ = gJ + s.mu * mP * s.eps0 * s2 * (Ac @ s.absY) * dlog
            g[-1] = s.mu * dm * (1 + s.eps0 * Ac.sum()) * s2
        g[:-1] = s.C.T @ gJ
        return W, g

    def L(s, x, v, potential=None, it=200):
        Mi = np.ones(len(v)); Mi[-1] = 1 / 20
        P = np.zeros(len(v)); err = np.inf
        s.count[0] += 1
        for k in range(it):
            Wv, g = s.WG(P, x, potential is not None)
            a = 0.5 * (Mi * v * v).sum(); b = (Mi * v * g).sum(); c = 0.5 * (Mi * g * g).sum() - Wv - tg.Een
            disc = b * b - 4 * a * c
            if not disc > 0:
                err = np.inf
                break
            Pn = Mi * ((-b + np.sqrt(disc)) / (2 * a) * v + g)
            err = np.abs(Pn - P).max(); P = Pn
            if err < 2e-16:
                break
        if not err < 1e-14:
            s.count[1] += 1
            return np.nan, P
        return P @ v, P


# check of the analytic gradient against differences
_M = Model3(2, 4, 1e-3, 1e-2, 1e-6); _r = np.random.default_rng(0)
_P = np.concatenate([_r.normal(size=_M.nv + 2) * 0.01, [0.01]]); _x = np.concatenate([_r.normal(size=_M.nv), _r.normal(size=2) * 5, [1.0]])
print("analytic gradient against central differences: max difference %.1e (size of the gradient %.1e)" % (
    np.abs(_M.WG(_P, _x, False)[1] - _M.dW(_P, _x)).max(), np.abs(_M.WG(_P, _x, False)[1]).max()))


tg.Model = Model3


def bound(B, m, lock):
    kap = float(B) ** (-m); K = 8 * (B + 1)
    return (5 * m - 3) * lock * 1.1 ** K * ((K / (0.9 * kap)) ** 2 + 7.7 * K / (0.9 * kap ** 2))


for (B, m, mu, eps0, lock, n) in ((2, 4, 1e-3, 1e-7, 1e-8, 20000), (3, 4, 1e-3, 1e-8, 1e-10, 20000), (2, 8, 1e-3, 1e-8, 1.5e-11, 10000)):
    print(f"--- bound of |d_p^2 W_L| for all p: {bound(B, m, lock):.3f} (must be < 0.45)", flush=True)
    Model3.count[:] = [0, 0]
    tg.tests(B, m, mu, eps0, lock, n)
    print(f"      evaluations of L: {Model3.count[0]}, not converged: {Model3.count[1]}", flush=True)
sys.argv = ["lemma44_curves.py", "1e-8", "3000"]
Model3.count[:] = [0, 0]
runpy.run_path("lemma44_curves.py", run_name="__main__")
print(f"      evaluations of L: {Model3.count[0]}, not converged: {Model3.count[1]}", flush=True)
