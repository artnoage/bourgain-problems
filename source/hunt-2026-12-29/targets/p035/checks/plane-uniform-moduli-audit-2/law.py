"""Independent numerical solver for the law of Section 9 of NOTE-FLOWS-ARBITRARY-SLICES.md (fast diffusion, registers, law).

Discretisation (periodic grid y_j = j/Ny, half points y_{j+1/2}):
  lambda_new - ds D2(sqrt(lambda_new)) = lambda_old          (Newton; v = sqrt(lambda) = c*lambda)
  conditional expectations m, h of the discrete Markov chain: exact monotone scheme
  alpha, G = differences of m, h at half points; |G| <= alpha, 0 <= Q <= Qbar <= alpha hold exactly for the scheme
  law: (F+u)_old - ds (c u')'_old = (F+u)_new - ds [ (cF')' - 2(c'F)' ]_new   (s_new > s_old), solved by Newton
Everything is exact for u = 0 and |p| <= A (discrete cancellation).
"""
import numpy as np
import numba as nb
from numba import njit, prange


@njit(cache=True)
def cyc_tridiag(a, b, c, d, x, w1, w2):
    """solve cyclic tridiagonal system a_i x_{i-1} + b_i x_i + c_i x_{i+1} = d_i ; result in x. w1,w2 work."""
    n = b.shape[0]
    gam = -b[0]
    # modified diagonal
    b0 = b[0] - gam
    bn = b[n - 1] - a[0] * c[n - 1] / gam
    # forward sweep for rhs d and u-vector simultaneously
    # w1 = c', x = d', w2 = u'
    beta = b0
    x[0] = d[0] / beta
    w2[0] = gam / beta
    for i in range(1, n):
        w1[i] = c[i - 1] / beta
        bi = b[i] if i < n - 1 else bn
        beta = bi - a[i] * w1[i]
        x[i] = (d[i] - a[i] * x[i - 1]) / beta
        ui = c[n - 1] if i == n - 1 else 0.0
        w2[i] = (ui - a[i] * w2[i - 1]) / beta
    for i in range(n - 2, -1, -1):
        x[i] -= w1[i + 1] * x[i + 1]
        w2[i] -= w1[i + 1] * w2[i + 1]
    fact = (x[0] + a[0] * x[n - 1] / gam) / (1.0 + w2[0] + a[0] * w2[n - 1] / gam)
    for i in range(n):
        x[i] -= fact * w2[i]


@njit(cache=True)
def newton_v(lam_old, v0, ds, dy, tol=1e-13, itmax=60):
    n = lam_old.shape[0]
    v = v0.copy()
    r = ds / dy ** 2
    a = np.empty(n); b = np.empty(n); c = np.empty(n); d = np.empty(n)
    x = np.empty(n); w1 = np.empty(n); w2 = np.empty(n)
    for it in range(itmax):
        mx = 0.0
        for j in range(n):
            jm = j - 1 if j > 0 else n - 1
            jp = j + 1 if j < n - 1 else 0
            res = v[j] ** 2 - r * (v[jp] - 2 * v[j] + v[jm]) - lam_old[j]
            a[j] = -r; c[j] = -r; b[j] = 2 * v[j] + 2 * r
            d[j] = -res
        cyc_tridiag(a, b, c, d, x, w1, w2)
        for j in range(n):
            vn = v[j] + x[j]
            if vn <= 0:
                vn = 0.1 * v[j]
            mx = max(mx, abs(vn - v[j]) / vn)
            v[j] = vn
        if mx < tol:
            break
    return v


