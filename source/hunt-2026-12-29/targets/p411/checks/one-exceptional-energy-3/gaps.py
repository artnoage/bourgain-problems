"""Section 6: the crossing of the two classes at distance |n| opens a gap of size exp(-L|n|+o(n)).
Gap with label n: IDS = {n w}.  Edges from periodic approximants (max_x E_k, min_x E_{k+1}), golden-section refined in x."""
import numpy as np
from density_lib import fib, GOLD
from lyap import lyap


def ev(vf, p, q, x, s):
    ph = x + np.arange(q)*p/q
    H = np.diag(vf(ph)) + np.diag(np.ones(q-1), 1) + np.diag(np.ones(q-1), -1)
    H[0, -1] += s
    H[-1, 0] += s
    return np.linalg.eigvalsh(H)


def edges(vf, p, q, nx=48):
    xs = (np.arange(nx)/nx)/q
    T = np.array([[ev(vf, p, q, x, s) for x in xs] for s in (1.0, -1.0)])   # s, x, k
    return xs, T


def refine(vf, p, q, xs, T, k, sign):
    """max over x of sign*E_k(x)"""
    best = -np.inf
    for si, s in enumerate((1.0, -1.0)):
        j = np.argmax(sign*T[si, :, k])
        h = xs[1]-xs[0]
        a, b = xs[j]-h, xs[j]+h
        g = (np.sqrt(5)-1)/2
        f = lambda x: sign*ev(vf, p, q, x, s)[k]
        c, d = b-g*(b-a), a+g*(b-a)
        fc, fd = f(c), f(d)
        for _ in range(32):
            if fc > fd:
                b, d, fd = d, c, fc
                c = b-g*(b-a)
                fc = f(c)
            else:
                a, c, fc = c, d, fd
                d = a+g*(b-a)
                fd = f(d)
        best = max(best, fc, fd)
    return best


pots = {
    "5cos+0.6 sin4pi x": lambda z: 5*np.cos(2*np.pi*z)+0.6*np.sin(4*np.pi*z),
    "GPS a=2.5 b=0.3": lambda z: 5*np.cos(2*np.pi*z)/(1-0.3*np.cos(2*np.pi*z)),
}
for name, vf in pots.items():
    p, q = fib(9)
    p, q = (p, q) if p < q else (q, p)
    xs, T = edges(lambda t: np.real(vf(t)), p, q)
    print(name, "p/q =", p, q)
    for n in list(range(1, 15)):
        out = []
        for sg in (1, -1):
            k = (sg*n*p) % q         # number of bands below the gap
            lo = refine(lambda t: np.real(vf(t)), p, q, xs, T, k-1, 1.0)
            hi = -refine(lambda t: np.real(vf(t)), p, q, xs, T, k, -1.0)
            G, em = hi-lo, (hi+lo)/2
            L = lyap(vf, em, 0.0, n=20000, nph=32)[0][0]
            out.append((sg*n, em, G, -np.log(max(G, 1e-300))/n, L))
        print("   " + "   ".join("n=%+3d e=%8.4f gap=%.3e -log(gap)/|n|=%.4f L=%.4f |n|(diff)=%+.2f" % (*o, o[0]*0+abs(o[0])*(o[3]-o[4])) for o in out))
