"""End-to-end numerical test (no proof) of Propositions 14 + 16: E int |d_t U - <xi,q>|^2 lambda_{s_0} dy / int |d_t f|^2 lambda_0 dy
as a function of A.  omega = d_t U - <xi,q_s> is recovered from omega' = d_t(F+u) - <xi, d_t G> and int lambda omega dy = 0
(which follows from (9.2)).  d_t by central differences."""
import sys, time
import numpy as np
from law import *
from law import psi1, eta1
from test_law import bumps


@njit(cache=True, parallel=True)
def law_final(V, LAM, AL, GG, QB, sgrid, dy, xi, A, K1, kap, k0, newton=6):
    """as law(), returns P = F+u - <xi,G> at the index k0 for all xi, and u"""
    K, n = V.shape; nu = GG.shape[1]; Nx = xi.shape[0]; A1 = K1 * A
    P = np.empty((Nx, n)); UU = np.empty((Nx, n))
    for ix in prange(Nx):
        u = np.zeros(n); Fnew = np.empty(n); rhs = np.empty(n)
        a = np.empty(n); b = np.empty(n); c = np.empty(n); d = np.empty(n)
        sol = np.empty(n); w1 = np.empty(n); w2 = np.empty(n)
        p = np.empty(n); Q = np.empty(n); lin = np.empty(n)
        for kk in range(K - 1, k0 - 1, -1):
            for j in range(n):
                pp = 0.0; q = 0.0
                for i in range(nu):
                    pp += xi[ix, i] * GG[kk, i, j]; q += GG[kk, i, j] ** 2
                p[j] = pp / AL[kk, j]; Q[j] = q / AL[kk, j]; lin[j] = pp
            if kk < K - 1:
                ds = sgrid[kk + 1] - sgrid[kk]; r = ds / dy ** 2
                for it in range(newton):
                    mx = 0.0
                    for j in range(n):
                        jp = j + 1 if j < n - 1 else 0
                        jm = j - 1 if j > 0 else n - 1
                        cj = 1.0 / V[kk, j]; cjp = 1.0 / V[kk, jp]
                        et, etd = eta1(u[j] / A1); ps, psd = psi1(p[j] / A)
                        F = et * AL[kk, j] * A * ps + 0.5 * kap * u[j] * (Q[j] + QB[kk, j])
                        Th = etd / A1 * AL[kk, j] * A * ps + 0.5 * kap * (Q[j] + QB[kk, j])
                        Lu = r * (cjp * (u[jp] - u[j]) - cj * (u[j] - u[jm]))
                        d[j] = -(F + u[j] - Lu - rhs[j])
                        a[j] = -r * cj; c[j] = -r * cjp; b[j] = 1.0 + Th + r * (cj + cjp)
                    cyc_tridiag(a, b, c, d, sol, w1, w2)
                    for j in range(n):
                        u[j] += sol[j]; mx = max(mx, abs(sol[j]))
                    if mx < 1e-12 * A1:
                        break
            for j in range(n):
                et, etd = eta1(u[j] / A1); ps, psd = psi1(p[j] / A)
                Fnew[j] = et * AL[kk, j] * A * ps + 0.5 * kap * u[j] * (Q[j] + QB[kk, j])
            if kk > k0:
                ds = sgrid[kk] - sgrid[kk - 1]
                for j in range(n):
                    jp = j + 1 if j < n - 1 else 0
                    jpp = jp + 1 if jp < n - 1 else 0
                    jm = j - 1 if j > 0 else n - 1
                    PhiR = (V[kk, jpp] * Fnew[jp] - V[kk, j] * Fnew[j]) / LAM[kk - 1, jp]
                    PhiL = (V[kk, jp] * Fnew[j] - V[kk, jm] * Fnew[jm]) / LAM[kk - 1, j]
                    rhs[j] = Fnew[j] + u[j] - ds / dy ** 2 * (PhiR - PhiL)
            else:
                for j in range(n):
                    P[ix, j] = Fnew[j] + u[j] - lin[j]; UU[ix, j] = u[j]
    return P, UU


def f_vals(t, y, fr, ph, kind):
    nu = len(fr)
    out = np.empty((nu, len(y)))
    for i in range(nu):
        w = 2 * np.pi * fr[i]
        if kind == 'wave':
            out[i] = np.sin(w * (t + y) + ph[i]) / w
        else:
            out[i] = np.sin(w * t + ph[i]) * np.cos(w * y + 1.3 * i) / w
    return out / np.sqrt(nu)


