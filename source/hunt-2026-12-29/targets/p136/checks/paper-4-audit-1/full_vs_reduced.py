"""Lemma 3.5 and the slow variables of Sections 4.8, 5.3, 6.4 by integration: the full equations in the coordinates zeta_n are integrated
and compared with the reduced system (3.21).  V_3 is replaced by a toy cubic function (KdV, NLS); BO is exact, with low modes present.
P is evaluated from its definition (3.2),(3.3) as a sum of complex monomials."""
import numpy as np
from scipy.integrate import solve_ivp
from check_cells import pte, tmc, sub
rng = np.random.default_rng(5)

class Pfun:
    """P restricted to the modes in 'modes' (all other zeta_n = 0): list of monomials coef * prod zeta^p * conj(zeta)^pb"""
    def __init__(self, cell, cs, modes):
        self.modes = list(modes); self.ix = {n: i for i, n in enumerate(self.modes)}; self.M = []
        for c in cs:
            D, Y, b, cp = cell(c); D1, Y1, _, _ = cell(cp)
            self.add(-1, {}, sub((1, D), (-2, D1))); self.add(-1, {b: 1}, Y1)
            one = lambda v, k: {n: k for n in v}
            mer = lambda *ds: {n: sum(d.get(n, 0) for d in ds) for n in set().union(*ds)}
            self.add(-1, mer(one(D, 1), one(Y, 1), one(Y1, 1)), sub((1, Y1), (-1, Y)))
            self.add(-1, mer(one(Y, 1), one(Y1, 1)), sub((1, Y1), (1, Y), (-1, D)))
            self.add(.5, one(Y, 2), sub((2, Y1), (-1, D))); self.add(.5, one(Y1, 2), sub((1, D), (-2, Y)))
    def add(self, co, I, k):
        S = set(I) | set(k)
        if not S <= set(self.modes): return
        n = sorted(S); ix = np.array([self.ix[x] for x in n]); i = np.array([I.get(x, 0) for x in n]); kk = np.array([k.get(x, 0) for x in n])
        self.M.append((co, ix, i + np.maximum(kk, 0), i + np.maximum(-kk, 0)))       # co * Re(zeta^p conj(zeta)^pb)
    def grad(self, z):
        """dP/d conj(zeta)"""
        g = np.zeros(len(z), complex)
        for co, ix, p, pb in self.M:
            zz = z[ix]; m = np.prod(zz ** p * np.conj(zz) ** pb)
            g[ix] += co / 2 * (m * pb / np.conj(zz) + np.conj(m) * p / np.conj(zz))   # Re m = (m + mbar)/2
        return g

def chain_sets(cell, c0, m):
    ch = [c0]
    while len(ch) < m + 2: ch.append(cell(ch[-1])[3])
    D = [cell(c)[0] for c in ch]; Y = [cell(c)[1] for c in ch]; bm = cell(ch[m])[2]
    E = sorted(set().union(*[set(D[j]) for j in range(m + 1)], *[set(Y[j]) for j in range(m + 2)]) | {bm})
    return ch, D, Y, bm, E

def reduced_rhs(m, D, Y, bm, E, J0, ka, epsq, gradPhi):
    """right side of P'=-dH/dX, X'=dH/dP for (3.21), with P_E from (3.8)"""
    ix = {n: i for i, n in enumerate(E)}; S = np.zeros((2 * m + 3, len(E)))
    for j in range(m + 1):
        for n, s in D[j].items(): S[j, ix[n]] = s
    for j in range(m + 2):
        for n, s in Y[j].items(): S[m + 1 + j, ix[n]] = s
    T = []                                              # monomials: exponents in J and the kind
    ind = lambda v: np.array([1.0 if n in v else 0.0 for n in E])
    for j in range(m): T.append((ind(D[j]) + 2 * ind(D[j + 1]), "e", j))
    T.append((ind({bm}) + ind(Y[m + 1]), "e", m))
    for j in range(m + 1): T.append((ind(D[j]) + 2 * ind(Y[j]) + 2 * ind(Y[j + 1]), "w", j))
    cc = np.array([(S[k] ** 2).sum() for k in range(2 * m + 3)]) / (S[0] ** 2).sum()
    def rhs(s, w):
        P, X = w[:2 * m + 3], w[2 * m + 3:]; d, y = X[:m + 1], X[m + 1:]; J = J0 + P @ S; lj = np.log(ka * J)
        dX = np.zeros(2 * m + 3); dJ = np.zeros(len(E))   # derivatives of -P_E
        for ex, kind, j in T:
            mon = np.exp(ex @ lj)
            if kind == "e":
                e = d[j] - 2 * d[j + 1] if j < m else y[m + 1]; f, fe = np.cos(e), -np.sin(e)
                if j < m: dX[j] += mon * fe; dX[j + 1] -= 2 * mon * fe
                else: dX[m + 1 + m + 1] += mon * fe
            else:
                A, B = y[j + 1] - y[j], y[j + 1] + y[j] - d[j]; f = 1 - (1 - np.cos(A)) * (1 - np.cos(B))
                fA, fB = -np.sin(A) * (1 - np.cos(B)), -(1 - np.cos(A)) * np.sin(B)
                dX[m + 1 + j + 1] += mon * (fA + fB); dX[m + 1 + j] += mon * (fB - fA); dX[j] -= mon * fB
            dJ += mon * f * ex / J
        k = epsq / ka ** 2
        return np.concatenate([-k * dX, cc * P - gradPhi(P, S) + k * (S @ dJ)])
    return rhs, S, cc
