"""
Section 8.2 of the paper, implemented literally: blocks, windows b_rho, cosines, X_{rho,l}.
Tests (floating point, tolerance 1e-9 unless stated): (8.2)-(8.4) counts of blocks, support of b_rho, orthogonality (8.7),
implication (8.10), sparsity 122 of the outer points, and the size of  sup ||f|| / max |X_{rho,l}|  (the constant of Step 4).
"""
import numpy as np, sys, math
def tau(x, k): return math.sqrt(k)*np.arcsin(np.sqrt(np.clip(np.asarray(x, float)/k, 0, 1)))
def om_t(t, k): return math.sqrt(k)*np.sin(2*np.asarray(t, float)/math.sqrt(k))
def omega(x, k): return 2*np.sqrt(np.maximum(np.asarray(x, float)*(k-np.asarray(x, float))/k, 0))
def rr(x):
    # r non-decreasing, C^infty, r(x)^2 + r(-x)^2 = 1, r = 0 for x <= -1, 1 for x >= 1
    x = np.asarray(x, float)
    def h(s): return np.where(s > 0, np.exp(-1/np.maximum(s, 1e-300)), 0.0)
    th = h(1+x)/(h(1+x)+h(1-x))            # th(x)+th(-x) = 1
    return np.sin(np.pi/2*th)
def logPhi(j, u, k):
    j = np.asarray(j, float); u = float(u)
    a = np.where(j > 0, j/2*np.log(u/np.maximum(j, 1e-300)), 0.0)
    b = np.where(k-j > 0, (k-j)/2*np.log((k-u)/np.maximum(k-j, 1e-300)), 0.0)
    return a+b
