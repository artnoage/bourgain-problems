"""Second derivation of Lemma 28.3 at the irrational golden mean (no rational omega'):
 T(s)   = (1/(N lam)) [ Tr(E-H'_box)^{-1} - Tr(E-G_box)^{-1} ],  Im s>0       (box 0<=n<N, |n-m|<=3)
 L(s)   = (1/N) sum_n log M_s(x_n,z_n),  M_s = l(X Y)/l(Y),  l(J,a)=J+i a     (exact cocycle along the orbit)
 claims: (1) two steps of the cocycle map every real direction into {Im(a/J)<0};
         (2) T - dL/ds is real up to O(Im s/lam^2)+O(1/N);
         (3) Im L(s0+i0) = 2 pi rho(s0)."""
import numpy as np, scipy.linalg as sl
from math import pi
from exact_cocycle import *
from test_count import make, v1, f1, f2, v3, f3, golden
from test_irr import rho

def spectra(mod, t, N, W):
    lam, om = mod.lam, mod.om
    b = 2 * W + 1
    def build(sel):
        ind = -np.ones(N * b, int); c = 0
        for n in range(N):
            for d in range(-W, W + 1):
                if sel(d): ind[n * b + d + W] = c; c += 1
        H = np.zeros((b + 2, c))
        for n in range(N):
            for d in range(-W, W + 1):
                i = ind[n * b + d + W]
                if i < 0: continue
                H[0, i] = mod.V(n, n - d, t, om)
                if d + 1 <= W:
                    j = ind[n * b + d + 1 + W]
                    if j >= 0: H[j - i, i] += -1.0
                    if n + 1 < N:
                        j = ind[(n + 1) * b + d + 1 + W]
                        if j >= 0: H[j - i, i] += 1.0
        return sl.eigvals_banded(H, lower=True)
    return build(lambda d: True), build(lambda d: d != 0)

def orbit(mod, s, t, N, W=3, J=2, m0=6):
    xs = [t + i * mod.om for i in range(-m0, N + m0)]
    Nj = N_rows(mod, complex(s), xs, mod.om, J, W=W, pad=2)
    u, w, X, it = fixed_point(mod, complex(s), xs, mod.om, Nj)
    return X[m0:N + m0]

def Lfun(X, Y=np.array([1.0, -1.0j])):
    # X = [[1,sl],[0,1]] [[1,0],[u,1+w]]; the two factors are applied one after the other, each turns a direction by less
    # than half a turn, so the principal branch of the logarithm is the one given by the homotopy to the identity
    tot = 0
    ell = lambda Y: Y[0] + 1j * Y[1]
    for M in X:
        lower = np.array([[1, 0], [M[1, 0], M[1, 1]]]); upper = np.array([[1, M[0, 1] / M[1, 1]], [0, 1]])
        for S in (lower, upper):
            Z = S @ Y
            tot += np.log(ell(Z) / ell(Y))
            Y = Z / np.linalg.norm(Z)
    return tot / len(X)

N, W, t = 600, 3, 0.2137
for name, mod, pts in (("general v, eta=.4/lam^2", make(v1, f1, golden, 60., 0.4), (0.5, 1.3, 2.2)),
                       ("general v, p>0", make(v1, f2, golden, 60., 0.4), (-1.3,)),
                       ("cos, u=2.5", make(v3, f3, golden, 60., 0.0), (0.7, 3.0))):
    eH, eG = spectra(mod, t, N, W)
    lam = mod.lam
    for s0 in pts:
        for eps in (0.1, 0.05):
            s = s0 + 1j * eps; E = lam * mod.f(0) + s / lam
            T = (np.sum(1 / (E - eH)) - np.sum(1 / (E - eG))) / (N * lam)
            h = 1e-3
            dL = (Lfun(orbit(mod, s + h, t, N)) - Lfun(orbit(mod, s - h, t, N))) / (2 * h)
            print("%-24s s=%.2f%+.2fi  T=%.4f%+.4fi  dL/ds=%.4f%+.4fi" % (name, s0, eps, T.real, T.imag, dL.real, dL.imag))
        X = orbit(mod, s0 + 0.01j, t, N)
        ys = np.linspace(0, .5, 181)[:-1]
        worst1 = worst2 = -9
        for n in range(0, N - 1, 7):
            for y in ys:
                Y = np.array([np.cos(2 * pi * y), np.sin(2 * pi * y)])
                Z1 = X[n] @ Y; Z2 = X[n + 1] @ Z1
                f = lambda Z: (Z[1] * np.conj(Z[0])).imag / np.vdot(Z, Z).real   # sign of Im(a/J)
                worst1 = max(worst1, f(Z1)); worst2 = max(worst2, f(Z2))
        L0 = Lfun(orbit(mod, s0 + 1e-4j, t, N))
        print("     Im s=0.01: max of Im(a conj J)/|Y|^2 after 1 step %.2e, after 2 steps %.2e ;  Im L(s0+i0)/2pi=%.5f, rho=%.5f" % (worst1, worst2, L0.imag / (2 * pi), rho(mod, s0, t, N)))
