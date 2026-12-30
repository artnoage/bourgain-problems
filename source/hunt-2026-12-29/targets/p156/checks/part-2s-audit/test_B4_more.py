"""More cases for test_B4 (same quantity sigma_d * rho_0^(-d/m); it must not tend to 0 as lambda -> infinity):
 (i)   m = 3 with a second parallel line of the same level, all three branches (two of them complex), rotation;
 (ii)  a_l = 2 (line 2x + y = 0, g has period 2 in Y), skew-shift and rotation;
 (iii) two lines of the same level that cross, base point close to the crossing point, skew-shift;
 (iv)  m = 2, chi = (0,1) and (1,0), sign of nu for which there is no real root.
Numerical evidence is not proof."""
from test_B4 import *
import test_B4


def run2(name, v, g, a, b, c, m, es, tau, o1, o2, lo, hi, k, Y0, eta, d, branches=(0,), nus=('0', '1', '-1', 'big', '-big')):
    print('---', name, ' k =', k, ' block [%d,%d]' % (lo, hi), ' d =', d)
    mon = [(i, j) for i in range(d+1) for j in range(d+1-i)]
    npt = 3*len(mon)
    for br in branches:
        for nutype in nus:
            out = []
            for lam in (mpf(10)**5, mpf(10)**7, mpf(10)**9):
                nu = {'0': mpf(0), '1': lam**-2, '-1': -lam**-2, 'big': lam**mpf('-1'), '-big': -lam**mpf('-1')}[nutype]
                rows = []; cplx = False
                X0 = (c - b*Y0)/a
                for t in range(npt):
                    y = Y0 + eta*cos(pi*(t+mpf(1)/2)/npt)
                    L, f, rho0 = curve(v, a, b, c, m, es, tau, o1, o2, lo, hi, k, lam, nu, y, g, br)
                    if fabs(L.imag) > fabs(L)*mpf(10)**(-6): cplx = True
                    X = (c - b*y)/a + L/a
                    rows.append([(y-Y0)**i*(X-X0)**j for i, j in mon])
                out.append(mp.nstr(smin(rows)/rho0**(mpf(d)/m), 3))
            print('   branch %d nu:%-4s %s ' % (br, nutype, 'complex' if cplx else 'real   '), '  '.join(out))


w1, w2 = gold, sqrt(2)-1
# (i) v = sin(L)(1-cos L)(2+cos x), L = 2 pi (x+y):  near x+y=0: (2 pi)^3/2 L^3 (2+cos 2 pi x)
v3 = lambda x, y: sin(2*pi*(x+y))*(1-cos(2*pi*(x+y)))*(2+cos(2*pi*x))
g3 = lambda Y: (2*pi)**3/2*(2+cos(2*pi*Y))
for d in (1, 2):
    run2('(i) m=3, rot', v3, g3, 1, 1, mpf(0), 3, mpf(0), 0, w1, w2, 0, 4, 2, mpf('0.2'), mpf('0.05'), d, (0, 1, 2))
# (ii) v = sin 2 pi (2x+y) (2 + cos 2 pi x), line 2x+y=0: dv = 2 pi L (2+cos(pi Y))
v4 = lambda x, y: sin(2*pi*(2*x+y))*(2+cos(2*pi*x))
g4 = lambda Y: 2*pi*(2+cos(pi*Y))
for d in (1, 2):
    run2('(ii) a=2, skew', v4, g4, 2, 1, mpf(0), 1, mpf(0), 1, mpf(0), gold, 0, 4, 2, mpf('0.23'), mpf('0.05'), d)
    run2('(ii) a=2, rot ', v4, g4, 2, 1, mpf(0), 1, mpf(0), 0, w1, w2, 0, 4, 4, mpf('0.23'), mpf('0.05'), d)
# (iii) v = sin 2 pi x sin 2 pi (x+2y), lines x=0 and x+2y=0 cross at (0,0); on x=0: g = 2 pi sin 4 pi Y
v5 = lambda x, y: sin(2*pi*x)*sin(2*pi*(x+2*y))
g5 = lambda Y: 2*pi*sin(4*pi*Y)
for Y0, eta in ((mpf('0.12'), mpf('0.05')), (mpf('0.03'), mpf('0.01'))):
    run2('(iii) crossing lines, skew, l={x=0}, Y0=%s' % mp.nstr(Y0, 3), v5, g5, 1, 0, mpf(0), 1, mpf(0), 1, mpf(0), gold, 0, 4, 2, Y0, eta, 1)
# (iv) m=2 at the ends of the block
v6 = lambda x, y: (1 - cos(2*pi*(x+y)))*(2 + cos(2*pi*x))
g6 = lambda Y: 2*pi**2*(2 + cos(2*pi*Y))
run2('(iv) m=2, chi=(1,0)', v6, g6, 1, 1, mpf(0), 2, mpf(0), 0, w1, w2, 0, 4, 0, mpf('0.2'), mpf('0.05'), 1, (0, 1))
run2('(iv) m=2, chi=(0,1)', v6, g6, 1, 1, mpf(0), 2, mpf(0), 0, w1, w2, 0, 4, 4, mpf('0.2'), mpf('0.05'), 1, (0, 1))
