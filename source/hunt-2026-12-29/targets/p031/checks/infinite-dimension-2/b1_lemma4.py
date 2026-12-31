"""Lemma 4, numerical test (test, not proof).
1. (L1), (L2) on fine grids in log scale near the point 1.
2. (L3): how large must n_j be; values with n_j = m * 4^j.
3. (L4), S J - id for s = 1 (C = N) and for a cone in Z^2, with random f_j; S_j g -> 0.
All mean values over roots of unity are computed directly on the circle."""
import numpy as np

rng = np.random.default_rng(3)
eta = 1 / 6
J = 12
r = 4.0 ** (-np.arange(1, J + 1))


def pt(rad, sign=1):
    # point of the circle with |z-1| = rad
    return np.exp(1j * sign * 2 * np.arcsin(rad / 2))


zj = pt(r)
yj = pt(2 * r)


def psi(j, z):
    a = eta * r[j]
    return (1 - z) / (1 - zj[j]) * (a / (a + 1 - np.conj(zj[j]) * z)) ** 2


# 1 -----------------------------------------------------------------
th = np.concatenate([np.exp(np.linspace(np.log(1e-9), np.log(np.pi), 400001)), -np.exp(np.linspace(np.log(1e-9), np.log(np.pi), 400001))])
z = np.exp(1j * th)
tot = np.zeros(len(z))
for j in range(J):
    tot += np.abs(psi(j, z))
print("(L1) sup of sum |psi_j| on the grid: %.4f (bound 2+4/27 = %.4f)" % (tot.max(), 2 + 4 / 27))
A = np.array([[abs(psi(i, zj[j])) for i in range(J)] for j in range(J)])
B = np.array([[abs(psi(i, yj[j])) for i in range(J)] for j in range(J)])
print("(L2) max_j sum_{i!=j}|psi_i(z_j)| = %.5f, max_j sum_i |psi_i(y_j)| = %.5f, 4/27 = %.5f, |psi_j(z_j)-1| max %.1e" % (
    (A.sum(1) - np.diag(A)).max(), B.sum(1).max(), 4 / 27, np.abs(np.diag(A) - 1).max()))
# other choice of the signs of the points z_j, y_j (the text leaves the choice free)
zs, ys = zj.copy(), yj.copy()
worst = 0
for trial in range(200):
    zj[:] = pt(r, rng.choice([1, -1], J))
    yj[:] = pt(2 * r, rng.choice([1, -1], J))
    A = np.array([[abs(psi(i, zj[j])) for i in range(J)] for j in range(J)])
    B = np.array([[abs(psi(i, yj[j])) for i in range(J)] for j in range(J)])
    worst = max(worst, (A.sum(1) - np.diag(A)).max(), B.sum(1).max())
print("     the same for 200 random choices of the half circle of z_j, y_j: %.5f" % worst)
zj, yj = zs, ys


# 2 -----------------------------------------------------------------
def fejer(n, x):
    # F_n(e^{ix})
    s = np.sin(x / 2)
    small = np.abs(s) < 1e-12
    s = np.where(small, 1, s)
    v = np.sin(n * x / 2) ** 2 / (n * s ** 2)
    return np.where(small, n, v)


def grids(M):
    return 2 * np.pi * (np.arange(M) + 0.5) / M


print("(L3) value |int phi_j psi_j - 1| + int h_j for n_j = m 4^j:")
for m in [20, 80, 320, 1280]:
    row = []
    for j in range(3):
        n = m * 4 ** (j + 1)
        M = 2 ** 20
        x = grids(M)
        zz = np.exp(1j * x)
        phi = fejer(n, x - np.angle(zj[j])) - fejer(n, x - np.angle(yj[j]))
        rest = sum(np.abs(psi(i, zz)) for i in range(J) if i != j)
        row.append(abs((phi * psi(j, zz)).mean() - 1) + (np.abs(phi) * rest).mean())
    print("   m = %5d:" % m, " ".join("%.4f" % v for v in row), " (limit <= 8/27 = %.4f, needed < 1/3)" % (8 / 27))

# 3 -----------------------------------------------------------------
print("(L4) and S J - id")
JJ = 4  # number of nonzero f_j in the test
nj = [320 * 4 ** (j + 1) for j in range(JJ)]


def A_N(F, w, N):
    """mean of F(w zeta) over zeta^N = 1, for a vector of points w"""
    out = np.zeros(len(w), complex)
    root = np.exp(2j * np.pi * np.arange(N) / N)
    for a, ww in enumerate(w):
        out[a] = F(ww * root).mean()
    return out


w0 = np.exp(1j * rng.uniform(0, 2 * np.pi, 40))
w0[0] = 1.0
Nj = []
for j in range(JJ):
    n = nj[j]
    N = 2 * n + j + 2
    while True:
        def phi_j(z, j=j, n=n):
            x = np.angle(z)
            return fejer(n, x - np.angle(zj[j])) - fejer(n, x - np.angle(yj[j]))

        def h_j(z, j=j):
            return np.abs(phi_j(z)) * sum(np.abs(psi(i, z)) for i in range(J) if i != j)

        val = np.abs(A_N(lambda z: phi_j(z) * psi(j, z), w0, N) - 1) + A_N(h_j, w0, N).real
        if val.max() <= 0.5:
            break
        N *= 2
    Nj.append(N)
    print("   j = %d, n_j = %7d, N_j = %7d: max over 40 points w(t) of (L4) = %.4f <= 1/2" % (j + 1, n, N, val.max()))
