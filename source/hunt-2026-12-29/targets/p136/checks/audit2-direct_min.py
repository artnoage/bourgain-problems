"""Hostile test of Lemma 4.8 in the model with 4 degrees of freedom (toy.py): is there a cheaper curve than the critical point found by the BVP?
Direct minimisation of the excess over ALL discrete curves from g=(Q0,X,pi/2) to Pi_1={Q=0,q=pi} with free X-end (S^+), and from Pi_0 to g (S^-).
Functional:  sum h [ l(xmid,(x_{i+1}-x_i)/h) + E ] - R e.(X_N-X_0),  l(x,v) = max_p (p.v - H(p,x))  (Legendre transform, Newton),
which is >= the excess of the polygonal curve for every curve (l + E >= L), with equality for the right speed.
Start curves: direct crossing; waiting at q=pi/2 for a better phase; waiting near the sheet; detours to other zeros of the lock (Q=+-pi);
going back to the other sheet first; large random curves.  L-BFGS with an exact tridiagonal preconditioner."""
import sys, time
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
from scipy.linalg import cholesky_banded, solve_banded
from toy import Hgrad, Hess, params
from toy_excess import solve_half, S_f

R = 0.5
E = R * R / 2
MI = np.array([1, 1, 1, 1 / 20])


CA = np.array([3, 3, 3, 0.25]); CD = np.array([0.5, 0.5, 0.5, 0.05]); KIN = np.array([1, 1, 1, 20.0])


def clip(p):
    """c(p)=p for |p_i|<=CA_i, smoothly bounded beyond.  On {H<=E} we have |p|<=2R=1, |varpi|<=0.224, so L(x,v) is not changed;
    but H is now convex for all p, and the Legendre transform exists for all v."""
    a = np.abs(p); far = a > CA
    th = np.tanh(np.maximum(a - CA, 0) / CD)
    c = np.where(far, np.sign(p) * (CA + CD * th), p)
    d1 = np.where(far, 1 - th * th, 1.0)
    d2 = np.where(far, -2 * np.sign(p) * th * (1 - th * th) / CD, 0.0)
    return c, d1, d2


def legendre(x, v, par):
    p = v * MI
    for k in range(80):
        c, d1, d2 = clip(p)
        z = np.concatenate([c, x], 1)
        H, G = Hgrad(z, par)
        Wp = KIN * c - G[:, :4]                      # d_p W at c
        r = v + Wp * d1 - KIN * p                    # v - d_p H~
        if np.abs(r).max() < 1e-12:
            break
        if k < 6:
            p = p + MI * r                           # contraction
        else:
            J = KIN * np.eye(4) - (np.eye(4) * KIN - Hess(z, par)[:, :4, :4]) * d1[:, :, None] * d1[:, None, :]
            J[:, range(4), range(4)] -= Wp * d2
            p = p + np.linalg.solve(J, r[:, :, None])[:, :, 0]
    Ht = H + 0.5 * (KIN * (p * p - c * c)).sum(1)
    return (p * v).sum(1) - Ht, p, -G[:, 4:], np.abs(r).max() < 1e-9


