"""The linear identity behind the second derivation of Prop. 18:
 (*)  D_x R_{x-y} n = D_y n - kappa (v(x)-v(y)),   kappa = 2<n,x-y>/|x-y|^2.
If |R_{x-y}n - s R_{x-y'}n'| <= err (s=+-1), then
 (**) (kappa - s kappa') v(x) = D_y n + kappa v(y) - s D_{y'}n' - s kappa' v(y') + O(err),
hence (a) x near L_s = span(v(y),v(y'),D_y n - s D_{y'}n') or (b) x near Sigma_s = ker B(D_y n + kappa_0 v(y), .),
kappa_0 = -<n - s n', y-y'>/|y-y'|^2.  Test of (*) with 60 digits and of the constants in (a), (b) in double precision;
also: L_s is the space L_+- of the text."""
from mpmath import mp, mpf, matrix, sqrt
import random, numpy as np
mp.dps = 60; random.seed(3)
def rv(): return [mpf(random.gauss(0, 1)) for _ in range(3)]
def dot(a, b): return sum(p*q for p, q in zip(a, b))
def V(x): return [*x, dot(x, x), mpf(1)]
def D(x, h): return [*h, 2*dot(x, h), mpf(0)]
w = mpf(0)
for _ in range(200):
    x, y, n = rv(), rv(), rv(); u = [a-b for a, b in zip(x, y)]; k = 2*dot(n, u)/dot(u, u)
    Rn = [a-k*b for a, b in zip(n, u)]
    lhs = D(x, Rn); rhs = [a-k*(b-c) for a, b, c in zip(D(y, n), V(x), V(y))]
    w = max(w, max(abs(a-b) for a, b in zip(lhs, rhs)))
print('(*) max error with 60 digits:', mp.nstr(w, 3))

rng = np.random.default_rng(8)
J = lambda v: v/(v@v); R = lambda v: np.eye(3)-2*np.outer(v, v)/(v@v)
v5 = lambda x: np.array([*x, x@x, 1.]); d5 = lambda x, h: np.array([*h, 2*x@h, 0.])
B = np.zeros((5, 5)); B[3, 4] = B[4, 3] = 1.; B[:3, :3] = -2*np.eye(3)
def unit(): v = rng.normal(size=3); return v/np.linalg.norm(v)
def ob(M):
    u, s, _ = np.linalg.svd(np.array(M).T, full_matrices=False); return u[:, s > 1e-12*s[0]]
def dist(a, Q): return np.linalg.norm(a-Q@(Q.T@a))
A_, B_, same, tr = {}, {}, 0., 9e9
N = 0
for t in range(300000):
    y = rng.uniform(-1, 1, 3); s = 10**rng.uniform(-4, 0); y2 = y+s*unit(); n = unit()
    if t % 3 == 0: x = rng.uniform(-1.5, 1.5, 3)
    else:                                                  # x near the sphere through y, y' with normal n at y
        z2 = J(y2-y); q = 10**rng.uniform(-7, -.5)*rng.choice([-1, 1]); a = rng.normal(size=3)*1.5-z2; a = a-(a@n)*n+q*np.linalg.norm(a)*n; z = z2+a
        if np.linalg.norm(z) < .2: continue
        x = y+J(z)
    if min(np.linalg.norm(x-y), np.linalg.norm(x-y2)) < .3 or np.linalg.norm(x) > 4: continue
    err = 10**rng.uniform(-9, -4); n2 = R(x-y2)@R(x-y)@n+err*unit(); n2 /= np.linalg.norm(n2); n2 *= rng.choice([-1, 1])
    p, p2 = R(x-y)@n, R(x-y2)@n2; sg = 1. if np.linalg.norm(p-p2) < np.linalg.norm(p+p2) else -1.; e = max(np.linalg.norm(p-sg*p2), 1e-12)
    k, k2 = 2*n@(x-y)/((x-y)@(x-y)), 2*n2@(x-y2)/((x-y2)@(x-y2)); g = abs(k-sg*k2); dec = int(np.floor(np.log10(np.linalg.norm(y-y2))))
    dd = np.linalg.norm(y-y2)
    if g > 10*e:
        # well conditioned basis of L_s: v(y), (v(y')-v(y))/|y-y'|, D_y n - s D_{y'} n'
        L = ob([v5(y), (v5(y2)-v5(y))/dd, d5(y, n)-sg*d5(y2, n2)]) ; A_[dec] = max(A_.get(dec, 0), dist(v5(x), L)*g/e)
        gg = n-sg*R(y2-y)@n2
        if np.linalg.norm(gg) > 1e-3 and L.shape[1] == 3:
            Lt = ob([v5(y), (v5(y2)-v5(y))/dd, d5(y, gg)/np.linalg.norm(gg)]); same = max(same, np.linalg.norm(L@L.T-Lt@Lt.T, 2)*np.linalg.norm(gg)*dd)
    k0 = -(n-sg*n2)@(y-y2)/dd**2; S = B@(d5(y, n)+k0*v5(y)); B_[dec] = max(B_.get(dec, 0), abs(S@v5(x))/np.linalg.norm(S)*dd/(g+e))
    if g < 1e-2: tr = min(tr, abs(S@d5(y, n))/np.linalg.norm(S))
    N += 1
print('configurations', N)
print('(a) max dist(v(x),L_s)|kappa-s kappa\'|/err by decade of |y-y\'|:', {k: round(float(v), 2) for k, v in sorted(A_.items())})
print('(b) max dist(v(x),Sigma_s)|y-y\'|/(|kappa-s kappa\'|+err)      :', {k: round(float(v), 2) for k, v in sorted(B_.items())})
print('L_s against L_+- of the text: max d |g||y-y\'| =', same)
print('transversality: min dist(D_y n, Sigma_s) =', round(float(tr), 3))
