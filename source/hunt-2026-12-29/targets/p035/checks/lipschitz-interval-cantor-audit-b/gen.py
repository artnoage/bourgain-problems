import numpy as np

def tent(x, l):
    y = np.mod(x, 2*l)
    return np.minimum(y, 2*l - y)

def gen_f(M, rng, kind=None):
    """random f[t,c], t=0..A, norm <=1"""
    A, nc, h = M.A, M.nc, M.h
    t = np.arange(A+1)*h
    if kind is None:
        kind = rng.integers(0, 6)
    def mcs(k):
        f = np.full((A+1, nc), np.inf)
        amp = 10.0**rng.uniform(-2.5, 0.3)
        for _ in range(k):
            t0 = rng.uniform(0, 1); c0 = rng.integers(nc); a0 = rng.uniform(0, amp)
            f = np.minimum(f, a0 + np.abs(t - t0)[:, None] + M.dist[:, c0][None, :])
        return f
    if kind == 0:
        f = mcs(rng.integers(1, 40))
    elif kind == 1:
        f = tent(mcs(rng.integers(1, 40)), 10.0**rng.uniform(-3, -0.3))
    elif kind == 2:
        f = -mcs(rng.integers(1, 40)); f = tent(f, 10.0**rng.uniform(-3, -0.3))
    elif kind == 3:
        g = mcs(rng.integers(1, 60)); g2 = -mcs(rng.integers(1, 60))
        f = np.maximum(np.minimum(g, g2 + rng.uniform(0, 1)), g2)
    elif kind == 4:
        # sum over the scales of independent patterns, normalized
        f = np.zeros((A+1, nc))
        for i in M.inner:
            b = M.nodes[i]
            r = M.r[i]
            k = max(2, int(1/(r*float(M.R)**int(rng.integers(-1, 3))))+1)
            kn = np.sort(rng.uniform(0, 1, k)); v = rng.uniform(-1, 1, k)*r/2
            pat = np.interp(t, kn, v)
            if rng.random() < 0.5: pat = pat*(rng.random(1) < 0.5)
            b1, b2 = M.nodes[b['ch'][0]], M.nodes[b['ch'][1]]
            f[:, b1['lo']:b1['hi']] += pat[:, None]
            f[:, b2['lo']:b2['hi']] -= pat[:, None]
    else:
        # function of c only plus small oscillation in time
        g = mcs(rng.integers(1, 10))
        f = g[rng.integers(0, A+1)][None, :] + tent(mcs(rng.integers(1, 40)), 10.0**rng.uniform(-3, -1))
    nf = M.dnorm(f)
    f = f/max(nf, 1e-300)
    if rng.random() < 0.3:
        f = f*rng.uniform(0.1, 1)
    f = f - f[0, 0]
    return f

def gen_T(M, S, p, rng, nev=60, kind=None, B0=300.):
    """random flows T[s,j,c] with sum_c T=0"""
    A, nc, h, R = M.A, M.nc, M.h, M.R
    T = np.zeros((S, A, nc))
    inner = M.inner
    mode = rng.integers(0, 3) if kind is None else kind
    for _ in range(nev):
        i = inner[rng.integers(len(inner))]
        r = M.r[i]
        ln = int(max(1, round(r/h*float(R)**rng.uniform(-1.5, 4))))
        j0 = rng.integers(-ln, A); j1 = min(A, j0+ln); j0 = max(j0, 0)
        if j1 <= j0: continue
        b1, b2 = M.nodes[M.nodes[i]['ch'][0]], M.nodes[M.nodes[i]['ch'][1]]
        def dis(b):
            k = b['hi'] - b['lo']
            q = rng.dirichlet(np.full(k, 10.0**rng.uniform(-1, 1)))
            return q
        q = np.zeros(nc)
        q[b1['lo']:b1['hi']] += dis(b1)
        q[b2['lo']:b2['hi']] -= dis(b2)
        amp = rng.exponential()/((j1-j0)*h + r)
        if mode == 0:
            a = np.full(S, amp)*rng.choice([-1, 1])
        elif mode == 1:
            a = amp*rng.normal(size=S)
        else:
            a = amp*(rng.random(S) < rng.uniform(0.05, 1))*rng.choice([-1, 1], size=S)
        T[:, j0:j1, :] += a[:, None, None]*q[None, None, :]
    return T
