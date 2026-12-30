"""Independent numerical test of Section 4 (d=2).  Sinc collocation in y = sqrt(mu) log r, Newton iteration.
Equation: R_yy = (1 + r^2/mu) R - (r^2/mu) R^3,  r = exp(y/sqrt(mu)).
All integrals of analytic, rapidly decaying functions on the line: trapezoidal rule."""
import numpy as np
from numpy.linalg import solve

def sinc_D2(n, h):
    k = np.arange(n)
    d = k[:, None] - k[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        D2 = -2.0 * (-1.0) ** d / (d * h) ** 2
    D2[np.arange(n), np.arange(n)] = -np.pi ** 2 / (3 * h ** 2)
    return D2

def sinc_D1(n, h):
    k = np.arange(n)
    d = k[:, None] - k[None, :]
    with np.errstate(divide='ignore', invalid='ignore'):
        D1 = (-1.0) ** d / (d * h)
    D1[np.arange(n), np.arange(n)] = 0
    return D1

def vortex(mu, n=700):
    sq = np.sqrt(mu)
    # the solution lives near r ~ sqrt(2 mu); left tail exp(y), right tail exp(-r)
    rmax = np.sqrt(2 * mu) + 45.0
    y1 = sq * np.log(rmax)
    y0 = sq * np.log(np.sqrt(2 * mu)) - 45.0
    y = np.linspace(y0, y1, n)
    h = y[1] - y[0]
    r = np.exp(y / sq)
    D2 = sinc_D2(n, h)
    # initial guess
    R = np.sqrt(3.0) / np.cosh(np.sqrt(1.5) * np.clip(r - np.sqrt(2 * mu), -300, 300))
    if mu < 3:
        R = 3.0 * r ** sq * np.exp(-r ** 2 / 4) / (1 + 0 * r)
    w = r ** 2 / mu
    for it in range(200):
        G = D2 @ R - (1 + w) * R + w * R ** 3
        J = D2 - np.diag(1 + w - 3 * w * R ** 2)
        dR = solve(J, -G)
        step = 1.0
        nrm = np.max(np.abs(dR))
        if nrm > 0.5:
            step = 0.5 / nrm
        R = R + step * dR
        if nrm < 1e-13:
            break
    ok = nrm < 1e-9 and R.min() > -1e-9 and R.max() > 0.5
    return y, h, r, R, it, ok

if __name__ == "__main__":
    print(" mu        it  minR      M/(8 sqrt3 pi sqrt(mu))   (T0+mu P0)/P2-1  2P2/F-1    P43/((2mu-2/9)P-23)-1   D/(mu H)")
    res = {}
    for mu in [0.5, 1, 1.5, 2, 3, 4, 6, 9, 16, 25, 36, 64, 100, 400]:
        y, h, r, R, it, ok = vortex(mu, 900 if mu < 30 else 1400)
        if not ok:
            print(f"{mu:7.2f} Newton iteration did not converge from this starting guess; row skipped, see sec4_check2.py (continuation in mu)")
            continue
        n = len(y)
        sq = np.sqrt(mu)
        Ry = sinc_D1(n, h) @ R
        ds = h / sq
        Rs = sq * Ry
        P = lambda k: np.sum(R ** 2 * r ** k) * ds
        T0 = np.sum(Rs ** 2) * ds
        F = np.sum(R ** 4 * r ** 2) * ds
        M = 2 * np.pi * P(2)
        lead = 8 * np.sqrt(3) * np.pi * sq
        up = 1 / (1 - 1 / (3 * mu)) if mu > 1 / 3 else np.inf
        res[mu] = M / lead
        # quantities in Lemma 4.3
        EY = P(2 / 3) / P(0); EY2 = P(4 / 3) / P(0); EY3 = P(2) / P(0); EYm = P(-2 / 3) / P(0)
        V = EY2 - EY ** 2
        print(f"{mu:7.2f} {it:4d} {R.min():9.2e}  {M/lead:.10f} (upper {up:.6f})  {(T0+mu*P(0))/P(2)-1: .2e}  {2*P(2)/F-1: .2e}  {P(4/3)/((2*mu-2/9)*P(-2/3))-1: .2e}   {T0/(mu*P(0)):.8f}   3V<=EY3EY-1-EY2: {3*V <= EY3*EYm-EY2}  V>=(EY)^2/(9 T0/P0): {V >= EY**2/(9*T0/P(0))}")
    ks = sorted(k for k in res if k >= 0.3)
    print("G strictly decreasing on the sample:", all(res[a] > res[b] for a, b in zip(ks, ks[1:])))
    for m in [1, 2, 3, 4, 5, 6, 8, 10, 20]:
        q = 11.7008965245596538
        if m * m not in res:
            print(m, "not converged here, see sec4_check2.py")
            continue
        val = res[m * m] * 8 * np.sqrt(3) * np.pi * m
        print(m, "M =", val, " M/|Q|^2 =", val / q, "  m(M - 8 sqrt3 pi m) =", m * (val - 8 * np.sqrt(3) * np.pi * m))
