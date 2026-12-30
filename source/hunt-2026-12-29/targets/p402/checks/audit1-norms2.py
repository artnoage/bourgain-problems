"""norm of B_T for sequences with fixed delta that approach groups with a large Fuchsian subgroup."""
import numpy as np, time, sys
from psnorm import *
target = float(sys.argv[1]); Tmax = int(sys.argv[2]); which = sys.argv[3]; Tmin = int(sys.argv[4]) if len(sys.argv) > 4 else 6
def F_plus_tiny(s, t):      # three discs on the real line (Fuchsian), one disc of radius t centred at 0.4+1.9i
    return np.array([-2.2, 0.0, 2.3, 0.4+1.9j]), np.array([0.95*s, 0.9*s, 1.0*s, t])
def orth_pair(s, D):        # triple on the real line around 0, triple on the vertical line Re=D (one disc centred at the crossing point)
    return np.array([-1.1, 0.0, 1.05, D, D+1.1j, D-1.05j]), s*np.array([0.5, 0.48, 0.5, 0.48, 0.5, 0.52])
def double_orth(s, D):      # triples on three mutually orthogonal/parallel lines: real line, Re=D, Im=D
    return np.array([-1.1, 0.0, 1.05, D, D+1.1j, D-1.05j, 1j*D, 1j*D+1.1, 1j*D-1.0]), s*np.array([0.5, 0.48, 0.5, 0.48, 0.5, 0.52, .5, .47, .49])
fams = {"tiny": [("Fuchsian triple + tiny disc t=%g" % t, (lambda t: lambda s: F_plus_tiny(s, t))(t), 0.05, 1.1) for t in (0.3, 0.03, 0.003, 0.0)],
        "orth": [("orthogonal triples D=%g" % D, (lambda D: lambda s: orth_pair(s, D))(D), 0.05, 1.0) for D in (2.6, 6.0)] +
                [("three triples on orthogonal lines D=%g" % D, (lambda D: lambda s: double_orth(s, D))(D), 0.05, 1.0) for D in (2.8,)]}[which]
Ts = 2**np.arange(Tmin, Tmax+1, 2)
print("target delta", target, " T = 2^", list(range(Tmin, Tmax+1, 2)))
for name, f, lo, hi in fams:
    if name.endswith("t=0"):
        f = lambda s: (np.array([-2.2, 0.0, 2.3]), s*np.array([0.95, 0.9, 1.0])); 
    s = tune(lambda s: delta(*f(s)), lo, hi, target, 26); c, r = f(s)
    G = Refl(c, r); out = []
    for T in Ts:
        d, C, R, m = G.ps(min(0.25/T, 0.2*r.min()))
        if len(C) > 12500: break
        out.append(norm(BT(C, m, T, 0.5*G.gap))); last = len(C)
    out = np.array(out); ex = -np.diff(np.log2(out))/2
    print("%-42s s=%.4f delta=%.4f gap=%.3f N=%d" % (name, s, d, G.gap, last))
    print("     norms    ", " ".join("%.4f" % x for x in out)); print("     exponents", " ".join("%.3f" % x for x in ex), flush=True)
