"""Random tests of Lemma 2.1, of (2.6) and of the inequality behind (2.14).

Series are dicts {(l,m): coefficient}; a coefficient is a C^1 function of v on a box, represented exactly in the Banach algebra
of 'jets' (sup|f|, sup|d_i f|) only through upper bounds - this would not test anything.  Therefore the coefficients are taken as
affine/trigonometric functions of v whose norms are computed on a fine grid for 1 or 2 parameters.  The sums over the monomials,
the weights W_k, g and the sup over k are computed literally from the definitions (2.2), (2.3)."""
import itertools, math, random
import numpy as np
from math import comb
s = 0.1
rng = np.random.default_rng(12345)
random.seed(12345)

class Setup:
    def __init__(self, L, npar=2, ngrid=41):
        self.L = L
        self.I = 10.0**(-rng.uniform(0, 6, L))
        self.p = 1+rng.uniform(0, 20, L)
        self.th = 2.0**(-rng.integers(3, 12))              # 2^{-m_n}
        self.tau = 2.0**(-rng.uniform(2, 20, L))
        self.g = np.maximum(1, self.th/self.tau)
        self.npar = npar
        b = np.minimum(self.tau[:npar], self.th)
        ax = [np.linspace(-b[i], b[i], ngrid) for i in range(npar)]
        self.v = np.meshgrid(*ax, indexing='ij')           # the box
    # a function is a tuple (values on the grid, list of derivative arrays)
    def const(self, c):
        z = np.zeros_like(self.v[0], dtype=complex)
        return (z+c, [z.copy() for _ in range(self.npar)])
    def rand(self, size):
        # a + b.v/th + c*sin(w.v/th)
        a, c = [(rng.normal()+1j*rng.normal())*size for _ in range(2)]
        b = [(rng.normal()+1j*rng.normal())*size for _ in range(self.npar)]
        w = rng.normal(size=self.npar)*2
        ph = sum(w[i]*self.v[i] for i in range(self.npar))/self.th
        val = a+sum(b[i]*self.v[i] for i in range(self.npar))/self.th+c*np.sin(ph)
        der = [b[i]/self.th+c*np.cos(ph)*w[i]/self.th for i in range(self.npar)]
        return (val, der)
    def mul(self, f, h):
        return (f[0]*h[0], [f[1][i]*h[0]+f[0]*h[1][i] for i in range(self.npar)])
    def add(self, f, h):
        return (f[0]+h[0], [f[1][i]+h[1][i] for i in range(self.npar)])
    def sc(self, a, f):
        return (a*f[0], [a*d for d in f[1]])
    def norm(self, f):
        return np.abs(f[0]).max()+self.th*sum(np.abs(d).max() for d in f[1])
    def W(self, k, supp):
        return max((self.I[k]/self.I[j])**(s/2) for j in set(supp) | {k})
    def G(self, l):
        S = [j for j in range(self.L) if l[j]]
        if not S: return 1.0
        return max(self.p[j] for j in S)*max(self.g[j] for j in S)
    def gg(self, l):
        S = [j for j in range(self.L) if l[j]]
        return max(self.g[j] for j in S) if S else 1.0
    def supp(self, l, m):
        return [j for j in range(self.L) if l[j] or m[j]]
    def ham(self, F, sigma):                                # (2.2)
        byl = {}
        for (l, m), f in F.items():
            byl.setdefault(l, []).append((m, self.norm(f)))
        tot = 0
        for l, lst in byl.items():
            best = 0
            for k in range(self.L):
                t = 0
                for m, nf in lst:
                    S = self.supp(l, m)
                    if k in S and nf > 0:
                        t += self.I[k]**(-s)*self.W(k, S)*nf**s*math.exp(s*sigma*(sum(map(abs, l))+sum(m)))
                best = max(best, t)
            tot += self.G(l)*best
        return tot
    def fam(self, w, sigma):                                # (2.3) with g_n(l) in place of p(l);  w = list of (site, series)
        byl = {}
        for idx, (k, F) in enumerate(w):
            for (l, m), f in F.items():
                byl.setdefault(l, {}).setdefault(idx, []).append((m, self.norm(f)))
        tot = 0
        for l, d in byl.items():
            best = 0
            for idx, lst in d.items():
                k = w[idx][0]
                t = sum(self.W(k, self.supp(l, m))*nf**s*math.exp(s*sigma*(sum(map(abs, l))+sum(m))) for m, nf in lst if nf > 0)
                best = max(best, t)
            tot += self.G(l)*best
        return tot