def df_vals(t, y, fr, ph, kind):
    nu = len(fr); out = np.empty((nu, len(y)))
    for i in range(nu):
        w = 2 * np.pi * fr[i]
        if kind == 'wave':
            out[i] = np.cos(w * (t + y) + ph[i])
        else:
            out[i] = np.cos(w * t + ph[i]) * np.cos(w * y + 1.3 * i)
    return out / np.sqrt(nu)


def run(name, lam0, kind, As, nmin=np.log(1e-12), nmax=0.5, dn=0.05, n0=np.log(1e-7), K1=6.0, kap=0.05, M=1500, tt=(0.13, 0.41), seed=1, dt=2e-5):
    Ny = len(lam0); y = np.arange(Ny) / Ny; dy = 1.0 / Ny
    fr = [1, 2, 4, 8, 16]; ph = [0.3, 1.1, 2.0, 0.7, 4.0]; nu = len(fr)
    xi = np.random.default_rng(seed).standard_normal((M, nu))
    sg = make_sgrid(nmin, nmax, dn); ng = np.log(sg)
    k1 = np.searchsorted(ng, n0 - 3 - 1e-9); k0 = np.searchsorted(ng, n0 - 1e-9)
    data = {}
    for t in tt:
        for sgn in (-1, 1):
            h0 = f_vals(t + sgn * dt, y, fr, ph, kind)
            data[t, sgn] = forward(lam0, h0, sg, dy, 24.0, k1)
    line = []
    for A in As:
        num = 0; den = 0; umean = 0
        for t in tt:
            Pp = []; 
            for sgn in (-1, 1):
                V, LAM, AL, GG, QB, XX = data[t, sgn]
                P, UU = law_final(V, LAM, AL, GG, QB, sg, dy, xi, A, K1, kap, k0)
                Pp.append(P)
            dP = (Pp[1] - Pp[0]) / (2 * dt)            # omega' at half points j+1/2
            om = np.concatenate([np.zeros((M, 1)), np.cumsum(dP[:, :-1] * dy, axis=1)], axis=1)   # omega at grid points
            lam = LAM[k0]
            om -= (om * lam).sum(1, keepdims=True) / lam.sum()
            num += ((om ** 2) * lam).sum(1).mean() * dy
            q0 = df_vals(t, y, fr, ph, kind)
            den += ((q0 ** 2).sum(0) * lam0).sum() * dy
            umean = max(umean, np.abs(UU).mean(0).max())
        line.append((A, num / den, umean))
    print('%-34s %-5s ' % (name, kind) + '  '.join('A=%.2g: %.2e' % (a, r) for a, r, _ in line), flush=True)
    return line


if __name__ == '__main__':
    t0 = time.time(); Ny = 1024
    As = [1.0, 1.5, 2.0, 2.5, 3.0]
    print('ratio E int |d_tU - <xi,q>|^2 lam / int |d_t f|^2 lam_0 ; reference E[z^2;|z|>A] =', ' '.join('%.2e' % (2 * (a * np.exp(-a * a / 2) / np.sqrt(2 * np.pi) + 0.5 * __import__('math').erfc(a / 2 ** .5))) for a in As))
    for kind in ('wave', 'prod'):
        run('uniform', np.ones(Ny), kind, As)
        run('two masses, .04 apart, bg 1e-8', bumps(Ny, [0.25, 0.29], [1.0, 1.0], 0.003, 1e-8), kind, As)
        run('two masses 1,1e-5, .04 apart', bumps(Ny, [0.25, 0.29], [1.0, 1e-5], 0.003, 1e-9), kind, As)
        c = [0.0]
        for lev in range(1, 5):
            c = [x + e * 0.75 * 4.0 ** (-(lev - 1)) for x in c for e in (0, 1)]
        c = np.array(c) * 0.9 + 0.02
        m = 10.0 ** (-8 * np.random.default_rng(3).random(len(c)))
        run('Cantor 4 levels, equal', bumps(Ny, c, np.ones(len(c)), 0.0025, 1e-9), kind, As)
        run('Cantor 4 levels, 1..1e-8', bumps(Ny, c, m, 0.0025, 1e-11), kind, As)
    print('time %.0f' % (time.time() - t0))
