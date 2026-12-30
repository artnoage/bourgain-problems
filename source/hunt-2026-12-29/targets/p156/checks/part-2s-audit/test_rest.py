"""T2 (function G), T3 (roots of unity, kappa_Q), T4 (Lemma S2, linear independence), T6 (S.3), T7 (visits), T9 (loss in Lemma 13S)."""
import numpy as np, sympy as sp, random, math
from fractions import Fraction as F
rng = np.random.default_rng(3)
pi = np.pi

print('--- T2: G is a trigonometric polynomial with frequencies in (1/2)Z^2')


def fourier_half(G, n=48):
    t = np.arange(n)*2.0/n + 0.0137          # period 2 grid, shifted away from the zero lines
    X, Y = np.meshgrid(t, t + 0.0071, indexing='ij')
    c = np.fft.fft2(G(X, Y))/n**2
    idx = np.fft.fftfreq(n, 1.0/n).astype(int)
    big = [(idx[i]/2, idx[j]/2, abs(c[i, j])) for i in range(n) for j in range(n) if abs(c[i, j]) > 1e-9]
    return big, np.abs(c).max()


def s(L):
    return np.sin(pi*L)


examples = {
 'cos+cos, e*=0': (lambda x, y: np.cos(2*pi*x)+np.cos(2*pi*y), [(lambda x, y: x+y-.5, 1), (lambda x, y: x-y-.5, 1)]),
 'cos-cos, e*=0': (lambda x, y: np.cos(2*pi*x)-np.cos(2*pi*y), [(lambda x, y: x+y, 1), (lambda x, y: x-y, 1)]),
 'one line, odd order': (lambda x, y: np.sin(2*pi*x)+(1-np.cos(2*pi*x))*np.cos(2*pi*y), [(lambda x, y: x, 1)]),
 'm=2': (lambda x, y: (1-np.cos(2*pi*(x+y)))*(2+np.cos(2*pi*x)), [(lambda x, y: x+y, 2)]),
 'm=3, two parallel lines': (lambda x, y: np.sin(2*pi*x)**3*(2+np.cos(2*pi*y)), [(lambda x, y: x, 3), (lambda x, y: x-.5, 3)]),
 'crossing lines, different m': (lambda x, y: (1-np.cos(2*pi*x))*np.sin(2*pi*(x+2*y))*(3+np.cos(2*pi*y)+np.sin(2*pi*x)), [(lambda x, y: x, 2), (lambda x, y: x+2*y, 1), (lambda x, y: x+2*y-.5, 1)]),
}
for name, (v, lines) in examples.items():
    def G(x, y):
        r = v(x, y)
        for L, m in lines:
            r = r/s(L(x, y))**m
        return r
    big, mx = fourier_half(G)
    print('  %-30s number of frequencies %3d, max |freq| = %s, half-integers occur: %s' % (name, len(big), max(max(abs(a), abs(b)) for a, b, _ in big), any((2*a) % 2 or (2*b) % 2 for a, b, _ in big)))

print('--- T3: product over roots of unity; lower bound for kappa_Q')
Y, Lp, W = sp.symbols('Y L W')
ok = True
for m in (1, 2, 3, 4):
    for d in (1, 2, 3):
        Q = sum(random.randint(-3, 3)*Y**i*Lp**j for i in range(d+1) for j in range(d+1-i)) + Lp**d
        R = sp.expand(sp.resultant(sp.expand(Q), Lp**m - W, Lp))
        P = sp.Poly(R, Y, W)
        degW = P.degree(W)
        tot = max(i + m*j for (i, j), c in P.terms())
        deg = max(i + j for (i, j), c in P.terms())
        num = {Y: 0.3+0.2j, Lp: 0.7-0.4j}
        prod = 1
        for k in range(m):
            prod *= complex(Q.subs({Y: num[Y], Lp: num[Lp]*np.exp(2j*pi*k/m)}))
        val = complex(R.subs({Y: num[Y], W: num[Lp]**m}))
        ok &= abs(abs(prod)-abs(val)) < 1e-8*max(1, abs(val)) and degW <= d and tot <= d*m and deg <= d*m
print('  product = +-Res_L(Q(Y,L), L^m - W), deg <= dm, deg_W <= d :', ok)
worst = 1e9
for _ in range(4000):
    d = rng.integers(1, 5); m = rng.integers(1, 4); rho = 10.0**(-rng.uniform(0, 9)); a = rng.integers(1, 4); b = rng.integers(-3, 4); L0 = rng.uniform(-1, 1)
    # random Q~ with max coeff kappa=1 -> coefficients of Q'(eta,xi) = Q~(eta, rho^{-1/m}(a xi + b eta + L0)); test ||Q'|| <= C rho^{-d/m}
    mon = [(i, j) for i in range(d+1) for j in range(d+1-i)]
    c = rng.normal(size=len(mon)) + 1j*rng.normal(size=len(mon)); c /= abs(c).max()
    co = {}
    for (i, j), cc in zip(mon, c):
        for p in range(j+1):
            for q in range(j-p+1):
                r = j-p-q
                t = math.factorial(j)/(math.factorial(p)*math.factorial(q)*math.factorial(r))*a**p*b**q*L0**r*rho**(-j/m)
                co[(i+q, p)] = co.get((i+q, p), 0) + cc*t
    nrm = max(abs(t) for t in co.values())
    worst = min(worst, rho**(-d/m)*1.0/nrm)