@njit(cache=True)
def forward(lam0, h0, sgrid, dy, Nreg, k1):
    """sgrid increasing; returns v, lam, alpha, G, Qbar at all times. Qbar starts at index k1 with Q."""
    n = lam0.shape[0]; K = sgrid.shape[0]; nu = h0.shape[0]
    V = np.empty((K, n)); LAM = np.empty((K, n)); AL = np.empty((K, n)); GG = np.empty((K, nu, n))
    QB = np.zeros((K, n)); XX = np.empty((K, n))
    lam_old = lam0.copy(); v = np.sqrt(lam0)
    x_old = np.zeros(n); h_old = h0.copy()
    a = np.empty(n); b = np.empty(n); c = np.empty(n); d = np.empty(n)
    sol = np.empty(n); w1 = np.empty(n); w2 = np.empty(n)
    s_old = 0.0
    qb_old = np.zeros(n)
    for kk in range(K):
        ds = sgrid[kk] - s_old
        v = newton_v(lam_old, v, ds, dy)
        r = ds / dy ** 2
        lam = np.empty(n)
        # use the conservative form for lam to keep exact mass
        for j in range(n):
            jm = j - 1 if j > 0 else n - 1
            jp = j + 1 if j < n - 1 else 0
            lam[j] = v[j] ** 2
        # backward form: lam_old (m_new - m_old) = r [ v_{j+1}(m_{j+1}-m_j) - v_{j-1}(m_j - m_{j-1}) ]
        for j in range(n):
            jm = j - 1 if j > 0 else n - 1
            jp = j + 1 if j < n - 1 else 0
            a[j] = -r * v[jm] / lam_old[j]
            c[j] = -r * v[jp] / lam_old[j]
            b[j] = 1.0 + r * (v[jm] + v[jp]) / lam_old[j]
            # x = m - y : extra source r*dy*(v_{j+1}-v_{j-1})/lam_old
            d[j] = x_old[j] + r * dy * (v[jp] - v[jm]) / lam_old[j]
        cyc_tridiag(a, b, c, d, sol, w1, w2)
        for j in range(n):
            XX[kk, j] = sol[j]
        x_new = sol.copy()
        for i in range(nu):
            for j in range(n):
                d[j] = h_old[i, j]
            cyc_tridiag(a, b, c, d, sol, w1, w2)
            for j in range(n):
                h_old[i, j] = sol[j]
        for j in range(n):
            jp = j + 1 if j < n - 1 else 0
            AL[kk, j] = 1.0 + (x_new[jp] - x_new[j]) / dy
            for i in range(nu):
                GG[kk, i, j] = (h_old[i, jp] - h_old[i, j]) / dy
        # delayed register at half points j+1/2 (index j)
        if kk == k1:
            for j in range(n):
                q = 0.0
                for i in range(nu):
                    q += GG[kk, i, j] ** 2
                qb_old[j] = q / AL[kk, j]
                QB[kk, j] = qb_old[j]
        elif kk > k1:
            rr = Nreg * ds / sgrid[kk]
            for j in range(n):
                # half point j+1/2 between grid points j and j+1
                jp = j + 1 if j < n - 1 else 0
                jpp = jp + 1 if jp < n - 1 else 0
                jm = j - 1 if j > 0 else n - 1
                # Phi_{j+1} = [v_{j+2} q_{j+3/2} - v_j q_{j+1/2}]/(dy lam_old_{j+1}); Phi_j = [v_{j+1} q_{j+1/2} - v_{j-1} q_{j-1/2}]/(dy lam_old_j)
                c[j] = -r * v[jpp] / lam_old[jp]
                a[j] = -r * v[jm] / lam_old[j]
                b[j] = 1.0 + r * (v[j] / lam_old[jp] + v[jp] / lam_old[j]) + rr
                q = 0.0
                for i in range(nu):
                    q += GG[kk, i, j] ** 2
                d[j] = qb_old[j] + rr * q / AL[kk, j]
            cyc_tridiag(a, b, c, d, sol, w1, w2)
            for j in range(n):
                qb_old[j] = sol[j]; QB[kk, j] = sol[j]
        for j in range(n):
            V[kk, j] = v[j]; LAM[kk, j] = lam[j]
            x_old[j] = x_new[j]
            lam_old[j] = lam[j]
        s_old = sgrid[kk]
    return V, LAM, AL, GG, QB, XX


