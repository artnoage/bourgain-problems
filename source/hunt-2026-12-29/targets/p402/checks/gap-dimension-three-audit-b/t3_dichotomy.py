"""Quantitative test of Step 1 of Proposition 18: (5.7) => (5.8) => (a)/(b).
Random (y,n), y', x with |y-y'| = s, and n' chosen such that the directions at x agree up to an error eps.
Reports max of dist(v(x),L_+-)*|g|*|y-y'|/eps  (case a)  and  dist(v(x),Sigma)*|y-y'|/(|g|+eps) (case b)."""
import numpy as np
rng = np.random.default_rng(7)
I3 = np.eye(3)
def J(v): return v/(v@v)
def R(v): return I3-2*np.outer(v, v)/(v@v)
def V(x): return np.array([*x, x@x, 1.0])
def D(x, h): return np.array([*h, 2*x@h, 0.0])
def ob(vs): return np.linalg.qr(np.array(vs).T)[0]
def dist(w, Q): return np.linalg.norm(w-Q@(Q.T@w))
def unit(): v = rng.normal(size=3); return v/np.linalg.norm(v)
c0 = 0.3      # lower bound for |x-y|,|x-y'|
resA, resB = {}, {}
cnt = 0
for trial in range(400000):
    y = rng.uniform(-1, 1, 3); s = 10**rng.uniform(-4, 0); y2 = y+s*unit(); n = unit()
    # choose x: either generic, or with <n,zhat> small (near the sphere through y,y' with normal n)
    mode = trial % 3
    if mode == 0:
        x = rng.uniform(-1.5, 1.5, 3)
    else:
        z2 = J(y2-y); t = 10**rng.uniform(-6, -0.5)*rng.choice([-1, 1])
        # z-z2 = vector orthogonal to n plus t*|.|*n; and |z| of order one
        zt = rng.normal(size=3)*1.5; w = zt-z2; w = w-(w@n)*n+t*np.linalg.norm(w)*n; z = z2+w
        if np.linalg.norm(z) < 0.2: continue
        x = y+J(z)
    if min(np.linalg.norm(x-y), np.linalg.norm(x-y2)) < c0 or np.linalg.norm(x) > 4: continue
    eps = 10**rng.uniform(-12, -5)
    n2 = R(x-y2)@R(x-y)@n; n2 = n2+eps*unit(); n2 /= np.linalg.norm(n2); n2 *= rng.choice([-1, 1])
    # (5.7) sign
    a = R(x-y)@n; b = R(x-y2)@n2
    sg = 1 if np.linalg.norm(a-b) < np.linalg.norm(a+b) else -1
    err = max(np.linalg.norm(a-sg*b), 1e-15)
    nn = R(y2-y)@n2; g = n-sg*nn; G = np.linalg.norm(g); s = np.linalg.norm(y-y2)
    if G > 10*err:
        L = ob([V(y), D(y, g/G), V(y2)])
        q = dist(V(x), L)*G*s/max(err, 1e-15)
        # ignore cases dominated by rounding
        if err > 1e-11: resA[int(np.log10(s))] = max(resA.get(int(np.log10(s)), 0), q)
    h1 = np.linalg.svd(n[None, :])[2][1:]
    S = ob([V(y), D(y, h1[0]), D(y, h1[1]), V(y2)])
    q = dist(V(x), S)*s/(G+err)
    resB[int(np.log10(s))] = max(resB.get(int(np.log10(s)), 0), q)
    cnt += 1
print('configurations', cnt)
print('case (a): max dist(v(x),L)*|g|*|y-y2|/err by decade of |y-y2|:', {k: round(v, 2) for k, v in sorted(resA.items())})
print('case (b): max dist(v(x),Sigma)*|y-y2|/(|g|+err)              :', {k: round(v, 2) for k, v in sorted(resB.items())})