def multi(L, q):
    if L == 1:
        yield (q,); return
    for a in range(q+1):
        for r in multi(L-1, q-a):
            yield (a,)+r

def shift(st, F, c, rho):                                   # S f = rho^{-1} f(theta, c+rho y)
    out = {}
    for (l, m), f in F.items():
        for mm in itertools.product(*[range(a+1) for a in m]):
            h = f; co = rho**(sum(mm)-1)
            for j in range(st.L):
                co *= comb(m[j], mm[j])
                for _ in range(m[j]-mm[j]): h = st.mul(h, c[j])
            h = st.sc(co, h)
            key = (l, mm)
            out[key] = st.add(out[key], h) if key in out else h
    return out

def deg(F, lo, hi): return {k: f for k, f in F.items() if lo <= sum(k[1]) <= hi}

worst = [0]*4
for trial in range(400):
    L = random.choice([2, 3])
    st = Setup(L, ngrid=9)
    rho = 4.0**(-1/s)*2.0**(-rng.uniform(0, 6))             # rho^s <= 1/4
    kap = rho*2.0**(-rng.uniform(0, 10)*random.choice([0, 1]))
    sigma = rng.uniform(0, 1)
    c = []
    for j in range(L):
        f = st.rand(1.0); f = st.sc(kap*random.choice([1, 0.5, 0.01])/st.norm(f), f); c.append(f)
    F = {}
    dmax = random.choice([1, 2, 3, 4])
    for _ in range(random.randint(1, 8)):
        l = tuple(int(x) for x in rng.integers(-2, 3, L))
        q = random.randint(0, dmax)
        m = random.choice(list(multi(L, q)))
        F[(l, m)] = st.rand(10.0**(-rng.uniform(0, 12)))
    f1, f2 = deg(F, 0, 1), deg(F, 2, 99)
    if f1:
        a = st.ham(shift(st, f1, c, rho), sigma); b = 2*rho**(-s)*st.ham(f1, sigma)
        if b > 0: worst[0] = max(worst[0], a/b)
    if f2:
        S = shift(st, f2, c, rho)
        b = st.ham(f2, sigma)
        worst[1] = max(worst[1], st.ham(deg(S, 0, 1), sigma)/((2*kap**s+rho**(-s)*kap**(2*s))*b))
        worst[2] = max(worst[2], st.ham(deg(S, 2, 99), sigma)/(4*rho**s*b))
    w = [(random.randrange(L), {key: f for key, f in F.items()})]
    S = {k: st.sc(rho, f) for k, f in shift(st, F, c, rho).items()}
    worst[3] = max(worst[3], st.fam([(w[0][0], S)], sigma)/st.fam(w, sigma))
print("Lemma 2.1, largest quotient lhs/rhs (must be <= 1):", ["%.4f" % x for x in worst])

# --- (2.6): composition with T = (theta+a, y+b), to third order in (a,b) for monomials of small degree (exact expansion in b, Taylor in a)
cs = sum(math.gamma(q+1)**(-s) for q in range(1, 170))
def mulser(st, A, B):
    out = {}
    for (l, m), f in A.items():
        for (l2, m2), h in B.items():
            key = (tuple(x+y for x, y in zip(l, l2)), tuple(x+y for x, y in zip(m, m2)))
            p = st.mul(f, h)
            out[key] = st.add(out[key], p) if key in out else p
    return out
def addser(st, A, B, c=1.0):
    out = dict(A)
    for k, f in B.items():
        out[k] = st.add(out[k], st.sc(c, f)) if k in out else st.sc(c, f)
    return out
