"""
Solver for the fast diffusion of [V], Section 1, in the variable  Lam = l^2 = s c :

     d_n Lam = Lam + (1/2) Lam Lam'' - (Lam')^2          (n = log s),

so a = Lam'/l, k = Lam'', e = 4/3 - Lam'^2/Lam, p = 2/3 - Lam''.  The exact tail of a pole, Lam = (y^2+b^2)/3, is a
quadratic polynomial in y, and the three point formulas are exact for it, also on nonuniform grids.

Grid: nonuniform, periodic; it is coarsened in time so that every interval has arc length about eps at the time n
(l is nondecreasing in n).  Time: BDF2 in n with constant step, Newton.
alpha: d_n alpha = (Lam alpha' - 2 Lam' alpha)'  (conservative finite volumes).
Backward equations with the generator L = d_y (Lam d_y).
"""
import numpy as np
from numba import njit


@njit(cache=True)
def tri_periodic(lo, di, up, rhs):
    """solve lo_i x_{i-1} + di_i x_i + up_i x_{i+1} = rhs_i, periodic"""
    n = di.size
    b = di.copy()
    gam = -b[0]
    b[0] -= gam
    b[n - 1] -= lo[0] * up[n - 1] / gam
    # solve T x = rhs, T z = u with u = (gam,0..0,up[n-1])
    cp = np.empty(n)
    x = np.empty(n)
    z = np.empty(n)
    bet = b[0]
    x[0] = rhs[0] / bet
    z[0] = gam / bet
    for i in range(1, n):
        cp[i] = up[i - 1] / bet
        bet = b[i] - lo[i] * cp[i]
        x[i] = (rhs[i] - lo[i] * x[i - 1]) / bet
        ui = up[n - 1] if i == n - 1 else 0.0
        z[i] = (ui - lo[i] * z[i - 1]) / bet
    for i in range(n - 2, -1, -1):
        x[i] -= cp[i + 1] * x[i + 1]
        z[i] -= cp[i + 1] * z[i + 1]
    fact = (x[0] + lo[0] * x[n - 1] / gam) / (1.0 + z[0] + lo[0] * z[n - 1] / gam)
    for i in range(n):
        x[i] -= fact * z[i]
    return x


@njit(cache=True)
def deriv(y, f):
    """first and second derivative, 3-point formulas exact for quadratics; period 1"""
    n = y.size
    d1 = np.empty(n)
    d2 = np.empty(n)
    for i in range(n):
        ip = i + 1 if i < n - 1 else 0
        im = i - 1 if i > 0 else n - 1
        hp = y[ip] - y[i] + (1.0 if i == n - 1 else 0.0)
        hm = y[i] - y[im] + (1.0 if i == 0 else 0.0)
        sp = (f[ip] - f[i]) / hp
        sm = (f[i] - f[im]) / hm
        d1[i] = (hm * sp + hp * sm) / (hp + hm)
        d2[i] = 2.0 * (sp - sm) / (hp + hm)
    return d1, d2


@njit(cache=True)
def step_Lam(y, Lo, Loo, dn, first):
    """one BDF2 (or backward Euler if first) step for Lam"""
    n = y.size
    L = Lo.copy() if first else np.maximum(2 * Lo - Loo, 0.5 * Lo)
    lo = np.empty(n)
    di = np.empty(n)
    up = np.empty(n)
    F = np.empty(n)
    for it in range(30):
        for i in range(n):
            ip = i + 1 if i < n - 1 else 0
            im = i - 1 if i > 0 else n - 1
            hp = y[ip] - y[i] + (1.0 if i == n - 1 else 0.0)
            hm = y[i] - y[im] + (1.0 if i == 0 else 0.0)
            sp = (L[ip] - L[i]) / hp
            sm = (L[i] - L[im]) / hm
            d1 = (hm * sp + hp * sm) / (hp + hm)
            d2 = 2.0 * (sp - sm) / (hp + hm)
            if first:
                tt = (L[i] - Lo[i]) / dn
                c0 = 1.0 / dn
            else:
                tt = (3 * L[i] - 4 * Lo[i] + Loo[i]) / (2 * dn)
                c0 = 1.5 / dn
            F[i] = tt - L[i] - 0.5 * L[i] * d2 + d1 * d1
            w1p = hm / (hp + hm) / hp
            w1m = -hp / (hp + hm) / hm
            w10 = -(w1p + w1m)
            w2p = 2.0 / (hp + hm) / hp
            w2m = 2.0 / (hp + hm) / hm
            w20 = -(w2p + w2m)
            up[i] = -0.5 * L[i] * w2p + 2 * d1 * w1p
            lo[i] = -0.5 * L[i] * w2m + 2 * d1 * w1m
            di[i] = c0 - 1.0 - 0.5 * d2 - 0.5 * L[i] * w20 + 2 * d1 * w10
        dx = tri_periodic(lo, di, up, -F)
        rel = 0.0
        damp = 1.0
        for i in range(n):
            q = dx[i] / L[i]
            if abs(q) > rel:
                rel = abs(q)
            if q < -0.5:
                damp = min(damp, -0.5 / q)
        for i in range(n):
            L[i] += damp * dx[i]
        if rel < 1e-12:
            break
    return L, rel, it


