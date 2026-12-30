"""Lemma 4.4 in R^4, N=3, V=span(e_4), m=1, (N-1)w<1<Nw:
     P_T[ prod_{j!=m} f_j^w (k_T *_V f_m)^w ](x)  <=  C prod_{j!=m} f_j(T)^w (k_T *_V f_m(T))^w (x).
u_j = sums of Gaussians, each invariant along a direction d=e_j+mu*a (so (4.1) holds with w_0=0, H=-a u).
Random search for large ratios; T is varied over 10 decades relative to the widths.
For comparison the same ratio without the averaging k_T, which must blow up like T^{(Nw-1)/2}.
The nodes of the outer integral are importance sampled (mixture proposal), 40000 points.
"""
import numpy as np
rng = np.random.default_rng(12)
n = 4; N = 3; mu = 0.02; BIG = 1e7
# Laplace-type density on R as Gaussian scale mixture: sigma^2 ~ Exp(mean 2) -> density e^{-|v|}/2
nodes, wts = np.polynomial.laguerre.laggauss(12)
SIG2, SW = 2*nodes, wts/wts.sum()

class Fn:
    def __init__(s, j, K):
        s.c = np.exp(rng.normal(size=K)*2); s.m = rng.normal(size=(K, n))*10**rng.uniform(-1, 1.5, (K, 1)); s.S = []
        for k in range(K):
            d = np.eye(n)[j]+mu*rng.normal(size=n)*(np.arange(n) != j)
            q, _ = np.linalg.qr(np.column_stack([d, rng.normal(size=(n, n-1))]))
            L = q[:, 1:]*10**rng.uniform(-1.5, 1.0, n-1)
            s.S.append(L@L.T+BIG**2*np.outer(q[:, 0], q[:, 0]))
        s.S = np.array(s.S)
    def ev(s, x, t, T=None):
        """P_t u at x (P,n); if T: k_T *_V applied too"""
        out = np.zeros(len(x))
        ls = [(0., 1.)] if T is None else [(T*a, b) for a, b in zip(SIG2, SW)]
        for c, m, S in zip(s.c, s.m, s.S):
            lam0 = np.linalg.slogdet(S)[1]
            for sg, b in ls:
                C = S+2*t*np.eye(n); C[3, 3] += sg
                ld = np.linalg.slogdet(C)[1]; y = x-m
                out += b*c*np.exp(.5*(lam0-ld)-.5*np.einsum('pi,ij,pj->p', y, np.linalg.inv(C), y))
        return out

def ratio(u, T, w, avg, M=40000):
    x0 = u[rng.integers(0, 3)].m[0]+rng.normal(size=n)*np.sqrt(T)*rng.random()
    # proposal: 1/2 heat kernel at x0, 1/2 clusters around the means, scales log-uniform
    P1 = x0+np.sqrt(2*T)*rng.normal(size=(M//2, n))
    ms = np.concatenate([f.m for f in u]); idx = rng.integers(0, len(ms), M-M//2)
    scales = np.geomspace(.03, np.sqrt(2*T)+1, 10); si = rng.integers(0, 10, M-M//2)
    ax = np.array([ms[rng.integers(0, len(ms), M-M//2), a] for a in range(n)]).T
    P2 = ax+scales[si][:, None]*rng.normal(size=(M-M//2, n))
    X = np.concatenate([P1, P2])
    lg = lambda y, s2: np.exp(-(y**2)/(2*s2))/np.sqrt(2*np.pi*s2)
    dens1 = np.prod(lg(X-x0, 2*T), 1)
    dens2 = np.zeros(len(X))
    for sc in scales:
        pr = np.ones(len(X))
        for a in range(n): pr *= lg(X[:, a:a+1]-ms[None, :, a], sc**2).mean(1)
        dens2 += pr/len(scales)
    prop = .5*dens1+.5*dens2
    F = np.ones(len(X)); G = 1.
    for j, f in enumerate(u):
        TT = T if (avg and j == 0) else None
        F *= f.ev(X, 0., TT)**w; G *= f.ev(x0[None], T, TT)[0]**w
    v = F*dens1/prop
    return v.mean()/G, v.std()/np.sqrt(len(v))/G

class Al(Fn):
    """aligned family: V-width about 1 for all functions, other widths about sqrt(T) (extremal for the version without k_T)"""
    def __init__(s, j, K, T):
        s.c = np.exp(rng.normal(size=K)); s.m = rng.normal(size=(K, n))*np.array([np.sqrt(T)]*3+[1.])*.3; s.S = []
        for k in range(K):
            d = np.eye(n)[j]+mu/np.sqrt(T+1)*rng.normal(size=n)*(np.arange(n) == 3)+mu*rng.normal(size=n)*(np.arange(n) < 3)*(np.arange(n) != j)
            wd = np.array([np.sqrt(T)*10**rng.uniform(-.5, .5)]*3+[10**rng.uniform(-.3, .3)])
            s.S.append(np.diag(wd**2)+BIG**2*np.outer(d, d))
        s.S = np.array(s.S)

for w in (.40, .45):
    print(f"aligned family, w={w}: prediction without averaging T^{(3*w-1)/2:.3f}, with averaging bounded")
    for T in 10.**np.arange(0, 9, 2):
        a = b = 0
        for tr in range(40):
            u = [Al(j, rng.integers(1, 4), T) for j in range(3)]
            r, e = ratio(u, T, w, True);  a = max(a, r-2*e)
            r, e = ratio(u, T, w, False); b = max(b, r-2*e)
        print(f"   T={T:.0e}: max ratio with k_T: {a:8.4f}     without averaging: {b:10.3f}   T^((Nw-1)/2)={T**((3*w-1)/2):.2f}")
import sys
if len(sys.argv) > 1: sys.exit()
for w in (.40, .45):
    print(f"w={w}: N w={3*w:.2f}, (N-1)w={2*w:.2f}")
    for T in 10.**np.arange(-2, 9, 2):
        a = b = 0
        for tr in range(60):
            u = [Fn(j, rng.integers(1, 4)) for j in range(3)]
            r, e = ratio(u, T, w, True);  a = max(a, r-2*e)
            r, e = ratio(u, T, w, False); b = max(b, r-2*e)
        print(f"   T={T:.0e}: max ratio with k_T: {a:8.3f}     without averaging: {b:10.3f}")
