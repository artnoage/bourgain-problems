# closer look at Lemma 3.4 (iv): log|P| <= |L|L - log(1/d) + excess,  excess <= log|L| + 2K, K = sup_x (log||M_n(x,e)|| - nL(e)), n <= |L|
import numpy as np, sys
from numpy.linalg import eigvalsh
rng = np.random.default_rng(7)
om = (np.sqrt(5)-1)/2
def ham(v, x, a, b):
    n = np.arange(a, b+1)
    return np.diag(v(x+n*om)) + np.diag(np.ones(b-a), 1) + np.diag(np.ones(b-a), -1)
def lyap(v, e, N=1500, nx=1500):
    x = rng.random(nx); th = rng.random(nx)*np.pi
    p = np.cos(th); q = np.sin(th); l = np.zeros(nx)
    for k in range(N):
        p, q = (e - v(x+k*om))*p - q, p
        if k % 5 == 4:
            r = np.hypot(p, q); p /= r; q /= r; l += np.log(r)
    l += np.log(np.hypot(p, q))
    # E log|cos(angle)| of a random start vector is -log 2 : correct for it
    return float((np.mean(l)+np.log(2))/N)
def Kval(v, e, L, nmax, nx=3000):
    x = np.linspace(0, 1, nx, endpoint=False)
    a = np.ones(nx); b = np.zeros(nx); c = np.zeros(nx); d = np.ones(nx); l = np.zeros(nx); K = 0
    for k in range(nmax):
        w = e - v(x+k*om)
        a, b, c, d = w*a - c, w*b - d, a, b
        r = np.sqrt(a*a+b*b+c*c+d*d); a, b, c, d = a/r, b/r, c/r, d/r; l += np.log(r)
        K = max(K, float(np.max(l - (k+1)*L)))
    return K
pots = {
 "AMO lam=2.5": lambda x: 5*np.cos(2*np.pi*x),
 "4cos1+5cos2": lambda x: 4*np.cos(2*np.pi*x)+5*np.cos(4*np.pi*x),
 "6cos2":       lambda x: 6*np.cos(4*np.pi*x),
}
for name, v in pots.items():
    big = eigvalsh(ham(v, 0.1234, -300, 300))
    rows = []
    for trial in range(250):
        x = rng.random(); a = -rng.integers(5, 61); b = rng.integers(5, 61)
        ev = eigvalsh(ham(v, x, a, b))
        j = rng.integers(len(ev)); e = ev[j]+np.exp(-rng.uniform(1, 25))*rng.choice([-1, 1])
        if np.min(abs(big-e)) > 0.5: continue
        d = np.min(abs(ev-e))
        if d < 1e-13: continue
        L = lyap(v, e); n = b-a+1
        exc = np.log(1/d) - (n*L - np.sum(np.log(abs(ev-e))))
        K = Kval(v, e, L, n)
        rows.append((exc, np.log(n)+2*K, K, L, np.log(1/d), (n*L - np.sum(np.log(abs(ev-e))))/(1+max(np.log(1/d), 0))))
    R = np.array(rows)
    i = np.argmax(R[:, 0]-R[:, 1])
    print(f"{name:12s} cases {len(R)}: max excess {R[:,0].max():.2f}; max(excess - log|L| - 2K) = {(R[:,0]-R[:,1]).max():.2f}; max K = {R[:,2].max():.2f}; max deficit/(1+log+ 1/d) = {R[:,5].max():.2f}", flush=True)
    k = np.argmax(R[:, 0]); print("   worst excess row (excess, log|L|+2K, K, L, log 1/d):", np.round(R[k, :5], 3), flush=True)