@njit(cache=True)
def step_alpha(y, Lnew, ao, aoo, dn, first):
    """implicit step for alpha_n = (Lam alpha' - 2 Lam' alpha)', finite volumes"""
    n = y.size
    lo = np.zeros(n)
    di = np.zeros(n)
    up = np.zeros(n)
    rhs = np.empty(n)
    c0 = (1.0 if first else 1.5) / dn
    for i in range(n):
        ip = i + 1 if i < n - 1 else 0
        im = i - 1 if i > 0 else n - 1
        hp = y[ip] - y[i] + (1.0 if i == n - 1 else 0.0)
        hm = y[i] - y[im] + (1.0 if i == 0 else 0.0)
        vol = 0.5 * (hp + hm)
        # flux at i+1/2: Lh (a_{i+1}-a_i)/hp - 2 (L_{i+1}-L_i)/hp * (a_{i+1}+a_i)/2
        Lp = 0.5 * (Lnew[i] + Lnew[ip])
        Lm = 0.5 * (Lnew[i] + Lnew[im])
        dp = (Lnew[ip] - Lnew[i]) / hp
        dm = (Lnew[i] - Lnew[im]) / hm
        up[i] = -(Lp / hp - dp) / vol
        lo[i] = -(Lm / hm + dm) / vol
        di[i] = c0 + (Lp / hp + dp + Lm / hm - dm) / vol
        rhs[i] = (ao[i] / dn) if first else (4 * ao[i] - aoo[i]) / (2 * dn)
    return tri_periodic(lo, di, up, rhs)


@njit(cache=True)
def step_back(y, Lnew, kill, src, uo, uoo, dn, first):
    """implicit step (in decreasing n) for  -d_n u = (Lam u')' - kill u + src ; Lnew, kill, src at the new (earlier) time"""
    n = y.size
    lo = np.zeros(n)
    di = np.zeros(n)
    up = np.zeros(n)
    rhs = np.empty(n)
    c0 = (1.0 if first else 1.5) / dn
    for i in range(n):
        ip = i + 1 if i < n - 1 else 0
        im = i - 1 if i > 0 else n - 1
        hp = y[ip] - y[i] + (1.0 if i == n - 1 else 0.0)
        hm = y[i] - y[im] + (1.0 if i == 0 else 0.0)
        vol = 0.5 * (hp + hm)
        # exact mean of Lam for the harmonic/quadratic case is not needed; arithmetic mean is second order
        Lp = 0.5 * (Lnew[i] + Lnew[ip])
        Lm = 0.5 * (Lnew[i] + Lnew[im])
        up[i] = -Lp / hp / vol
        lo[i] = -Lm / hm / vol
        di[i] = c0 - up[i] - lo[i] + kill[i]
        rhs[i] = ((uo[i] / dn) if first else (4 * uo[i] - uoo[i]) / (2 * dn)) + src[i]
    return tri_periodic(lo, di, up, rhs)


@njit(cache=True)
def coarsen_mask(y, l, eps):
    """keep a subset of nodes such that intervals have arc length <= eps where possible (greedy)"""
    n = y.size
    keep = np.ones(n, dtype=np.bool_)
    # arc length of interval (i,i+1)
    last = 0
    acc = 0.0
    for i in range(1, n):
        h = y[i] - y[i - 1]
        ds = 2 * h / (l[i] + l[i - 1])
        # next interval
        if i < n - 1:
            hn = y[i + 1] - y[i]
            dsn = 2 * hn / (l[i + 1] + l[i])
        else:
            hn = 1.0 + y[0] - y[n - 1]
            dsn = 2 * hn / (l[0] + l[n - 1])
        acc += ds
        if acc + dsn <= eps:
            keep[i] = False
        else:
            acc = 0.0
            last = i
    return keep


