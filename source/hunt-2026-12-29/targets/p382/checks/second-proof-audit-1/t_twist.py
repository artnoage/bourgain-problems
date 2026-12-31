# Direct test of Proposition 5.1 (and the summary (T)): growth rate of the normalised twisted operator
# hat L_s on C(I) x l^2_0(G_q), parity theta in {0,1}, s = delta + i b, by power iteration on Chebyshev nodes.
import numpy as np, sys, time
from t_gap import g as gi, mul, inv, bar, group, leftperm
from numpy.polynomial import chebyshev as Ch
delta = 0.32060444439383506
I = {0: (1, 3), 1: (5, 7), 2: (-3, -1), 3: (-7, -5)}
n = 7
nodes = np.cos(np.pi*(np.arange(n)+.5)/n)
def pts(j): lo, hi = I[j]; return (lo+hi)/2+(hi-lo)/2*nodes
def bary(j, x):
    lo, hi = I[j]; t = (np.asarray(x)-(lo+hi)/2)/((hi-lo)/2)
    return Ch.chebvander(t, n-1)@np.linalg.inv(Ch.chebvander(nodes, n-1))
mob = lambda M, x: (M[0]*x+M[1])/(M[2]*x+M[3])
den = lambda M, x: M[2]*x+M[3]
def run(q, b, th, proj, its=60, seed=0):
    E, key = group(q); N = len(E); rng = np.random.default_rng(seed)
    P = {i: leftperm(E, key, gi[i], q) for i in range(4)}      # (lambda(g)^{-1} f)(x) = f(g x)
    neg = leftperm(E, key, (-1, 0, 0, -1), q)
    H = rng.normal(size=(4, n, N))+1j*rng.normal(size=(4, n, N))
    def pr(H):
        if proj == 0: H = H+H[..., neg]
        else: H = H-H[..., neg]
        return H-H.mean(-1, keepdims=True)
    H = pr(H); s = delta+1j*b
    ops = []
    for j in range(4):
        for i in range(4):
            if i == bar(j): continue
            x = pts(j); d = den(gi[i], x)
            ops.append((j, i, (np.sign(d)**th*abs(d)**(-2*s))[:, None]*bary(i, mob(gi[i], x))))
    logs = []
    for it in range(its):
        K = np.zeros_like(H)
        for j, i, A in ops: K[j] += A@H[i][:, P[i]]
        r = np.linalg.norm(K); H = K/r; logs.append(np.log(r))
    return np.exp(np.mean(logs[its//2:]))
if __name__ == "__main__":
    for q in [int(x) for x in sys.argv[1].split(',')]:
        t = time.time(); out = []
        for proj in (0, 1):
            for th in (0, 1):
                out.append((proj, th, [round(float(run(q, b, th, proj)), 4) for b in (0, .5, 1, 2, 5)]))
        for proj, th, v in out: print(f"q={q} V_{proj} theta={th}: growth of L_(delta+ib), b=0,.5,1,2,5:", v, flush=True)
        print(f"   {time.time()-t:.0f}s", flush=True)
