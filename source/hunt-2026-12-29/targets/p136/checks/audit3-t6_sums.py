"""Numerical sanity test of (2.1)-(2.4), of the vector field bound in Lemma 3.1(b) (constant families) and of (10.1), (10.2)
for j = 3 (with r = 3 instead of 33), random and concentrated sequences."""
import numpy as np, itertools, math
rng = np.random.default_rng(1)
G = 7; idx = np.arange(-G, G+1); D = len(idx); w = np.sqrt(1.0+idx**2)
def H1(a): return math.sqrt((w**2*a**2).sum())
worst = {k: 0 for k in ['2.1a', '2.1b', '2.2', '2.3', '2.4']}
for trial in range(300):
    typ = rng.integers(3)
    a = rng.random(D)
    if typ == 1: a = a/w**2
    if typ == 2: a = a*(rng.random(D) < 0.3)
    if a.sum() == 0: continue
    n1 = H1(a)
    worst['2.1a'] = max(worst['2.1a'], a.sum()/(2*n1))
    for j in (2, 3):
        # convolution of 2j-1 sequences, j-1 (or j) reflected
        conv = np.array([1.0]); off = 0
        for i in range(2*j-1):
            conv = np.convolve(conv, a if i % 2 == 0 else a[::-1]); off += G
        l = np.arange(-off, off+1); wl = np.sqrt(1.0+l**2)
        nc = math.sqrt((wl**2*conv**2).sum())
        p = 2*j-1
        worst['2.1b'] = max(worst['2.1b'], nc/(p*2**(p-1)*n1**p))
        worst['2.3'] = max(worst['2.3'], nc/((2*j-1)*(2*n1)**(2*j-2)*n1))
        full = np.convolve(conv, a[::-1]); mid = len(full)//2
        worst['2.2'] = max(worst['2.2'], full[mid]/(2*n1)**(2*j))
        # (2.4): 2j * sum_l <l>^2 a_l conv(l)
        c = conv[off-G:off+G+1]
        worst['2.4'] = max(worst['2.4'], 2*j*(w**2*a*c).sum()/(4*j*j*(2*n1)**(2*j)))
print("ratios lhs/rhs (must be <= 1):", {k: round(v, 4) for k, v in worst.items()})

# (10.1)
bad = 0
for trial in range(2000):
    a = rng.random(D)/w**rng.integers(0, 3); x = 10**rng.uniform(-1, math.log10(G))
    m = np.abs(idx) >= x
    if a[m].sum() > 2*x**-0.5*math.sqrt((w[m]**2*a[m]**2).sum())*(1+1e-12): bad += 1
print("(10.1) violations:", bad)

# (10.2) with j=3, r=3: ratio of the full sum over high resonant sextuples to the right hand side without C
def ratio(N, L, a, r=3):
    ix = np.arange(-L, L+1); W = np.sqrt(1.0+ix**2)
    T = lambda x: (W[np.abs(ix) >= x]**2*a[np.abs(ix) >= x]**2).sum()
    # dictionary (sum, sumsq) -> list of unordered triples
    from collections import defaultdict
    dd = defaultdict(list)
    supp = [i for i in range(-L, L+1) if a[i+L] > 0]
    for t in itertools.combinations_with_replacement(supp, 3):
        dd[(sum(t), sum(x*x for x in t))].append(t)
    S = 0.0
    from math import factorial
    def mult(t):
        c = {}
        for x in t: c[x] = c.get(x, 0)+1
        m = 6
        for v in c.values(): m //= factorial(v)
        return m
    for lst in dd.values():
        if len(lst) < 2: continue
        for s in lst:
            for t in lst:
                if s == t: continue
                k = {}
                for x in s: k[x] = k.get(x, 0)+1
                for x in t: k[x] = k.get(x, 0)-1
                if any(v != 0 and abs(x) > N for x, v in k.items()):
                    p = mult(s)*mult(t)*sum(abs(v) for v in k.values())
                    for x in s+t: p *= a[x+L]
                    S += p
    rhs = N**-1.25*T(N/(2*r))*math.sqrt(T(math.sqrt(N)/r))
    return S/rhs
for N in (4, 8, 12, 16, 20, 24):
    L = N+4
    ix = np.arange(-L, L+1); W = np.sqrt(1.0+ix**2)
    out = []
    for typ in range(3):
        if typ == 0: a = 1/W**1.6
        if typ == 1: a = rng.random(2*L+1)/W**1.5
        if typ == 2:
            a = 1/W**2; q = int(round(math.sqrt(N)))
            a[(np.abs(ix) >= N)] = 1/W[(np.abs(ix) >= N)]; a[(np.abs(np.abs(ix)-q) <= 1)] = 1/W[(np.abs(np.abs(ix)-q) <= 1)]
        a = a/math.sqrt((W**2*a**2).sum())
        out.append(ratio(N, L, a))
    print("(10.2) N=%d: sum/rhs = %s" % (N, ["%.4f" % o for o in out]))