class Run:
    """stores the whole evolution: for every time level the grid (indices into the finest grid), Lam, alpha"""

    def __init__(self, y, lam0, nmin, nmax, dn, eps, coarsen_every=25, minpts=64, verbose=False):
        self.dn = dn
        self.y0 = y
        s = np.exp(nmin)
        L = s * lam0 ** (-0.5)
        al = np.ones_like(y)
        idx = np.arange(y.size)
        self.n = [nmin]
        self.idx = [idx]
        self.Lam = [L]
        self.al = [al]
        Lo, Loo = L, L
        ao, aoo = al, al
        nsteps = int(round((nmax - nmin) / dn))
        yy = y.copy()
        for j in range(1, nsteps + 1):
            first = (j == 1)
            Ln, rel, it = step_Lam(yy, Lo, Loo, dn, first)
            if not np.all(np.isfinite(Ln)) or Ln.min() <= 0:
                raise RuntimeError(f'failure at step {j}, n={nmin + j * dn}')
            an = step_alpha(yy, Ln, ao, aoo, dn, first)
            Loo, Lo = Lo, Ln
            aoo, ao = ao, an
            self.n.append(nmin + j * dn)
            self.idx.append(idx)
            self.Lam.append(Ln)
            self.al.append(an)
            if j % coarsen_every == 0 and yy.size > minpts:
                # the grid must also resolve the data that have not started to move: use l only where it is large
                keep = coarsen_mask(yy, np.sqrt(Ln), eps)
                if keep.sum() >= minpts and keep.sum() < 0.97 * yy.size:
                    yy = yy[keep]
                    idx = idx[keep]
                    Lo, Loo, ao, aoo = Lo[keep], Loo[keep], ao[keep], aoo[keep]
                    # the level just stored is replaced by its restriction, so levels j and j+1 live on the same grid
        self.n = np.array(self.n)
        if verbose:
            print('points at start/end', self.idx[0].size, self.idx[-1].size)

    def geom(self, j):
        y = self.y0[self.idx[j]]
        L = self.Lam[j]
        d1, d2 = deriv(y, L)
        e = 4.0 / 3 - d1 ** 2 / L
        p = 2.0 / 3 - d2
        return y, np.sqrt(L), d1 / np.sqrt(L), d2, e, p


def make_grid(centers, widths, eps, background=0.05, core=12.0):
    """grid on (-1/2,1/2] with spacing ~ eps * min_i sqrt((y-y_i)^2+b_i^2) (periodic distance), limited by background"""
    centers = np.asarray(centers, float)
    widths = np.asarray(widths, float)
    # build by marching, robust for many scales
    def h(y):
        d = np.abs(y - centers)
        d = np.minimum(d, 1 - d)
        dd = np.maximum(d - core * widths, 0.0)
        return eps * min(background, np.min(np.sqrt(dd ** 2 + widths ** 2)))
    pts = []
    # march outwards from every center to the midpoints between neighbours
    order = np.argsort(centers)
    c = centers[order]
    m = c.size
    bounds = []
    for i in range(m):
        nxt = c[(i + 1) % m] + (1.0 if i == m - 1 else 0.0)
        bounds.append((c[i], nxt))
    for (l_, r_) in bounds:
        # from l_ to r_ : march with offsets measured from both ends for accuracy
        left = [0.0]
        while True:
            x = left[-1]
            hh = h(((l_ + x + 0.5) % 1.0) - 0.5) if x > 0 else h(l_)
            if left[-1] + hh > (r_ - l_) / 2:
                break
            left.append(left[-1] + hh)
        right = [0.0]
        while True:
            x = right[-1]
            hh = h(((r_ - x + 0.5) % 1.0) - 0.5) if x > 0 else h(((r_ + 0.5) % 1.0) - 0.5)
            if right[-1] + hh > (r_ - l_) / 2:
                break
            right.append(right[-1] + hh)
        seg = [l_ + x for x in left] + [r_ - x for x in right[:0:-1]]
        pts += seg
    pts = np.array(pts)
    pts = np.where(pts > 0.5, pts - 1.0, pts)
    pts = np.unique(pts)
    # remove points that are too close
    hh = np.diff(pts)
    good = np.ones(pts.size, bool)
    for i in range(1, pts.size):
        if pts[i] - pts[i - 1] < 0.2 * h(pts[i]):
            if not np.any(np.isclose(pts[i], centers, rtol=0, atol=0)):
                good[i] = False
    return pts[good]