class Basis:
    def __init__(s, k, q, p):
        s.k, s.q, s.p = k, q, p
        N = (k-p)//q+1; s.N = N
        T = math.pi/2*math.sqrt(k)
        nu = np.arange(N); s.x = p+q*nu; t = tau(s.x, k)
        good = []
        for i in range(0, int(math.floor(T))):
            if i+1 <= T and min(om_t(i, k), om_t(i+1, k)) >= 16*q: good.append(i)      # omega concave: minimum at an end
        s.good = good
        assert good == list(range(good[0], good[-1]+1)) if good else True
        s.omi = {i: float(min(om_t(i, k), om_t(i+1, k))) for i in good}
        lab = np.floor(t).astype(int)
        blocks = []; n = 0
        while n < N:
            if lab[n] in s.omi:
                m = n
                while m < N and lab[m] == lab[n]: m += 1
                blocks.append((n, m, int(lab[n]))); n = m
            else:
                blocks.append((n, n+1, None)); n += 1
        s.blocks = blocks; R = len(blocks)
        for (a, b, i) in blocks:
            if i is not None:
                c = b-a; assert s.omi[i]/q-1 <= c <= s.omi[i]/q+3 and c >= 15, ("8.2", k, q, p)
        assert sum(1 for b in blocks if b[2] is not None) == len(good), "every good number has a block"
        for i in good[:-1]: assert abs(s.omi[i]-s.omi[i+1]) <= 2+1e-9
        tt = np.linspace(0, T, 4001)
        if good:
            i1, i2 = good[0], good[-1]
            m1 = [b[1]-b[0] for b in blocks if b[2] == i1][0]; m2 = [b[1]-b[0] for b in blocks if b[2] == i2][0]
            assert m1 <= 21 and m2 <= 21, "8.3"
            z = np.concatenate([tt[tt <= i1], [i1], tt[tt >= i2+1], [i2+1]]); assert om_t(z, k).max() <= 18*q+1e-9, "8.3"
        else: assert om_t(tt, k).max() <= 18*q+1e-9, "8.3b"
        s.m = np.array([b[1]-b[0] for b in blocks]); s.sig = np.array([b[0]-.5 for b in blocks]+[N-.5])
        eta = [0]*(R+1)
        for r in range(1, R):
            if blocks[r-1][2] is not None and blocks[r][2] is not None: eta[r] = int(min(s.m[r-1], s.m[r])//2)
        s.eta = eta
        s.inner = [r for r, b in enumerate(blocks) if b[2] is not None and b[2] not in (good[0], good[-1])]
        s.rows = []                                   # (rho, support nu, b_rho(nu))
        for r in range(R):
            assert eta[r] <= s.m[r]/2 and eta[r+1] <= s.m[r]/2 and eta[r]+eta[r+1] <= s.m[r]
            sup = np.arange(int(s.sig[r]-eta[r]+.5), int(s.sig[r+1]+eta[r+1]+.5))
            assert sup[0] >= 0 and sup[-1] <= N-1 and len(sup) <= 2*s.m[r]
            y = sup-s.sig[r]; w = s.sig[r+1]-sup
            f1 = rr(y/eta[r]) if eta[r] else (y > 0)*1.0
            f2 = rr(w/eta[r+1]) if eta[r+1] else (w > 0)*1.0
            s.rows.append((sup, f1*f2))
        for r in s.inner:
            i = blocks[r][2]; u = k*math.sin((i+.5)/math.sqrt(k))**2; ou = float(omega(u, k))
            assert s.omi[i] <= ou+1e-9 <= s.omi[i]+1+2e-9 and ou >= 16
            assert min(eta[r], eta[r+1]) >= 3/8*s.omi[i]/q
            lo, hi = p+q*(s.sig[r]-eta[r]), p+q*(s.sig[r+1]+eta[r+1])         # b_rho((x-p)/q) != 0 only between lo and hi
            assert max(abs(lo-u), abs(hi-u)) <= 2*ou, ("8.10", k, q, p)
            assert s.m[r] <= 19/16*s.omi[i]/q+1e-9
        # sparsity of the outer points
        S = set()
        for r in range(R):
            if r not in s.inner: S |= set(s.rows[r][0].tolist())
        s.outer_pts = np.array(sorted(S), int)
        if len(S):
            ts = t[s.outer_pts]; cnt = max(np.searchsorted(ts, ts+1+1e-12, side='right')-np.arange(len(ts)))
            assert cnt <= 122; s.sparse = int(cnt)
        else: s.sparse = 0
    def matrix(s):
        O = np.zeros((s.N, s.N)); n = 0
        for r, (sup, b) in enumerate(s.rows):
            m = s.m[r]; l = np.arange(m)[:, None]
            O[n:n+m, sup] = math.sqrt(2/m)*b*np.cos(np.pi*(l+.5)*(sup-s.sig[r])/m); n += m
        return O
    def upper(s, nv=60, nt=None):
        """sup over a grid (v,t) of sum_{rho,l} (2/m)|sum_nu b c Phi e^{i nu q t}| = norm of X -> f on the grid."""
        k, q = s.k, s.q; best = 0
        for tv in np.linspace(.02, math.pi/2*math.sqrt(k)-.02, nv):
            v = k*math.sin(tv/math.sqrt(k))**2
            Ph = np.exp(logPhi(s.x, v, k)); tot = None
            for r, (sup, b) in enumerate(s.rows):
                w = b*Ph[sup]
                if w.max() < 1e-13: continue
                m = s.m[r]; L = 512 if nt is None else nt
                th = 2*np.pi*np.arange(L)/L
                l = np.arange(m)[:, None]; A = (2/m)*w*np.cos(np.pi*(l+.5)*(sup-s.sig[r])/m)
                val = np.abs(A@np.exp(1j*np.outer(sup, th))).sum(0)
                tot = val if tot is None else tot+val
            if tot is not None: best = max(best, float(tot.max()))
        return best
if __name__ == "__main__":
    rng = np.random.default_rng(1); worst = 0; n = 0; wsp = 0
    for k in list(range(1, 60))+[64, 100, 255, 256, 257, 300, 400, 777, 1000, 1024, 2000, 3001, 5000, 20000, 100003, 1000000]:
        qs = [1, 2, 3, 5, 7, 11, 16, 40] if k < 5000 else [1, 3, 10, 30, 60, 100]
        for q in qs:
            ps = range(min(q, k+1)) if q <= 5 else sorted(set([0, 1, q//2, q-1]))
            for p in ps:
                if p > k: continue
                if (k-p)//q+1 > 2500 and k < 100000: pass
                B = Basis(k, q, p); n += 1; wsp = max(wsp, B.sparse)
                if B.N <= 1100:
                    O = B.matrix(); e = np.abs(O@O.T-np.eye(B.N)).max(); worst = max(worst, e)
    print(f"{n} triples (k,q,p): all counts and supports as stated; orthogonality error <= {worst:.2e}; outer points: sparsity <= {wsp} (text: 122)")
    for k, q in [(256, 1), (1000, 1), (4000, 1), (4000, 2), (10000, 3), (20000, 5), (40000, 1)]:
        B = Basis(k, q, 1 % q); print(f"k={k} q={q}: N={B.N}, good blocks {len(B.good)}, inner {len(B.inner)}, ||f|| <= {B.upper():.3f} max|X| (grid)", flush=True)
