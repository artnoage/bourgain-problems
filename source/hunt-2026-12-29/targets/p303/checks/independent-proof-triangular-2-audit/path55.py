"""Numerical test of Lemma 5.1(b), 5.2, 5.3 and 5.5: random coins from all components, follow the path of Lemma 5.5."""
import numpy as np, itertools, sys
from crit import haar, coords, mu, Phi
Cf = np.array([[-2, 1, 2], [1, -2, 2], [2, 2, 1]])/3

def Bmat(x, y): return np.array([[1/3+x[(-i-j) % 3]+y[(j-i) % 3] for j in range(3)] for i in range(3)])
def f_B(B):
    L = np.sqrt(np.maximum(B[0]*B[1], 0)); return (L[0]+L[1]+L[2])*(L[0]+L[1]-L[2])*(L[0]-L[1]+L[2])*(-L[0]+L[1]+L[2])
def f_poly(B):
    L2 = B[0]*B[1]; return 4*L2[0]*L2[1]-(L2[2]-L2[0]-L2[1])**2
def inD(x, y):
    B = Bmat(x, y); return B.min() > 0 and f_poly(B) > 0
def Npm(B, sg):
    """N_+ or N_- of Lemma 5.1(b): first row and first column positive"""
    L = np.sqrt(B[0]*B[1])
    # L0 + L1 e^{-i p1} + L2 e^{-i p2} = 0
    c1 = np.clip((L[2]**2-L[0]**2-L[1]**2)/(2*L[0]*L[1]), -1, 1); s1 = sg*np.sqrt(1-c1**2)
    e1 = c1-1j*s1                     # e^{-i p1}
    e2 = -(L[0]+L[1]*e1)/L[2]
    r0 = np.sqrt(B[0]).astype(complex)
    r1 = np.sqrt(B[1])*np.array([1, np.conj(e1), np.conj(e2)])
    r2 = np.conj(np.cross(r0, r1)); r2 = r2*np.conj(r2[0])/abs(r2[0])
    return np.array([r0, r1, r2])
def orient(C): return np.sign((C[0, 0]*C[1, 1]*np.conj(C[0, 1]*C[1, 0])).imag)
def dephase(C):
    """E1,E2 with C = E1 N E2, N first row and column positive"""
    a = np.angle(C[:, 0]); b = np.angle(C[0, :])
    # C_ij = e^{i a_i} N_ij e^{i(b_j - a_0)}
    E1 = np.diag(np.exp(1j*a)); E2 = np.diag(np.exp(1j*(b-a[0])))
    return E1, E1.conj()@C@E2.conj(), E2
def radial(x, y):
    """r(x,y) of Lemma 5.2 by scanning + bisection; also counts the sign changes of f on (0,t1)"""
    b = Bmat(x, y)-1/3; t1 = 1/np.max(-3*b)
    t = np.linspace(0, t1, 2001)[1:-1]
    fv = np.array([f_poly(1/3+s*b) for s in t]); ch = int((np.diff(np.sign(fv)) != 0).sum())
    if fv[-1] > 0 and ch == 0: 
        # could still have a zero very close to t1
        return t1, ch
    i = np.nonzero(fv <= 0)[0][0]; lo, hi = (t[i-1] if i else 0), t[i]
    for _ in range(80):
        m = .5*(lo+hi)
        if f_poly(1/3+m*b) > 0: lo = m
        else: hi = m
    return lo, ch

