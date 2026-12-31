"""One gap, more quadrature nodes on the band; Stokes coefficients from testE_onegap.py: omega = k^3 - 6 I + (9/2) I^2/k^3 - (21/2) I^3/k^6 + O(I^4)"""
import testB_curve as T, mpmath as mpm
from mpmath import mp, mpf, pi
mp.dps = 40
orig = T.Curve.band_int
T.Curve.band_int = lambda self, c, lo, hi, nq=600: orig(self, c, lo, hi, nq)
for n, I in ((1,'0.01'),(1,'0.03'),(1,'0.1'),(1,'0.3'),(2,'1.5'),(3,'0.7')):
    I = mpf(I); cu, x, err = T.solve_curve([n],[I]); e = cu.band_values(cu.Q)[0]; k = 2*pi*n
    s = 4*pi*n*(3*cu.lam0+cu.al[0]**2+cu.be[0]**2)
    st = k**3-6*I+mpf(9)/2*I**2/k**3-mpf(21)/2*I**3/k**6
    print("n=%d I=%s  8e_n = %s   8e_n - cnoidal speed formula = %.1e   (8e_n - Stokes)/(I^4/k^9) = %s" % (n, mpm.nstr(I,3), mpm.nstr(8*e,18), float(8*e-s), mpm.nstr((8*e-st)*k**9/I**4, 8)))
