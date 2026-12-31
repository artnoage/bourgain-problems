"""Lemma 4, Steps 2-5, for a cone in Z^2 (test, not proof): direct evaluation of the averages over K_N.
lambda: Z^2 -> Z^3, lambda(x) = (x1, 2 x2 - x1, 3 x1 - x2) (fat, c = (1,1)); also a non-primitive vector c to see that division matters."""
import numpy as np

rng = np.random.default_rng(11)
eta = 1 / 6
r = 4.0 ** (-np.arange(1, 13))


def pt(rad):
    return np.exp(2j * np.arcsin(rad / 2))


zj, yj = pt(r), pt(2 * r)
lam = np.array([[1, 0], [-1, 2], [3, -1]])


def incone(x):
    return np.all(lam @ x >= 0)


def psi(j, z):
    a = eta * r[j]
    return (1 - z) / (1 - zj[j]) * (a / (a + 1 - np.conj(zj[j]) * z)) ** 2


def fejer(n, x):
    s = np.sin(x / 2)
    small = np.abs(s) < 1e-12
    s = np.where(small, 1, s)
    return np.where(small, n, np.sin(n * x / 2) ** 2 / (n * s ** 2))


def phi(j, n, z):
    x = np.angle(z)
    return fejer(n, x - np.angle(zj[j])) - fejer(n, x - np.angle(yj[j]))


pts = [np.array([a, b]) for a in range(0, 9) for b in range(0, 9) if incone(np.array([a, b]))]
c = np.array([1, 1])
assert np.all(lam @ c > 0)


def randpoly():
    k = np.array([pts[i] for i in rng.choice(len(pts), 8, replace=False)])
    a = rng.normal(size=8) + 1j * rng.normal(size=8)
    g = 2 * np.pi * np.arange(64) / 64
    X, Y = np.meshgrid(g, g, indexing="ij")
    v = sum(ai * np.exp(1j * (ki[0] * X + ki[1] * Y)) for ai, ki in zip(a, k))
    return k, a / (np.abs(v).max() * 1.05)


def ev(p, T1, T2):
    k, a = p
    return sum(ai * np.exp(1j * (ki[0] * T1 + ki[1] * T2)) for ai, ki in zip(a, k))


# equidistribution of w on K_N, for primitive and for non-primitive c
for cc in [(1, 1), (2, 3), (2, 2), (3, 6)]:
    N = 30
    v = np.stack(np.meshgrid(range(N), range(N), indexing="ij"), -1).reshape(-1, 2)
    cnt = np.bincount((v @ np.array(cc)) % N, minlength=N)
    print("c =", cc, "values of c.v mod 30: min count %d, max count %d (equal only if gcd(c) is prime to N)" % (cnt.min(), cnt.max()))

n = [320 * 4, 320 * 16]
Nj = []
for j in range(2):
    lc = (lam @ c).max()
    N = max(n[j] * lc, j + 1 + n[j] * np.abs(c).max()) + 1
    Nj.append(int(N))
print("n_j =", n, " N_j =", Nj)
f = [randpoly() for _ in range(2)]


def Jf(T1, T2):
    w = np.exp(1j * (c[0] * T1 + c[1] * T2))
    return sum(psi(j, w) * ev(f[j], Nj[j] * T1, Nj[j] * T2) for j in range(2))


# g_1(t) = A_{N_1}((phi_1 o w) Jf)(t), N_1 = 2561: N_1^2 points, in slices
j = 0
N = Nj[j]
u = 2 * np.pi * np.arange(N) / N
worst = 0
for trial in range(4):
    t = rng.uniform(0, 2 * np.pi, 2)
    acc = 0
    acc1 = 0
    acch = 0
    for a in range(N):
        T1 = t[0] + u[a]
        T2 = t[1] + u
        w = np.exp(1j * (c[0] * T1 + c[1] * T2))
        ph = phi(j, n[j], w)
        acc += (ph * Jf(np.full(N, T1), T2)).sum()
        acc1 += (ph * psi(j, w)).sum()
        acch += (np.abs(ph) * sum(np.abs(psi(i, w)) for i in range(12) if i != j)).sum()
    g1 = acc / N ** 2
    L4 = abs(acc1 / N ** 2 - 1) + acch / N ** 2
    err = abs(g1 - ev(f[j], N * t[0], N * t[1]))
    worst = max(worst, err)
    print("t = (%.3f, %.3f): |S_1 J f - f_1|(N_1 t) = %.5f, (L4) = %.5f <= 1/2" % (t[0], t[1], err, L4))
    assert err <= L4 + 1e-9 and L4 <= 0.5
