# Check of the inequality used in Proposition X0:  q(x) = sum q_m(x_m), q_m mean zero  ==>  sum ||q_m|| <= pi ||q||,
# and of the marginal identity  int q dmu = sum int q_m dmu_m.   Finite groups, complete enumeration.
import numpy as np, itertools
rng = np.random.default_rng(1)
worst = 0
for trial in range(4000):
    M = rng.integers(2, 4)
    sizes = [int(rng.integers(2, 9)) for _ in range(M)]
    qs = []
    for n in sizes:
        kind = rng.integers(3)
        if kind == 0:
            v = rng.normal(size=n) + 1j*rng.normal(size=n)
        elif kind == 1:                       # peaked function
            v = np.zeros(n, complex); v[0] = np.exp(2j*np.pi*rng.random())
        else:                                 # one character of Z/n
            k = int(rng.integers(1, n)); v = np.exp(2j*np.pi*(k*np.arange(n)/n + rng.random()))
        v = v - v.mean(); qs.append(v)
    tot = qs[0]
    for v in qs[1:]:
        tot = (tot[..., None] + v)
    r = sum(abs(v).max() for v in qs) / abs(tot).max()
    worst = max(worst, r)
    mu = rng.random(tot.shape)**4; mu /= mu.sum()
    s = 0
    for m, v in enumerate(qs):
        marg = mu.sum(axis=tuple(a for a in range(M) if a != m))
        s += (marg*v).sum()
    assert abs(s - (mu*tot).sum()) < 1e-9
print("max of sum||q_m|| / ||q|| =", worst, "<= pi:", worst <= np.pi)
# near-extremal case: one-sided peaks pointing in M equidistributed directions
for M in (3, 6, 12, 24, 48):
    # q_m = e^{2 pi i m/M} * (peak on a set of measure 1/n), mean subtracted, n large: values e(m/M)(1-1/n) and -e(m/M)/n
    n = 10**6
    e = np.exp(2j*np.pi*np.arange(M)/M)
    best = max(sum(max((np.exp(1j*t)*z).real*(1-1/n), (-np.exp(1j*t)*z/n).real) for z in e) for t in np.linspace(0, 2*np.pi, 2001))
    print("M =", M, " ratio =", (1-1/n)*M/best)
