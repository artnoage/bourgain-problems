"""Density of states = sum of 1/|velocity| over two classes with opposite signs (acceleration one).
Consequences that can be tested: (1) mean of |a_k| over the eigenvalues of a long box = 2|Sigma|;
(2) near a typical e the velocities form exactly two groups, one of each sign, and
#eigenvalues in [e-d,e+d]/(N*2d) is close to 1/|a_+| + 1/|a_-|  (up to the gaps inside the window).
Double precision; evidence only."""
import numpy as np
from scipy.linalg import eigh_tridiagonal

GOLD = (np.sqrt(5.0)-1)/2


def box(vf, dvf, w, N, x):
    ph = x + np.arange(N)*w
    d = vf(ph)
    E, V = eigh_tridiagonal(d, np.ones(N-1))
    a = (V**2 * dvf(ph)[:, None]).sum(axis=0)
    edge = (V[:15]**2).sum(axis=0) + (V[-15:]**2).sum(axis=0)
    c = np.argmax(abs(V), axis=0)
    return E, a, c, edge


def spectrum_measure(vf, p, q, nx=400):
    """|union over x of sigma(p/q,x)|: for each band index the eigenvalues of the periodic problem
    (theta=0 and theta=1/2) as functions of x."""
    lo = np.full(q, np.inf)
    hi = np.full(q, -np.inf)
    ints = []
    for x in (np.arange(nx)+0.5)/nx/q:
        ph = x + np.arange(q)*p/q
        for s in (1.0, -1.0):
            H = np.diag(vf(ph)) + np.diag(np.ones(q-1), 1) + np.diag(np.ones(q-1), -1)
            H[0, -1] += s
            H[-1, 0] += s
            E = np.linalg.eigvalsh(H)
            lo = np.minimum(lo, E)
            hi = np.maximum(hi, E)
    iv = sorted(zip(lo, hi))
    tot, ce = 0.0, -np.inf
    for l, h in iv:
        if h > ce:
            tot += h - max(l, ce)
            ce = h
    return tot


def fib(n):
    a, b = 1, 1
    for _ in range(n):
        a, b = b, a+b
    return a, b


tests = {
    "AMO lambda=2": (lambda x: 4*np.cos(2*np.pi*x), lambda x: -8*np.pi*np.sin(2*np.pi*x)),
    "2*2.5(cos+0.12 sin4pi x)": (lambda x: 5*np.cos(2*np.pi*x)+0.6*np.sin(4*np.pi*x),
                                 lambda x: -10*np.pi*np.sin(2*np.pi*x)+2.4*np.pi*np.cos(4*np.pi*x)),
    "GPS a=2.5 b=0.3": (lambda x: 5*np.cos(2*np.pi*x)/(1-0.3*np.cos(2*np.pi*x)),
                        lambda x: -10*np.pi*np.sin(2*np.pi*x)/(1-0.3*np.cos(2*np.pi*x))**2),
}
for name, (vf, dvf) in tests.items():
    E, a, c, edge = box(vf, dvf, GOLD, 6000, 0.31)
    ok = edge < 1e-10
    m = []
    for n in (10, 11, 12):
        p, q = fib(n)
        m.append(spectrum_measure(vf, p, q, nx=60))
    print(f"{name}: mean|a|/2 = {abs(a[ok]).mean()/2:.5f};  |Sigma(p/q)| for q={[fib(n)[1] for n in (10,11,12)]}: "
          + " ".join("%.5f" % t for t in m) + f";  mean a = {a[ok].mean():.2e}")
    # local test
    rng = np.random.default_rng(3)
    ks = rng.choice(np.where(ok)[0], 400, replace=False)
    dens, good, two = [], 0, 0
    for k in ks:
        e = E[k]
        near = np.argsort(abs(E-e))[:12]
        near = near[ok[near]]
        pos, neg = a[near][a[near] > 0], a[near][a[near] < 0]
        if len(pos) >= 3 and len(neg) >= 3:
            spp, spn = np.std(pos)/abs(np.mean(pos)), np.std(neg)/abs(np.mean(neg))
            two += 1
            if max(spp, spn) < 0.02:
                good += 1
                dens.append((1/abs(np.median(pos))+1/abs(np.median(neg)), len(near)/(len(E)*(E[near].max()-E[near].min())), np.median(pos), np.median(neg)))
    dens = np.array(dens)
    r = dens[:, 1]/dens[:, 0]
    print("   windows with both signs: %d of 400; with two sharply defined velocities: %d; ratio (counted density)/(1/|a+|+1/|a-|): median %.3f, quartiles %.3f %.3f"
          % (two, good, np.median(r), *np.quantile(r, [.25, .75])))
    print("   |a+|/|a-| ranges over [%.3f, %.3f]" % ((dens[:, 2]/abs(dens[:, 3])).min(), (dens[:, 2]/abs(dens[:, 3])).max()))
