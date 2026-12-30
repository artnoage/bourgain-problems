"""Test 6: the transition estimate (Lemma 4.7 of [C] with the weights and energy classes of ADDENDUM-NLS-RAPID-DECAY.md, Section 3.4), Lemma 4.8 with Gamma_n = 1,
 on random finite series, computed directly from the definition (4.6) of [C] (norms are sums over classes of sup over rows k)."""
import numpy as np, math, collections
rng = np.random.default_rng(21)
s = 1e-3
def lse(x):
    m = max(x); return m+math.log(sum(math.exp(y-m) for y in x))
class Level:
    def __init__(self, n, J, b, h):
        self.n = n; self.J = J; self.b = b; self.h = h
    def cls(self, l):
        return (tuple(sorted((j, c) for j, c in l.items() if j <= self.J and c)), sum(c for j, c in l.items() if j > self.J), sum(j*j*c for j, c in l.items() if j > self.J))
    def logg(self, l):
        e = abs(sum(j*j*c for j, c in l.items()))
        return s*self.b*(self.h(math.sqrt(e)) if e else 0.0)+s*2.0**(-self.n-6)*e
    def norm(self, E, sig, I):
        """E: list of (l,m,|coef|).  returns log-safe float of || [[E]]_sigma ||_g"""
        cl = collections.defaultdict(list)
        for (l, m, co) in E: cl[self.cls(l)].append((l, m, co))
        tot = []
        for c, L in cl.items():
            rows = collections.defaultdict(list)
            for (l, m, co) in L:
                d = collections.Counter()
                for j, x in l.items(): d[j] += abs(x)
                for j, x in m.items(): d[j] += 2*x
                supp = [j for j in d if d[j]]
                lw = sum(s*d[j]*(sig+self.b*self.h(j)) for j in supp)
                mn = min(I[j] for j in supp)
                for k in supp:
                    W = max(1.0, (I[k]/mn))**(s/2)
                    rows[k].append(math.log(W)+s*math.log(co)+lw-2*s*self.b*self.h(k)-s*math.log(I[k]))
            tot.append(self.logg(L[0][0])+max(lse(r) for r in rows.values()))
        return lse(tot)
    def normo(self, E, sig, I):
        rows = collections.defaultdict(list)
        for (l, m, co) in E:
            d = collections.Counter()
            for j, x in l.items(): d[j] += abs(x)
            for j, x in m.items(): d[j] += 2*x
            supp = [j for j in d if d[j]]; mn = min(I[j] for j in supp); mu = sum(d.values())
            for k in supp: rows[k].append(s/2*math.log(max(1.0, I[k]/mn))+s*math.log(co)+s*sig*mu-s*math.log(I[k]))
        return max(lse(r) for r in rows.values())
def rand_mono(N, J, a, cl_low):
    """monomial with a_n = a, |m|<=1"""
    l = collections.Counter(); m = collections.Counter(); r = a
    if r >= 2 and rng.uniform() < .2: m[int(rng.integers(J+1, N+1))] += 1; r -= 2
    for _ in range(r): l[int(rng.integers(J+1, N+1))] += int(rng.choice([-1, 1]))
    for j, c in cl_low: l[j] += c
    l = collections.Counter({j: c for j, c in l.items() if c})
    return l, m
def an(l, m, J): return sum(abs(c) for j, c in l.items() if j > J)+2*sum(c for j, c in m.items() if j > J)
for name, h, eta, J, J2, mn, N in [("G theta=1.5", lambda x: x**1.5, 2-2**.75, 3, 12, 1000.0, 25), ("G theta=1.9", lambda x: x**1.9, 2-2**.95, 4, 14, 1000.0, 25), ("L sigma=1.5", lambda x: math.log(math.exp(3)+x)**1.5, .75, 3, 15, 1000.0, 25)]:
    n = 0
    dn = math.log(2)/(5*s*eta)*mn/h(J); b1 = 0.3*dn; b0 = b1+dn
    L0 = Level(n, J, b0, h); L1 = Level(n+1, J2, b1, h)
    sig1 = 0.9; dl = 2.0**(-n-13)
    res = {}
    for a in [0, 1, 2, 3, 4, 5]:
        worst = -np.inf; w48 = -np.inf
        for rep in range(60):
            I = np.concatenate([[0], np.exp(-rng.uniform(0, 3)*np.arange(1, N+1)**rng.uniform(.2, 1.5))])
            E = []
            lows = [[(int(j), int(c)) for j, c in zip(rng.integers(1, J+1, 2), rng.choice([-1, 1], 2))] for _ in range(3)]+[[]]
            for q in range(rng.integers(1, 60)):
                l, m = rand_mono(N, J, a, lows[rng.integers(0, 4)])
                if an(l, m, J) != a or (not l and not m): continue
                E.append((l, m, 10.0**rng.uniform(-3000, 0) if rng.uniform() < .5 else 1.0) if False else (l, m, math.exp(-rng.uniform(0, 300))))
            if not E: continue
            for sgpp in [sig1+3*dl, sig1+4*dl]:
                r = L1.norm(E, sig1, I)-L0.norm(E, sgpp, I)
                worst = max(worst, r)
            w48 = max(w48, L0.normo(E, sig1, I)-L0.norm(E, sig1, I))
        bound = math.log(J2+1) if a <= 2 else a*math.log(3*J2)-(a-2)*mn/5*math.log(2)
        res[a] = (worst, bound, w48)
    print(name, "b_n=%.3g" % b0)
    for a, (w, b, w4) in res.items(): print(f"   a={a}: max log(ratio of the norms) {w:.3f} <= log(bound) {b:.3f}: {w <= b};   Lemma 4.8: max log(ratio) {w4:.4f} <= 0: {w4 <= 1e-9}")
