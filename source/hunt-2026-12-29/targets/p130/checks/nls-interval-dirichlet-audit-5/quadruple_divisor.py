"""Independent check of the term -(b^2/8) sum_l I_l^2 G_l(j^2) in the frequencies (NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md, (3.19), (3.20)), which gives the
lower bound for the divisors of the resonant quadruples in Lemma 6.5.

(1) Exact: second order perturbation theory in the sine basis (no circle, no Birkhoff normal form of the text).
    Standing wave of the mode l with action I.  For j > 2l the modes j couples to k = j+2l, j-2l, and
      omega_j - j^2 = 2bI + I^2 b^2 [ sum_k 1/(j^2-k^2)  - 1/(2j^2-2l^2)  - (1/4) sum_k 1/(j^2+k^2-2l^2) ] + O(I^3).
    We check with rational arithmetic that the bracket is -(1/8) G_l(j^2).
(2) Numerical: spectrum of the linearization at the exact standing wave of the mode 1, f(y)=b y + c y^2;
    kappa.omega / I^2 for quadruples, compared with -(b^2/8) sum_j kappa_j G_1(j^2).
(3) Numerical: large quadruples; kappa.omega / (I^2 kappa.z), which must stay close to -b^2/4 although kappa.z is much smaller than
    a^-2 (this tests the cancellation of odd powers of 1/j up to all orders in I).
"""
from fractions import Fraction as F
import numpy as np
from mpmath import mp, mpf, matrix, eig, sqrt as msqrt


def G(l, t):
    return F(2 * (t + l * l), (t - l * l) ** 2)


bad = 0
for l in range(1, 12):
    for j in range(2 * l + 1, 200):
        ks = (j + 2 * l, j - 2 * l)
        br = sum(F(1, j * j - k * k) for k in ks) - F(1, 2 * j * j - 2 * l * l) - F(1, 4) * sum(F(1, j * j + k * k - 2 * l * l) for k in ks)
        if br != -G(l, j * j) / 8:
            bad += 1
print("(1) exact identity for l<=11, 2l<j<200: failures", bad)


def quads(nmax):
    d = {}
    for a in range(1, nmax + 1):
        for b in range(a, nmax + 1):
            d.setdefault(a * a + b * b, []).append((a, b))
    out = []
    for v in d.values():
        for i in range(len(v)):
            for k in range(i + 1, len(v)):
                (a, b), (c, e) = sorted((v[i], v[k]))
                out.append((a, b, c, e))      # a < c <= e < b
    return sorted(out)


def spectrum(I, b, c, K):
    """frequencies omega_1..omega_K' of the standing wave with mass I (double precision, quadrature on an equispaced grid)"""
    n = 4 * K
    x = np.pi * (np.arange(n) + 0.5) / n
    S = np.sqrt(2) * np.sin(np.outer(np.arange(1, K + 1), x))       # orthonormal w.r.t. mean over (0,pi)
    j2 = np.arange(1, K + 1, dtype=float) ** 2
    q = np.zeros(K)
    q[0] = np.sqrt(I)
    mu = 1 + 1.5 * b * I
    for it in range(60):
        phi = q @ S
        y = phi ** 2
        Fv = j2 * q + (S @ ((b * y + c * y * y) * phi)) / n - mu * q
        W = 3 * b * y + 5 * c * y * y
        J = np.diag(j2 - mu) + (S * W) @ S.T / n
        M = np.zeros((K + 1, K + 1))
        M[:K, :K] = J
        M[:K, K] = -q
        M[K, :K] = 2 * q
        r = np.concatenate([Fv, [q @ q - I]])
        dx = np.linalg.solve(M, -r)
        q += dx[:K]
        mu += dx[K]
        if np.max(abs(dx)) < 1e-16:
            break
    phi = q @ S
    y = phi ** 2
    B = (S * (b * y + 2 * c * y * y)) @ S.T / n
    L = np.diag(j2 - mu) + (S * (b * y + c * y * y)) @ S.T / n + B
    # (L - B)(L + B) has the eigenvalues nu^2
    Lp, Lm = L + B, L - B
    nu2 = np.sort(np.linalg.eigvals(Lm @ Lp).real)
    nu = np.sqrt(np.abs(nu2))
    om = mu + nu
    om[0] = mu
    return om


if __name__ == '__main__':
    qs = quads(40)
    print("(2) kappa.omega/I^2 for the standing wave of mode 1 (f = b y + c y^2)")
    K = 48
    for (b, c) in ((1.0, 0.0), (-1.0, 0.0), (1.0, 2.0)):
        for (a, bb, cc, d) in ((2, 11, 5, 10), (3, 11, 7, 9), (4, 13, 8, 11), (5, 20, 13, 16), (6, 17, 10, 15)):
            assert a * a + bb * bb == cc * cc + d * d
            pred = -b * b / 8 * float(G(1, a * a) + G(1, bb * bb) - G(1, cc * cc) - G(1, d * d))
            row = []
            for I in (0.04, 0.02, 0.01):
                om = spectrum(I, b, c, K)
                row.append((om[a - 1] + om[bb - 1] - om[cc - 1] - om[d - 1]) / I ** 2)
            ext = 2 * row[2] - row[1]
            print("   b=%4.1f c=%.1f (%2d,%2d;%2d,%2d): I=.04,.02,.01: %.6f %.6f %.6f  extrapolated %.6f  predicted %.6f%s"
                  % (b, c, a, bb, cc, d, *row, ext, pred, "   (a=2l: mirrored pair of mode 2, see text)" if a == 2 else ""))
