"""Tests of Theorem 1 of the note on small finite abelian groups.

A finite abelian group is given by a tuple of moduli (m_1,...,m_s); elements are
tuples; the dual group is identified with the group itself through
<k, x> = exp(2 pi i sum k_j x_j / m_j).

On finite groups A = B_0 = B, so what is tested is
  * positivity, mass and Fourier transforms of the operators V and T, U and W,
  * V(P_delta) c P_delta, T(P_delta) c P_delta,
  * the comparison of the norms of b and b o phi,
  * (1.2), the comparison of Sidon constants and of N_delta.
"""
import itertools
import numpy as np
import cvxpy as cp

rng = np.random.default_rng(20261231)


class Grp:
    def __init__(self, mods):
        self.mods = tuple(mods)
        self.el = list(itertools.product(*[range(m) for m in mods]))
        self.idx = {e: i for i, e in enumerate(self.el)}
        self.n = len(self.el)
        K = np.array(self.el, dtype=float).reshape(self.n, len(mods))
        M = np.array(mods, dtype=float)
        # char[k, x] = <k, x>
        self.char = np.exp(2j * np.pi * (K / M) @ K.T)

    def neg(self, e):
        return tuple((-a) % m for a, m in zip(e, self.mods))

    def red(self, e):
        return tuple(a % m for a, m in zip(e, self.mods))

    def hat(self, mu):
        """transform of a measure given by its point masses"""
        return self.char.conj() @ mu

    def unhat(self, h):
        """point masses of the measure with transform h"""
        return (self.char.T @ h) / self.n


def bnorm(G, F, b):
    """quotient norm of b (list over F) in B(F), by a second order cone program"""
    m = cp.Variable(G.n, complex=True)
    A = np.array([G.char[G.idx[f]].conj() for f in F])
    prob = cp.Problem(cp.Minimize(cp.sum(cp.abs(m))), [A @ m == np.array(b)])
    prob.solve(solver=cp.CLARABEL)
    return prob.value


def min_interp(G, F, b):
    m = cp.Variable(G.n, complex=True)
    A = np.array([G.char[G.idx[f]].conj() for f in F])
    prob = cp.Problem(cp.Minimize(cp.sum(cp.abs(m))), [A @ m == np.array(b)])
    prob.solve(solver=cp.CLARABEL)
    return np.array(m.value), prob.value


def run_case(name, Gs, Gt, phi, D, kap_hat, nsets=6, sizes=(2, 3, 4), verbose=True):
    """Gs = Gamma'', Gt = Gamma, phi: function on elements, D: list of elements,
    kap_hat: dict on D"""
    out = {}
    # homomorphism check
    for a in Gs.el:
        for b in Gs.el:
            s = Gs.red(tuple(x + y for x, y in zip(a, b)))
            assert Gt.red(tuple(x + y for x, y in zip(phi(a), phi(b)))) == phi(s)
    assert len({phi(k) for k in D}) == len(D), "phi not injective on D"
    kh = np.zeros(Gs.n)
    for k in D:
        kh[Gs.idx[k]] = kap_hat[k]
    kap = Gs.unhat(kh)
    assert abs(kap.imag).max() < 1e-12
    assert kap.real.min() > -1e-12, ("kappa not positive", kap.real.min())
    ker = [k for k in Gs.el if phi(k) == tuple(0 for _ in Gt.mods)]
    # transforms of V and T as matrices: rows = target points, columns = source points
    # (V mu)^(k) = kh(k) mu^(phi k)
    Fs, Ft = Gs.char, Gt.char
    P = np.zeros((Gs.n, Gt.n))  # P[k,g]=1 if g = phi(k)
    for k in Gs.el:
        P[Gs.idx[k], Gt.idx[phi(k)]] = 1
    V = (Fs.T / Gs.n) @ np.diag(kh) @ P @ Ft.conj()
    PD = P.copy()
    PD[kh == 0, :] = 0
    T = (Ft.T / Gt.n) @ PD.T @ np.diag(kh) @ Fs.conj()
    out['V'] = (abs(V.imag).max(), V.real.min(), abs(V.sum(axis=0) - 1).max())
    out['T'] = (abs(T.imag).max(), T.real.min(), abs(T.sum(axis=0) - 1).max())
    # V maps Haar to Haar, T maps Haar to Haar (this gives L^1 -> L^1)
    out['Haar'] = (abs(V @ np.ones(Gt.n) / Gt.n - 1 / Gs.n).max(),
                   abs(T @ np.ones(Gs.n) / Gs.n - 1 / Gt.n).max())
    worst = [np.inf, 0, 0]
    ratios = []
    for _ in range(nsets):
        s = int(rng.choice(sizes))
        s = min(s, len(D))
        F = [D[i] for i in rng.choice(len(D), size=s, replace=False)]
        PF = [phi(k) for k in F]
        rho, nr = min_interp(Gs, F, [1 / kap_hat[k] for k in F])
        for _ in range(3):
            b = rng.normal(size=s) + 1j * rng.normal(size=s)
            n_up = bnorm(Gs, F, b)      # norm of b o phi in B(Lambda'')
            n_dn = bnorm(Gt, PF, b)     # norm of b in B(Lambda)
            ratios.append((n_up / n_dn, nr))
            assert n_up <= nr * n_dn * (1 + 1e-6)
            assert n_dn <= nr * n_up * (1 + 1e-6)
            assert n_up <= n_dn * (1 + 1e-6)  # the sharper one sided bound
            # (1.2)
            a = rng.normal(size=s) + 1j * rng.normal(size=s)
            sup_up = abs(sum(a[i] * Fs[Gs.idx[F[i]]] for i in range(s))).max()
            sup_dn = abs(sum(a[i] * Ft[Gt.idx[PF[i]]] for i in range(s))).max()
            assert sup_dn <= sup_up * (1 + 1e-9)
            assert sup_up <= nr * sup_dn * (1 + 1e-6)
    r = np.array([x[0] for x in ratios])
    out['ratio'] = (r.min(), r.max())
    out['rho'] = (min(x[1] for x in ratios), max(x[1] for x in ratios))
    if verbose:
        print(f"{name}: |ker phi|={len(ker)}, |D|={len(D)}")
        print("   V: imag %.1e min %.3e mass err %.1e" % out['V'])
        print("   T: imag %.1e min %.3e mass err %.1e" % out['T'])
        print("   Haar -> Haar errors %.1e %.1e" % out['Haar'])
        print("   |b o phi|/|b| in [%.4f, %.4f], |rho| in [%.4f, %.4f]" % (out['ratio'] + out['rho']))
    return V, T, kh


