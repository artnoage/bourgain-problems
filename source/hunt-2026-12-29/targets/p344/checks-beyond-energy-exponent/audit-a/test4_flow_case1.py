r"""Numerical test of the localised flow with absorption (Prop. 3.1 + Lemma 3.2, Case 1) on explicit functions, n = 4, N = 3.

Coordinates 0,1,2 (main indices) and 3 = l (V = R e_l).  u_m(x) = prod_{k != m} a_{m,k}(x_k), m = 0,1,2, where the a_{m,k} are
mixtures of one-dimensional Gaussians (variances between 1 and T_b).  So (3.2) holds with mu = 0, J = 0, the heat flow is
explicit, Phi = prod f_m^w and Phi^(j) are products in x.  Integrals of products: 1-d quadrature on refined grids.  Integrals
over the sets Y and B: sampling with the density Phi(t)dx/A(t) (4000 points for each t).

w = (1-eps_w)/2, eps_a = eps_w/2, eps_b = 3 eps_w/(2-eps_w), p_min = (1-eps_a) eps_b/3, f_m normalised by sup f_m(t_b) = 1.
  (Q)  check of the quadrature: A(t_b) - A(t_a) = int int Phi ( sum w|X_m|^2 - |sum w X_m|^2 ) dx dt       (relative error)
  (Y)  Lemma 3.2(a) with the constant of its proof:
       int int_Y Phi D^2 dx dt/t  <=  delta sum_j (eps_a p_min)^{-1} [ int Phi^(j)(t_b) - int Phi^(j)(t_a) ]  (ratio must be <= 1)
  (F)  flow with absorption: A(t_a) + int int Phi D^2 <= C ( A(t_b) + delta sum_j int Phi^(j)(t_b) + int int_{B minus Y} Phi D^2 ),
       B = { sqrt t |d_l log f_m| >= c_1 D for all m },  c_1 = eps_w/20;   C must not grow with log(T_b/t_a)
  (b)  Lemma 3.2(b): outside Y all f_m >= delta^{1/w'}                                      (printed: log f_min/log delta * w' < 1)
Controls: (F-) the event term omitted;  (F+) w = 1.25/(n-2), so (N-1)w > 1, with the event term.  Both must grow with S.
Floating point; a consistency check, not a proof.
"""
import numpy as np, sys
from multiprocessing import Pool
n, N = 4, 3
trap = np.trapezoid if hasattr(np, 'trapezoid') else np.trapz


def mix(rng, kind, S):
    """list of (weight, mean, variance): 1-d function at time 0; S = sqrt(T_b)"""
    J = int(np.log2(S))
    if kind == 0:
        return [(1.0, 0.0, 4.0 ** rng.integers(0, J + 1))]
    if kind == 1:
        g = rng.uniform(0, 1.6)
        return [(2.0 ** (-g * j), 0.0, 4.0 ** j) for j in range(J + 1)]
    if kind == 2:
        k = rng.integers(2, 6)
        return [(np.exp(rng.normal(0, 2)), rng.normal(0, 1) * 2.0 ** rng.uniform(0, J - 1), 4.0 ** rng.integers(0, J)) for _ in range(k)]
    if kind == 3:
        j0 = rng.integers(1, J); g1, g2 = rng.uniform(0, 1.8, 2)
        return [(2.0 ** (-g1 * min(j, j0) - g2 * max(j - j0, 0)), 0.0, 4.0 ** j) for j in range(J + 1)]


def ev(mx, t, x):
    """e^{t Lap} a and its derivative, a = sum c exp(-(x-m)^2/(2v)); Lap without the factor 1/2: variance v + 2t"""
    f = np.zeros_like(x); d = np.zeros_like(x)
    for c, m, v in mx:
        vt = v + 2 * t
        g = c * np.sqrt(v / vt) * np.exp(-np.minimum((x - m) ** 2 / (2 * vt), 700))
        f += g; d += -(x - m) / vt * g
    return f, d


def grid(mxs, S, t):
    pts = [np.zeros(1)]
    for mx in mxs:
        for c, m, v in mx:
            r = np.geomspace(0.05 * np.sqrt(v + 2 * t), 80 * S, 90)
            pts += [m + r, m - r, np.array([m])]
    return np.unique(np.concatenate(pts))