class Problem:
    def __init__(s, g, e, par, sign, T, N):
        s.g, s.e, s.par, s.sign, s.N, s.h = np.array(g + (np.pi / 2,)), e, par, sign, N, T / N
        s.bad = 0  # evaluations with a failed Legendre transform
        lam2 = 40 * par[0]
        s.fac = []
        for comp in range(4):  # tridiagonal preconditioner for the N+1 nodes of each component (free nodes only)
            kin = (1 / 20 if comp == 3 else 1.0) / s.h
            mass = s.h * {0: 0.3, 1: 1e-4, 2: 1e-4, 3: lam2 / 20}[comp]
            n = s.nfree(comp)
            d = np.full(n, 2 * kin + mass); o = np.full(n, -kin)
            if comp in (1, 2):  # free end
                d[-1 if sign > 0 else 0] = kin + mass
            ab = np.zeros((2, n)); ab[0, 1:] = o[1:]; ab[1] = d
            s.fac.append(cholesky_banded(ab))  # upper: M = U^T U

    def nfree(s, comp):
        return s.N if comp in (1, 2) else s.N - 1

    def unpack(s, y):
        x = np.empty((s.N + 1, 4)); k = 0
        for c in range(4):
            n = s.nfree(c); u = solve_banded((0, 1), s.fac[c], y[k:k + n]); k += n
            x[s.sl(c), c] = u
        end = np.array([0, np.nan, np.nan, np.pi if s.sign > 0 else 0.0])
        if s.sign > 0:
            x[0] = s.g; x[-1, [0, 3]] = end[[0, 3]]
        else:
            x[-1] = s.g; x[0, [0, 3]] = end[[0, 3]]
        return x

    def sl(s, c):
        if c in (1, 2):
            return slice(1, s.N + 1) if s.sign > 0 else slice(0, s.N)
        return slice(1, s.N)

    def pack(s, x):
        out = []
        for c in range(4):
            U = s.fac[c]; u = x[s.sl(c), c]
            y = U[1] * u; y[:-1] += U[0, 1:] * u[1:]
            out.append(y)
        return np.concatenate(out)

    def f(s, y):
        x = s.unpack(y)
        v = np.diff(x, axis=0) / s.h; xm = 0.5 * (x[1:] + x[:-1])
        l, p, lx, ok = legendre(xm, v, s.par)
        val = s.h * (l + E).sum() - R * s.e @ (x[-1, 1:3] - x[0, 1:3])
        g = np.zeros_like(x)
        g[1:] += p + 0.5 * s.h * lx; g[:-1] += -p + 0.5 * s.h * lx
        g[-1, 1:3] -= R * s.e; g[0, 1:3] += R * s.e
        out = []
        for c in range(4):
            U = s.fac[c]
            L = np.zeros_like(U); L[0] = U[1]; L[1, :-1] = U[0, 1:]
            out.append(solve_banded((1, 0), L, g[s.sl(c), c]))
        if not ok:
            s.bad += 1
        return val, np.concatenate(out)


def starts(P, rng):
    N, h, e, par, sg = P.N, P.h, P.e, P.par, P.sign
    t = np.arange(N + 1) * h
    if sg < 0:
        t = t[::-1]  # time distance from g
    lam = np.sqrt(40 * par[0]); kap = par[2]
    g = P.g
    def curve(q, X, Q):
        x = np.empty((N + 1, 4)); x[:, 0] = Q; x[:, 1:3] = X; x[:, 3] = q if sg > 0 else np.pi - q
        return x
    sep = lambda s_: 2 * np.arctan(np.exp(lam * np.maximum(s_, 0)))
    Xl = g[1:3] + sg * R * t[:, None] * e
    dec = g[0] * np.exp(-t)
    out = {'direct': curve(sep(t), Xl, dec)}
    # best phase points near g: 2 kap X = pi mod 2 pi
    ph = (2 * kap * g[1:3] - np.pi + np.pi) % (2 * np.pi) - np.pi
    best = g[1:3] - ph / (2 * kap)
    dist = np.linalg.norm(best - g[1:3])
    tw = min(max(dist / R, 1.0), 0.6 * t.max())
    w = np.clip(t / tw, 0, 1)[:, None]
    Xw = (1 - w) * g[1:3] + w * best + sg * R * np.maximum(t - tw, 0)[:, None] * e
    out['wait at q=pi/2'] = curve(sep(t - tw), Xw, dec)
    for d0 in (0.5, 0.15):
        qn = np.maximum(np.minimum(sep(t), np.pi - d0), sep(t - tw))
        out[f'wait at distance {d0}'] = curve(qn, Xw, dec)
    for z in (np.pi, -np.pi):
        b = np.clip(t / 3, 0, 1) * np.clip((0.7 * t.max() - t) / 3, 0, 1)
        out[f'lock zero Q={z:+.2f}'] = curve(sep(t - 4), Xl, dec * (1 - b) + z * b)
    back = np.where(t < tw, np.pi / 2 * np.exp(-lam * t), 2 * np.arctan(np.exp(np.clip(lam * (t - tw - 0.1 * t.max()), -50, 50))))
    back[t == 0] = np.pi / 2
    out['back to the other sheet'] = curve(back, Xw, dec)
    for r in range(5):
        amp = np.array([4.0, 20.0, 20.0, 1.5]) * rng.uniform(0.1, 1)
        S = np.zeros((N + 1, 4))
        for k in range(1, 9):
            S += np.sin(np.pi * k * t / t.max())[:, None] * rng.normal(size=4) * amp / k
        out[f'random {r}'] = curve(sep(t), Xl, dec) + S
    return out


