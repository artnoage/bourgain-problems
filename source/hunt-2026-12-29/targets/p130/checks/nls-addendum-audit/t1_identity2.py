"""Check of the identity (2): int psi_j^2 (psi_m chi)' dx = delta_jm / 2, for large non-symmetric V.
Eigenfunctions from a sine-Galerkin matrix (spectrally accurate for smooth V up to end-point effects),
polished by Taylor-series integration in mpmath with 40 digits: everything is done in mpmath.
"""
import mpmath as mp
mp.mp.dps = 34


def rk_grid(V, lam, y0, dy0, x0, x1, n):
    """classical Taylor-free integrator: Gauss-Legendre collocation of order 8 would be better;
    here: Numerov-like high order via mp.odefun is slow, so use 8th order Gragg extrapolation by hand."""
    raise NotImplementedError


def solve(Vf, lam, y0, dy0, xs):
    """solve y''=(V-lam) y on the grid xs by the 6th order implicit Gauss (3 stages), linear => explicit solve"""
    s15 = mp.sqrt(15)
    c = [mp.mpf(1) / 2 - s15 / 10, mp.mpf(1) / 2, mp.mpf(1) / 2 + s15 / 10]
    A = [[mp.mpf(5) / 36, mp.mpf(2) / 9 - s15 / 15, mp.mpf(5) / 36 - s15 / 30],
         [mp.mpf(5) / 36 + s15 / 24, mp.mpf(2) / 9, mp.mpf(5) / 36 - s15 / 24],
         [mp.mpf(5) / 36 + s15 / 30, mp.mpf(2) / 9 + s15 / 15, mp.mpf(5) / 36]]
    b = [mp.mpf(5) / 18, mp.mpf(4) / 9, mp.mpf(5) / 18]
    Y = [mp.mpf(y0)]; Z = [mp.mpf(dy0)]
    for i in range(len(xs) - 1):
        h = xs[i + 1] - xs[i]
        q = [Vf(xs[i] + ci * h) - lam for ci in c]
        # stages: k_i = z + h sum A_ij l_j ; l_i = q_i (y + h sum A_ij k_j)
        M = mp.matrix(3, 3); r = mp.matrix(3, 1)
        AA = [[sum(A[i1][k] * A[k][j] for k in range(3)) for j in range(3)] for i1 in range(3)]
        for i1 in range(3):
            for j in range(3):
                M[i1, j] = (1 if i1 == j else 0) - h * h * q[i1] * AA[i1][j]
            r[i1] = q[i1] * (Y[-1] + h * c[i1] * Z[-1])
        l = mp.lu_solve(M, r)
        k = [Z[-1] + h * sum(A[i1][j] * l[j] for j in range(3)) for i1 in range(3)]
        Y.append(Y[-1] + h * sum(b[j] * k[j] for j in range(3)))
        Z.append(Z[-1] + h * sum(b[j] * l[j] for j in range(3)))
    return Y, Z


def simpson6(xs, f):
    """Boole's rule (order 6) on a uniform grid with 4 | n"""
    n = len(xs) - 1
    h = xs[1] - xs[0]
    s = mp.mpf(0)
    for i in range(0, n, 4):
        s += 7 * f[i] + 32 * f[i + 1] + 12 * f[i + 2] + 32 * f[i + 3] + 7 * f[i + 4]
    return s * 2 * h / 45


def run(name, Vf, lams0, n=1600):
    xs = [mp.pi * i / n for i in range(n + 1)]
    data = []
    for l0 in lams0:
        lam = mp.mpf(l0)
        for it in range(12):   # two-sided shooting with matching at the maximum
            YL, ZL = solve(Vf, lam, 0, 1, xs)
            YR, ZR = solve(Vf, lam, 0, 1, xs[::-1])
            YR = YR[::-1]; ZR = ZR[::-1]
            # matching point: where |YL YR| is maximal
            k = max(range(1, n), key=lambda i: abs(YL[i] * YR[i]))
            r = YL[k] / YR[k]
            Y = YL[:k + 1] + [y * r for y in YR[k + 1:]]
            jump = ZL[k] - r * ZR[k]
            Z = ZL[:k + 1] + [z * r for z in ZR[k + 1:]]
            nrm = simpson6(xs, [y * y for y in Y])
            dl = Y[k] * jump / nrm      # first order correction
            lam += -dl if False else dl
            if abs(dl) < mp.mpf(10) ** (-16):
                break
        s = 1 / mp.sqrt(nrm)
        data.append((lam, [y * s for y in Y], [z * s for z in Z]))
    print(name)
    print('   lambda', [mp.nstr(d[0], 12) for d in data])
    worst = 0
    for m, (lam, psi, dpsi) in enumerate(data):
        k = max(range(n + 1), key=lambda i: abs(psi[i]))
        xr = xs[k:]; xl = xs[:k + 1][::-1]
        a = mp.mpf('0.3')
        # chi(x_k)=a psi'(x_k)*0 + ...: any solution with wronskian 1 ; choose chi(x_k)=a, chi'=(1+psi' a)/psi
        chi0 = a; dchi0 = (1 + dpsi[k] * a) / psi[k]
        Yr, Zr = solve(Vf, lam, chi0, dchi0, xr)
        Yl, Zl = solve(Vf, lam, chi0, dchi0, xl)
        chi = Yl[::-1] + Yr[1:]; dchi = Zl[::-1] + Zr[1:]
        wr = max(abs(psi[i] * dchi[i] - dpsi[i] * chi[i] - 1) for i in range(n + 1))
        for j, (l2, psj, _) in enumerate(data):
            val = simpson6(xs, [psj[i] ** 2 * (dpsi[i] * chi[i] + psi[i] * dchi[i]) for i in range(n + 1)])
            err = abs(val - (mp.mpf(1) / 2 if j == m else 0))
            worst = max(worst, err)
    print('   max |int psi_j^2 (psi_m chi)'"'"' - delta/2| =', mp.nstr(worst, 5))


if __name__ == '__main__':
    import numpy as np
    import common as cm
    T = {
        '30cos x - 25 cos 3x + 17 sin 2x': (lambda x: 30 * mp.cos(x) - 25 * mp.cos(3 * x) + 17 * mp.sin(2 * x),
                                            lambda x: 30 * np.cos(x) - 25 * np.cos(3 * x) + 17 * np.sin(2 * x)),
        'double well 60 cos 2x + 0.01 x': (lambda x: 60 * mp.cos(4 * x) + x / 100,
                                           lambda x: 60 * np.cos(4 * x) + x / 100),
        '-80 exp(-8(x-1)^2)+20x': (lambda x: -80 * mp.exp(-8 * (x - 1) ** 2) + 20 * x,
                                   lambda x: -80 * np.exp(-8 * (x - 1) ** 2) + 20 * x),
    }
    for name, (Vm, Vn) in T.items():
        c = cm.cos_integrals_numeric(Vn, 400)
        lam, U = cm.eig(c, 200)
        run(name, Vm, [float(v) for v in lam[:5]], n=800)
