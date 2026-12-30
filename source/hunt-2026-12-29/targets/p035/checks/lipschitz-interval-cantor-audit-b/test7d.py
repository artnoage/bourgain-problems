"""Section 7 tests with data tuned to rule R3b: small oscillation on the left of a time t*, large slopes on the right (or conversely),
nearly constant flow, so that a loud window with a quiet ancestor inside Q=ref is next to a frozen window of type K."""
import sys, time
import numpy as np
from test7 import *
KAP = [0.1]; LAM = [1]
def structured3(M, S, p, rng):
    A, nc, h, R = M.A, M.nc, M.h, M.R
    kap, lam = KAP[0], LAM[0]
    t = np.arange(A+1)*h
    i = int(rng.integers(max(1, M.N-2), M.N+1)); IW = float(R)**(lam-i)
    ell = rng.uniform(R**2, R**3)*kap*IW; per = max(1, int(round(ell/h)))
    ts = int(rng.integers(A//8, A)); big = int(R**int(rng.integers(max(0, M.Np-3), M.Np+1)))
    sl = np.where((np.arange(A)//per) % 2 == 0, 1.0, -1.0)
    s2 = np.where((np.arange(A)//big) % 2 == 0, 1.0, -1.0)
    sl[ts:] = s2[ts:]
    if rng.random() < 0.5: sl = sl[::-1]
    base = np.concatenate([[0], np.cumsum(sl)*h])
    f = np.repeat(base[:, None], nc, axis=1)
    if rng.random() < 0.5: f = f+0.05*gen_f(M, rng)
    f = f/max(M.dnorm(f), 1.0); f = f-f[0, 0]
    q = np.zeros(nc)
    for _ in range(int(rng.integers(1, 4))):
        c1, c2 = rng.integers(nc), rng.integers(nc); a = rng.exponential()
        q[c1] += a; q[c2] -= a
    xi = rng.normal(size=S) if rng.random() < 0.5 else (rng.random(S) < rng.uniform(0.3, 1)).astype(float)
    T = (xi[:, None]*q[None])[:, None, :]*np.ones((1, A, 1))
    if abs(T).max() == 0: T = T+gen_T(M, S, p, rng, nev=5)
    F0 = Flow(M, T, p, f, 3); T = T*10.0**rng.uniform(0, 4)/max(F0.B0, 1e-12)
    if rng.random() < 0.3:
        T2 = gen_T(M, S, p, rng, nev=int(rng.integers(1, 10))); F0 = Flow(M, T2, p, f, 3)
        T = T+T2*10.0**rng.uniform(-1, 2)/max(F0.B0, 1e-12)
    return f, T
if __name__ == '__main__':
    m, R, N, Np, S, lam = map(int, sys.argv[1:7]); LAM[0] = lam
    n0, n1 = int(sys.argv[7]), int(sys.argv[8])
    M = Model(m, R, N, Np); t0 = time.time()
    for seed in range(n0, n1):
        rng = np.random.default_rng(seed+4*10**6)
        kap = float(rng.uniform(0.03, 0.4)/R**lam); KAP[0] = kap
        A2 = min(1/8, float(rng.uniform(0.2, 1))*kap*R**(lam+1))
        mu = float(rng.choice([0.5, rng.uniform(0.001, 0.5), rng.uniform(0.001, 0.05)]))
        eps8 = float(rng.choice([rng.uniform(0.02, 0.3), rng.uniform(0.2, 1)]))
        ns = lam+1
        while 4*R**(-ns) >= min(kap, A2): ns += 1
        try:
            run(M, seed, S, lam, kap, mu, eps8, A2, ns, fT=structured3)
        except AssertionError:
            print('ASSERTION FAILED seed', seed, 'kap', kap, 'mu', mu, 'eps8', eps8, 'A2', A2, 'ns', ns); raise
    print('params', sys.argv[1:], 'time', round(time.time()-t0, 1)); print('  ', dict(sorted(STAT.items())))
    for k in sorted(MAXR): print('  %-22s max ratio %.4f  seed %s' % (k, MAXR[k][0], MAXR[k][1]))
