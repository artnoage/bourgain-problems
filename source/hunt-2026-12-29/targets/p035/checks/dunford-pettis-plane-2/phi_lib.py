"""Illustration (no proof): the function Phi of Section 3 of NOTE-LAW-FOR-RARE-LABELS.md for s=1,2,3, computed from (G.9) and the formula for the mixed derivative.
Every probability is a polynomial in F(u/r_j); integrals over u by Gauss-Legendre on [t0, 2 max r] after a substitution u = exp(x).
Tests: Lemma G4 (a)-(c), Lemma G5 (i)-(iv) at random points, with z_m of very different size, and at specially chosen points.
Prints the largest quotients (left side)/(right side with constant 1)."""
import numpy as np
from numpy.polynomial.legendre import leggauss

rng = np.random.default_rng(5)
# density f on (1,2): C^infty bump, F its distribution function
xx = np.linspace(1, 2, 20001)
with np.errstate(divide="ignore", over="ignore"):
    fb = np.where((xx > 1) & (xx < 2), np.exp(-1 / np.maximum((xx - 1) * (2 - xx), 1e-300)), 0.0)
cum = np.concatenate([[0], np.cumsum((fb[1:] + fb[:-1]) / 2)]) * (xx[1] - xx[0])
nrm = cum[-1]
fb, cum = fb / nrm, cum / nrm
f = lambda w: np.interp(w, xx, fb, left=0, right=0)
F = lambda w: np.interp(w, xx, cum, left=0, right=1)
GX, GW = leggauss(400)
WX, WW = leggauss(200)
wq, wwq = 1.5 + WX / 2, WW / 2


# rho0, rho1 : second derivatives in [0,2]
def smooth(x):
    x = np.clip(x, 0, 1)
    with np.errstate(divide="ignore", over="ignore"):
        a = np.where(x > 0, np.exp(-1 / np.maximum(x, 1e-300)), 0.0)
        b = np.where(x < 1, np.exp(-1 / np.maximum(1 - x, 1e-300)), 0.0)
    return a / (a + b)


zz = np.linspace(0, 60, 600001)
r0pp = 2 * (1 - smooth(zz - 1))
r1pp = 2 * smooth((zz - 0.5) / 0.9)          # 0 on [0,1/2], >=1 for z>=0.95
ci = lambda q: np.concatenate([[0], np.cumsum((q[1:] + q[:-1]) / 2)]) * (zz[1] - zz[0])
r0p, r1p = ci(r0pp), ci(r1pp)
r0_, r1_ = ci(r0p), ci(r1p)


def rho(j, z, tm):
    x = np.abs(z) / tm
    sg = np.sign(z)
    A = (r0_, r0p, r0pp) if j == 0 else (r1_, r1p, r1pp)
    big = x > 59
    v = np.interp(x, zz, A[0]); d = np.interp(x, zz, A[1]); dd = np.interp(x, zz, A[2])
    if big.any():
        x0 = 59.0
        i = int(round(x0 / (zz[1] - zz[0])))
        c = 2.0 if j == 1 else 0.0
        v = np.where(big, A[0][i] + A[1][i] * (x - x0) + c * (x - x0) ** 2 / 2, v)
        d = np.where(big, A[1][i] + c * (x - x0), d)
        dd = np.where(big, c, dd)
    return tm ** 2 * v, tm * sg * d, dd


def counts(P):
    """P: array (n_u, J) of probabilities p_j(u) = P(sig_j r_j > u); returns P(# = k), k=0..J  as array (n_u, J+1)"""
    out = np.zeros((P.shape[0], P.shape[1] + 1))
    out[:, 0] = 1
    for j in range(P.shape[1]):
        p = P[:, j:j + 1]
        new = out * (1 - p)
        new[:, 1:] += out[:, :-1] * p
        out = new
    return out


def ups(r, s, t0, second=True):
    """value, gradient, Hessian of Upsilon at r (length q); s extra numbers t0"""
    q = len(r)
    R = np.concatenate([np.full(s, t0), r])
    J = len(R)
    pos = np.maximum(R, 1e-300)
    mx = R.max()
    # value: s*t0 + int_{t0}^{2mx} E min(s,#) du, split at the points where something changes
    br = np.unique(np.concatenate([[t0, 2 * mx], R[(R > t0)], 2 * R[(2 * R > t0)]]))
    val = s * t0
    for a, b in zip(br[:-1], br[1:]):
        nn = 60
        x, w = leggauss(nn)
        u = (a + b) / 2 + (b - a) / 2 * x
        C = counts(1 - F(u[:, None] / pos[None, :]))
        k = np.minimum(np.arange(J + 1), s)
        val += ((C * k).sum(1) * w).sum() * (b - a) / 2
    grad = np.zeros(q)
    H = np.zeros((q, q))
    act = [j for j in range(q) if r[j] > t0 / 2]
    ax, aw = leggauss(120)
    for j in act:
        # integrate over w in (1,2), split where r_j w = r_i, 2 r_i
        pts = [1.0, 2.0] + [x for i in range(J) for x in (R[i] / r[j], 2 * R[i] / r[j]) if 1 < x < 2]
        pts = np.unique(pts)
        W = np.concatenate([(a + b) / 2 + (b - a) / 2 * ax for a, b in zip(pts[:-1], pts[1:])])
        WG = np.concatenate([aw * (b - a) / 2 for a, b in zip(pts[:-1], pts[1:])])
        u = r[j] * W
        P = 1 - F(u[:, None] / pos[None, :])
        keep = [i for i in range(J) if i != s + j]
        C = counts(P[:, keep])
        Hj = C[:, :s].sum(1)
        fw = f(W)
        grad[j] = (W * fw * Hj * WG).sum()
        if second:
            for m in act:
                if m == j or not (0.5 < r[j] / r[m] < 2):
                    continue
                keep2 = [i for i in range(J) if i not in (s + j, s + m)]
                C2 = counts(P[:, keep2])
                h1 = C2[:, :s].sum(1); h2 = C2[:, :s - 1].sum(1) if s > 1 else 0 * h1
                H[j, m] = -(W * fw * (h1 - h2) * u / r[m] ** 2 * f(u / r[m]) * WG).sum()
            # diagonal: Upsilon' s homogeneity: sum_i r_i d_i d_j Ups = 0 (including the variables t0) -> use H' directly
            # H'(u) = sum_{i != j} P(exactly s-1 of the others > u) * f(u/r_i)/r_i
            hp = 0 * u
            for i in keep:
                k2 = [l for l in keep if l != i]
                Ck = counts(P[:, k2])
                hp += Ck[:, s - 1] * f(u / pos[i]) / pos[i] if R[i] > 0 else 0
            H[j, j] = (W ** 2 * fw * hp * WG).sum()
    return val, grad, H


def phi(z, tms, s, t0):
    z = np.asarray(z, float)
    a = [rho(0, z[m:m + 1], tms[m]) for m in range(len(z))]
    b = [rho(1, z[m:m + 1], tms[m]) for m in range(len(z))]
    r = np.array([x[0][0] for x in b]); rp = np.array([x[1][0] for x in b]); rpp = np.array([x[2][0] for x in b])
    v, g, H = ups(r, s, t0)
    val = sum(x[0][0] for x in a) + v
    gr = np.array([x[1][0] for x in a]) + g * rp
    He = np.diag(np.array([x[2][0] for x in a]) + g * rpp) + H * np.outer(rp, rp)
    return val, gr, He, r, g, H