def follow(C0, K=400, KT=60):
    x, y = coords(C0); P0 = Phi(x, y); a = int(np.argmin(x)); sg = orient(C0)
    assert inD(x, y), "C0 not in D"
    E1, N0, E2 = dephase(C0)
    s_ = max((+1, -1), key=lambda t: -np.abs(Npm(Bmat(x, y), t)-N0).max())
    err0 = np.abs(Npm(Bmat(x, y), s_)-N0).max()
    xs = np.full(3, 1/9); xs[a] = -2/9
    ord0 = (tuple(np.argsort(x)), tuple(np.argsort(y))); e0 = np.sign(P0-1)
    ks = np.concatenate([np.linspace(0, .99, K//2), 1-.01*2.0**(-np.linspace(0, 26, K//2))])
    ok = True; mins = [9]*4; eps_prev = None; worst_r = 9
    path = []
    for ik, k in enumerate(ks):
        X = (1-k)*x+k*xs; Y = (1-k)*y; ph = Phi(X, Y); W = (X/ph, Y/ph)
        B = Bmat(*W)
        if not (B.min() > 0 and f_poly(B) > 0): ok = False; print("  W(k) not in D", k, B.min(), f_poly(B))
        r, ch = radial(*W); worst_r = min(worst_r, r-1)
        if ch > 1: ok = False; print("  more than one sign change")
        eps = min(.5*(r-1), .5*(1-k), .5) if e0 > 0 else min(.5*(1-k), .5)
        path.append((k, W, eps))
    # first part: ray from Phi_0 to 1+e0 eps(0)
    W0 = path[0][1]; T = np.linspace(P0, 1+e0*path[0][2], KT)
    seq = [(t, W0) for t in T]+[(1+e0*eps, W) for k, W, eps in path]
    Cprev = None; maxjump = 0
    for t, W in seq:
        X, Y = t*W[0], t*W[1]
        if not inD(X, Y): ok = False; print("  left D", t)
        if (tuple(np.argsort(X)), tuple(np.argsort(Y))) != ord0: ok = False; print("  left the sector")
        if np.sign(Phi(X, Y)-1) != e0: ok = False; print("  crossed Phi=1", Phi(X, Y)-1, e0)
        C = E1@Npm(Bmat(X, Y), s_)@E2
        if np.abs(C@C.conj().T-np.eye(3)).max() > 1e-6: ok = False; print("  not unitary", np.abs(C@C.conj().T-np.eye(3)).max())
        if np.abs(abs(C)**2-Bmat(X, Y)).max() > 1e-6: ok = False; print("  moduli wrong")
        if orient(C) != sg: ok = False; print("  orientation changed")
        if Cprev is not None: maxjump = max(maxjump, np.abs(C-Cprev).max())
        Cprev = C
    # limit coin
    Bs = Bmat(xs, np.zeros(3)); lim = E1@Npm(Bs, s_)@E2
    dlim = np.abs(Cprev-lim).max()
    # is the limit = E1' Pi C_flat Pi^-1 E2' ?
    best = 9
    for p in itertools.permutations(range(3)):
        Cp = Cf[np.ix_(p, p)]
        n1 = dephase(lim)[1]; n2 = dephase(Cp.astype(complex))[1]
        best = min(best, np.abs(n1-n2).max())
    comp = (ord0, int(e0), int(sg))
    return ok, comp, err0, worst_r, maxjump, dlim, best

if __name__ == "__main__":
    rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5)
    comps = {}; n = 0; good = 0; W = [0, 9, 0, 0, 0]
    per = int(sys.argv[2]) if len(sys.argv) > 2 else 2
    while (len(comps) < 144 or min(comps.values()) < per) and n < 4000:
        C = haar(rng); x, y = coords(C); P = Phi(x, y)
        key = ((tuple(np.argsort(x)), tuple(np.argsort(y))), int(np.sign(P-1)), int(orient(C)))
        if comps.get(key, 0) >= per: continue
        ok, comp, e0, wr, mj, dl, best = follow(C, 160)
        assert comp == key
        comps[key] = comps.get(key, 0)+1; n += 1; good += ok
        W = [max(W[0], e0), min(W[1], wr), max(W[2], mj), max(W[3], dl), max(W[4], best)]
    print("components met:", len(comps), "of 144;  coins followed:", n, " all conditions satisfied:", good)
    print("max error of the lift at the start %.1e; min of r(W(k))-1 over all paths %.2e; largest step %.2e; distance of last point to limit %.1e; distance of limit to a C_flat-type coin %.1e" % tuple(W))