# ---- truncation functions (smooth, odd / even) ---------------------------------------------------------
@njit(cache=True, inline='always')
def psi1(p):
    """Psi for A = 1: identity on |p|<=1, 0<=Psi'<=1, |Psi|<=2; C^2: Psi' = (1-(q)^2)^2 with q=(|p|-1)/L on [1,1+L]"""
    LL = 1.5
    ap = abs(p)
    if ap <= 1.0:
        return p, 1.0
    q = (ap - 1.0) / LL
    if q >= 1.0:
        val = 1.0 + LL * 8.0 / 15.0
        return (val if p > 0 else -val), 0.0
    val = 1.0 + LL * (q - 2.0 * q ** 3 / 3.0 + q ** 5 / 5.0)
    return (val if p > 0 else -val), (1 - q * q) ** 2


@njit(cache=True, inline='always')
def eta1(u):
    """eta for A_1 = 1: 1 on |u|<=1/2, 0 for |u|>=1, C^2 transition"""
    au = abs(u)
    if au <= 0.5:
        return 1.0, 0.0
    if au >= 1.0:
        return 0.0, 0.0
    q = (au - 0.5) * 2.0
    val = 1.0 - q ** 3 * (10.0 - 15.0 * q + 6.0 * q * q)
    der = -(30.0 * q ** 2 * (1 - q) ** 2) * 2.0
    return val, (der if u > 0 else -der)


@njit(cache=True, parallel=True)
def law(V, LAM, AL, GG, QB, sgrid, dy, xi, wts, A, K1, kap, k0, newton=4):
    """solve the law backwards for all xi (rows), return E|u|, E u^2, max|u|, P(|p|>A), E(bracket) at all places k>=k0.
    Start at the last index with u=0 (it is checked by the caller that |p|<=A/2 there)."""
    K, n = V.shape; nu = GG.shape[1]; Nx = xi.shape[0]
    A1 = K1 * A
    nthr = nb.get_num_threads()
    Eu = np.zeros((nthr, K, n)); Eu2 = np.zeros((nthr, K, n))
    maxu = np.zeros(Nx)
    residual = np.zeros(Nx)
    for ix in prange(Nx):
        th = nb.get_thread_id()
        u = np.zeros(n); Fnew = np.empty(n); rhs = np.empty(n)
        a = np.empty(n); b = np.empty(n); c = np.empty(n); d = np.empty(n)
        sol = np.empty(n); w1 = np.empty(n); w2 = np.empty(n)
        p = np.empty(n); Q = np.empty(n)
        # F at the last time
        for kk in range(K - 1, k0 - 1, -1):
            # current time index kk; u known if kk = K-1 (=0), otherwise solve
            for j in range(n):
                pp = 0.0; q = 0.0
                for i in range(nu):
                    pp += xi[ix, i] * GG[kk, i, j]; q += GG[kk, i, j] ** 2
                p[j] = pp / AL[kk, j]; Q[j] = q / AL[kk, j]
            if kk < K - 1:
                ds = sgrid[kk + 1] - sgrid[kk]
                r = ds / dy ** 2
                for it in range(newton):
                    mx = 0.0
                    for j in range(n):
                        jp = j + 1 if j < n - 1 else 0
                        jm = j - 1 if j > 0 else n - 1
                        cj = 1.0 / V[kk, j]; cjp = 1.0 / V[kk, jp]
                        et, etd = eta1(u[j] / A1)
                        ps, psd = psi1(p[j] / A)
                        F = et * AL[kk, j] * A * ps + 0.5 * kap * u[j] * (Q[j] + QB[kk, j])
                        Th = etd / A1 * AL[kk, j] * A * ps + 0.5 * kap * (Q[j] + QB[kk, j])
                        Lu = r * (cjp * (u[jp] - u[j]) - cj * (u[j] - u[jm]))
                        d[j] = -(F + u[j] - Lu - rhs[j])
                        a[j] = -r * cj; c[j] = -r * cjp; b[j] = 1.0 + Th + r * (cj + cjp)
                    cyc_tridiag(a, b, c, d, sol, w1, w2)
                    for j in range(n):
                        u[j] += sol[j]
                        mx = max(mx, abs(sol[j]))
                    if mx < 1e-11 * A1:
                        break
                residual[ix] = max(residual[ix], mx)
            # statistics
            for j in range(n):
                au = abs(u[j])
                Eu[th, kk, j] += wts[ix] * au
                Eu2[th, kk, j] += wts[ix] * au * au
                maxu[ix] = max(maxu[ix], au)
            # prepare the right side for the next (smaller) time: F(kk) + u(kk) - ds * Lspatial[F(kk)], ds = s_kk - s_{kk-1}
            if kk > k0:
                ds = sgrid[kk] - sgrid[kk - 1]
                for j in range(n):
                    et, etd = eta1(u[j] / A1)
                    ps, psd = psi1(p[j] / A)
                    Fnew[j] = et * AL[kk, j] * A * ps + 0.5 * kap * u[j] * (Q[j] + QB[kk, j])
                for j in range(n):
                    jp = j + 1 if j < n - 1 else 0
                    jpp = jp + 1 if jp < n - 1 else 0
                    jm = j - 1 if j > 0 else n - 1
                    PhiR = (V[kk, jpp] * Fnew[jp] - V[kk, j] * Fnew[j]) / LAM[kk - 1, jp]
                    PhiL = (V[kk, jp] * Fnew[j] - V[kk, jm] * Fnew[jm]) / LAM[kk - 1, j]
                    rhs[j] = Fnew[j] + u[j] - ds / dy ** 2 * (PhiR - PhiL)
    return Eu.sum(axis=0), Eu2.sum(axis=0), maxu, residual


