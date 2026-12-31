"""Lemma 4 in an example (d=2, no proof): |int e^{iP} dmu| for polynomials P with large coefficients R, for a group with
limit set on a line (alpha=0; no decay for P=R x_2), for 'line + one disc' (alpha <= delta-delta_1 = 0.16: slow decay for P=R x_2),
and for a generic group.  Maximum over a window [R,1.3R]."""
import numpy as np, re
src = open('examples_d2.py').read(); exec(src[:src.index("line = [")].replace('"""d=2', 'r"""d=2'))
line = [((-1.5, 0.), .6), ((-.3, 0.), .5), ((.75, 0.), .45), ((1.7, 0.), .4)]
sets = {'line': line, 'line+disc': line+[((.3, 1.), .45)], 'generic': [((1., 0.), .55), ((-.5, .87), .55), ((-.5, -.87), .55), ((.1, .05), .3), ((1.2, 1.1), .5)]}
polys = {'R x_2': lambda x: x[:, 1], 'R x_1': lambda x: x[:, 0], 'R(|x|^2-1)': lambda x: x[:, 0]**2+x[:, 1]**2-1, 'R x_1 x_2': lambda x: x[:, 0]*x[:, 1], 'R x_2(x_2-1)': lambda x: x[:, 1]*(x[:, 1]-1)}
for name, G in sets.items():
    A, R2 = setup(G); d, x, m = ps(A, R2, 8)
    print(name, 'delta=%.3f' % d)
    for pn, f in polys.items():
        v = f(x); out = []
        for R in (10., 100., 1000., 10000.):
            out.append(max(abs(np.sum(m*np.exp(1j*r*v))) for r in np.linspace(R, 1.3*R, 25)))
        print('   %-13s' % pn, ' '.join('%.3f' % o for o in out))
