"""T8: Lemma 9.5(a),(c) in d = 3 for all combinations of dimensions (circle / 2-sphere) and special positions. N(m) by a Gram matrix."""
import numpy as np, itertools, time
rng = np.random.default_rng(11)
def grid(c, side, L):
    s = side/L; g = (np.arange(L)+.5)*s-side/2
    return np.stack(np.meshgrid(g, g, g, indexing='ij'), -1).reshape(-1, 3)+c, s
class Sph:   # round sphere: centre z, radius r, orthonormal basis P (rows) of the linear span
    def __init__(self, z, r, P): self.z, self.r, self.P = np.array(z, float), r, np.array(P, float)
    def dist(self, y):
        v = y-self.z; vp = v@self.P.T; n2 = (v**2).sum(-1)-(vp**2).sum(-1); return np.sqrt((np.linalg.norm(vp, axis=-1)-self.r)**2+np.maximum(n2, 0))
    def maxdist(self, y):
        v = y-self.z; vp = v@self.P.T; n2 = (v**2).sum(-1)-(vp**2).sum(-1); return np.sqrt((np.linalg.norm(vp, axis=-1)+self.r)**2+np.maximum(n2, 0))
    def D(self, y): return self.dist(y)*self.maxdist(y)/self.r
def through(x0, r, tangent):   # sphere through x0 with given tangent space (rows orthonormal), centre in direction nu
    T = np.array(tangent, float); nu = rng.normal(size=3)
    nu -= T.T@(T@nu); nu /= np.linalg.norm(nu); return Sph(x0+r*nu, r, np.vstack([T, nu]))
def N(xA, a, yB, bp, L, S, S2, q=4, fac=1.0, extra=None):
    Ac, ap = grid(xA, a, L); Bc, b = grid(yB, bp, L); T = 3/(a*b)
    Ac = Ac[S.dist(Ac) <= fac*ap]; Bc = Bc[S2.dist(Bc) <= fac*b]
    if extra is not None: Bc = Bc[extra(Bc)]
    off, _ = grid(np.zeros(3), ap, q); w = (ap/q)**3; G = np.zeros((len(Bc), len(Bc)), complex)
    ch = max(1, 6000000//(q**3*max(1, len(Bc))))
    for s in range(0, len(Ac), ch):
        x = (Ac[s:s+ch][:, None]+off[None]).reshape(-1, 3)
        E = np.exp(1j*T*.5*(np.log(((x[:, None]-Bc[None])**2).sum(2))-np.log(((x-yB)**2).sum(1))[:, None]))
        G += w*(E.conj().T@E)
    return np.sqrt(np.linalg.eigvalsh(G)[-1]/a**3), len(Ac), len(Bc)
x0 = np.zeros(3); y0 = np.array([.8, .35, .3]); om = (x0-y0)/np.linalg.norm(x0-y0); R = np.eye(3)-2*np.outer(om, om)
Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
t1, t2, n = Q[:, 0], Q[:, 1], Q[:, 2]
if __name__ == '__main__':
    print("Lemma 9.5(a), d=3: S young with radius rho*a; positions of the tangent spaces: 'deg' = R(T_x S) contained in / orthogonal to T_y S' as far as possible")
    cases = {
     'S circle, S2 circle, deg (no oscillation)': ([t1], [R@t2]),
     'S circle, S2 circle, parallel':             ([t1], [R@t1]),
     'S circle, S2 2-sphere, deg':                ([t1], [R@t2, R@n]),
     'S 2-sphere, S2 circle, deg':                ([t1, t2], [R@n]),
     'S 2-sphere, S2 2-sphere, orthogonal':       ([t1, t2], [R@n, R@t1]),
     'S 2-sphere, S2 2-sphere, parallel':         ([t1, t2], [R@t1, R@t2]),
    }
    for name, (TS, TS2) in cases.items():
        for rho in (1.0, 4.0):
            row = []
            for L in (8, 16, 32):
                nB = L**len(TS2)
                if nB*3 > 2600: continue
                a = 2**-2; bp = 1/L; ap = a/L; b = bp/L
                S = through(x0, rho*a, TS); S2 = through(y0, 2.5, TS2)
                v, na, nb = N(x0, a, y0, bp, L, S, S2); bd = (ap/(a*a*S.D(y0)))**.25
                row.append(f"L{L}: N={v:.3f} N/bd={v/bd:.2f}")
            print(f"  {name:44s} rho={rho:.0f}  "+"  ".join(row), flush=True)
    print("Lemma 9.5(c), d=3: x near S (radius 1), y within tau of S, S2 orthogonal to S")
    for TS, nm in (([t1], 'S circle'), ([t1, t2], 'S 2-sphere')):
        row = []
        for L in (8, 16):
            a = 1/L; bp = 2**-3; ap = a/L; b = bp/L
            S = through(x0, 1.0, TS)
            # a point y1 of S at distance about .8 from x0, S2 a 2-sphere through y1 whose tangent space contains the normal of S
            c = S.z; e1 = (x0-c)/S.r; e2 = np.array(TS[0]); y1 = c+S.r*(np.cos(.85)*e1+np.sin(.85)*e2)
            nr = np.cos(.85)*e1+np.sin(.85)*e2; tt = np.cross(nr, e2-(e2@nr)*nr); tt /= np.linalg.norm(tt)
            S2 = through(y1, 2.0, [nr, tt]); tau = bp/8
            v, na, nb = N(x0, a, y1, bp, L, S, S2, extra=lambda B: S.dist(B) <= tau); bd = np.sqrt((tau+b)/bp)
            row.append(f"L{L}: N={v:.3f} N/bd={v/bd:.2f} (#B={nb})")
        print(f"  {nm:12s} tau=b'/8  "+"  ".join(row), flush=True)
