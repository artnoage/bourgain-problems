"""d=2, groups GA, GB of group2.py.  Lemma 3: sup over x_0 and over a family of polynomials of mu{x in B(x_0,2h): |F((x-x_0)/h)|<=eps}/h^delta for h=1,0.1,0.01.
Lemma 4: h^{-delta}|int chi e^{iR F((x-x_0)/h)} dmu| for F with |F|_inf=1, many of them functions of one variable or with a line/circle of critical points.
Evidence only (floating point, finitely many x_0 and F)."""
import numpy as np, sys, time
from group2 import GA, GB
rng = np.random.default_rng(5)

def ball_cells(G, x0, rad, tau):
    return G.cells(tau, keep=lambda z, D: abs(z-x0) < rad+D)

def norm1(c):                       # c: dict (i,j)->coefficient of v1^i v2^j ; normalised to |F|_inf=1
    m = max(abs(v) for v in c.values()); return {k: v/m for k, v in c.items()}
def ev(c, v):
    x, y = v.real, v.imag; s = 0
    for (i, j), a in c.items(): s = s+a*x**i*y**j
    return s
def mul(a, b):
    o = {}
    for (i, j), u in a.items():
        for (k, l), v in b.items(): o[(i+k, j+l)] = o.get((i+k, j+l), 0)+u*v
    return o
def lin(e, t):                      # <e,v>-t
    return {(1, 0): e.real, (0, 1): e.imag, (0, 0): -t}

def family(G, C, x0, h):
    """polynomials whose zero sets pass through limit points of B(x_0,h) (lines, products of lines, circles, powers)"""
    y, w = G.quad(C); z = (y*w).sum(1)/w.sum(1); v = (z-x0)/h; v = v[abs(v) < 1.5]; out = {}
    def line():
        for _ in range(100):
            a, b = v[rng.integers(len(v), size=2)]
            if abs(a-b) > 0.1: break
        e = 1j*(b-a)/abs(b-a); return lin(e, (a*np.conj(e)).real)
    L = [line() for _ in range(6)]
    out['line'] = L[0]; out['line^2'] = mul(L[1], L[1]); out['2 lines'] = mul(L[0], L[1]); out['3 lines'] = mul(out['2 lines'], L[2])
    out['line^4'] = mul(out['line^2'], out['line^2'])
    a = v[rng.integers(len(v))]; c = a+0.7*np.exp(2j*np.pi*rng.random()); circ = {(2, 0): 1., (0, 2): 1., (1, 0): -2*c.real, (0, 1): -2*c.imag, (0, 0): abs(c)**2-abs(a-c)**2}
    out['circle'] = circ; out['circle^2'] = mul(circ, circ)
    b = v[rng.integers(len(v))]; out['|v-a|^2'] = {(2, 0): 1., (0, 2): 1., (1, 0): -2*b.real, (0, 1): -2*b.imag, (0, 0): abs(b)**2}
    # one variable, Chebyshev-like: product of (<e,v>-t_j) for the four most populated strips in a direction
    e = L[3]; e0 = e[(1, 0)]+1j*e[(0, 1)]; t = (v*np.conj(e0)).real; H, ed = np.histogram(t, 60); js = np.argsort(-H)[:4]; p = {(0, 0): 1.}
    for j in js: p = mul(p, lin(e0, (ed[j]+ed[j+1])/2))
    out['1 var deg 4'] = p
    return {k: norm1(c) for k, c in out.items()}

def lemma3(G, name):
    eps = 2.0**-np.arange(1, 10); res = {}
    for h in (1.0, 0.1, 0.01):
        for it in range(10):
            x0 = G.limit_point(rng); C = ball_cells(G, x0, 2*h, 1.5e-3*h)
            y, w = G.quad(C); v = (y-x0)/h; inb = abs(v) <= 2
            for k, c in family(G, C, x0, h).items():
                F = abs(ev(c, v)); M = np.array([(w*(inb & (F <= e))).sum() for e in eps])/h**G.delta
                res[(k, h)] = np.maximum(res.get((k, h), 0), M)
    print(name, 'Lemma 3: max over 10 points x_0 of mu{..}/h^delta, eps=2^-1..2^-9; slope over the last 5')
    for k in sorted({a for a, _ in res}):
        for h in (1.0, 0.1, 0.01):
            M = res[(k, h)]; print('  %-12s h=%-5g' % (k, h), ' '.join('%.3f' % x for x in M), ' slope %.2f' % np.polyfit(np.log(eps[-5:]), np.log(np.maximum(M[-5:], 1e-12)), 1)[0])
    sys.stdout.flush()

def chi(v):                         # C^1, 1 for |v|<=1, 0 for |v|>=2, gradient <= 3/2 (here in units of 1/h)
    s = np.clip(abs(v)-1, 0, 1); return 1-3*s**2+2*s**3

def lemma4(G, name, Rs):
    res = {}
    for h in (1.0, 0.03):
        for it in range(4):
            x0 = G.limit_point(rng); fam = family(G, ball_cells(G, x0, 2*h, 5e-3*h), x0, h)
            fam['v1'] = {(1, 0): 1.}; fam['v1^2'] = {(2, 0): 1.}; fam['v1^8'] = {(8, 0): 2.0**-8}
            for R in Rs:
                C = ball_cells(G, x0, 2*h, h*min(0.05, 1.0/R)*1.0); acc = {k: 0 for k in fam}
                for i in range(0, len(C[0]), 20000):
                    y, w = G.quad(tuple(c[i:i+20000] for c in C)); v = (y-x0)/h; wc = w*chi(v)
                    for k, c in fam.items(): acc[k] = acc[k]+(wc*np.exp(1j*R*ev(c, v))).sum()
                for k in fam: res.setdefault((k, h), {}).setdefault(R, []).append(abs(acc[k])/h**G.delta)
    print(name, 'Lemma 4: max over 4 points x_0 of h^-delta |int chi e^{iRF}dmu|, R =', Rs)
    for k in sorted({a for a, _ in res}):
        for h in (1.0, 0.03):
            M = np.array([max(res[(k, h)][R]) for R in Rs]); print('  %-12s h=%-5g' % (k, h), ' '.join('%.4f' % x for x in M), ' slope %.2f' % np.polyfit(np.log(Rs[1:]), np.log(M[1:]), 1)[0])
    sys.stdout.flush()

if __name__ == '__main__':
    t = time.time()
    for G, name in ((GA, 'GA'), (GB, 'GB')):
        lemma3(G, name); print('time %.0f' % (time.time()-t), flush=True)
    for G, name in ((GB, 'GB'), (GA, 'GA')):
        lemma4(G, name, [1, 10, 100, 1000, 5000]); print('time %.0f' % (time.time()-t), flush=True)
