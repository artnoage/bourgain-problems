"""Numerical test (no proof) of Section 6 of NOTE-LAW-FOR-RARE-LABELS.md on many scales, with an own solver in zoom coordinates.

Density lambda_0(y) = |y|^gam (gam > -1) on the line; the fast diffusion is self-similar: lambda = s^{gam b} Lam(x), y = s^b x, b = 2/(4+gam).
With C = Lam^{-1/2}:  s(c v')' = (C v_x)_x,  s(c'v)' = (C_x v)_x,  D = C^{1/2} d_x,  d_n|_y = d_n|_x - b x d_x .
So hundreds of e-folds of the scale can be followed around the place y = 0 with a fixed grid in x.
Slopes h'(y) = p(log|y|, sign y): label 1 (the condition) oscillates at all scales, the other labels are active in windows of scales.
Law: equation (9.3) with the registers Q_J, bar Q_J of (G.12) ('new') or with Q, bar Q of [V] ('old')."""
import sys, time, itertools
import numpy as np
from numba import njit, prange
import numba as nb
from phi_test import ft, Ft, ESIG, R0, R1, rho, RHO11, ups_all, xq8, wq8, dz, NT

# ---------------- linear algebra ------------------------------------------------------------------------------
@njit(cache=True)
def tri(a, b, c, d, w):
    n = b.shape[0]; w[0] = c[0] / b[0]; d[0] = d[0] / b[0]
    for i in range(1, n):
        m = b[i] - a[i] * w[i - 1]
        w[i] = c[i] / m; d[i] = (d[i] - a[i] * d[i - 1]) / m
    for i in range(n - 2, -1, -1): d[i] -= w[i] * d[i + 1]

# ---------------- profile ---------------------------------------------------------------------------------------
def profile(gam, X, Nx):
    """stationary profile Lam of the fast diffusion in zoom coordinates (implicit steps, Newton in v = Lam^{1/2})"""
    b = 2.0 / (4.0 + gam); aa = gam * b
    x = np.linspace(-X, X, Nx); dx = x[1] - x[0]
    Lam = (x ** 2 + 0.3) ** (gam / 2)
    v = np.sqrt(Lam); vb = X ** (gam / 2)
    from scipy.linalg import solve_banded
    dn = 0.02
    for it in range(4000):
        old = v ** 2; vn = v.copy()
        for nt in range(8):
            r = np.zeros(Nx); J = np.zeros((3, Nx))
            up = b * x[1:-1] / (2 * dx)
            r[1:-1] = (vn[1:-1] ** 2 - old[1:-1]) / dn + aa * vn[1:-1] ** 2 - up * (vn[2:] ** 2 - vn[:-2] ** 2) - (vn[2:] - 2 * vn[1:-1] + vn[:-2]) / dx ** 2
            J[1, 1:-1] = 2 * vn[1:-1] / dn + 2 * aa * vn[1:-1] + 2 / dx ** 2
            J[0, 2:] = -up * 2 * vn[2:] - 1 / dx ** 2; J[2, :-2] = up * 2 * vn[:-2] - 1 / dx ** 2
            r[0] = vn[0] - vb; r[-1] = vn[-1] - vb; J[1, 0] = J[1, -1] = 1
            dv = solve_banded((1, 1), J, -r); vn = vn + dv
            if np.abs(dv).max() < 1e-13: break
        ch = np.abs(vn - v).max(); v = vn
        if ch < 1e-11: break
    return x, b, v ** 2

@njit(cache=True)
def up_linear(C, Cx_h, x, b, dn, src, damp, v, a, bb, c, w):
    """one implicit step upwards (n -> n+dn):  v_n|_x = (C v_x)_x - 2 (C_x v)_x + b x v_x - damp v + src ; Dirichlet values = v at both ends."""
    n = x.shape[0]; dx = x[1] - x[0]; r = dn / dx ** 2
    for i in range(1, n - 1):
        Cp = 0.5 * (C[i] + C[i + 1]); Cm = 0.5 * (C[i] + C[i - 1])
        ad = b * x[i] * dn / (2 * dx)
        # -2 (C_x v)_x : flux at half points C_x * mean(v)
        fp = Cx_h[i] * dn / dx; fm = Cx_h[i - 1] * dn / dx
        a[i] = -r * Cm + ad - fm; c[i] = -r * Cp - ad + fp
        bb[i] = 1 + r * (Cp + Cm) + fp - fm + damp * dn
        v[i] += dn * src[i]
    a[0] = 0; c[0] = 0; bb[0] = 1; a[n - 1] = 0; c[n - 1] = 0; bb[n - 1] = 1
    tri(a, bb, c, v, w)

@njit(cache=True)
def evolve_up(C, Cx_h, x, b, ns, bdL, bdR, init):
    """R[v] = 0 with boundary values bdL(n), bdR(n)"""
    K = ns.shape[0]; n = x.shape[0]; out = np.empty((K, n)); v = init.copy(); out[0] = v
    a = np.empty(n); bb = np.empty(n); c = np.empty(n); w = np.empty(n); z = np.zeros(n)
    for k in range(1, K):
        v[0] = bdL[k]; v[n - 1] = bdR[k]
        up_linear(C, Cx_h, x, b, ns[k] - ns[k - 1], z, 0.0, v, a, bb, c, w)
        out[k] = v
    return out

