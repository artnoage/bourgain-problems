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


worst = {}


def rec(key, val, info=None):
    if key not in worst or val > worst[key][0]:
        worst[key] = (val, info)


for s in (1, 2, 3):
    worst.clear()
    for trial in range(1500):
        q = int(rng.integers(s, 9))
        eta = 10.0 ** rng.uniform(-6, 0, q)
        etabar = np.sqrt(eta).sum()
        fac = min(1, rng.uniform(0.1, 1) / etabar)
        eta *= fac ** 2
        etabar = np.sqrt(eta).sum()
        tms = np.sqrt(eta) / (16 * etabar)
        r11 = r1_[int(round(1 / (zz[1] - zz[0])))]
        t0 = min(etabar ** 2, (tms.min() ** 2) * r11 / 2)
        kind = rng.integers(0, 3)
        if kind == 0:
            z = rng.uniform(-1, 1, q)
        elif kind == 1:
            z = np.sign(rng.normal(size=q)) * 10.0 ** rng.uniform(-4, 0, q)
        else:
            base = 10.0 ** rng.uniform(-3, 0)
            z = np.clip(np.sign(rng.normal(size=q)) * base * rng.uniform(0.6, 1.4, q), -1, 1)
            z[rng.uniform(size=q) < 0.3] = 0
        val, gr, He, r, g, H = phi(z, tms, s, t0)
        rec("G4a  sum dUps/(2s)", g.sum() / (2 * s))
        rec("G4a  max dUps/2", g.max() / 2)
        for j in range(q):
            for m in range(q):
                if r[j] > 0 and r[m] > 0:
                    rec("G4c  |d_j d_m Ups| (r_j r_m)^(1/2)", abs(H[j, m]) * np.sqrt(r[j] * r[m]))
        rec("G5i  Phi/(2s+1)", val / (2 * s + 1))
        rec("G5i  Phi/(2s t0+3|z|^2)", val / (2 * s * t0 + 3 * (z ** 2).sum()))
        rec("G5ii sum|dPhi|/(4s+1)", np.abs(gr).sum() / (4 * s + 1))
        nz = np.abs(z) > 0
        rec("G5ii |d_m Phi|/(6|z_m|)", (np.abs(gr[nz]) / (6 * np.abs(z[nz]))).max() if nz.any() else 0)
        ev = np.linalg.eigvalsh(He)
        rec("convexity: -min eigenvalue", -ev.min())
        SS = rng.choice(q, size=int(rng.integers(1, s + 1)), replace=False)
        zS = np.zeros(q); zS[SS] = z[SS]
        _, _, HeS, rS, gS, _ = phi(zS, tms, s, t0)
        sub = HeS[np.ix_(SS, SS)]
        e = np.linalg.eigvalsh(sub)
        rec("G5iii 1/(min eigenvalue)", 1 / e.min())
        rec("G5iii max eigenvalue", e.max())
        notS = np.setdiff1d(np.arange(q), SS)
        exc = [m for m in notS if abs(z[m]) > tms[m] / 2]
        nn = len(exc)
        HS0 = np.zeros((q, q)); HS0[np.ix_(SS, SS)] = sub
        Dm = He - HS0
        # (iv): find the best constant C: Dm - 2 P_notS <= C (1+n) P_(S + exc),   -(Dm + 2 P_notS) <= ...
        Pn = np.zeros(q); Pn[notS] = 2
        if nn == 0:
            rec("G5iv n=0: max eig(+-D - 2P)", max(np.linalg.eigvalsh(Dm - np.diag(Pn)).max(), np.linalg.eigvalsh(-Dm - np.diag(Pn)).max()))
        else:
            ide = np.concatenate([SS, exc]).astype(int)
            M1 = (Dm - np.diag(Pn))[np.ix_(ide, ide)]; M2 = (-Dm - np.diag(Pn))[np.ix_(ide, ide)]
            rec("G5iv n>=1: C", max(np.linalg.eigvalsh(M1).max(), np.linalg.eigvalsh(M2).max()) / (1 + nn))
            rest = np.setdiff1d(np.arange(q), ide)
            if len(rest):
                rec("G5iv n>=1: rest not controlled by 2P (should be <=0)", max(np.linalg.eigvalsh((Dm - np.diag(Pn))[np.ix_(rest, rest)]).max(), np.abs(Dm[np.ix_(rest, ide)]).max()))
    print(f"s={s}: largest quotients over 1500 random points (<=1 required where the right side has an explicit constant; otherwise this is the constant C)")
    for k_ in worst:
        print(f"   {k_:55s} {worst[k_][0]: .4f}")
# finite difference check of gradient and Hessian at one point per s
for s in (1, 2):
    q = 5
    eta = np.array([0.01, 0.02, 0.005, 0.01, 0.03]); eb = np.sqrt(eta).sum(); tms = np.sqrt(eta) / (16 * eb)
    t0 = min(eb ** 2, tms.min() ** 2 * r1_[int(round(1 / (zz[1] - zz[0])))] / 2)
    z = np.array([0.30, -0.33, 0.29, 0.01, 0.41])
    v0, g0, H0, *_ = phi(z, tms, s, t0)
    h = 2e-3
    gn = np.array([(phi(z + h * e, tms, s, t0)[0] - phi(z - h * e, tms, s, t0)[0]) / (2 * h) for e in np.eye(q)])
    Hn = np.array([(phi(z + h * e, tms, s, t0)[1] - phi(z - h * e, tms, s, t0)[1]) / (2 * h) for e in np.eye(q)])
    print(f"s={s}: finite differences: |grad error| = {np.abs(gn - g0).max():.1e}, |Hessian error| = {np.abs(Hn - H0).max():.1e},  max|Hessian| = {np.abs(H0).max():.2f}")
