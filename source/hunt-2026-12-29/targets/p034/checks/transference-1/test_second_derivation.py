"""Checks of the second derivation of Theorem 2 (a) (direct maps between G and G', no operator on G'').

Gamma'' = Z/m x Z/m (m a multiple of 3, large enough to separate D), D = {-1,0,1}^2, |J| = number of nonzero coordinates,
phi_1(a,b) = a + s b in Z/n (or the identity on (Z/m)^2), phi_2 = reduction mod 3 in both coordinates.
M'_t : measures on G -> measures on G',  (M'_t nu)^(phi_2(k)) = t^|J(k)| nu^(phi_1(k)) on D, 0 elsewhere
M_t  : measures on G' -> measures on G,  the same with the roles exchanged.
Claims: both have nonnegative kernels with column sums 1 for 0 < t <= 1/b, b = 3;
  p' = sum a_k phi_2(k) -> sum_j lambda_j (p' integrated against M'_{t_j} delta_x) = sum a_k b^|J| phi_1(k)(x) if |J| <= r;
  M_{1/b} maps P_delta(G') into P_delta(G), and int q dM_{1/b}nu' = int p' dnu'.
"""
import numpy as np
from test_theorem1 import Grp
from test_theorem2 import vandermonde

rng = np.random.default_rng(11)
b = 3


def kernel(Gsrc, Gdst, psrc, pdst, D, t):
    """matrix K[y, x]: K delta_x = measure on the dual of Gdst with transform  pdst(k) -> t^|J| delta_x^(psrc(k))"""
    K = np.zeros((Gdst.n, Gsrc.n), dtype=complex)
    for x in range(Gsrc.n):
        e = np.zeros(Gsrc.n)
        e[x] = 1
        h = Gsrc.hat(e)
        F = np.zeros(Gdst.n, dtype=complex)
        for k, J in D.items():
            F[Gdst.idx[pdst(k)]] = t ** J * h[Gsrc.idx[psrc(k)]]
        K[:, x] = Gdst.unhat(F)
    return K


D = {(a, c): abs(a) + abs(c) for a in (-1, 0, 1) for c in (-1, 0, 1)}
for name, G1, phi1 in (("Z/9, a+3b", Grp((9,)), lambda k: ((k[0] + 3 * k[1]) % 9,)),
                       ("Z/40, a+7b", Grp((40,)), lambda k: ((k[0] + 7 * k[1]) % 40,)),
                       ("Z/25, a+5b", Grp((25,)), lambda k: ((k[0] + 5 * k[1]) % 25,))):
    G2 = Grp((3, 3))
    phi2 = lambda k: (k[0] % 3, k[1] % 3)
    assert len({phi1(k) for k in D}) == 9 and len({phi2(k) for k in D}) == 9
    for r in (1, 2):
        t, lam = vandermonde(b, r)
        t = [float(x) for x in t]
        lam = np.array([float(x) for x in lam])
        C = abs(lam).sum()
        # mu_j: sum mu_j t_j^s = 1
        mu = np.array([np.prod([(1 - t[i]) / (t[j] - t[i]) for i in range(r + 1) if i != j]) for j in range(r + 1)])
        assert (abs(mu) <= abs(lam) + 1e-9).all()
        Mp = [kernel(G1, G2, phi1, phi2, D, x) for x in t]      # M'_t
        M = [kernel(G2, G1, phi2, phi1, D, x) for x in t]       # M_t
        mn = min(min(K.real.min() for K in Mp), min(K.real.min() for K in M))
        im = max(max(abs(K.imag).max() for K in Mp), max(abs(K.imag).max() for K in M))
        cs = max(max(abs(K.sum(0) - 1).max() for K in Mp), max(abs(K.sum(0) - 1).max() for K in M))
        assert mn > -1e-12 and im < 1e-12 and cs < 1e-12
        F = [k for k, J in D.items() if 1 <= J <= r]
        worst = worstS = 0
        for _ in range(300):
            a = rng.normal(size=len(F)) + 1j * rng.normal(size=len(F))
            hp = np.zeros(G2.n, dtype=complex)
            hq = np.zeros(G1.n, dtype=complex)
            h1 = np.zeros(G1.n, dtype=complex)
            for c, k in zip(a, F):
                hp[G2.idx[phi2(k)]] += c
                hq[G1.idx[phi1(k)]] += c * b ** D[k]
                h1[G1.idx[phi1(k)]] += c
            # unhat gives densities times 1/n; a polynomial as a function is n * unhat
            p2 = G2.n * G2.unhat(hp)
            q = G1.n * G1.unhat(hq)
            p1 = G1.n * G1.unhat(h1)
            q_ = sum(l * (p2 @ K) for l, K in zip(lam, Mp))
            assert abs(q - q_).max() < 1e-7 * C
            worst = max(worst, abs(q).max() / abs(p2).max())
            p2_ = sum(m * (p1 @ K) for m, K in zip(mu, M))
            assert abs(p2 - p2_).max() < 1e-7 * C
            worstS = max(worstS, abs(p2).max() / abs(p1).max())
            # duality with a random probability measure nu' on G'
            nu = rng.random(G2.n) ** 6
            nu /= nu.sum()
            last = M[-1]                                  # t_r = 1/b
            assert abs(t[-1] - 1 / b) < 1e-12
            assert abs(q @ (last @ nu) - p2 @ nu) < 1e-7 * C
            d2 = max(abs(G2.hat(nu)[i]) for i in range(G2.n) if any(G2.el[i]))
            h = G1.hat(last @ nu)
            d1 = max(abs(h[i]) for i in range(G1.n) if any(G1.el[i]))
            assert d1 <= d2 + 1e-12
        print(f"{name}, r={r}: C={C:.1f}, sum|mu|={abs(mu).sum():.1f}, min kernel entry {mn:.2e}; "
              f"max |q|/|p'| = {worst:.3f} (<= C), max |p'|/|p| = {worstS:.3f} (<= C)")
