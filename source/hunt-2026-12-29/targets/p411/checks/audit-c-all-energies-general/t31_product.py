# Corrected sentence for F2 (a): Psi(n1,n2) = psi(n1) * (-1)^{n2} * psi(tau (n2-p)), h_{v1}(theta1) psi = e psi.
# Claim: ||(H_0-E_0) Psi|| <= sup|v'| * dist(theta1 - tau theta2 - c - tau p om, Z) * ||Psi||.
import numpy as np
from scipy.linalg import eigh_tridiagonal

om = (np.sqrt(5) - 1) / 2
E0, c = 0.7, 0.31
v = lambda x: 4 * np.cos(2 * np.pi * x) + 0.4 * np.sin(4 * np.pi * x)
dv = lambda x: -8 * np.pi * np.sin(2 * np.pi * x) + 1.6 * np.pi * np.cos(4 * np.pi * x)
X = np.linspace(0, 1, 200001)
supdv = np.abs(dv(X)).max()
th1, th2 = 0.1234, 0.777
N = 400
n = np.arange(-N, N + 1)


def hop(a):
    b = np.zeros_like(a)
    b[1:] += a[:-1]
    b[:-1] += a[1:]
    return b


w, U = eigh_tridiagonal(v(th1 + n * om), np.ones(2 * N))
cen = n[np.argmax(np.abs(U), axis=0)]
for tau in (1, -1):
    ps = np.arange(-150, 151)
    d = th1 - tau * th2 - c - tau * ps * om
    d = np.abs(d - np.round(d))
    p = ps[np.argmin(d)]
    dist = d.min()
    worst = worst_nosign = 0.0
    for a in np.where(np.abs(cen) <= 100)[0]:
        psi = U[:, a]
        phi = np.zeros_like(psi)
        idx = tau * (n - p) + N
        ok = (idx >= 0) & (idx <= 2 * N)
        phi[ok] = psi[idx[ok]]
        v2 = E0 - v(tau * (th2 + n * om) + c)
        for sign in (True, False):
            f = phi * (-1.0) ** np.abs(n) if sign else phi
            # (H0-E0)(psi x f) = psi x (h2 - (E0-e)) f up to the boundary of the box
            r = np.linalg.norm(hop(f) + v2 * f - (E0 - w[a]) * f)
            if sign:
                worst = max(worst, r)
            else:
                worst_nosign = max(worst_nosign, r)
    print("tau=%2d p=%4d dist=%.3e bound=%.3e max residual with (-1)^n2: %.3e, without: %.3e" % (tau, p, dist, supdv * dist, worst, worst_nosign))