@njit(cache=True)
def evolve_bar(C, Cx_h, x, b, ns, Q, N):
    K = ns.shape[0]; n = x.shape[0]; out = np.empty((K, n)); v = Q[0].copy(); out[0] = v
    a = np.empty(n); bb = np.empty(n); c = np.empty(n); w = np.empty(n)
    for k in range(1, K):
        v[0] = Q[k, 0]; v[n - 1] = Q[k, n - 1]
        up_linear(C, Cx_h, x, b, ns[k] - ns[k - 1], N * Q[k], N, v, a, bb, c, w)
        v[0] = Q[k, 0]; v[n - 1] = Q[k, n - 1]
        out[k] = v
    return out

# ---------------- the function Phi ------------------------------------------------------------------------------
@njit(cache=True)
def rho1(tab, z):
    az = abs(z); x = min(az, 2.0) / dz; i = min(int(x), NT - 2); fr = x - i
    v0 = tab[0][i] * (1 - fr) + tab[0][i + 1] * fr; v1 = tab[1][i] * (1 - fr) + tab[1][i + 1] * fr; v2 = tab[2][i] * (1 - fr) + tab[2][i + 1] * fr
    ex = max(az - 2.0, 0.0); s = 1.0 if z > 0 else (-1.0 if z < 0 else 0.0)
    return v0 + v1 * ex + 0.5 * v2 * ex * ex, s * (v1 + v2 * ex), v2

@njit(cache=True)
def phi_point(z, dz_, t, t0, s, T0, T1, R):
    """Phi(z) and Phi''(z)[dz,dz]; R = work array of length s+q"""
    q = z.shape[0]; val = 0.0; quad = 0.0; nact = 0; last = -1
    for j in range(s): R[j] = t0
    for m in range(q):
        r0, r0p, r0pp = rho1(T0, z[m] / t[m]); r1, r1p, r1pp = rho1(T1, z[m] / t[m])
        val += t[m] ** 2 * r0; quad += r0pp * dz_[m] ** 2
        R[s + m] = t[m] ** 2 * r1
        if R[s + m] > 0.5 * t0: nact += 1; last = m
    if nact == 0:
        return val + s * t0 * ESIG, quad
    if nact <= s and nact == 1 and R[s + last] >= 2 * t0:
        r1, r1p, r1pp = rho1(T1, z[last] / t[last])
        return val + ESIG * (R[s + last] + (s - 1) * t0), quad + ESIG * r1pp * dz_[last] ** 2
    v, g, H = ups_all(R, s, ft, Ft, xq8, wq8)
    d = np.empty(q)
    for m in range(q):
        r1, r1p, r1pp = rho1(T1, z[m] / t[m]); d[m] = t[m] * r1p * dz_[m]
        quad += g[s + m] * r1pp * dz_[m] ** 2
    for m in range(q):
        for j in range(q): quad += H[s + m, s + j] * d[m] * d[j]
    return val + v, quad

@njit(cache=True, parallel=True)
def phi_field(gJ, DgJ, t, t0, s, T0, T1):
    """gJ, DgJ : (q, K, n)"""
    q, K, n = gJ.shape; P = np.empty((K, n)); H = np.empty((K, n))
    for k in prange(K):
        z = np.empty(q); d = np.empty(q); R = np.empty(s + q)
        for i in range(n):
            for m in range(q): z[m] = gJ[m, k, i]; d[m] = DgJ[m, k, i]
            P[k, i], H[k, i] = phi_point(z, d, t, t0, s, T0, T1, R)
    return P, H

# ---------------- truncations (C^2) --------------------------------------------------------------------------------
@njit(cache=True)
def psi(p, A):
    """Psi, Psi', Psi'' : identity on |p|<=A, constant for |p|>=2.5A"""
    LL = 1.5 * A; ap = abs(p); s = 1.0 if p > 0 else -1.0
    if ap <= A: return p, 1.0, 0.0
    q = (ap - A) / LL
    if q >= 1: return s * (A + LL * 8 / 15), 0.0, 0.0
    return s * (A + LL * (q - 2 * q ** 3 / 3 + q ** 5 / 5)), (1 - q * q) ** 2, -s * 4 * q * (1 - q * q) / LL

@njit(cache=True)
def eta(u, A1):
    au = abs(u); s = 1.0 if u > 0 else -1.0
    if au <= 0.5 * A1: return 1.0, 0.0, 0.0
    if au >= A1: return 0.0, 0.0, 0.0
    q = (au / A1 - 0.5) * 2
    return 1 - q ** 3 * (10 - 15 * q + 6 * q * q), -s * 30 * q ** 2 * (1 - q) ** 2 * 2 / A1, -(60 * q - 180 * q ** 2 + 120 * q ** 3) * 4 / A1 ** 2

