"""
Dynamics test of (20.8) in a small Galerkin system (13 modes of Z^2, G with (DC)), independent code.
Lawson-RK4 in the interaction picture.  Compares
   W(t)-W(0)                          (expected O(eta) + O(eta^2 t))
   E(t)-E(0), E = W+eta E4+eta^2 E6   (expected O(eta^2 t) with a small constant, no O(eta) part)
"""
import numpy as np, numba as nb, time, sys
from energy_test import *

@nb.njit(cache=True, fastmath=True)
def grad_b(N, M, c, v, gb):
    K, j = N.shape
    vb = np.conj(v)
    for k in range(K):
        p = c[k]
        for a in range(j): p = p * v[N[k, a]]
        for a in range(j):
            q = p
            for b in range(j):
                if b != a: q = q * vb[M[k, b]]
            gb[M[k, a]] += q

@nb.njit(cache=True, fastmath=True)
def rhs(t, a, w0, N4, M4, c4, N6, M6, c6, eta):
    v = a * np.exp(-1j * w0 * t)
    gb = np.zeros(len(a), dtype=np.complex128); g6 = np.zeros(len(a), dtype=np.complex128)
    grad_b(N4, M4, c4, v, gb)
    grad_b(N6, M6, c6, v, g6)
    return -1j * (eta * gb + eta * eta * g6) * np.exp(1j * w0 * t)

@nb.njit(cache=True, fastmath=True)
def run(a, w0, N4, M4, c4, N6, M6, c6, eta, h, nsteps, nout):
    out = np.zeros((nsteps // nout + 1, len(a)), dtype=np.complex128)
    out[0] = a
    t = 0.0; r = 1
    for i in range(nsteps):
        k1 = rhs(t, a, w0, N4, M4, c4, N6, M6, c6, eta)
        k2 = rhs(t + h / 2, a + h / 2 * k1, w0, N4, M4, c4, N6, M6, c6, eta)
        k3 = rhs(t + h / 2, a + h / 2 * k2, w0, N4, M4, c4, N6, M6, c6, eta)
        k4 = rhs(t + h, a + h * k3, w0, N4, M4, c4, N6, M6, c6, eta)
        a = a + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        t += h
        if (i + 1) % nout == 0:
            out[r] = a * np.exp(-1j * w0 * t); r += 1
    return out[:r]

if __name__ == '__main__':
    modes = [(a, b) for a in range(-2, 3) for b in range(-2, 3) if a * a + b * b <= 4]
    L = len(modes); idx = {m: i for i, m in enumerate(modes)}
    clusters = [[idx[(1, 1)], idx[(2, 0)]], [idx[(-1, 1)], idx[(0, 2)], idx[(-1, 0)]], [idx[(0, -2)], idx[(-1, -1)]]]
    rng = np.random.default_rng(11)
    A = np.array(modes); w0 = np.array([om(n) for n in modes]); mod = np.sqrt((A ** 2).sum(1))
    lam = 1.0; s = 1.7; Theta = 1.1; rho = 0.5
    P = make(modes, clusters, lam, rho, s, Theta, f6=False)
    w = P['w']
    # sparse F6: random monomials + all S=0 sextics in the box with coefficient of size 1
    N6, M6 = tuples(modes, 3)
    S = (A[N6][:, :, :, None] * A[N6][:, :, None, :]).sum(1) - (A[M6][:, :, :, None] * A[M6][:, :, None, :]).sum(1)
    res = (np.abs(S).sum((1, 2)) == 0)
    nontr = np.array([sorted(a) != sorted(b) for a, b in zip(N6[res].tolist(), M6[res].tolist())])
    R = np.where(res)[0][nontr]
    pick = rng.choice(len(N6), 600, replace=False)
    sel = np.concatenate([R, pick])
    c = np.exp(2j * np.pi * rng.uniform(size=len(sel)))
    N = np.vstack([N6[sel], M6[sel]]); M = np.vstack([M6[sel], N6[sel]]); cc = np.concatenate([c, np.conj(c)]) / 2
    O = w0[N].sum(1) - w0[M].sum(1); g = w[N].sum(1) - w[M].sum(1); x = np.maximum(mod[N].max(1), mod[M].max(1))
    inN = (np.abs(g) > 1e-9) & (np.abs(O) >= 0.5 * x ** rho)
    E6 = Poly(N, M, np.where(inN, cc * g / np.where(inN, O, 1), 0))
    print("modes", L, "non-trivial S=0 sextics in F6:", len(R), " with g != 0:", int((np.abs(g[:len(R)]) > 1e-9).sum()), " other monomials", 600)
    v0 = (rng.normal(size=L) + 1j * rng.normal(size=L)); v0 *= 1.0 / np.abs(v0).sum()
    v0 = v0 * 1.6
    print("l1 norm of the data", np.abs(v0).sum())
    print("  eta     T        max|W-W0|/eta   max_{t<=1/eta}|E-E0|/eta   max|E-E0|/(eta^2 T)   max|E-E0|   mass err   energy err")
    for eta in (0.16, 0.08, 0.04, 0.02):
        T = 1 / eta ** 2
        h = 0.02
        ns = int(T / h); nout = max(1, ns // 20000)
        t0 = time.time()
        o = run(v0.astype(np.complex128), w0, P['H4'].N, P['H4'].M, P['H4'].c, N, M, cc, eta, h, ns, nout)
        tt = np.arange(len(o)) * nout * h
        Wt = (np.abs(o) ** 2 * w).sum(1)
        sub = np.arange(0, len(o), max(1, len(o) // 2500))
        e4 = np.array([P['E4'].vg(o[i])[0].real for i in sub]); e6 = np.array([E6.vg(o[i])[0].real for i in sub])
        E = Wt[sub] + eta * e4 + eta ** 2 * e6
        Hm = np.array([P['Lam'].vg(o[i])[0].real + eta * P['H4'].vg(o[i])[0].real + eta ** 2 * Poly(N, M, cc).vg(o[i])[0].real for i in sub[::50]])
        mass = (np.abs(o) ** 2).sum(1)
        early = tt[sub] <= 1 / eta
        print("%6.3f %9.1f  %10.4f     %10.4f               %10.4f        %9.2e  %.1e  %.1e   (%.0f s)" % (eta, T,
              np.abs(Wt - Wt[0]).max() / eta, np.abs(E - E[0])[early].max() / eta, np.abs(E - E[0]).max() / (eta ** 2 * T),
              np.abs(E - E[0]).max(), np.abs(mass - mass[0]).max(), np.abs(Hm - Hm[0]).max(), time.time() - t0), flush=True)
