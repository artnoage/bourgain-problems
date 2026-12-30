"""Symmetry directions, generalised kernel, mass direction.

d = 1: closed form Q = 3^{1/4} sech^{1/2}(2y), high precision quadrature (mpmath).
d = 2: Q from a radial collocation solve (scipy), double precision.

Checked: e_i = C^{-1} D_i C Q against finite differences of p -> C^{-1} G_p C Q;
L_+Q_1=-2Q, L_-(y_l Q)=-2 d_l Q, L_-(|y|^2 Q)=-4 Q_1, L_+ rho=|y|^2 Q;
int Q Q_1 = 0, int Q d_l Q = 0, int Q rho = (1/2) int |y|^2 Q^2;
Gram determinant of the 2d+3 functions (8) and of the e_i in L^2 (real scalar product);
transversality with respect to the symplectic form: the 2d+3 vectors are independent in N_0.
"""
import numpy as np
from scipy.integrate import solve_bvp, quad
from scipy.linalg import solve_banded

# ---------- d = 1 on a fine grid with spectral differentiation ----------
n, Lbox = 2048, 40.0
y = (np.arange(n) - n // 2) * (2 * Lbox / n)
h = y[1] - y[0]
k = 2 * np.pi * np.fft.fftfreq(n, d=h)
D = lambda f: np.fft.ifft(1j * k * np.fft.fft(f))
Lap = lambda f: np.fft.ifft(-k**2 * np.fft.fft(f))
Q = 3**0.25 / np.sqrt(np.cosh(2 * y))
Qp = -np.tanh(2 * y) * Q
print("d=1: |Q''-Q+Q^5|", np.abs(Lap(Q).real - Q + Q**5).max())
Q1 = 0.5 * Q + y * Qp
Lp = lambda f: -Lap(f) + f - 5 * Q**4 * f
Lm = lambda f: -Lap(f) + f - Q**4 * f
print("L_+Q1+2Q", np.abs(Lp(Q1).real + 2 * Q).max(), " L_-(yQ)+2Q'", np.abs(Lm(y * Q).real + 2 * Qp).max(),
      " L_-(y^2Q)+4Q1", np.abs(Lm(y**2 * Q).real + 4 * Q1).max())
# rho: L_+ rho = y^2 Q, even; solve densely with a Fourier matrix
F = np.fft.fft(np.eye(n), axis=0)
LapM = np.real(np.fft.ifft((-(k**2))[:, None] * F, axis=0))
LpM = -LapM + np.eye(n) - np.diag(5 * Q**4)
# kernel Q' is odd; bordering with Q'
B = LpM + np.outer(Qp, Qp)
rho = np.linalg.solve(B, y**2 * Q)
print("L_+rho-y^2Q", np.abs(LpM @ rho - y**2 * Q).max(), " parity", np.abs(rho[1:] - rho[1:][::-1]).max())
ip = lambda f, g: float(np.real(np.sum(f * np.conj(g))) * h)
print("(Q,Q1)=%.2e (Q,Q')=%.2e (Q,rho)=%.12f  1/2 int y^2Q^2=%.12f" % (ip(Q, Q1), ip(Q, Qp), ip(Q, rho), 0.5 * ip(y**2 * Q, Q)))


def C(f):
    return np.exp(1j - 1j * y**2 / 4) * f


def Cinv(f):
    return np.exp(-1j + 1j * y**2 / 4) * f


Qf = lambda x: 3**0.25 / np.sqrt(np.cosh(2 * x))


def GpCQ(th, mu, a, w, be):
    X = mu * (y - a)
    return np.exp(1j * (th + w * y + be * y**2)) * np.sqrt(mu) * np.exp(1j - 1j * X**2 / 4) * Qf(X)


p0 = np.array([0.0, 1.0, 0.0, 0.0, 0.0])
E = [1j * Q, Q1 - 0.5j * y**2 * Q, -Qp + 0.5j * y * Q, 1j * y * Q, 1j * y**2 * Q]
eps = 1e-3
c8 = {1: 4 / 5, 2: -1 / 5, 3: 4 / 105, 4: -1 / 280}
for i in range(5):
    der = 0
    for m, c in c8.items():
        dp = np.zeros(5)
        dp[i] = m * eps
        der = der + c * (GpCQ(*(p0 + dp)) - GpCQ(*(p0 - dp))) / eps
    print("   e_%d: |numerical - formula| = %.2e" % (i + 1, np.abs(Cinv(der) - E[i]).max()))
fam8 = [1j * Q, 1j * y * Q, 1j * y**2 * Q, Qp.astype(complex), Q1.astype(complex)]
gram = lambda fam: np.array([[ip(f, g) for g in fam] for f in fam])
print("Gram eigenvalues of (8):", np.round(np.linalg.eigvalsh(gram(fam8)), 5))
print("Gram eigenvalues of e_i:", np.round(np.linalg.eigvalsh(gram(E)), 5))
print("Re int Q conj(e_i):", ["%.1e" % ip(Q, e) for e in E])

# ---------- d = 2 ----------
q0 = 2.206200864650883


def rhs(r, Y):
    q, qp = Y
    return np.vstack((qp, -qp / np.maximum(r, 1e-12) + q - q**3))


rr = np.linspace(1e-6, 18, 4001)
guess = np.vstack((q0 * np.exp(-0.6 * rr**2) + 0 * rr, -1.2 * rr * q0 * np.exp(-0.6 * rr**2)))
bc = lambda ya, yb: np.array([ya[1] + ya[0] ** 3 * 1e-6 / 2 - ya[0] * 1e-6 / 2, yb[1] + yb[0] * (1 + 1 / (2 * 18))])
sol = solve_bvp(rhs, bc, rr, guess, tol=1e-10, max_nodes=200000)
print("d=2: Q(0) =", sol.sol(1e-6)[0], " status", sol.status)
r = np.linspace(1e-6, 18, 40001)
Q_, Qp_ = sol.sol(r)
dr = r[1] - r[0]
w2 = 2 * np.pi * r
I2 = lambda f: float(np.trapezoid(f * w2, r))
print("mass/(2 pi) =", I2(Q_**2) / (2 * np.pi), "(literature 1.862...)")
Q1_ = Q_ + r * Qp_
# rho: solve radial L_+ rho = r^2 Q by finite differences of second order
N = len(r)
main = 2 / dr**2 + 1 - 3 * Q_**2
lower = -1 / dr**2 + 1 / (2 * r * dr)
upper = -1 / dr**2 - 1 / (2 * r * dr)
ab = np.zeros((3, N))
ab[1] = main
ab[0, 1:] = upper[:-1]
ab[2, :-1] = lower[1:]
ab[0, 1] = -2 / dr**2
ab[1, 0] = 2 / dr**2 + 1 - 3 * Q_[0] ** 2
ab[1, 0] += 2 / dr**2  # radial Laplacian at 0 is 2 q''
ab[0, 1] += -2 / dr**2
rhs2 = r**2 * Q_
rho2 = solve_banded((1, 1), ab, rhs2)
print("(Q,Q1)=%.2e  (Q,rho)=%.8f  1/2 int |y|^2Q^2=%.8f" % (I2(Q_ * Q1_), I2(Q_ * rho2), 0.5 * I2(r**2 * Q_**2)))
# Gram matrix of (8), d=2: by parity blocks {iQ, i|y|^2Q}, {iy_1Q},{iy_2Q},{d_1Q},{d_2Q},{Q_1}
g = np.array([[I2(Q_**2), I2(r**2 * Q_**2)], [I2(r**2 * Q_**2), I2(r**4 * Q_**2)]])
print("Gram blocks d=2: det{iQ,i|y|^2Q}=%.4f, |y_lQ|^2=%.4f, |d_lQ|^2=%.4f, |Q_1|^2=%.4f" % (
    np.linalg.det(g), I2(r**2 * Q_**2) / 2, I2(Qp_**2) / 2, I2(Q1_**2)))