@njit(cache=True)
def law_down(C, x, b, ns, al, Dal, p, Dp, QQ, DQQ, Del, A, K1, kap, iters):
    """solves (9.3) downwards from u=0 at the last time; p = <xi,g>, Dp = <xi,Dg>, QQ = Q+bar Q (registers used), Del = clock.
    Returns u(n,x)."""
    K, n = al.shape; dx = x[1] - x[0]; A1 = K1 * A
    out = np.zeros((K, n)); u = np.zeros(n)
    ad = np.empty(n); bb = np.empty(n); cc = np.empty(n); rhs = np.empty(n); w = np.empty(n)
    sq = np.sqrt(C); Cx = np.empty(n)
    for i in range(1, n - 1): Cx[i] = (C[i + 1] - C[i - 1]) / (2 * dx)
    for k in range(K - 2, -1, -1):
        dn = ns[k + 1] - ns[k]; uo = u.copy(); un = u.copy()
        for it in range(iters):
            for i in range(1, n - 1):
                ps, ps1, ps2 = psi(p[k, i], A); e, e1, e2 = eta(un[i], A1)
                Th = e1 * al[k, i] * ps + 0.5 * kap * QQ[k, i]
                Thu = e2 * al[k, i] * ps
                DyTh = e1 * (ps * Dal[k, i] + al[k, i] * ps1 * Dp[k, i]) + 0.5 * kap * DQQ[k, i]
                a_ = Cx[i] / sq[i]
                Du = sq[i] * (un[i + 1] - un[i - 1]) / (2 * dx)
                f = 1 / (1 + Th)
                # (1+Th) u_tau|_y = (1-Th) L u - 2(DyTh - a Th) Du - Thu (Du)^2 - e al ps2 Dp^2 - kap Del u ;  u_tau|_x = u_tau|_y - b x u_x
                dif = (1 - Th) * f / dx ** 2 * dn
                adv = (-2 * (DyTh - a_ * Th) - Thu * Du) * f * sq[i] - b * x[i]
                adv *= dn / (2 * dx)
                Cp = 0.5 * (C[i] + C[i + 1]); Cm = 0.5 * (C[i] + C[i - 1])
                ad[i] = -dif * Cm + adv; cc[i] = -dif * Cp - adv
                bb[i] = 1 + dif * (Cp + Cm) + kap * Del[k, i] * f * dn
                rhs[i] = uo[i] - dn * f * e * al[k, i] * ps2 * Dp[k, i] ** 2
            bb[0] = 1; cc[0] = -1; ad[0] = 0; rhs[0] = 0; bb[n - 1] = 1; ad[n - 1] = -1; cc[n - 1] = 0; rhs[n - 1] = 0
            tri(ad, bb, cc, rhs, w)
            mx = 0.0
            for i in range(n):
                mx = max(mx, abs(rhs[i] - un[i])); un[i] = rhs[i]
            if mx < 1e-10: break
        u = un.copy(); out[k] = u
    return out

class Zoom:
    def __init__(self, gam, X=8.0, Nx=401, nmin=-60.0, nmax=0.0, dn=0.05, N=24.0):
        self.gam = gam; self.x, self.b, self.Lam = profile(gam, X, Nx); self.dx = self.x[1] - self.x[0]
        self.C = self.Lam ** -0.5; self.Cxh = np.zeros(Nx); self.Cxh[:-1] = np.diff(self.C) / self.dx
        self.ns = np.arange(nmin, nmax + dn / 2, dn); self.N = N; K = len(self.ns)
        one = np.ones(K); warm = np.arange(-20, 0.001, 0.05)
        al = evolve_up(self.C, self.Cxh, self.x, self.b, warm, np.ones(len(warm)), np.ones(len(warm)), np.ones(Nx))[-1]
        self.al = np.repeat(al[None], K, 0)
        self.sq = np.sqrt(self.C)
    def D(self, f):
        r = np.zeros_like(f); r[..., 1:-1] = (f[..., 2:] - f[..., :-2]) / (2 * self.dx) * self.sq[1:-1]
        r[..., 0] = r[..., 1]; r[..., -1] = r[..., -2]
        return r
    def slope(self, hp, warm=12.0):
        """relative slope g for the initial slope hp(logabsy, sign)"""
        dn = self.ns[1] - self.ns[0]; W = int(warm / dn); ns = np.concatenate([self.ns[0] - dn * np.arange(W, 0, -1), self.ns])
        X = self.x[-1]; y0 = np.maximum(np.abs(self.x), 1e-9)
        ini = hp(np.log(y0) + self.b * ns[0], np.sign(self.x)); L = hp(np.log(X) + self.b * ns, -1.0 + 0 * ns); Rr = hp(np.log(X) + self.b * ns, 1.0 + 0 * ns)
        G = evolve_up(self.C, self.Cxh, self.x, self.b, ns, L, Rr, ini)[W:]
        return G / self.al
    def bar(self, Q): return evolve_bar(self.C, self.Cxh, self.x, self.b, self.ns, Q, self.N)
