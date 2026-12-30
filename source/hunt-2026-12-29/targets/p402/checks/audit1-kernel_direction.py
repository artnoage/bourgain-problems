"""Direct look at the degenerate direction (Lemma 11 / own Claim 2) on the crossing group (delta=0.5).
For x0 in Lambda and y,y' in Lambda: K(y,y') = average over mu|B(x0,s) of exp(iT(log|x-y'|-log|x-y|)), s=4T^{-0.55}.
With D=T(1/(x0-y')-1/(x0-y)) the phase is Re(D(x-x0))+O(Ts^2). If mu near x0 lies along a line of direction L at scale 1/|D|, K does not
decay iff cos(arg D+L)~0, i.e. iff y,y' lie on a common circle through x0 orthogonal to L."""
import numpy as np
from crossfam import *
rho = 0.12; zs = np.sqrt(rho)*1.9*np.exp(1j*phi*0.52)
s0 = tune(lambda s: delta(*family(s, rho, zs)), 0.02, 0.999, 0.5, 26); c, r = family(s0, rho, zs); G = Refl(c, r)
T = 2.0**18; d, C, R, m = G.ps(0.25/T)
z = zs+1/C; onR = np.abs(z.imag) < 1e-5*np.abs(z); on2 = np.abs(z.real) < 1e-5*np.abs(z)
rng = np.random.default_rng(0); s = T**-0.55*4
print("points", len(C), " on R:", onR.sum(), " on iR:", on2.sum(), " s=%.2e  T s^2=%.3f" % (s, T*s*s))
f = lambda z: 1/(z-zs)
def direction(x0z):  return np.angle(-1/(x0z-zs)**2) % np.pi            # image of direction 1 (the line R) at f(x0z)
rows = []
idx = np.where(onR & (np.abs(z) < 1) & (np.abs(z) > rho))[0]
for i in rng.choice(idx, 40, replace=False):
    x0 = C[i]; near = np.where(np.abs(C-x0) < s)[0]
    near = near[onR[near]]                       # the part of mu near x0 that lies on the line R (the set H of Lemma 11)
    if len(near) < 12: continue
    L = direction(z[i]); w = m[near]/m[near].sum(); x = C[near]
    far = np.where(np.abs(C-x0) > 0.3)[0]
    y = C[rng.choice(far, 3000, p=m[far]/m[far].sum())]; y1 = C[rng.choice(far, 3000, p=m[far]/m[far].sum())]
    D = T*(1/(x0-y1)-1/(x0-y)); ok = np.abs(D)*s > 30; D = D[ok]; y = y[ok]; y1 = y1[ok]
    K = np.abs(np.exp(1j*T*(np.log(np.abs(x[:, None]-y1[None]))-np.log(np.abs(x[:, None]-y[None])))).T@w)
    ce = np.abs(np.cos(np.angle(D)+L)); rows.append(np.c_[ce*np.abs(D)*s, K, ce])
A = np.concatenate(rows); print("x0 used:", len(rows), " pairs:", len(A))
print("effective frequency |D| s |cos(arg D+L)|  :  mean |K|, max |K|, number of pairs")
for a, b in [(0, .3), (.3, 1), (1, 3), (3, 10), (10, 30), (30, 100), (100, 1000), (1000, 1e6)]:
    q = (A[:, 0] >= a) & (A[:, 0] < b)
    if q.sum(): print("   [%6g,%6g)   %.3f  %.3f  %d" % (a, b, A[q, 1].mean(), A[q, 1].max(), q.sum()))
# control: the same pairs, but the local set rotated by 90 degrees (then the pairs with |cos|~1 must be the degenerate ones)