worst26 = 0
for trial in range(60):
    L = 2
    st = Setup(L, npar=1, ngrid=7)
    delta = rng.uniform(0.05, 1); sigma = rng.uniform(0, 1)
    def rs(size, nm, dm):
        F = {}
        for _ in range(nm):
            F[(tuple(int(x) for x in rng.integers(-1, 2, L)), random.choice(list(multi(L, random.randint(0, dm)))))] = st.rand(size*10.0**(-rng.uniform(0, 3)))
        return F
    a = [rs(1, 2, 1) for _ in range(L)]; b = [rs(1, 2, 1) for _ in range(L)]
    fam = [(k, a[k]) for k in range(L)]+[(k, b[k]) for k in range(L)]
    u0 = st.fam(fam, sigma)
    # scale so that c_s u = theta * s*delta/2
    u = 0.5*s*delta/cs*random.choice([1, 0.3])
    fac = (u/u0)**(1/s)
    a = [{k: st.sc(fac, f) for k, f in A.items()} for A in a]; b = [{k: st.sc(fac, f) for k, f in A.items()} for A in b]
    u = st.fam([(k, a[k]) for k in range(L)]+[(k, b[k]) for k in range(L)], sigma)
    w = [(random.randrange(L), rs(1, 3, 3)) for _ in range(2)]
    zero = (0,)*L
    diff = []
    for k, F in w:
        D = {}
        for (l, m), f in F.items():
            P = {(zero, zero): st.const(1.0)}
            for j in range(L):
                for _ in range(m[j]):
                    ej = tuple(int(i == j) for i in range(L))
                    P = mulser(st, P, addser(st, {(zero, ej): st.const(1.0)}, b[j]))
            la = {}
            for j in range(L):
                if l[j]: la = addser(st, la, a[j], 1j*l[j])
            E = {(zero, zero): st.const(1.0)}; T = dict(E)
            if la:
                for q in range(1, 3):
                    T = {kk: st.sc(1.0/q, ff) for kk, ff in mulser(st, T, la).items()}
                    E = addser(st, E, T)
            P = mulser(st, mulser(st, P, E), {(l, zero): f})
            P = addser(st, P, {(l, m): f}, -1.0)
            D = addser(st, D, P)
        diff.append((k, D))
    lhs = st.fam(diff, sigma); rhs = 2*cs*u/(s*delta)*st.fam(w, sigma+delta)
    worst26 = max(worst26, lhs/rhs)
print("(2.6)=(4.7), largest quotient (must be <= 1): %.4f" % worst26)

# --- (2.14): x_n(v) with 2^{-m_{n+1}} sum_i sup|d_i x_j| <= g_j/8 ;  |sum_l b_{j;l,0} e^{il.x}| in the norm <= |b|^{1/s} at sigma=1/2
worst214 = 0; worste = 0
for trial in range(2000):
    L = random.choice([2, 3, 4])
    st = Setup(L, npar=2, ngrid=15)
    x = []
    for j in range(L):
        f = st.rand(1.0); f = (f[0].real, [d.real for d in f[1]])
        dsum = st.th*sum(np.abs(d).max() for d in f[1])
        fac = st.g[j]/8/dsum*random.choice([1, 1, 0.3])
        x.append((f[0]*fac, [d*fac for d in f[1]]))
    b = {}
    for _ in range(random.randint(1, 6)):
        l = tuple(int(q) for q in rng.integers(-3, 4, L))
        b[(l, (0,)*L)] = st.rand(10.0**(-rng.uniform(0, 5)))
    val = st.const(0.0)
    for (l, m), f in b.items():
        ph = sum(l[j]*x[j][0] for j in range(L)); dp = [sum(l[j]*x[j][1][i] for j in range(L)) for i in range(2)]
        e = (np.exp(1j*ph), [1j*dp[i]*np.exp(1j*ph) for i in range(2)])
        worste = max(worste, st.norm(e)/(st.gg(l)*math.exp(sum(map(abs, l))/8)))
        val = st.add(val, st.mul(f, e))
    j = random.randrange(L)
    worst214 = max(worst214, st.norm(val)/st.fam([(j, b)], 0.5)**(1/s))
print("(2.14): ||e^{il.x}|| quotient %.4f, ||c_j|| quotient %.4e (must be <= 1)" % (worste, worst214))
