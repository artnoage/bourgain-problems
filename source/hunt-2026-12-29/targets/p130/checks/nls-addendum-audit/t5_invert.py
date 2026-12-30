"""(ND_0) at A+G^2(x-pi/2)^2: smallest singular value of 1+E (on l^2, truncated) as a function of G, for antisymmetric A with failing (ND_0) at G=0;
and (8): |int (psi_j(V)^2-psi_j^2) w_m| <= 6 a^2 d_j^-2 |w_m|_inf, with w_m computed by a stable double precision method."""
import numpy as np
import common as cm

A_ = 700
N = 250


def smin(V, breaks=()):
    c = cm.cos_integrals_numeric(V, 2 * A_, breaks=breaks)
    lam, U = cm.eig(c, A_)
    B, Bp = cm.split(cm.Bmat(U, N, 2 * N + 1), N)
    sv = np.linalg.svd(B, compute_uv=False)
    s, ld = np.linalg.slogdet(B)
    E = B - np.eye(N)
    det2 = s * np.exp(ld - np.trace(E))
    return sv[-1], det2, np.abs(E).sum(1).max()


t0 = 3 * np.pi ** 2 / 8
for nm, Af, br in [('3pi^2/8 cos x', lambda x: t0 * np.cos(x), (np.pi / 2,)),
                   ('5 t0 cos x (t=15pi^2/8)', lambda x: 5 * t0 * np.cos(x), (np.pi / 2,)),
                   ('30 sign(pi/2-x)', lambda x: 30 * np.sign(np.pi / 2 - x), (np.pi / 2,))]:
    print(nm)
    for G in (0, 0.3, 1, 2, 4, 8, 16, 32):
        V = lambda x: Af(x) + G * G * (x - np.pi / 2) ** 2
        r = smin(V, br)
        print('   G=%-5g smallest s.v. of 1+E: %.5g   det_2 = %.5g   |E|_{l^inf} = %.4g' % (G, *r))

print('F(t cos x) along t: sign changes of det_2')
prev = None
for t in np.arange(0, 40, 0.5):
    V = lambda x: t * np.cos(x)
    r = smin(V)
    if prev is not None and prev[1] * r[1] < 0:
        print('   sign change between t=%.2f and %.2f (det_2 %.3g -> %.3g)' % (prev[0], t, prev[1], r[1]))
    prev = (t, r[1])
print('   predicted zeros: t = ab pi^2/8, ab =', [(ab, round(ab * np.pi ** 2 / 8, 3)) for ab in (3, 5, 7, 9, 11, 13, 15, 21, 27, 33)][:10])
