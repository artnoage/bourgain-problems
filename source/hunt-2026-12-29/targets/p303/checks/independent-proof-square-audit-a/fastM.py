"""vectorised adaptive Gauss-Kronrod quadrature for M(s;C) (k1-integral exact)."""
import numpy as np
from msc import inner_k1
from scipy.integrate._quad_vec import _quadrature_gk21  # nodes only used for reference
# Gauss-Kronrod 21 nodes/weights
xgk = np.array([0.995657163025808080735527280689003, 0.973906528517171720077964012084452, 0.930157491355708226001207180059508,
                0.865063366688984510732096688423493, 0.780817726586416897063717578345042, 0.679409568299024406234327365114874,
                0.562757134668604683339000099272694, 0.433395394129247190799265943165784, 0.294392862701460198131126603103866,
                0.14887433898163121088482600112972, 0.0])
wgk = np.array([0.011694638867371874278064396062192, 0.03255816230796472747881897245939, 0.05475589657435199603138130024458,
                0.07503967481091995276704314091619, 0.093125454583697605535065465083366, 0.109387158802297641899210590325805,
                0.123491976262065851077958109585166, 0.134709217311473325928054001771707, 0.142775938577060080797094273138717,
                0.147739104901338491374841515972068, 0.149445554002916905664936468389821])
wg = np.array([0.066671344308688137593568809893332, 0.149451349150580593145871339209604 - 0.0, 0.219086362515982043995534934228163,
               0.269266719309996355091226921569469, 0.295524224714752870173815619188769])
wg[1] = 0.149451349150580593145871339209604
X = np.concatenate([-xgk, xgk[:-1][::-1]])
WK = np.concatenate([wgk, wgk[:-1][::-1]])
WG = np.zeros(21)
gi = [1, 3, 5, 7, 9]
for a, w in zip(gi, wg):
    WG[a] = w
    WG[20 - a] = w


def Mfast(s, C, tol=1e-11, n0=24, maxlev=60):
    z = np.exp(1j * s)
    a = np.linspace(0, 2 * np.pi, n0 + 1)[:-1] + 0.01234
    h = np.full(n0, 2 * np.pi / n0)
    tot = np.zeros((4, 4), complex)
    err = 0
    for lev in range(maxlev):
        mid = a + h / 2
        k = (mid[:, None] + h[:, None] / 2 * X[None, :]).ravel()
        v = inner_k1(z, np.exp(1j * k), C).reshape(len(a), 21, 4, 4)
        IK = np.einsum('q,nqij->nij', WK, v) * (h / 2)[:, None, None]
        IG = np.einsum('q,nqij->nij', WG, v) * (h / 2)[:, None, None]
        e = abs(IK - IG).max((1, 2))
        good = (e < tol * np.maximum(h / (2 * np.pi), 1e-3)) | (h < 1e-15) | (e < 3e-13 * abs(IK).max((1, 2)))
        if len(a) > 20000:
            good[:] = True
        tot += IK[good].sum(0)
        err += e[good].sum()
        if good.all():
            break
        a, h = a[~good], h[~good]
        a = np.concatenate([a, a + h / 2])
        h = np.concatenate([h / 2, h / 2])
    return tot / (2 * np.pi), err


if __name__ == '__main__':
    import time
    from qw import haar
    from msc import M
    rng = np.random.default_rng(1)
    C = haar(rng)
    for s in (0.3 + 0.01j, 0.3 + 1e-5j, 0.3 + 1e-9j):
        t0 = time.time()
        a, e = Mfast(s, C)
        t1 = time.time()
        if s.imag > 1e-6:
            b, _ = M(s, C)
            print(s, np.abs(a - b).max(), e, t1 - t0, time.time() - t1)
        else:
            print(s, e, t1 - t0)
