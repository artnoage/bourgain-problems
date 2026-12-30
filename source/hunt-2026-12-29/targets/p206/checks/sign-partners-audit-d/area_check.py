"""Area balance for the first state (Lemma 6.1, toy parameters p, P=81), p206-audit-d.
Exactly disjoint spectra imply int Q~ dH~ = 0.  The kink contributes int Q_K dH_K = (1/2) int_0^{pi/2} cos^2 b db = pi/8.
So the small, fast part must contribute int x~ dy~ = -pi/8 although |x~|,|y~| are of size p^{-1/2}.
This is the quantity which makes BV / H^{1/2} solutions impossible; it is a sharp test that the construction does what it must do."""
import sys, os
import numpy as np
here = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(here, 'toy_first_state.py')).read().split("# (3) Lemma 3.4")[0]
for p_ in (sys.argv[1:] or ['101', '401']):
    sys.argv = ['x', p_, '256' if int(p_) < 300 else '128']
    ns = {}
    exec(compile(src, 'toy_first_state.py(first part)', 'exec'), ns)
    rf, irf, nn = ns['rf'], ns['irf'], ns['nn']
    d = lambda F: irf(2j * np.pi * nn * rf(F))
    QK, HK, xt, yt, Qt, Ht = (ns[k] for k in ('QK', 'HK', 'xt', 'yt', 'Qt', 'Ht'))
    aK = (QK * d(HK)).mean(); axy = (xt * d(yt)).mean(); atot = (Qt * d(Ht)).mean()
    print("   AREA p=%s: int Q_K dH_K = %.9f (pi/8 = %.9f); int x~ dy~ = %.9f; int Q~ dH~ = %.1e; sup|x~| sup|y~| = %.2e; needed frequency >= (pi/8)/(sup sup) = %.0f"
          % (p_, aK, np.pi / 8, axy, atot, np.abs(xt).max() * np.abs(yt).max(), np.pi / 8 / (np.abs(xt).max() * np.abs(yt).max())))
