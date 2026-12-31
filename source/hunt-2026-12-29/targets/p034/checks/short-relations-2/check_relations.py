"""(1) Theorem 4 (ii): exact expected number of relations (coefficient of z^0 of
prod(1+q z^m+q z^-m)) for p_n that is NOT monotone, against the bound of the proof.
(2) Lemma (a) and (c) for unions of quasi-independent sets of integers."""
import numpy as np, math, random
from scipy.special import iv as bes
rng = np.random.default_rng(31122026)
bad = 0; done = 0

def expected_relations(ms, qs):
    S = int(sum(ms)); a = np.zeros(2*S+1); a[S] = 1.0; w = 0
    for m, q in zip(ms, qs):
        b = a.copy(); lo, hi = S-w, S+w+1
        b[lo+m:hi+m] += q*a[lo:hi]; b[lo-m:hi-m] += q*a[lo:hi]
        a = b; w += m
    return 0.5*(a[S]-1.0)

worst = 0
for trial in range(120):
    beta = rng.choice([0.25, 0.5, 1.0]); 
    # block 1 after n1, block 2 after n2 (the numbers p_m for m<=n_1 matter only through P_{n_1})
    n1 = int(rng.integers(8, 40)); P1 = float(rng.uniform(2, max(2.001, math.log(n1)+.5)))
    B = 1.0 if rng.random() < .5 else float(rng.uniform(1, 3))
    C = max(1.0, P1/math.log(n1))
    def block(n, P, width):
        """positions after n, scattered, with p_m <= B n^-beta, total between P and P+1"""
        cap = min(1.0, B*n**(-beta)); pos = []; p = []; tot = 0; m = n
        while tot < P:
            m += int(rng.integers(1, width)); v = cap*float(rng.choice([1.0, 1.0, .3, .05]))
            pos.append(m); p.append(v); tot += v
        return pos, p, m
    pos1, p1, e1 = block(n1, P1, 3)
    n2 = max(e1, int(math.exp(P1+1))+1, 8); P2 = 2*P1 + float(rng.uniform(0, 1.0))
    C = max(C, P2/math.log(n2))
    pos2, p2, e2 = block(n2, P2, 3)
    if sum(pos1)+sum(pos2) > 60_000: continue
    done += 1
    for r in (1, 2, math.ceil(4*(C+2)/beta)):
        E = expected_relations(pos1+pos2, [x/r for x in p1+p2])
        bound = 0.0
        for n, p, Q in ((n1, p1, C*math.log(n1)+1), (n2, p2, math.log(n2)+C*math.log(n2)+1)):
            bound += sum(p)/r * B*n**(-beta)/r * 2*(math.exp(2*Q/r)-1)
        worst = max(worst, E/bound)
        if E > bound*(1+1e-9): bad += 1; print("VIOLATION (ii)", trial, r, E, bound)
print("Theorem 4 (ii):", done, "profiles, largest quotient expected number / bound:", round(worst, 4), flush=True)

# (2)
wa = wc = 0
for trial in range(60):
    s = int(rng.integers(2, 7)); t = int(rng.integers(1, 9))
    us = rng.choice([u for u in range(1, 60) if u % 3], size=t, replace=False)
    A = np.array(sorted({int(u)*3**k for u in us for k in range(s)}))
    assert len(A) == s*t                      # u prime to 3: the sets B_i are disjoint
    G = 2**15; x = np.arange(G)/G
    f = np.zeros(G)
    for a in A: f += np.cos(2*np.pi*((a*np.arange(G)) % G)/G)
    M = s*t
    for tau in (0.01/t, 0.1/t, 0.5/t, 1/t, 2/t):
        F = math.log(np.mean(np.exp(tau*f)))
        b = tau**2*M**2/(2*s)
        wa = max(wa, F/b)
        if F > b*(1+1e-9)+1e-12: bad += 1; print("VIOLATION (a)", s, t, tau, F, b)
print("Lemma (a): largest quotient F / (tau^2 M^2/(2s)):", round(wa, 4))
for trial in range(12):
    s = 3; t = int(rng.integers(1, 6)); us = rng.choice([1, 2, 4, 5, 7, 8, 10], size=t, replace=False)
    A = [int(u)*3**k for u in us for k in range(s)]; M = len(A); g = 1024
    y = np.arange(g)
    for beta in (0.2, 0.5, 1.0):
        L = np.zeros(g)                       # log E I^2 integrand depends on x-y only through |a(x)+a(y)|
        for a in A: L += np.log(bes(0, beta*np.abs(1+np.exp(2j*np.pi*((a*y) % g)/g))))
        EI2 = np.mean(np.exp(L)); F = math.log(np.mean(np.exp(beta**2/2*sum(np.cos(2*np.pi*((a*y) % g)/g) for a in A))))
        up = beta**2*M/2+F; lo = 2*M*math.log(bes(0, beta))
        wc = max(wc, math.log(EI2)/up)
        if math.log(EI2) > up*(1+1e-12) or lo < beta**2*M/2-beta**4*M/16-1e-12: bad += 1; print("VIOLATION (c)")
print("Lemma (c): largest quotient log E I^2 / bound:", round(wc, 4))
print("violations:", bad)