def geometry(V, sgrid, dy):
    """c, l at half points, a, k (grid points), V_geom etc."""
    c = 1.0 / V
    s = sgrid[:, None]
    cp = (np.roll(c, -1, 1) - np.roll(c, 1, 1)) / (2 * dy)
    cpp = (np.roll(c, -1, 1) - 2 * c + np.roll(c, 1, 1)) / dy ** 2
    l = np.sqrt(s * c)
    a = l * cp / c
    k = s * cpp
    efr = 4 / 3 - a ** 2
    pfr = 2 / 3 - k
    gam = 1 + k / 2 - a ** 2
    return dict(c=c, l=l, a=a, k=k, e=efr, p=pfr, gam=gam, V=0.5 * (efr + pfr))


def cell_average(E, l, ngrid, dy):
    """<.>_1 on unit cells: integral over {theta_n(y,y')<=1, n<=t<=n+1} of E dy'/l(y',n) dt, for all places on the grid
    with n+1 <= n_max.  E, l: arrays (K, Ny) (l evaluated at the same points as E)."""
    K, n = E.shape
    dn = np.diff(ngrid)
    # integrate in time over [n,n+1] by cumulative sums (trapezoid)
    cum = np.zeros((K, n))
    cum[1:] = np.cumsum(0.5 * (E[1:] + E[:-1]) * dn[:, None], axis=0)
    out = np.full((K, n), np.nan)
    for kk in range(K):
        t1 = ngrid[kk] + 1.0
        if t1 > ngrid[-1]:
            tint = cum[-1] - cum[kk]
        else:
            k2 = np.searchsorted(ngrid, t1)
            f = (t1 - ngrid[k2 - 1]) / (ngrid[k2] - ngrid[k2 - 1])
            tint = (1 - f) * cum[k2 - 1] + f * cum[k2] - cum[kk]
        w = dy / l[kk]
        th = np.concatenate([[0], np.cumsum(w)])          # theta at cell edges, period th[-1]
        per = th[-1]
        ci = np.concatenate([[0], np.cumsum(tint * w)])
        tot = ci[-1]
        mid = 0.5 * (th[1:] + th[:-1])
        def I(x):
            q = np.floor(x / per)
            return q * tot + np.interp(x - q * per, th, ci)
        out[kk] = I(mid + 1.0) - I(mid - 1.0)
    return out


def make_sgrid(nmin, nmax, dn):
    return np.exp(np.arange(nmin, nmax + dn / 2, dn))
