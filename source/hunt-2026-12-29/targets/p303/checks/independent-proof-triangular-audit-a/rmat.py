# R(C) with boundary values on |z|=1, high accuracy. M depends on z^3 only, so theta in an interval of length 2pi/3.
import numpy as np
from coins import *
from mz import adj3
_X = np.array([1, np.exp(2j*np.pi/3), np.exp(-2j*np.pi/3)])
_F = np.conj(np.array([[x**k for x in _X] for k in range(3)]))/3
_nod, _wt = np.polynomial.legendre.leggauss(20)

def Nb(z, C, y):
    """as mz.Ny, for |z|=1 (limit |z| -> 1-): branch chosen by the derivative of |x| in |z|"""
    n = y.shape[0]
    Pv = np.empty((3, n, 3, 3), complex)
    for a, x in enumerate(_X):
        d = np.stack([1/(x*y), np.full(n, x), y], 1)
        Pv[a] = x*adj3(np.eye(3)[None]-z*d[:, :, None]*C[None])
    P0, P1, P2 = np.tensordot(_F, Pv, axes=(1, 0))
    c0, c1, c2 = np.diag(C); de = det(C); b0, b1, b2 = np.conj([c0, c1, c2])
    A = z*z*de*b0*y-z*c1; G = z*z*de*b1-z*c0/y; B = 1-z**3*de-z*c2*y+z*z*de*b2/y
    Az = 2*z*de*b0*y-c1; Gz = 2*z*de*b1-c0/y; Bz = -3*z*z*de-c2*y+2*z*de*b2/y
    sq = np.sqrt(B*B-4*A*G)
    x1 = (-B+sq)/(2*A); x2 = (-B-sq)/(2*A)
    der = np.real(-z*(Az*x1*x1+Bz*x1+Gz)/(x1*sq))      # d log|x1| / d log|z|,  q_x(x1)=sq
    onc = np.abs(np.abs(x1)-np.abs(x2)) < 1e-7
    first = np.where(onc, der > 0, np.abs(x1) < np.abs(x2))
    sg = np.where(first, sq, -sq)
    e = lambda f: f[:, None, None]
    N2 = P1-e(B/(2*G))*P0-e(B/(2*A))*P2
    return P0/e(2*G)+P2/e(2*A)+N2/e(sg)

def Mb(z, C, tol=1e-12):
    c0, c1, c2 = np.diag(C); de = det(C); b0, b1, b2 = np.conj([c0, c1, c2])
    # y^2 disc = (bb)^2-4 y aa gg ; polynomial in y of degree 4
    bb = np.poly1d([-z*c2, 1-z**3*de, z*z*de*b2]); aa = np.poly1d([z*z*de*b0, -z*c1]); gg = np.poly1d([z*z*de*b1, -z*c0])
    ro = (bb*bb-4*np.poly1d([1, 0])*aa*gg).roots
    br = np.sort(np.angle(ro) % TP)
    br = np.concatenate([br, [br[0]+TP]])
    # substitution k = m - h cos(pi u) on each interval removes 1/sqrt end points; adaptive bisection in u
    tot = np.zeros((3, 3), complex)
    a = []; b = []; lo = []; hi = []
    for i in range(4):
        if br[i+1]-br[i] < 1e-15: continue
        for j in range(4): a.append(j/4); b.append((j+1)/4); lo.append(br[i]); hi.append(br[i+1])
    a, b, lo, hi = map(np.array, (a, b, lo, hi))
    def panel(a, b, lo, hi):
        m = .5*(a+b); h = .5*(b-a)
        u = (m[:, None]+h[:, None]*_nod[None])
        k = .5*(lo+hi)[:, None]-.5*(hi-lo)[:, None]*np.cos(np.pi*u)
        jac = .5*(hi-lo)[:, None]*np.pi*np.sin(np.pi*u)
        v = Nb(z, C, np.exp(1j*k.ravel())).reshape(len(a), len(_nod), 3, 3)
        return np.einsum('ij,ijkl->ikl', _wt[None]*jac*h[:, None], v)/TP
    I = panel(a, b, lo, hi)
    for it in range(15):
        m = .5*(a+b)
        I1 = panel(a, m, lo, hi); I2 = panel(m, b, lo, hi)
        err = np.max(np.abs(I1+I2-I), axis=(1, 2))
        # rounding noise of the discriminant near a branch point grows like 2^depth: stop refining at that level
        good = (err < np.maximum(tol, 2.0**it*4e-15*(1+np.max(np.abs(I), axis=(1, 2)))))
        tot += (I1+I2)[good].sum(0)
        if good.all(): return tot
        g = ~good
        a, b, lo, hi = np.concatenate([a[g], m[g]]), np.concatenate([m[g], b[g]]), np.concatenate([lo[g]]*2), np.concatenate([hi[g]]*2)
        I = np.concatenate([I1[g], I2[g]])
    tot += I.sum(0)
    return tot

