"""
Test of Lemma 20.5 / (20.13), (20.14) in a small system (13 modes in Z^2, G with (DC), independent code).
1. H o Phi_2 = Lam + eta h0 + eta^2 ( F6 + 1/2{H4,chi2} + 1/2{h0,chi2} ) + O(eta^3): numerically, by integrating the flow of eta*chi2.
2. {Lam,chi2} = h0 - H4.
3. exact expansion of the brackets as polynomials: {h0,chi2} has no resonant monomials, resonant <=> S=0.
"""
import numpy as np, itertools, collections
from energy_test import *

def flow(chi, z, eta, n=400):
    """time one flow of eta*chi: dz/dt = -i eta d chi/d zbar (RK4)"""
    h = 1.0 / n
    f = lambda y: -1j * eta * chi.vg(y)[2]
    for _ in range(n):
        k1 = f(z); k2 = f(z + h / 2 * k1); k3 = f(z + h / 2 * k2); k4 = f(z + h * k3)
        z = z + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
    return z

if __name__ == '__main__':
    modes = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if a * a + b * b <= 4]
    L = len(modes); A = np.array(modes); w0 = np.array([om(n) for n in modes])
    lam = -1.3
    N4, M4 = tuples(modes, 2)
    nontriv = np.array([sorted(a) != sorted(b) for a, b in zip(N4.tolist(), M4.tolist())])
    O4 = w0[N4].sum(1) - w0[M4].sum(1)
    diag = np.arange(L).reshape(-1, 1)
    Lam = Poly(diag, diag, w0)
    H4 = Poly(N4, M4, np.full(len(N4), lam / 2))
    chi = Poly(N4, M4, np.where(nontriv, lam / 2 * 1j / np.where(nontriv, O4, 1), 0))
    h0 = Poly(N4, M4, np.where(nontriv, 0, lam / 2))
    rng = np.random.default_rng(3)
    N6, M6 = tuples(modes, 3)
    F6 = Poly(N6, M6, symmetrized_random(N6, M6, rng))
    z = (rng.normal(size=L) + 1j * rng.normal(size=L)); z *= 1.2 / np.abs(z).sum()
    print("chi2 real:", abs(chi.vg(z)[0].imag), " h0 - (lam M^2 - lam/2 sum|z|^4) =",
          abs(h0.vg(z)[0] - (lam * (np.abs(z) ** 2).sum() ** 2 - lam / 2 * (np.abs(z) ** 4).sum())))
    print("{Lam,chi2} - (h0-H4) =", abs(bracket(Lam, chi, z) - (h0.vg(z)[0] - H4.vg(z)[0])))
    second = F6.vg(z)[0] + 0.5 * bracket(H4, chi, z) + 0.5 * bracket(h0, chi, z)
    wrong = F6.vg(z)[0] + 1.0 * bracket(H4, chi, z) + 0.5 * bracket(h0, chi, z)
    for eta in (0.1, 0.05, 0.025, 0.0125):
        y = flow(chi, z, eta)
        val = Lam.vg(y)[0] + eta * H4.vg(y)[0] + eta ** 2 * F6.vg(y)[0]
        r = (val - Lam.vg(z)[0] - eta * h0.vg(z)[0]) / eta ** 2
        print("eta %.4f: [H o Phi_2 - Lam - eta h0]/eta^2 = %.8f ; text %.8f ; diff/eta %.4f ; |Phi(z)-z| = %.2e" % (eta, r.real, second.real, (r.real - second.real) / eta, np.abs(y - z).sum()))
    # exact expansion
    def expand(P, Q):
        """{P,Q} as dict of (sorted n, sorted m) -> coefficient"""
        # derivative lists
        dPv = collections.defaultdict(list); dPb = collections.defaultdict(list)
        dQv = collections.defaultdict(list); dQb = collections.defaultdict(list)
        for (X, dv, db) in ((P, dPv, dPb), (Q, dQv, dQb)):
            for n, m, c in zip(X.N.tolist(), X.M.tolist(), X.c.tolist()):
                if c == 0: continue
                for a in range(len(n)): dv[n[a]].append((n[:a] + n[a + 1:], m, c))
                for a in range(len(m)): db[m[a]].append((n, m[:a] + m[a + 1:], c))
        out = collections.defaultdict(complex)
        for l in range(L):
            for (n1, m1, c1) in dPv[l]:
                for (n2, m2, c2) in dQb[l]:
                    out[(tuple(sorted(n1 + n2)), tuple(sorted(m1 + m2)))] += -1j * c1 * c2
            for (n1, m1, c1) in dPb[l]:
                for (n2, m2, c2) in dQv[l]:
                    out[(tuple(sorted(n1 + n2)), tuple(sorted(m1 + m2)))] -= -1j * c1 * c2
        return out
    # sum of like monomials first
    def Sof(n, m):
        T = sum(np.outer(A[i], A[i]) for i in n) - sum(np.outer(A[i], A[i]) for i in m)
        return tuple(T.flatten().tolist())
    b = expand(h0, chi); a = expand(H4, chi)
    z0 = (0, 0, 0, 0)
    print("monomials of {h0,chi2} with S=0: max|coef| =", max([abs(c) for (n, m), c in b.items() if Sof(n, m) == z0] + [0]))
    print("smallest |Omega| of the monomials of {H4,chi2} with S != 0:", min(abs(w0[list(n)].sum() - w0[list(m)].sum()) for (n, m) in a if Sof(n, m) != z0))
    nt = [(k, c) for k, c in a.items() if Sof(*k) == z0 and k[0] != k[1]]
    tr = [(k, c) for k, c in a.items() if Sof(*k) == z0 and k[0] == k[1]]
    print("S=0 monomials of {H4,chi2}: non-trivial", len(nt), "max|coef| =", max(abs(c) for k, c in nt), "; trivial", len(tr), "max|coef| =", max(abs(c) for k, c in tr))
    val = sum(c * np.prod(z[list(n)]) * np.prod(np.conj(z[list(m)])) for (n, m), c in a.items())
    print("check of the expansion:", abs(val - bracket(H4, chi, z)))
