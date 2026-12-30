"""Two circles crossing at a right angle AT A POINT OF THE LIMIT SET.
Reflection group: |z|=rho, |z|=1 (their product fixes 0 and infinity), discs centred on R and discs centred on iR in the annulus.
R and iR are both limit circles of Fuchsian subgroups and cross orthogonally at 0 and infinity, both in Lambda.
Moved into C by a Moebius map z -> 1/(z-zs), zs in the fundamental domain."""
import numpy as np, sys, time
from psnorm import *
target = float(sys.argv[1]); Tmax = int(sys.argv[2]); phi = float(sys.argv[3])*np.pi if len(sys.argv) > 3 else np.pi/2
def disc_image(c, r, zs, outside=False):     # image of the circle |z-c|=r under 1/(z-zs)
    w = c-zs; D = abs(w)**2-r**2
    return np.conj(w)/D, r/abs(D)
def family(s, rho, zs):
    g = np.sqrt(rho); L = [(0, rho), (0, 1)]
    for d in (1, -1): L.append((d*g, s*g*0.62))
    for d in (1, -1): L.append((d*g*np.exp(1j*phi), s*g*0.70))
    im = [disc_image(c, r, zs) for c, r in L]
    return np.array([a for a, b in im]), np.array([b for a, b in im])
rho = 0.12; zs = np.sqrt(rho)*1.9*np.exp(1j*phi*0.52)
s = tune(lambda s: delta(*family(s, rho, zs)), 0.02, 0.999, target, 26)
c, r = family(s, rho, zs); G = Refl(c, r)
print("angle/pi=%.3f s=%.4f rho=%.3f gap=%.4f radii" % (phi/np.pi, s, rho, G.gap), np.round(r, 3))
f = lambda z: 1/(z-zs); x0 = f(0); inf = 0j
full = []; cross = []
for e in range(6, Tmax+1, 2):
    T = 2.0**e; d, C, R, m = G.ps(min(0.25/T, 0.2*r.min()))
    if len(C) > 12500: break
    z = zs+1/C                                    # back to the picture where the circles are R and iR
    onR = np.abs(z.imag) < 1e-3*np.abs(z)+1e-12; on2 = np.abs((z*np.exp(-1j*phi)).imag) < 1e-3*np.abs(z)+1e-12
    n = norm(BT(C, m, T, 0.3*G.gap)); full.append(n)
    # x near the crossing point 0 on the line R, y on the second line with |z|~1..
    X = np.where((np.abs(z) < rho) & onR)[0]; Y = np.where(on2 & (np.abs(z) > rho) & (np.abs(z) < 1))[0]
    k = norm(BT(C, m, T, 1e-3, X, Y)); cross.append(k)
    print("T=2^%-3d N=%-6d delta=%.4f  full %.4f   x in R near the crossing, y in the orthogonal circle: %.4f  (#X=%d #Y=%d)" % (e, len(C), d, n, k, len(X), len(Y)), flush=True)
print("exponents full ", np.round(-np.diff(np.log2(full))/2, 3)); print("exponents cross", np.round(-np.diff(np.log2(cross))/2, 3), "   delta/4=%.3f delta/2=%.3f" % (target/4, target/2))
