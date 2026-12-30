"""Numerical checks for Appendix A of the note, version 9 (high precision where cheap).

1. Identity (A.2): int psi_j^2 (psi_m chi)' dx = delta_jm / 2 for a non-symmetric potential.
2. Remark 2: Phi solves the hyperbolic equation, vanishes on y=0 and x=pi;
   int f psi_j(V)^2 dx = 0 for V = m + (3/8) pi^2 cos x.
3. The finite sections of 1+E(V)^T at V = m + t cos x: smallest singular value -> 0
   exactly at t = (3/8) pi^2 (and = (1/2) alpha beta for other odd a != b).
Method: Galerkin matrix in the basis phi_a = sqrt(2/pi) sin ax, exact matrix elements.
"""
import numpy as np
import mpmath as mp

np.set_printoptions(precision=6, linewidth=150)


def W_from_cos(coef, n):
    """matrix <phi_a, V phi_b>, V = sum_k coef[k] cos kx, a,b = 1..n (exact)."""
    a = np.arange(1, n + 1)
    W = np.zeros((n, n))
    for k, c in coef.items():
        if k == 0:
            W += c * np.eye(n)
        else:
            A, B = np.meshgrid(a, a, indexing="ij")
            W += c * 0.5 * ((np.abs(A - B) == k).astype(float) - (A + B == k).astype(float))
    return W


def eig(coef, n):
    a = np.arange(1, n + 1)
    H = np.diag(a.astype(float) ** 2) + W_from_cos(coef, n)
    ev, U = np.linalg.eigh(H)
    return ev, U


def cos_moments(U, j, kmax):
    """int cos(kx) psi_j^2 dx for k=0..kmax, psi_j = sum_a U_aj phi_a (exact in the basis)."""
    u = U[:, j]
    n = len(u)
    out = np.zeros(kmax + 1)
    # psi^2 = sum u_a u_b (1/pi)(cos(a-b)x - cos(a+b)x); int cos kx cos mx = pi/2 (|m|=k>0), pi (k=m=0)
    corr = np.correlate(u, u, mode="full")  # lag -(n-1)..(n-1)
    conv = np.convolve(u, u)  # index s -> a+b = s+2
    for k in range(kmax + 1):
        d = corr[n - 1 + k] if k < n else 0.0
        if k == 0:
            out[0] = corr[n - 1]
        else:
            s = conv[k - 2] if 0 <= k - 2 < len(conv) else 0.0
            out[k] = 0.5 * (2 * d) - 0.5 * s
    return out


def E_matrix(coef, n, size, wave=True):
    ev, U = eig(coef, n)
    lam = np.sqrt(ev[:size]) if wave else None
    B = np.zeros((size, size))
    for j in range(size):
        m = cos_moments(U, j, 2 * size)
        for i in range(1, size + 1):
            B[j, i - 1] = (-(2 * i / lam[j]) if wave else -2.0) * m[2 * i]
    return B - np.eye(size), ev, U


print("== 1. identity (A.2) with mpmath, V = 5 + 3 cos x - 2 cos 2x + x (non symmetric) ==")
mp.mp.dps = 25


def V1(x):
    return 5 + 3 * mp.cos(x) - 2 * mp.cos(2 * x) + x


def shoot(nu, y0, dy0, npts=400):
    """RK4-free: use mp.odefun (Taylor)"""
    return mp.odefun(lambda x, y: [y[1], (V1(x) - nu) * y[0]], 0, [y0, dy0], tol=mp.mpf(10) ** (-18))


def eigen(guess):
    f = lambda nu: shoot(nu, mp.mpf(0), mp.mpf(1))(mp.pi)[0]
    return mp.findroot(f, (guess, guess + mp.mpf("0.01")), tol=1e-15, solver="secant")


# starting guesses from a Galerkin computation (x expanded in cosines)
coef = {0: 5 + np.pi / 2, 1: 3.0, 2: -2.0}
for k in range(1, 200, 2):
    coef[k] = coef.get(k, 0.0) - 4 / (np.pi * k**2)
ev, U = eig(coef, 200)
print("Galerkin eigenvalues:", ev[:4])
nus = [eigen(mp.mpf(float(ev[i]))) for i in range(3)]
print("shooting eigenvalues:", [mp.nstr(v, 12) for v in nus])
nodes = [mp.pi * i / 240 for i in range(241)]
sols = []
for nu in nus:
    s = shoot(nu, mp.mpf(0), mp.mpf(1))
    vals = [s(x) for x in nodes]
    sols.append(vals)