def R(C, nt=14, T=34.0, np_=5, tol=1e-11, ths=None):
    """R(C)= (1/2pi) int M^{-1*}M^{-1} dtheta - 1"""
    if ths is None:
        cz = critical_zeros(C, 6000)
        ths = np.array([c['theta'] % (TP/3) for c in cz])
        ths = np.sort(ths); keep = [ths[0]]
        for t in ths[1:]:
            if t-keep[-1] > 1e-9: keep.append(t)
        if len(keep) > 1 and keep[-1]-TP/3-keep[0] > -1e-9: keep.pop()
        ths = np.array(keep)
    if len(ths) == 0: ths = np.array([0.0])
    ends = np.append(ths, ths[0]+TP/3)
    x, w = np.polynomial.legendre.leggauss(nt)
    # on [a, a+h] : theta = a + h e^{-t}, t in [0,T]; panels graded
    te = np.concatenate([[0, .5, 1.2, 2.4, 4.5, 8, 14, 22], [T]])
    tot = np.zeros((3, 3), complex)
    for i in range(len(ths)):
        a, b = ends[i], ends[i+1]; h = .5*(b-a)
        for sgn, base in ((1, a), (-1, b)):
            for p in range(len(te)-1):
                m = .5*(te[p]+te[p+1]); hh = .5*(te[p+1]-te[p])
                for q in range(nt):
                    t = m+hh*x[q]; e = h*np.exp(-t)
                    if e < 3e-14: continue
                    Mi = inv(Mb(np.exp(1j*(base+sgn*e)), C, tol))
                    tot += w[q]*hh*e*(Mi.conj().T@Mi)
    return tot*3/TP-np.eye(3), len(ths)

def R_series(C, n):
    """sum_{m<=n} a_m^* a_m by direct evolution (for a check)"""
    L = n+3; psi = np.zeros((2*L+1, 2*L+1, 3, 3), complex)
    psi[L, L] = np.eye(3); out = np.zeros((3, 3), complex)
    for m in range(1, n+1):
        phi = np.einsum('ij,xyjk->xyik', C, psi)
        new = np.zeros_like(phi)
        new[:-1, :-1, 0] = phi[1:, 1:, 0]; new[1:, :, 1] = phi[:-1, :, 1]; new[:, 1:, 2] = phi[:, :-1, 2]
        a = new[L, L].copy(); out += a.conj().T@a; new[L, L] = 0; psi = new
    return out

if __name__ == "__main__":
    import time
    rng = np.random.default_rng(2)
    C = haar(rng); t0 = time.time()
    r1, k = R(C); t1 = time.time(); print("critical values per period:", k, " time %.1f s" % (t1-t0))
    r2, k = R(C, nt=20, tol=1e-12); print("change with more nodes: %.1e" % np.max(abs(r1-r2)), " time %.1f s" % (time.time()-t1))
    for n in (60, 120, 240): 
        s = R_series(C, n); print(n, "evolution: R - partial sum, eigenvalues of the rest:", np.linalg.eigvalsh(r2-s))
    print("eigenvalues of R:", np.linalg.eigvalsh(r2))
    Cs = np.array([[-1, -2, -2], [-2, 2, -1], [-2, -1, 2]])/3
    s = R_series(Cs, 240); print("C_*: partial sums (240 steps):", np.linalg.eigvalsh(s))
