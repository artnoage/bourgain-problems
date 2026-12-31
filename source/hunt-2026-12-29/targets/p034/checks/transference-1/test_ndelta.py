"""S(F) against S(phi F) and N_delta(F) against N_delta(phi F) (Theorem 1 (b)).

Both quantities are maxima of convex functions; they are computed by alternating
maximisation with many random starts.  This gives lower bounds which are sharp in
such small examples (checked: the best value is reached from many starts).
"""
import numpy as np
import cvxpy as cp
from test_theorem1 import Grp, min_interp

rng = np.random.default_rng(7)


class NSolver:
    def __init__(self, G, F):
        self.G, self.F = G, F
        self.s = len(F)
        self.C = np.array([G.char[G.idx[f]] for f in F])  # values of the characters
        # problem in a : max Re sum w_k a_k, |sum a_k k(x)| <= 1
        self.a = cp.Variable(self.s, complex=True)
        self.w = cp.Parameter(self.s, complex=True)
        self.pa = cp.Problem(cp.Maximize(cp.real(self.w @ self.a)),
                             [cp.abs(self.C.T @ self.a) <= 1])
        # problem in nu
        self.nu = cp.Variable(G.n, nonneg=True)
        self.v = cp.Parameter(G.n)
        self.delta = cp.Parameter(nonneg=True)
        rest = [i for i, e in enumerate(G.el) if any(e)]
        H = G.char[rest]
        self.pn = cp.Problem(cp.Maximize(self.v @ self.nu),
                             [cp.sum(self.nu) == 1, cp.abs(H @ self.nu) <= self.delta])

    def best_a(self, w):
        self.w.value = np.array(w, dtype=complex)
        self.pa.solve(solver=cp.CLARABEL)
        return self.pa.value, np.array(self.a.value)

    def sidon(self, starts=12):
        best, vals = 0, []
        for _ in range(starts):
            z = np.exp(2j * np.pi * rng.random(self.s))
            old = -1
            for _ in range(60):
                val, a = self.best_a(z)
                val = abs(a).sum()
                if val < old + 1e-9:
                    break
                old = val
                z = np.where(abs(a) > 1e-12, a.conj() / np.maximum(abs(a), 1e-12), z)
            vals.append(val)
            best = max(best, val)
        return best, np.mean(np.array(vals) > best - 1e-5)

    def ndelta(self, delta, starts=12):
        self.delta.value = delta
        best, vals = 0, []
        for _ in range(starts):
            a = rng.normal(size=self.s) + 1j * rng.normal(size=self.s)
            a /= abs(self.C.T @ a).max()
            old = -1
            for _ in range(60):
                self.v.value = (self.C.T @ a).real
                self.pn.solve(solver=cp.CLARABEL)
                nu = np.array(self.nu.value)
                w = self.C @ nu
                val, a = self.best_a(w)
                if val < old + 1e-9:
                    break
                old = val
            vals.append(val)
            best = max(best, val)
        return best, np.mean(np.array(vals) > best - 1e-5)


def case(name, Gs, Gt, phi, D, kap, sets, deltas=(0.05, 0.15, 0.3, 0.6)):
    print(name)
    for F in sets:
        PF = [phi(k) for k in F]
        rho, nr = min_interp(Gs, F, [1 / kap[k] for k in F])
        A, B = NSolver(Gs, F), NSolver(Gt, PF)
        s1, c1 = A.sidon()
        s2, c2 = B.sidon()
        ok = s1 <= s2 * (1 + 1e-5) and s2 <= nr * s1 * (1 + 1e-5)
        line = "  F=%s |rho|=%.3f S(F)=%.4f S(phiF)=%.4f %s" % (F, nr, s1, s2, "ok" if ok else "VIOLATION")
        print(line)
        assert ok
        for d in deltas:
            n1, e1 = A.ndelta(d)
            n2, e2 = B.ndelta(d)
            ok = n1 <= nr * n2 * (1 + 1e-5) and n2 <= nr ** 2 * n1 * (1 + 1e-5)
            print("      delta=%.2f N(F)=%.4f N(phiF)=%.4f ratio=%.3f  hit rates %.2f %.2f %s"
                  % (d, n1, n2, n2 / n1, e1, e2, "ok" if ok else "VIOLATION"))
            assert ok


if __name__ == "__main__":
    Gs, Gt = Grp((24,)), Grp((8,))
    D = [(k % 24,) for k in range(-3, 4)]
    kap = {(k % 24,): 1 - abs(k) / 4 for k in range(-3, 4)}
    case("Z/24 -> Z/8, Fejer 3", Gs, Gt, lambda k: (k[0] % 8,), D, kap,
         [[(1,), (2,)], [(1,), (2,), (3,)], [(1,), (23,), (3,)], [(1,), (22,), (2,), (3,)]])

    Gs, Gt = Grp((2, 12)), Grp((12,))
    D, kap = [], {}
    for a in (0, 1):
        for b in (-1, 0, 1):
            k = (a, b % 12)
            D.append(k)
            kap[k] = (0.5 if a else 1.0) * (0.5 if b else 1.0)
    case("Z/2 x Z/12 -> Z/12, 6a+4b", Gs, Gt, lambda k: ((6 * k[0] + 4 * k[1]) % 12,), D, kap,
         [[(1, 0), (0, 1)], [(1, 0), (0, 1), (1, 1)], [(1, 1), (1, 11), (0, 1), (0, 11)]])

    Gs, Gt = Grp((9, 9)), Grp((3, 3))
    D, kap = [], {}
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            k = (a % 9, b % 9)
            D.append(k)
            kap[k] = 0.5 ** (abs(a) + abs(b))
    case("Z/9^2 -> Z/3^2", Gs, Gt, lambda k: (k[0] % 3, k[1] % 3), D, kap,
         [[(1, 0), (0, 1), (1, 1)], [(1, 0), (8, 0), (0, 1), (1, 8)]], deltas=(0.1, 0.4))