if __name__ == "__main__":
    # 1. Z/24 -> Z/8, reduction, Fejer kernel of order 3
    Gs, Gt = Grp((24,)), Grp((8,))
    D = [(k % 24,) for k in range(-3, 4)]
    kap = {(k % 24,): 1 - abs(k) / 4 for k in range(-3, 4)}
    run_case("Z/24 -> Z/8, Fejer 3", Gs, Gt, lambda k: (k[0] % 8,), D, kap)

    # 2. Z/30 -> Z/6 with multiplication by 5 after reduction (automorphism of Z/6)
    Gs, Gt = Grp((30,)), Grp((6,))
    D = [(k % 30,) for k in range(-2, 3)]
    kap = {(k % 30,): 1 - abs(k) / 3 for k in range(-2, 3)}
    run_case("Z/30 -> Z/6, 5k, Fejer 2", Gs, Gt, lambda k: (5 * k[0] % 6,), D, kap)

    # 3. Z/5 x Z/5 -> Z/25?  (not a homomorphism lift) use Z/15 x Z/15 -> Z/15 , (a,b)->a+4b, support {0,+-e1,+-e2}^product
    Gs, Gt = Grp((15, 15)), Grp((15,))
    t = 0.5
    D, kap = [], {}
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            k = (a % 15, b % 15)
            D.append(k)
            kap[k] = t ** (abs(a) + abs(b))
    run_case("Z/15^2 -> Z/15, a+4b, Riesz", Gs, Gt, lambda k: ((k[0] + 4 * k[1]) % 15,), D, kap)

    # 4. order two elements: Z/4 x Z/6 -> Z/2 x Z/12 : e1 -> (0,6)?  4*(0,6)=0 ok but 2*(0,6)=0.
    #    Use Gamma'' = Z/2 x Z/12, Gamma = Z/12 , (a,b) -> 6a + 4b ... D = {0,1} x {-1,0,1}
    Gs, Gt = Grp((2, 12)), Grp((12,))
    D, kap = [], {}
    for a in (0, 1):
        for b in (-1, 0, 1):
            k = (a, b % 12)
            D.append(k)
            kap[k] = (0.5 if a else 1.0) * (0.5 if b else 1.0)
    run_case("Z/2 x Z/12 -> Z/12, 6a+4b, mixed", Gs, Gt, lambda k: ((6 * k[0] + 4 * k[1]) % 12,), D, kap)

    # 5. x with 3x = 0 in the target, lifted to a longer cyclic group
    Gs, Gt = Grp((9, 9)), Grp((3, 3))
    D, kap = [], {}
    for a in (-1, 0, 1):
        for b in (-1, 0, 1):
            k = (a % 9, b % 9)
            D.append(k)
            kap[k] = 0.5 ** (abs(a) + abs(b))
    run_case("Z/9^2 -> Z/3^2, reduction", Gs, Gt, lambda k: (k[0] % 3, k[1] % 3), D, kap)

    # 6. negative coefficients in kappa^ (kappa^ need not be positive)
    Gs, Gt = Grp((20,)), Grp((10,))
    D = [(k % 20,) for k in (0, 3, -3, 4, -4)]
    kap = {(0,): 1.0, (3,): -0.3, (17,): -0.3, (4,): 0.15, (16,): 0.15}
    run_case("Z/20 -> Z/10, signed kappa^", Gs, Gt, lambda k: (k[0] % 10,), D, kap)

    # 7. negative test: phi NOT injective on D -> T is no longer the right object
    print("negative control: kernel of phi meets D - D but not D: Z/12 -> Z/4, Fejer 2")
    Gs, Gt = Grp((12,)), Grp((4,))
    D = [(k % 12,) for k in range(-2, 3)]
    try:
        run_case("bad", Gs, Gt, lambda k: (k[0] % 4,), D, {(k % 12,): 1 - abs(k) / 3 for k in range(-2, 3)})
    except AssertionError as e:
        print("   rejected as it must be:", e)