opt = dict(method="DOP853", rtol=1e-11, atol=1e-13)

def test_kdv_nls(name, cell, m, c0, P0size, J00, ka, eps, T_sigma, kind):
    ch, D, Y, bm, E = chain_sets(cell, c0, m); En = np.array(E, float); b0 = len(D[0]); q = {"kdv": 24, "nls": 8}[kind] * b0
    J0 = np.full(len(E), J00); a = rng.normal(size=len(E)) / len(E); cub = 0.3
    V3 = lambda I: cub * (a @ I) ** 3; dV3 = lambda I: 3 * cub * (a @ I) ** 2 * a
    gradPhi = lambda P, S: S @ dV3(ka * (J0 + P @ S)) * ka / (q * ka ** 2)
    rhs, S, cc = reduced_rhs(m, D, Y, bm, E, J0, ka, eps / q, gradPhi)
    P0 = rng.normal(size=2 * m + 3); P0 *= P0size / np.max(np.abs(P0))
    red = solve_ivp(rhs, (0, T_sigma), np.concatenate([P0, np.zeros(2 * m + 3)]), t_eval=np.linspace(0, T_sigma, 6), **opt)
    pf = Pfun(cell, range(0, ch[-1] + 1), E); I0 = ka * (J0 + P0 @ S); z0 = np.sqrt(I0).astype(complex)
    # full equation; the linear frequencies are removed exactly by the rotation psi_n = zeta_n exp(+-i lambda_n t), under which P is invariant by (C2)
    def full(t, w):
        z = w[:len(E)] + 1j * w[len(E):]; I = np.abs(z) ** 2
        if kind == "kdv": dHdI = -6 * I + dV3(I); sg = -1
        else: dHdI = 4 * I.sum() - 2 * I + dV3(I); sg = 1
        f = sg * 1j * (dHdI * z + eps * pf.grad(z)); return np.concatenate([f.real, f.imag])
    T = T_sigma / (q * ka)
    sol = solve_ivp(full, (0, T), np.concatenate([z0.real, z0.imag]), t_eval=np.linspace(0, T, 6), **opt)
    I = sol.y[:len(E)] ** 2 + sol.y[len(E):] ** 2; J_red = J0[:, None] + S.T @ red.y[:2 * m + 3]
    dP = np.max(np.abs(red.y[:2 * m + 3] - P0[:, None])); X = red.y[2 * m + 3:]
    print(f"{name}: m={m}, {len(E)} modes; change of P {dP:.3g}, max|X| {np.max(np.abs(X)):.3g}; max |I_n/kappa - J_n(reduced)| = {np.max(np.abs(I / ka - J_red)):.2e}")
def test_linear_rotation(kind, cell, cs, modes):
    """P is invariant under zeta_n -> exp(i t lambda_n) zeta_n with lambda_n = (2 pi n)^3 or 4 pi^2 n^2 (this uses (C2) for k=3, 2)"""
    pf = Pfun(cell, cs, modes); z = (0.98 + 0.04 * rng.random(len(modes))) * np.exp(2j * np.pi * rng.random(len(modes)))
    n = np.array(modes, float); lam = n ** 3 if kind == "kdv" else n ** 2; th = 1e-3 * rng.random()
    r = np.exp(1j * th * lam); g1 = pf.grad(z * r); g2 = pf.grad(z) * r
    return np.max(np.abs(g1 - g2)) / np.max(np.abs(g2))
