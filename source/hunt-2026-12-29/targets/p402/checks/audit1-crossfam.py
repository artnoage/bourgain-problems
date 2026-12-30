"""Two circles crossing at a right angle AT A POINT OF THE LIMIT SET.
Reflection group: |z|=rho, |z|=1 (their product fixes 0 and infinity), discs centred on R and discs centred on iR in the annulus.
R and iR are both limit circles of Fuchsian subgroups and cross orthogonally at 0 and infinity, both in Lambda.
Moved into C by a Moebius map z -> 1/(z-zs), zs in the fundamental domain."""
import numpy as np, sys, time
from psnorm import *
target = 0.5; phi = np.pi/2
def disc_image(c, r, zs, outside=False):     # image of the circle |z-c|=r under 1/(z-zs)
    w = c-zs; D = abs(w)**2-r**2
    return np.conj(w)/D, r/abs(D)
def family(s, rho, zs):
    g = np.sqrt(rho); L = [(0, rho), (0, 1)]
    for d in (1, -1): L.append((d*g, s*g*0.62))
    for d in (1, -1): L.append((d*g*np.exp(1j*phi), s*g*0.70))
    im = [disc_image(c, r, zs) for c, r in L]
    return np.array([a for a, b in im]), np.array([b for a, b in im])
