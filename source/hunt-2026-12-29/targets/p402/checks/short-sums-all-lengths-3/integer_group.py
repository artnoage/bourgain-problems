"""An attempt to break Theorem 1: a thin Schottky subgroup of SL_2(Z[i]) with o=o'=j, so 2 D_g = |a|^2+|b|^2+|c|^2+|d|^2 is an integer.
Isometric circles of radius 1 about points of the lattice (2+i)Z[i]+shift.  Sup over T of the normalised sum.  Evidence, no proof."""
from cosh_sums import *
def integer_schottky(gen, seed=1):
    rng = np.random.default_rng(seed)
    P = np.array([(2+1j)*(i+1j*k)+1 for i in range(-6, 7) for k in range(-6, 7)])
    P = P[np.argsort(np.abs(P))][:2*gen]; p = rng.permutation(2*gen)
    # g=[[a,ad-1],[1,d]]: outside of |z+d|<1 onto the inside of |z-a|<1, that is R R' e^{i theta} = -1
    return Schottky([(P[p[2*i]], 1.0, P[p[2*i+1]], 1.0, np.pi) for i in range(gen)])
import sys
S = integer_schottky(8); o = (0j, 1.0)
Xs = [int(x) for x in sys.argv[1:]] or [100, 300, 1000, 3000]
Z, E, M = S.orbit(o, 1/(2*2*Xs[-1])); D = coshd(o, (Z, E))
print("integer entries, largest deviation %.1e;" % np.abs(M*1j*0+M-np.round(M.real)-1j*np.round(M.imag)).max(), "2D integer up to %.1e" % np.abs(2*D-np.round(2*D)).max(), "gap %.3f" % S.gap)
D = np.round(2*D)/2
for X in Xs:
    row = []
    for kap in (1, 2, 3):
        lo, hi = (X**(kap-1) if kap > 1 else X**0.5), X**kap
        if hi > (3e7 if len(sys.argv) == 1 else 2e8): continue
        b, N, rm, n = scan(D, X, lo, hi)
        row.append("T in [X^%s,X^%d]: %.4f at T=%.1f (random size %.4f)" % (kap-1 if kap > 1 else "1/2", kap, b[0], b[1], rm*np.sqrt(np.log(n))))
    print("  X=%d N=%d distinct %d  " % (X, N, len(np.unique(D[(D > X) & (D < 2*X)])))+";  ".join(row), flush=True)
