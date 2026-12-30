# Section 7: (P1), (P2), (7.1), (7.2), monotonicity zone and the measure bound of (P3), (7.4); also energies where the
# periodic operator (nu = u = 0) has a flat band at E (some b_j = E), and E = 0.
import numpy as np, sys, math
from geom import Shape, nb, CORN
rng = np.random.default_rng(3)

def profile(C):
    q = len(C)
    s = [np.sign(C[j]*C[(j+1) % q]) for j in range(q)]
    f = [0.5*sum((-1)**i*s[(j+i) % q] for i in range(q)) for j in range(q)]
    for j in range(q): assert abs(f[j]+f[(j+1) % q]-s[j]) < 1e-12 and abs(f[j]) <= q/2
    return np.array(s), np.array(f)

class Mod:
    def __init__(self, L, ks, E, C, nu):
        self.sh = Shape(L, ks); self.E, self.C, self.nu, self.q = E, np.array(C), nu, len(C)
        self.s, self.f = profile(C)
        self.V = [x for x in self.sh.Vo if x != (0, 0)]
        self.ix = {x: i for i, x in enumerate(self.V)}
        n = len(self.V); self.n = n
        self.A = np.zeros((n, n))
        for x in self.V:
            for y in nb(x):
                if y in self.ix: self.A[self.ix[x], self.ix[y]] = 1
        self.J = np.array([(x[0]+x[1]+1) % self.q for x in self.V])
    def ph(self, x, u):
        j = (x[0]+x[1]+1) % self.q
        return math.exp(-self.nu*max(abs(x[0]), abs(x[1])))*self.C[j]*math.exp(u*self.f[j])
    def v0(self, u): return np.array([self.E-sum(self.ph(y, u) for y in nb(x))/self.ph(x, u) for x in self.V])
    def mat(self, u): return self.A+np.diag(self.v0(u)-self.E)
    def energy(self, u, h):
        g = {x: h[i]/self.ph(x, u) for i, x in enumerate(self.V)}
        tot = 0; tot_signed = 0; seen = set()
        for x in self.V:
            for y in nb(x):
                b = frozenset((x, y))
                if b in seen: continue
                seen.add(b)
                w = self.ph(x, u)*self.ph(y, u)*(g[x]-g.get(y, 0.0))**2
                tot += abs(w); tot_signed += w
        return tot, tot_signed

def test(L, K, E, C, nu, name):
    m = Mod(L, {c: K for c in CORN}, E, C, nu)
    q = m.q
    b = [E-2*(C[(j+1) % q]+C[j-1])/C[j] for j in range(q)]
    m0 = Mod(L, {c: K for c in CORN}, E, C, 0.0)
    v00 = m0.v0(0.0)
    assert max(abs(v00[i]-b[m.J[i]]) for i in range(m.n)) < 1e-9
    k1, k2 = min(abs(np.array(C)))*math.exp(-q/2), max(abs(np.array(C)))*math.exp(q/2)
    c5 = (k1/k2)**2/10
    F = np.diag(m.f[m.J])
    maxslope = -np.inf; dev71 = dev72 = 0; minE = np.inf
    for u in np.linspace(-1, 1, 9):
        lam, U = np.linalg.eigh(m.mat(u))
        near = np.argsort(abs(lam))[:6]
        hh = 1e-5
        lp, lm = np.linalg.eigvalsh(m.mat(u+hh)), np.linalg.eigvalsh(m.mat(u-hh))
        dA = (np.diag(m.v0(u+hh))-np.diag(m.v0(u-hh)))/(2*hh)
        for k in near:
            h = U[:, k]
            Eh, Es = m.energy(u, h)
            dev71 = max(dev71, abs(Es+h@m.mat(u)@h))
            lpr = h@dA@h
            dev72 = max(dev72, abs(-Eh-2*lam[k]*(h@F@h)-lpr)/max(1, abs(lpr)))
            minE = min(minE, Eh)
            if abs(lam[k]) <= 0.02: maxslope = max(maxslope, lpr)
    # number of eigenvalues in a window crosses only downwards: count of negative eigenvalues is non-decreasing in u
    neg = [int((np.linalg.eigvalsh(m.mat(u)) < 0).sum()) for u in np.linspace(-1, 1, 41)]
    mono = all(neg[i+1] >= neg[i] for i in range(40))
    # measure of bad u
    us = np.linspace(-1, 1, 801); dlt = 1e-3
    bad = np.mean([np.abs(np.linalg.eigvalsh(m.mat(u))).min() <= dlt for u in us])*2
    print('%-26s L=%d n=%d: (7.1) dev %.1e, (7.2) rel dev %.1e, min E-form %.3g (c5 L^-3 = %.2g), max slope near 0: %.3g, #neg monotone %s (%d..%d), |bad u|(delta=1e-3) = %.3f'
          % (name, L, m.n, dev71, dev72, minE, c5/L**3, maxslope, mono, neg[0], neg[-1], bad))

def twoval(E, a, q):
    th = math.acos((E-a)/4)
    C = [math.cos(th*(j-q/2)) for j in range(q)]
    b = [E-2*(C[(j+1) % q]+C[j-1])/C[j] for j in range(q)]
    G = a-4*math.sin(th)*math.tan(q*th/2)
    assert max(abs(b[j]-a) for j in range(1, q)) < 1e-9 and abs(b[0]-G) < 1e-8*max(1, abs(G)), (b, a, G)
    return C, G

for (E, a, q) in [(0.0, 1.3, 3), (0.0, -2.2, 5), (1.7, 0.4, 7), (0.0, 0.9, 9)]:
    C, G = twoval(E, a, q)
    print('E %.2f a %.2f q %d: G_q(a) = %.4f' % (E, a, q, G))
    test(9, 4, E, C, 0.3, 'two-valued q=%d' % q)
    test(9, 4, E, C, 0.0, 'same, nu=0')
# flat band at E: b_1 = E needs C_2 + C_0 = 0: q = 3, C = (1, 1.3, -1)
test(9, 4, 0.0, [1.0, 1.3, -1.0], 0.0, 'flat band b_1=E, nu=0')
test(9, 4, 0.0, [1.0, 1.3, -1.0], 0.5, 'flat band b_1=E, nu=.5')