def run(args):
    seed, S, w, delta, eps_w, same_l = args
    rng = np.random.default_rng(seed)
    nt_per, ns = 4, 4000
    ea = eps_w / 2; eb = (n - 1) * eps_w / (2 - eps_w); wp = (1 - eps_w) / 2 - eps_w / 2
    c1 = eps_w / 20
    P = np.full((N, N), (1 - ea) * eb / (n - 1))              # P[j, m] = exponent of f_m in Phi^(j)
    P[np.arange(N), np.arange(N)] += (1 - ea) * (1 - eb)
    pmin = (1 - ea) * eb / (n - 1)
    a = {(m, k): mix(rng, rng.integers(0, 4), S) for m in range(N) for k in range(n) if k != m}
    if same_l == 1:
        a[1, 3] = a[0, 3]; a[2, 3] = a[0, 3]
    if same_l == 2:
        a[0, 3] = [(1.0, 0.0, (4 * S) ** 2)]
    tb = float(S) ** 2; ta = 1.0
    col = [[a[m, k] for m in range(N) if m != k] for k in range(n)]
    lam = []
    for m in range(N):
        lam.append(np.prod([ev(a[m, k], tb, grid(col[k], S, tb))[0].max() for k in range(n) if k != m]))
    lam = np.array(lam)
    ts = np.geomspace(ta, tb, int(nt_per * np.log2(tb / ta)) + 1)
    A, ED, EQ, EY, EB = [], [], [], [], []; worst = 0.0; Pint = []
    for t in ts:
        xs = np.zeros((n, ns)); Z = np.ones(n); I2 = np.zeros((n, N)); Q = np.zeros(n); Zj = np.ones((N, n))
        for k in range(n):
            G = grid(col[k], S, t)
            v = np.ones((N, len(G))); X1 = np.zeros((N, len(G)))
            for m in range(N):
                if m != k:
                    v[m], d = ev(a[m, k], t, G); v[m] = np.maximum(v[m], 1e-290); X1[m] = d / v[m]
            dens = np.prod(v, axis=0) ** w
            cdf = np.concatenate([[0], np.cumsum(0.5 * (dens[1:] + dens[:-1]) * np.diff(G))])
            Z[k] = cdf[-1]
            I2[k] = [trap(dens * X1[m] ** 2, G) for m in range(N)]
            Q[k] = trap(dens * (w * (X1 ** 2).sum(0) - (w * X1.sum(0)) ** 2), G)
            for j in range(N):
                Zj[j, k] = trap(np.prod(v ** P[j][:, None], axis=0), G)
            xs[k] = np.interp(rng.random(ns) * cdf[-1], cdf, G)
        nrm = np.prod(lam ** w)
        full = np.prod(Z) / nrm
        A.append(full)
        ED.append(t * full * sum(I2[k].sum() / Z[k] for k in range(n)))
        EQ.append(t * full * sum(Q[k] / Z[k] for k in range(n)))
        Pint.append([np.prod(Zj[j]) / np.prod(lam ** P[j]) for j in range(N)])
        f = np.ones((N, ns)); X = np.zeros((N, n, ns))
        for m in range(N):
            for k in range(n):
                if k != m:
                    v, d = ev(a[m, k], t, xs[k]); f[m] *= v; X[m, k] = d / np.maximum(v, 1e-290)
            f[m] /= lam[m]
        D2 = t * (X ** 2).sum(axis=(0, 1))
        Phi = np.prod(f, axis=0) ** w
        Pj = sum(np.prod(f ** P[j][:, None], axis=0) for j in range(N))
        Y = Phi <= delta * Pj
        B = np.all(np.sqrt(t) * np.abs(X[:, 3]) >= c1 * np.sqrt(D2), axis=0)
        EY.append(full * (D2 * Y).mean()); EB.append(full * (D2 * (B & ~Y)).mean())
        if (~Y).any():
            worst = max(worst, (np.log(f.min(axis=0)[~Y]) / np.log(delta)).max() * wp)
    lt = np.log(ts); tr = lambda y: trap(np.array(y), lt)
    Pint = np.array(Pint)
    left = A[0] + tr(ED)
    base = A[-1] + delta * Pint[-1].sum()
    return dict(F=left / (base + tr(EB)), Fm=left / base,
                Y=tr(EY) / (delta * (Pint[-1] - Pint[0]).sum() / (ea * pmin)), b=worst,
                Q=abs(A[-1] - A[0] - tr(EQ)) / (A[0] + A[-1] + tr(ED)), D=tr(ED))


if __name__ == '__main__':
    print('    S   #ex |  max Q (rel.err.)  max Y (<=1)   max F      max F-      max (b) (<1) |  control F+')
    with Pool(8) as pool:
        for S in (8, 32, 128, 512, 2048, 8192, 32768):
            jobs, ctl = [], []
            for it in range(480):
                eps_w = [0.1, 0.25][it % 2]; delta = [0.5, 0.1, 0.01, 1e-4][it % 4]
                jobs.append((it, S, (1 - eps_w) / 2, delta, eps_w, it % 3))
                if it % 2 == 0:
                    ctl.append((10000 + it, S, 1.25 / 2, delta, eps_w, 2))
            out = pool.map(run, jobs, chunksize=8); co = pool.map(run, ctl, chunksize=8)
            g = lambda k: max(o[k] for o in out)
            print(f'{S:6d} {len(out):4d} | {g("Q"):12.2e} {g("Y"):15.4f} {g("F"):10.2f} {g("Fm"):12.2f} {g("b"):12.4f}      | {max(o["F"] for o in co):10.2f}')
            sys.stdout.flush()
