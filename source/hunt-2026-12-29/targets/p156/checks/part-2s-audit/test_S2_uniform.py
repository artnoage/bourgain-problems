"""Lemma S2, direct test of "F is not identically 0, uniformly in the parameters" for v = cos 2 pi x + a cos 2 pi y, a = +-1.

For every line l_+-, chi in {(1,1),(1,0),(0,1)}, and (nu', mu') on the boundary max(|nu'|, mu') = 1 (both signs of nu',
mu' = 0 included) we compute the smallest singular value of the linear map

    P  ->  F(Y) = Pi(Y)^D P(Y - Y0, f(Y)),   deg P <= D,   Pi = h_1 h_{-1} g,

on a sample of one period.  Pi f is entire, so F is evaluated without division:
    Pi^D (Y-Y0)^i f^j = (Y-Y0)^i (Pi f)^j Pi^(D-j).
Columns are not renormalised (the coefficients of P are normalised as in Lemma S2).
Then the minimum over all parameters is printed.  Control: g replaced by a constant (first condition of (N2) violated),
and h_{-1} := -h_1 (last condition violated).
Numerical evidence is not proof.
"""
import numpy as np, itertools
tp = 2*np.pi

def data(a, sgn, model, om):
    c = 0.5 if a == 1 else 0.0
    v = lambda x, y: np.cos(tp*x) + a*np.cos(tp*y)
    x = lambda Y: c - sgn*Y            # line x + sgn*y = c
    if model == 'skew':
        w = om[0]
        T  = lambda x, y: (x + y, y + w)
        Ti = lambda x, y: (x - y + w, y - w)
    else:
        T  = lambda x, y: (x + om[0], y + om[1])
        Ti = lambda x, y: (x - om[0], y - om[1])
    h1  = lambda Y: v(*T(x(Y), Y))
    hm1 = lambda Y: v(*Ti(x(Y), Y))
    g   = lambda Y: -tp*np.sin(tp*x(Y))
    assert np.max(np.abs(v(x(np.linspace(0, 1, 50)), np.linspace(0, 1, 50)))) < 1e-12
    return h1, hm1, g

def smin(h1, hm1, g, chi, nu, mu, D, Y0=0.0, n=400):
    Y = Y0 + np.linspace(-0.5, 0.5, n)
    a, b, c = h1(Y), hm1(Y), g(Y)
    Pi  = a*b*c
    Pf  = nu*a*b + mu*(chi[0]*b + chi[1]*a)
    cols = [(Y - Y0)**i * Pf**j * Pi**(D - j) for i in range(D+1) for j in range(D+1-i)]
    M = np.array(cols).T/np.sqrt(n)
    return np.linalg.svd(M, compute_uv=False)[-1]

params = [(s, m) for m in (0, 1e-6, 1e-4, 1e-2, .03, .1, .2, .3, .5, .7, .9, 1) for s in (1, -1)] + \
         [(n, 1) for n in np.linspace(-1, 1, 41)]
gold = (np.sqrt(5)-1)/2
oms = {'skew': [(gold,), (np.sqrt(2)-1,), (0.1234567891,), (np.e-2.5,)],
       'rot':  [(np.sqrt(2)-1, np.sqrt(3)-1), (gold, np.sqrt(7)-2), (0.0917263, 0.3310293), (np.pi-3, np.e-2)]}
for D in (1, 2, 3):
    for model in ('skew', 'rot'):
        best = (9, None)
        for om in oms[model]:
            for a in (1, -1):
                for sgn in (1, -1):
                    h1, hm1, g = data(a, sgn, model, om)
                    for chi in ((1, 1), (1, 0), (0, 1)):
                        for nu, mu in params:
                            for Y0 in (0.0, 0.17, 0.41):
                                s = smin(h1, hm1, g, chi, nu, mu, D, Y0)
                                if s < best[0]: best = (s, (om, a, sgn, chi, nu, mu, Y0))
        print('D=%d %s: min singular value over all parameters = %.3e at %s' % (D, model, best[0], best[1]))
# controls
h1, hm1, g = data(1, 1, 'skew', (gold,))
const = lambda Y: 3.0 + 0*Y
print('control g const, mu\'=0    :', '%.1e' % smin(h1, hm1, const, (1, 1), 1, 0, 1))
print('control h_-1=-h_1, nu\'=0  :', '%.1e' % smin(h1, lambda Y: -h1(Y), g, (1, 1), 0, 1, 1))
print('control h_1 const=c, nu\'=-1/c, chi=(1,0):', '%.1e' % smin(const, hm1, g, (1, 0), -1/3., 1, 1))
