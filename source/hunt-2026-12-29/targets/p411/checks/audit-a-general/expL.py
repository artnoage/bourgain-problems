"""
Experiment L (evidence only).  Which pairs v1, v2 have flat pairs of energy curves?
(1) reflected pairs v2(x) = -v1(x+.3) and v2(x) = -v1(-x+.3) of a generic v1: flat at E=0 with s=+1 resp. s=-1 (exact, see report).
(2) v1=v2=lam*v0, v0 ASYMMETRIC (neither v0(b-x)=-v0(x) nor v0(x+1/2)=-v0(x)) but with int v0^3 = 0, so that Theorem 3(b) does not exclude E=0:
    the strengthened Corollary 5 (report) says: no flat pair for large lam.
"""
import numpy as np
src = open('expH.py').read().split("ds = [.1")[0]; exec(src)
ds = [.1, .03, .01, .003, .001]
f1 = np.pi-np.arctan(5.0)
v0 = lambda x: np.cos(tp*x)+.1*np.cos(2*tp*x+f1)+.1*np.cos(3*tp*x+np.pi/2)
x = np.arange(4096)/4096; y = v0(x)
print("v0: mean %.1e, third moment %.1e, local extrema per period %d" % (y.mean(), (y**3).mean(), (np.diff(np.sign(np.diff(np.r_[y, y[:2]]))) != 0).sum()))
print("   asymmetry: min_b max|v0(b-x)+v0(x)| = %.3f,  max|v0(x+1/2)+v0(x)| = %.3f" % (min(np.abs(v0(b-x)+y).max() for b in np.arange(2000)/2000), np.abs(v0(x+.5)+y).max()))
g = lambda x: 4*(np.cos(tp*x)+.15*np.cos(2*tp*x+.9))
cases = {"g and -g(x+.3)": (g, lambda x: -g(x+.3)), "g and -g(-x+.3)": (g, lambda x: -g(-x+.3)),
         "4 v0 twice": (lambda x: 4*v0(x),)*2, "8 v0 twice": (lambda x: 8*v0(x),)*2}
for nm, (v1, v2) in cases.items():
    A, b1 = curve(v1); B, b2 = curve(v2)
    print("%-20s (filled %.1f%%)" % (nm, 100*b1))
    for s, r in flat(A, B, ds): print("    s=%+d  " % s+"  ".join("d=%g: %.3f (c=%.3f,E=%+.3f)" % (d, m, c, E) for d, (m, c, E) in zip(ds, r)))
