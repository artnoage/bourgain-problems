"""Random tests: (3.5), (3.7), Lemma 8(b), g_{n'} and the inequality W_{n+1}(m';xi) <= theta W_n(m';xi) of class II, (W1)-(W3) for (4.2)."""
import math, random
random.seed(5)
INF = float("inf")
def lr(j, N, L, M): return -M/2*math.log(j) + (0 if N == INF else L*max(0, math.log(j/N)))     # log rho
def W(mp, xi, n, Ns, L, M):      # log W_n(m';xi) = sup over n'>=n (incl. inf), t in {0,3}
    best = -INF
    for N in Ns[n:]+[INF]:
        for t in (0, 3):
            f = lambda j: t*math.log(j)+lr(j, N, L, M)
            best = max(best, sum(f(j) for j in mp)-f(xi))
    return best
viol = 0; cnt = 0; tight = -INF
for trial in range(30000):
    L = random.uniform(5, 40); M = 2*L+20+random.uniform(0, 10)
    lg = sorted(random.uniform(0, 12) for _ in range(5))
    Ns = [math.exp(x) for x in lg]                     # N_0<N_1<...
    n = random.randrange(0, 4)
    d = random.randint(3, 9)                           # |m|
    dp = max(d, random.randint(3, 40))                 # d' >= |m|
    Nst = 4*math.sqrt(dp)*Ns[n+1]
    nu3 = Nst*math.exp(random.expovariate(1.0))
    nu2 = nu3*math.exp(random.expovariate(.7)); nu1 = nu2*random.uniform(1, 2*math.sqrt(dp))
    rest = [random.choice([1.0, math.exp(random.uniform(0, math.log(nu3)))]) for _ in range(d-3)]
    m = [nu1, nu2, nu3]+rest
    i = random.randrange(d) if random.random() < .5 else 0
    xi = m[i]; mp = m[:i]+m[i+1:]
    logth = L*(math.log(Ns[n])-math.log(Ns[n+1]))
    diff = W(mp, xi, n+1, Ns, L, M)-W(mp, xi, n, Ns, L, M)-logth
    cnt += 1; tight = max(tight, diff); viol += diff > 1e-9
    # O-part
    k = random.randrange(d-1); mo = mp[:k]+mp[k+1:]
    do = sum(lr(j, Ns[n+1], L, M)-lr(j, Ns[n], L, M) for j in mo)-logth
    viol += do > 1e-9
    # (W3): I_j W(m;xi) <= W(m+pair_j;xi), I_j = j^{-M}
    j = math.exp(random.uniform(0, 12))
    viol += (-M*math.log(j)+W(mp, xi, n, Ns, L, M) > W(mp+[j, j], xi, n, Ns, L, M)+1e-9)
print("class II / (W3): tests", cnt, "violations", viol, " max of log(W_{n+1}/(theta W_n)) =", tight)

# (3.5), (3.7), Lemma 8(b)
v35 = v37 = v8 = n35 = n8 = 0
def zsum(a, N=200000): return sum(k**-a for k in range(1, N)) + N**(1-a)/(a-1)
CC = {s: (5/4)**s*(2*zsum(2*s/(1-s), 2000))**(1-s) for s in (.4, .6)}
for trial in range(60000):
    # lh monomials
    k = random.choice([3, 5, 7]); lo = [random.randint(1, random.choice([2, 5, 30])) for _ in range(k)]
    s2 = sum(x*x for x in lo); hi = math.isqrt(4*s2)+1+random.randint(0, 3)
    if hi*hi > 4*s2:
        m = [hi]+lo; sg = [1]*((k+1)//2)+[-1]*((k+1)//2); random.shuffle(sg)
        om = [x*x+random.choice([-.25, .25]) for x in m]
        om = {x: x*x+random.uniform(-.25, .25) for x in m}
        val = abs(sum(s*om[x] for s, x in zip(sg, m))); n35 += 1
        v35 += (val < 7/16*hi*hi-1e-9) + (len(m) > 1.25*hi*hi)
        from collections import Counter
        c = Counter(zip(m[1:], sg[1:]))
        for s in (.4, .6):
            C = CC[s]
            v37 += sum(x**s for x in c.values()) > C*hi**(2*s)
    # Lemma 8(b): random resonant-ish monomials
    d = random.choice([4, 6, 8]);
    lab = [random.randint(1, 6) for _ in range(d-2)]
    sg = [random.choice([1, -1]) for _ in range(d-2)]
    # two high labels
    x = random.randint(1, 60); y = random.randint(1, 60)
    m = [(x, 1), (y, -1)]+list(zip(lab, sg)) if random.random() < .7 else [(x, 1), (y, 1)]+list(zip(lab, sg))
    if sum(s for _, s in m) != 0: continue
    om = {j: j*j+random.uniform(-.25, .25) for j, _ in m}
    ell = {}
    for j, s in m: ell[j] = ell.get(j, 0)+s
    ell = {j: e for j, e in ell.items() if e}
    if not ell: continue
    l1 = sum(abs(e) for e in ell.values())
    if abs(sum(e*om[j] for j, e in ell.items())) > .25: continue
    dfr = max(2, l1, d-2); nu = sorted((j for j, _ in m), reverse=True); n8 += 1
    v8 += nu[0] > 2*math.sqrt(dfr+2)*nu[1] + 1e-9
    v8 += max(ell) > 2*dfr*max(1, nu[2])**2
print("(3.5) tests", n35, "viol", v35, "| (3.7) viol", v37, "| Lemma 8(b) resonant samples", n8, "viol", v8)

# Lemma 8(a): omega = v + small nonlinear map with Lip 1/4 in the sup norm
import numpy as np
rng = np.random.default_rng(2); worst = 0
for trial in range(80):
    k = rng.integers(1, 6); Q = rng.uniform(.01, 1, k)*rng.choice([1, .1], k)
    ell = rng.integers(-4, 5, k); ell[ell == 0] = 1
    V = (rng.random((50000, k))-.5)*Q
    A = rng.normal(size=(k, k)); A = A/np.abs(A).sum(1, keepdims=True)*.25
    freq = rng.uniform(1, 40)
    om = V + np.sin(freq*(V@A.T)*1.0)/freq + rng.normal(size=k)*Q*.3
    S = np.abs(om@ell); u = float(np.quantile(S, rng.uniform(.001, .05)))
    pr = (S <= u).mean(); worst = max(worst, pr/(3*u/ Q.min()))
print("Lemma 8(a): max of P/(3u max|Q_j|^-1) =", worst)