print('  min of kappa_Q*rho^{-d/m}/||Q\'|| over random Q (4000 samples): %.3g  (must stay away from 0; constant depends on d,a,b)' % worst)

print('--- T4: Lemma S2 for cos2pix + a cos2piy, a=+-1: linear independence of h1 h-1, chi+ h-1 + chi- h1, g h1 h-1')
gold = (5**.5-1)/2
ys = np.linspace(0, 1, 400, endpoint=False)


def minsv(cols):
    A = np.array(cols).T
    A = A/np.sqrt((A**2).mean(axis=0))
    return np.linalg.svd(A/np.sqrt(len(ys)), compute_uv=False)[-1]


for a in (1, -1):
    c = .5 if a == 1 else 0.
    v = lambda x, y: np.cos(2*pi*x)+a*np.cos(2*pi*y)
    for sg in (1, -1):
        px, py = c - sg*ys, ys
        g = -2*pi*np.sin(2*pi*px)
        for mod in ('skew', 'rot'):
            res = []
            for om in (gold, 2**.5-1, math.e-2, 0.110001):
                if mod == 'skew':
                    h1 = v(px+py, py+om); hm = v(px-py+om, py-om)
                else:
                    h1 = v(px+om, py+3**.5-1); hm = v(px-om, py-3**.5+1)
                res.append(min(minsv([h1*hm, cp*hm+cm*h1, g*h1*hm]) for cp, cm in ((1, 1), (1, 0), (0, 1))))
            print('  a=%2d line x%+dy=c  %-4s  smallest normalized singular value:' % (a, sg, mod), ' '.join('%.3g' % r for r in res))

print('--- T6: S.3(b)')
bad = 0
for _ in range(2000):
    # random element of SL2(Z)
    M = sp.eye(2)
    A = [[1, 0], [0, 1]]
    for _k in range(5):
        k = random.randint(-3, 3)
        B = [[1, k], [0, 1]] if random.random() < .5 else [[1, 0], [k, 1]]
        A = [[sum(A[i][l]*B[l][j] for l in range(2)) for j in range(2)] for i in range(2)]
    m11, m12, m21, m22 = A[0][0], A[0][1], A[1][0], A[1][1]
    x0, y0, x = [F(random.randint(-50, 50), 7) for _k in range(3)]
    xp0, yp0 = m11*x0+m12*y0, m21*x0+m22*y0
    xp, yp = m11*x+m12*y0, m21*x+m22*y0
    mx = max(abs(m11), abs(m21))
    Q = lambda yy, xx: F(m11*yy-m21*xx-y0)/mx
    nrm = max(abs(Q(yp0, xp0)), F(abs(m11), mx), F(abs(m21), mx))
    if Q(yp, xp) != 0 or nrm != 1 or yp != yp0+m21*(x-x0) or m11*m22-m12*m21 != 1:
        bad += 1
print('  failures:', bad)

print('--- T7: visits to a neighbourhood of a line (threshold N^-2)')
for tau, o1, o2 in ((1, 0., gold), (-2, .3, 2**.5-1), (0, gold, 2**.5-1)):
    mx = 0
    N = 400
    j = np.arange(N+1)
    for _ in range(4000):
        a, b = rng.integers(1, 4), rng.integers(-3, 4); cc = rng.uniform()
        j1, j2 = sorted(rng.choice(N+1, 2, replace=False))
        # force two visits (skew-shift) resp. one visit (rotation)
        y = rng.uniform(); x = rng.uniform()
        if tau:
            f = lambda k, yy: a*(tau*k*yy+k*o1+tau*k*(k-1)/2*o2)+b*(yy+k*o2)
            d0 = f(j2, 0)-f(j1, 0); y = (round(d0 + rng.integers(-5, 5)) - d0)/(a*tau*(j2-j1))
            x = (cc-f(j1, y))/a
        th = a*(x+tau*j*y+j*o1+tau*j*(j-1)/2*o2)+b*(y+j*o2)-cc
        mx = max(mx, int((np.abs(th-np.round(th)) < N**-2.).sum()))
    print('  tau=%2d: maximal number of visits found: %d' % (tau, mx))

print('--- T9: loss in Lemma 13S for cos+cos, Q = (x-1/2)^2 - y^2 - e/(2 pi^2): measure of {|v-e|<=delta} on Q=0, |y|<=0.05')
yy = np.linspace(-.05, .05, 400001)
for e in (1e-2, 1e-3, 1e-4):
    xx = .5+np.sqrt(yy**2+e/(2*pi**2))
    val = np.abs(np.cos(2*pi*xx)+np.cos(2*pi*yy)-e)
    out = []
    for dl in (1e-6, 1e-7, 1e-8):
        ms = (val <= dl).mean()*.1
        out.append('%.3g (predicted scale (delta/e)^(1/2) = %.3g)' % (ms, (dl/e)**.5))
    print('  e=%g:' % e, '; '.join(out))
