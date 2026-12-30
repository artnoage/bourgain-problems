"""Check of the reduction 4.2/4.5: compare the complex equations i w' = dH/dwbar, H = Lambda+Z_4+P, on the invariant
subspace with (4.6)/(4.7) and with the projected system (4.9), at random points (finite differences, mpmath 40 digits)."""
import random
from mpmath import mp, mpf, mpc, sqrt, exp, cos, sin, pi, arg, matrix, diff

mp.dps = 40
random.seed(5)
B, m = 2, 4
beta = 1  # any value does for this identity test
N = 5 * m + 5
chain = [2 * n + 2 for n in range(N)]
pend = [1, 3, 5, 7]
s = m + 2 * B + 1
modes = pend + chain + [s]
idx = {nu: i for i, nu in enumerate(modes)}


def polymul(a, b):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    return r


CUBE = [-1, 3, -3, 1]
LOCK = polymul(CUBE, [-1, 0, 0, 0, 0, B])
kP = {nu: c for nu, c in zip(pend, CUBE)}
ks = [{2 * (i + r) + 2: c for r, c in enumerate(LOCK) if c} for i in range(5 * m - 3)]
Ys = [{2 * (5 * m + a - 1 + r) + 2: c for r, c in enumerate(CUBE)} for a in (1, 2)]


def H(w, lam, b):
    """w: list of complex numbers"""
    I = [abs(z) ** 2 for z in w]
    M = sum(I)
    Lam = sum(nu ** 2 * I[idx[nu]] for nu in modes)
    Z4 = lam * M ** 2 - lam / 2 * sum(x * x for x in I)

    def z(k):
        r = mpc(1)
        for nu, c in k.items():
            r *= (w[idx[nu]].conjugate()) ** c if c > 0 else w[idx[nu]] ** (-c)
        return r

    W = z(kP).imag ** 2 * (1 + b * sum((z(y) ** 2).real for y in Ys)) + sum(z(k).imag ** 2 for k in ks)
    P = lam * I[idx[s]] * W
    return Lam + Z4 + P


def rhs_complex(w, lam, b):
    h = mpf(10) ** (-14)
    out = []
    for i in range(len(w)):
        def f(dz):
            ww = list(w)
            ww[i] = ww[i] + dz
            return H(ww, lam, b)
        dre = (f(h) - f(-h)) / (2 * h)
        dim = (f(mpc(0, h)) - f(mpc(0, -h))) / (2 * h)
        dbar = (dre + mpc(0, 1) * dim) / 2
        out.append(-mpc(0, 1) * dbar)
    return out


for lam in (mpf(1) * mpf("0.7"), -mpf("1.3")):
    eps = mpf("0.93")
    b = mpf(B) ** (-beta * m)
    J = [mpf(random.uniform(0.5, 1.6)) for _ in modes]
    th = [mpf(random.uniform(0, 6.28)) for _ in modes]
    w = [eps * sqrt(Jn) * exp(-mpc(0, 1) * t) for Jn, t in zip(J, th)]
    wd = rhs_complex(w, lam, b)
    Mass = eps ** 2 * sum(J)
    # dI/dt, dtheta/dt
    Id = [2 * (z.conjugate() * zd).real for z, zd in zip(w, wd)]
    thd = [-(zd / z).imag for z, zd in zip(w, wd)]
    # slow quantities: sigma = -lam eps^2 t ; J = I/eps^2 ; vartheta = theta + (nu^2+2 lam M)/(lam eps^2) sigma
    dJ = [x / eps ** 2 / (-lam * eps ** 2) for x in Id]
    dvt = [x / (-lam * eps ** 2) + (nu ** 2 + 2 * lam * Mass) / (lam * eps ** 2) for x, nu in zip(thd, modes)]

    def sfW(J, vt):
        def mk(k):
            r = mpf(1)
            for nu, c in k.items():
                r *= J[idx[nu]] ** abs(c)
            return r

        def ph(k):
            return sum(c * vt[idx[nu]] for nu, c in k.items())
        g = J[idx[s]]
        return (g * eps ** 14 * mk(kP) * sin(ph(kP)) ** 2 * (1 + b * eps ** 16 * sum(mk(y) * cos(2 * ph(y)) for y in Ys))
                + g * eps ** (16 * B + 14) * sum(mk(k) * sin(ph(k)) ** 2 for k in ks))

    h = mpf(10) ** (-14)
    err1 = err2 = mpf(0)
    size = mpf(0)
    for i, nu in enumerate(modes):
        if nu == s:
            assert abs(dJ[i]) < mpf(10) ** (-20)
            continue
        Jp = list(J); Jp[i] += h
        Jm = list(J); Jm[i] -= h
        dWdJ = (sfW(Jp, th) - sfW(Jm, th)) / (2 * h)
        tp = list(th); tp[i] += h
        tm = list(th); tm[i] -= h
        dWdt = (sfW(J, tp) - sfW(J, tm)) / (2 * h)
        err1 = max(err1, abs(dJ[i] - dWdt))
        err2 = max(err2, abs(dvt[i] - (J[i] - dWdJ)))
        size = max(size, abs(dWdt), abs(dWdJ))
    print(f"lambda={float(lam):+.2f}: max|dJ/dsigma - dW/dtheta| = {float(err1):.2e}, "
          f"max|dtheta/dsigma - (J - dW/dJ)| = {float(err2):.2e}  (size of the W-terms {float(size):.2e})")

# J^0 orthogonal to all angle vectors, |k_P|^2=20
J0 = {nu: 1 for nu in pend}
for n, nu in enumerate(chain):
    J0[nu] = mpf(B) ** (-(n // 5))
print("max |J0.k| =", max(abs(sum(c * J0[nu] for nu, c in k.items())) for k in [kP] + ks + Ys))
