"""T3 (numerical).  The inequality (4.3) / property (R), tested on functions g in H^1_0 with ||Im g||_1 / ||g||_1 -> 0.

For F in L^1 the number  D(F) = sup{ |int h F dm| : h in H^inf, ||h|| <= 1 } = dist_{L^1}(F, H^1_0)  is computed by iteratively
reweighted least squares; each weighted projection onto H^2_0(w) is explicit: w = |phi|^2, phi outer, k = phi^{-1} P_0(phi F).
Every iterate gives an upper bound of D(F).

Prediction of the main lemma: for odd N,  D(N(Re g)) / ||g||_1 -> 0  if ||Im g||_1/||g||_1 -> 0.   For even N this is false.
Family 1: g = i sum_k c_k ((1+eps) a_k + z)/((1+eps) a_k - z), c_k in R^d, sum c_k = 0.
Family 2: cascades: Im g = a vector measure on a tree with L levels whose direction performs a random walk with steps ~ 1/sqrt(L)
          (total variation bounded, ||Re g||_1 ~ L): here the direction of Re g changes at all scales.
"""
import numpy as np

rng = np.random.default_rng(5)


def P0(f):
    c = np.fft.fft(f, axis=-1)
    n = f.shape[-1]
    c[..., 0] = 0
    c[..., n//2:] = 0
    return np.fft.ifft(c, axis=-1)


def outer(w):
    """phi outer with |phi|^2 = w"""
    n = len(w)
    c = np.fft.fft(0.5*np.log(w))
    c[1:n//2] *= 2
    c[n//2:] = 0
    return np.exp(np.fft.ifft(c))


def dist(F, it=60):
    k = P0(F)
    best = np.mean(abs(F-k))
    s = np.mean(abs(F))
    best = min(best, s)
    e = 1e-1*s
    for i in range(it):
        w = 1/np.sqrt(abs(F-k)**2+e*e)
        phi = outer(w)
        k = P0(phi*F)/phi
        best = min(best, np.mean(abs(F-k)))
        e = max(e*0.8, 1e-5*s)
    return best


def odd1(x):                                   # x1^3/|x|^2
    r2 = np.sum(x*x, 0)+1e-300
    return x[0]**3/r2


def odd2(x):                                   # Re (x1+i x2)^3/|x|^2 : odd, orthogonal to the linear functions
    r2 = np.sum(x*x, 0)+1e-300
    return (x[0]**3-3*x[0]*x[1]**2)/r2


def odd3(x):                                   # x1 |x2| (x2^2)/|x|^3-like, only Lipschitz: x1|x2|/|x|
    r = np.sqrt(np.sum(x*x, 0))+1e-300
    return x[0]*abs(x[1])/r


def even1(x):
    return np.sqrt(np.sum(x*x, 0))


def even2(x):                                  # (x1^2-x2^2)/|x|
    r = np.sqrt(np.sum(x*x, 0))+1e-300
    return (x[0]**2-x[1]**2)/r


Ns = [('x1^3/|x|^2', odd1), ('Re(x1+ix2)^3/|x|^2', odd2), ('x1|x2|/|x|', odd3), ('|x| (even)', even1), ('(x1^2-x2^2)/|x| (even)', even2)]


def report(label, g):
    ng = np.mean(np.sqrt(np.sum(abs(g)**2, 0)))
    ni = np.mean(np.sqrt(np.sum(g.imag**2, 0)))
    row = ['%.3f' % (dist(N(g.real).astype(complex))/ng) for _, N in Ns]
    print('  %-26s ||Im g||/||g|| = %.3f   D(N(Re g))/||g||:  ' % (label, ni/ng)+'  '.join(row), flush=True)


print('columns: '+', '.join(n for n, _ in Ns))
print('Family 1 (three poles, directions c_k with sum 0)')
n = 2**17
zeta = np.exp(2j*np.pi*(np.arange(n)+.5)/n)
c = np.array([[1, 0], [-.5, np.sqrt(3)/2], [-.5, -np.sqrt(3)/2]]).T
a = np.exp(1j*np.array([0.3, 2.2, 4.4]))
for eps in [1e-1, 1e-2, 1e-3, 1e-4]:
    g = sum(1j*c[:, [k]]*(((1+eps)*a[k]+zeta)/((1+eps)*a[k]-zeta))[None, :] for k in range(3))
    report('eps = %.0e' % eps, g)

print('Family 2 (cascades; the direction diffuses over L levels)')
for L in [5, 8, 11, 14]:
    n = 2**(L+3)
    # tree with branching 2: every node carries a vector v; children v/2 + t, v/2 - t with |t| ~ |v|/sqrt(L) orthogonal steps
    # and unequal splitting, so that the measure is singular at every scale
    V = np.array([[1.0, 0.0]]).T
    for l in range(L):
        m = V.shape[1]
        p = np.where(rng.random(m) < .5, .9, .1)
        r = np.sqrt(np.sum(V**2, 0))
        perp = np.array([-V[1], V[0]])
        s = rng.choice([-1, 1], m)*np.sqrt(2.0/L)*np.minimum(p, 1-p)
        c1 = V*p+perp*s
        c2 = V*(1-p)-perp*s
        V = np.stack([c1, c2], 2).reshape(2, 2*m)
    mu = np.repeat(V, 8, axis=1)/8*n            # density on the grid with n points, 8 points per cell
    # subtract the mean by a smooth part, Im g = mu - mean, g = i (mu + i H mu) analytic with g(0) = 0
    c = np.fft.fft(mu, axis=1)
    c[:, 0] = 0
    c[:, 1:n//2] *= 2
    c[:, n//2:] = 0
    # smooth at the scale of one cell
    fr = np.arange(n)
    c = c*np.exp(-0.5*(fr/(n/8.0))**2)[None, :]
    g = 1j*np.fft.ifft(c, axis=1)
    report('L = %d' % L, g)