def job(a):
    kap, sign, ph1, ph2, Q0, th, seed, T, N = a
    par = params(kap=kap)
    e = np.array([np.cos(th), np.sin(th)])
    X = (np.pi / 2 + np.array([ph1, ph2]) / 2) / kap
    P = Problem((Q0, X[0], X[1]), e, par, sign, T, N)
    rng = np.random.default_rng(seed)
    res = {}
    for name, x in starts(P, rng).items():
        r = minimize(P.f, P.pack(x), jac=True, method='L-BFGS-B', options=dict(maxiter=2500, maxfun=4000, maxcor=30, ftol=1e-15, gtol=1e-9))
        xx = P.unpack(r.x)
        res[name] = (r.fun, np.abs(r.jac).max(), r.nit, np.abs(xx[:, 0]).max())
    try:
        bvp = solve_half((Q0, X[0], X[1]), e, par, R, sign, T=T)[0]
    except RuntimeError:
        bvp = np.nan
    return a, res, bvp, P.bad


if __name__ == "__main__":
    t0 = time.time()
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        a, res, bvp, bad = job((0.2, 1, np.pi, np.pi / 2, 0.0, 0.7, 0, 60.0, 600))
        for k, v in res.items():
            print(f"{k:28s} value {v[0]:.8f}  |grad| {v[1]:.1e}  it {v[2]}  max|Q| {v[3]:.2f}")
        print("BVP", bvp, "failed Legendre transforms", bad, "time", time.time() - t0)
        sys.exit()
    jobs = []
    grid = [(i * np.pi / 2, j * np.pi / 2) for i in range(-1, 3) for j in range(-1, 3)]
    for kap in (0.5, 0.2, 0.05):
        for sign in (1, -1):
            for ph in grid:
                jobs.append((kap, sign, ph[0], ph[1], 0.0, 0.7, len(jobs), 60.0, 600))
    with Pool() as pool:
        out = pool.map(job, jobs, chunksize=1)
    import pickle
    pickle.dump(out, open("direct_min.pkl", "wb"))
    allv = np.array([[v[0] for v in o[1].values()] for o in out])
    print(f"{len(out)} points g, {allv.shape[1]} starts each; runs with a non-finite value: {np.sum(~np.isfinite(allv))}; failed Legendre transforms in all evaluations: {sum(o[3] for o in out)}")
    for kap in (0.5, 0.2, 0.05):
        mu, eps0 = params()[0], params()[1]
        for sign in (1, -1):
            sel = [o for o in out if o[0][0] == kap and o[0][1] == sign]
            cen = [o for o in sel if o[0][2] == 0 and o[0][3] == 0][0]
            c0 = min(v[0] for v in cen[1].values())
            gap = []
            low = 0.0
            for a, res, bvp, bad in sel:
                m = min(v[0] for v in res.values())
                low = min(low, m - res['direct'][0])
                if 2 - np.cos(a[2]) - np.cos(a[3]) >= 0.1:
                    gap.append(((m - c0) / (eps0 * np.sqrt(mu)), a[2], a[3], min(res, key=lambda k: res[k][0])))
            g = min(gap)
            print(f"kap={kap} S^{'+' if sign>0 else '-'}: value at the centre {c0:.7f} (BVP {cen[2]:.7f}); smallest gap/(eps0 sqrt mu) over {len(gap)} points with Theta>=0.1: "
                  f"{g[0]:.4f} at phi=({g[1]:.2f},{g[2]:.2f}) [start: {g[3]}]; best start beats the direct one by at most {-low:.1e}; "
                  f"max |BVP - minimum| = {max(abs(o[2]-min(v[0] for v in o[1].values())) for o in sel):.1e}")
    print("largest final gradient of the best runs:", max(min(o[1].values(), key=lambda v: v[0])[1] for o in out), " time %.0f s" % (time.time() - t0))
    # how often did each start reach the minimum
    names = list(out[0][1].keys())
    for n in names:
        d = np.array([o[1][n][0] - min(v[0] for v in o[1].values()) for o in out])
        print(f"   start {n:28s}: reaches the minimum up to 1e-6 in {np.mean(d<1e-6)*100:5.1f} %, median excess over the minimum {np.median(d):.1e}")