def test_bo(nu, Nlow, m, ka, eps, T_sigma):
    ch, D, Y, bm, E = chain_sets(pte, 2 ** nu - 1, m); q = 48
    rho = 0.3; rj = [max(2.0 ** -j, rho) for j in range(m + 2)]; om = lambda n: 12.0 if (n % 24) in (5, 8, 17, 20) else 6.0
    J0 = np.array([rho if n == bm else om(n) * rj[[j for j in range(m + 2) if n in D[j] or n in Y[j]][0]] for n in E])
    rhs, S, cc = reduced_rhs(m, D, Y, bm, E, J0, ka, eps / q, lambda P, S: 0)
    P0 = rng.normal(size=2 * m + 3); P0 *= np.array([rj[j] for j in range(m + 1)] + [rj[j] for j in range(m + 2)]) / np.max(np.abs(P0))
    red = solve_ivp(rhs, (0, T_sigma), np.concatenate([P0, np.zeros(2 * m + 3)]), t_eval=np.linspace(0, T_sigma, 6), **opt)
    low = list(range(1, 24 * Nlow + 1)); modes = low + E; n = np.array(modes, float); mn = np.minimum.outer(n, n)
    pf = Pfun(pte, range(0, ch[-1] + 1), modes); nlow = len(low)
    z0 = np.concatenate([(0.5 + 0.5 * rng.random(nlow)) * np.exp(2j * np.pi * rng.random(nlow)), np.sqrt(ka * (J0 + P0 @ S))])
    T = T_sigma / (q * ka)
    def full(t, w):                                      # interaction picture for the linear part n^2
        z = w[:len(n)] + 1j * w[len(n):]; g = np.abs(z) ** 2; r = np.exp(1j * n ** 2 * t)
        f = 1j * (-2 * (mn @ g) * z + eps * np.conj(r) * pf.grad(z * r)); return np.concatenate([f.real, f.imag])
    sol = solve_ivp(full, (0, T), np.concatenate([z0.real, z0.imag]), t_eval=np.linspace(0, T, 6), **opt)
    g = sol.y[:len(n)] ** 2 + sol.y[len(n):] ** 2
    # (6.x): P(t)=P^(48 ka t): time reversal by evenness: the solution of dP/dt=48 ka dH/dX, dX/dt=-48 ka dH/dP with X(0)=0 has the same P
    J_red = J0[:, None] + S.T @ red.y[:2 * m + 3]
    low_terms = sum(1 for co, ix, p, pb in pf.M if np.all(ix < nlow))
    print(f"BO: nu={nu}, chain {ch}, m={m}, {nlow} low modes with {low_terms} monomials of P_low; change of P {np.max(np.abs(red.y[:2*m+3]-P0[:,None])):.3g}, max|X| {np.max(np.abs(red.y[2*m+3:])):.3g};"
          f" change of the low actions {np.max(np.abs(g[:nlow]-g[:nlow,:1])) if nlow else 0:.2e}; max |gamma_n/kappa - J_n(reduced)| = {np.max(np.abs(g[nlow:] / ka - J_red)):.2e}")
if __name__ == "__main__":
    print("invariance under the linear flows: KdV, Thue-Morse cells %.1e;  NLS, PTE cells %.1e" % (
        test_linear_rotation("kdv", tmc, range(3), [2 * i + 1 for i in range(4 * 129)]), test_linear_rotation("nls", pte, range(4), list(range(1, 24 * 8)))))
    for m in (1, 2): test_kdv_nls("NLS + toy V_3, PTE cells", pte, m, 0, 0.12, 1.0, 1.0, 1.0, 60.0, "nls")
    test_kdv_nls("NLS + toy V_3, PTE cells, chain nu=1, kappa=1/2", pte, 2, 1, 0.2, 2.0, 0.5, 0.5, 40.0, "nls")
    test_kdv_nls("KdV + toy V_3, PTE cells", pte, 2, 0, 0.12, 1.0, 1.0, 3.0, 60.0, "kdv")
    test_kdv_nls("KdV + toy V_3, Thue-Morse cells", tmc, 1, 0, 0.004, 1.0, 1.0, 1.5, 200.0, "kdv")
    test_bo(0, 0, 1, 1 / 6, 0.3, 12.0); test_bo(0, 0, 2, 1 / 6, 0.3, 12.0); test_bo(1, 1, 2, 1 / 6, 0.3, 12.0); test_bo(2, 3, 2, 1 / 6, 0.3, 12.0)