def simpson(vals):
    h = mp.pi / 240
    n = len(vals) - 1
    return h / 3 * (vals[0] + vals[-1] + 4 * sum(vals[1:n:2]) + 2 * sum(vals[2:n - 1:2]))


norms = [mp.sqrt(simpson([v[0] ** 2 for v in s])) for s in sols]
for m, nu in enumerate(nus):
    # chi with psi chi' - psi' chi = 1 : at x=0 psi=0, psi'=1/norm -> chi(0) = -norm, chi'(0)=arbitrary (take 0.3)
    c = shoot(nu, -norms[m], mp.mpf("0.3"))
    ch = [c(x) for x in nodes]
    for j in range(3):
        integrand = [
            (sols[j][i][0] / norms[j]) ** 2
            * (sols[m][i][1] / norms[m] * ch[i][0] + sols[m][i][0] / norms[m] * ch[i][1])
            for i in range(241)
        ]
        print("  j=%d m=%d : %s" % (j + 1, m + 1, mp.nstr(simpson(integrand), 10)))

print("== 2. Remark 2: derivative of the eigenvalues in the direction f ==")


def Phi_diag_coef(a, b, kmax=200):
    """f = d/dx[ sin(al) sin(be cos x) - sin(be) sin(al cos x) ] ; cosine coefficients by mp quadrature (FFT here)"""
    al, be = a * np.pi / 2, b * np.pi / 2
    M = 4096
    x = np.pi * np.arange(M + 1) / M
    f = -np.sin(x) * (np.sin(al) * be * np.cos(be * np.cos(x)) - np.sin(be) * al * np.cos(al * np.cos(x)))
    # cosine coefficients f = c0 + sum c_k cos kx, trapezoid (f is a smooth function times sin x: even extension only C^0)
    from scipy.integrate import simpson as simp

    ks = np.arange(0, kmax + 1)
    c = np.array([simp(f * np.cos(k * x), x=x) * (1 if k == 0 else 2) / np.pi for k in ks])
    return c


for a, b in [(1, 3), (1, 5), (3, 5)]:
    al, be = a * np.pi / 2, b * np.pi / 2
    t = al * be / 2
    c = Phi_diag_coef(a, b)
    print("a,b=", a, b, " t=", t, " c0=%.2e  max odd coefficient %.2e  c2,c4,c6=" % (c[0], np.max(np.abs(c[1::2]))), c[2:8:2])
    for tt in [t, 0.9 * t, 0.5 * t]:
        ev, U = eig({0: 50.0, 1: tt}, 300)
        der = []
        for j in range(6):
            m = cos_moments(U, j, 200)
            der.append(sum(c[k] * m[k] for k in range(0, 201)))
        print("   t'=%.5f  <f,psi_j^2>, j=1..6:" % tt, np.array(der))

print("== 3. smallest singular value of the finite section of 1+E(V) (wave normalisation), V=50+t cos x ==")
for size in [20, 40, 80]:
    row = []
    for tt in [0.0, 1.0, 2.0, 3.0, 3.5, 3 * np.pi**2 / 8, 3.9, 4.5, 6.0]:
        E, ev, U = E_matrix({0: 50.0, 1: tt}, 400, size)
        s = np.linalg.svd(np.eye(size) + E, compute_uv=False)
        row.append((round(tt, 4), s[-1]))
    print(" size", size, ["t=%s: %.3e" % r for r in row])
E, ev, U = E_matrix({0: 50.0, 1: 3 * np.pi**2 / 8}, 400, 80)
print("sup_j sum_i |E_ji| =", np.max(np.sum(np.abs(E), axis=1)), " j*row sums:", (np.arange(1, 81) * np.sum(np.abs(E), axis=1))[:12])
print("det(1+E) for t around (3/8)pi^2 = %.6f:" % (3 * np.pi**2 / 8))
for tt in [3.6, 3.65, 3.7, 3 * np.pi**2 / 8, 3.75, 3.8]:
    E, _, _ = E_matrix({0: 50.0, 1: tt}, 400, 60)
    print("   t=%.6f det=%.6e" % (tt, np.linalg.det(np.eye(60) + E)))
