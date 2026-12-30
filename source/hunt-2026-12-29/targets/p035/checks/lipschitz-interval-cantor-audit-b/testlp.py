"""LP-extremal functionals for the main inequality, fed into the assertions of test7x.run"""
import sys, time
import numpy as np
from lp import *
import test7x
from test7x import run, STAT, MAXR

def one(M, seed, S, lam, kap, mu, eps8, A2, nstar, eps, f, verbose=False, rngL=None):
    rng = np.random.default_rng(seed+77)
    p = np.full(S, 1.0/S); h = M.h; R = M.R
    tau = int(rng.integers(0, R**(M.Np+nstar)))
    K0, busyk, active, W1, units = status(M, f, kap, mu, lam, nstar)
    G, EP = EPsets(M, lam, tau, nstar, busyk, W1, units)
    Ls = assign(EP, S, rng)
    Lget = lambda e: Ls.setdefault(e, np.zeros(S, bool))
    us, ws = served(M, S, lam, busyk, W1, units, Lget)
    r = solve(M, f, p, us, ws, eps)
    c, phi, D, v, g = r['c'], r['phi'], r['D'], r['v'], r['g']
    # checks of the dual solution
    yf = float(((f[1:]-f[:-1])*v).sum()+h*(f*g).sum())
    T = v[None]-phi
    e1 = abs(T.sum(2)).max()
    Tn = M.nodesum(T); ext = np.concatenate([np.zeros((S, 1, M.nn)), Tn, np.zeros((S, 1, M.nn))], axis=1); dT = np.diff(ext, axis=1)
    gn = M.nodesum(g); e2 = 0.; N = h*abs(v).sum(); val = np.zeros(S); mJ = np.zeros(S)
    jt = np.maximum(np.arange(M.A+1)-1, 0)
    for q, (b, e) in enumerate(r['ch']):
        e2 = max(e2, abs(dT[:, :, e]-h*(gn[None, :, e]-D[:, :, q])).max())
        N += h*M.r[b]*abs(gn[:, e]).sum()
        val += h*M.r[b]*(np.where(ws[b][:, jt], 1.0, eps)*abs(D[:, :, q])).sum(1); mJ += h*M.r[b]*abs(D[:, :, q]).sum(1)
    val += h*(np.where(us, 1.0, eps)*abs(phi)).sum((1, 2)); mJ += h*abs(phi).sum((1, 2))
    obj = float(p@val)+eps*N
    if verbose: print('  LP %s c=%.4f y(f)=%.6f obj=%.6f  N(y)=%.3f E m=%.3f  err %.1e %.1e  time %.1f' % (r['status'], c, yf, obj, N, p@mJ, e1, e2, r['time']))
    # remove the rounding error of the circulation condition, scale to N(y)=1
    T = T-T.mean(2, keepdims=True)
    pre = dict(p=p, f=f, T=T/N, v=v/N, g=g/N, Ls=Ls, Xs={e: np.zeros(S, bool) for e in Ls}, tau=tau)
    class DD(dict):
        def __missing__(self, k): self[k] = np.zeros(S, bool); return self[k]
    pre['Xs'] = DD(pre['Xs'])
    run(M, seed, S, lam, kap, mu, eps8, A2, nstar, pre=pre, verbose=verbose)
    return c, N, float(p@mJ), sum(m.any() for m in Ls.values()), len({int(np.argmax(m)) for m in Ls.values() if m.any()})

if __name__ == '__main__':
    m, R, N, Np, S, lam = map(int, sys.argv[1:7]); n0, n1 = int(sys.argv[7]), int(sys.argv[8]); eps = float(sys.argv[9])
    M = Model(m, R, N, Np); t0 = time.time(); cs = []
    for seed in range(n0, n1):
        rng = np.random.default_rng(seed+5*10**6)
        kap = float(rng.choice([rng.uniform(0.2, 0.9)*eps, rng.uniform(0.02, 0.5)/R**lam]))
        A2 = min(1/8, float(rng.uniform(0.2, 1))*kap*R**(lam+1))
        mu = float(rng.choice([rng.uniform(0.2, 1)*eps, rng.uniform(0.01, 0.5)]))
        eps8 = float(rng.uniform(0.02, 0.6)); ns = lam+1
        while 4*R**(-ns) >= min(kap, A2): ns += 1
        f = gen_f(M, rng)
        f = f/max(M.dnorm(f), 1e-300)
        r = one(M, seed, S, lam, kap, mu, eps8, A2, ns, eps, f, verbose=(len(sys.argv) > 10))
        cs.append(r)
    cs = np.array(cs)
    print('params', sys.argv[1:], 'time', round(time.time()-t0, 1))
    print('   c: min %.4f median %.4f max %.4f;  N(y) max %.2f; E m max %.2f; lost e: up to %d, different lost s up to %d' % (cs[:, 0].min(), np.median(cs[:, 0]), cs[:, 0].max(), cs[:, 1].max(), cs[:, 2].max(), cs[:, 3].max(), cs[:, 4].max()))
    print('  ', dict(sorted(STAT.items())))
    for k in sorted(MAXR): print('  %-22s max ratio %.4f  seed %s' % (k, MAXR[k][0], MAXR[k][1]))
