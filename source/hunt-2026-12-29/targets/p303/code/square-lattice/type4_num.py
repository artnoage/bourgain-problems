"""Test only (not used in the proof): floating point check of type4.py, Lemma 10.3(b) of the note.
Same coin, built from phi, e1, e2, e0 numerically; unitarity is tested; Disc(w) is computed from disc_X (not disc_Y) at 64 points
of a circle, the coefficients come from an FFT, the zeros from numpy.  Also: the 12 residual zeros are compared with the critical
values of w found by Newton's method for p_C = 0, x p_x = 0, y p_y = 0."""
import numpy as np
rng = np.random.default_rng(1)
a, b, tau, x1, x2, y1, y2, T00 = 3/5, 4/5, 1/2, 1/3, -2/5, 3/4, 5/7, -1/6
T = np.array([[0, 1j*tau, x1+1j*y1], [-1j*tau, 0, x2+1j*y2], [x1-1j*y1, x2-1j*y2, T00]])
V = (T+1j*np.eye(3)) @ np.linalg.inv(T-1j*np.eye(3))
B = np.array([[1, 0, b, a], [-1, 0, b, a], [0, 1, -a, b], [0, -1, -a, b]])/2**.5
K = np.eye(4, dtype=complex); K[:3, :3] = V
C = B @ K @ B.T
print('unitary', np.abs(C @ C.conj().T-np.eye(4)).max(), ' C phi = phi', np.abs(C @ B[:, 3]-B[:, 3]).max())

def minors():
    q = np.zeros((3, 3, 3), complex)
    for S in range(16):
        s = [i for i in range(4) if S >> i & 1]
        m = (-1)**len(s)*(np.linalg.det(C[np.ix_(s, s)]) if s else 1)
        q[1+(0 in s)-(1 in s), 1+(2 in s)-(3 in s), (0 in s)+(2 in s)] += m
    return q
q = minors()
def disc(w):
    Q = q @ np.array([1, w, w*w])            # Q[i][j] X^i Y^j
    A, Bb, Cc = Q[2], Q[1], Q[0]             # quadratic in X, coefficients polynomials in Y
    r = np.convolve(Bb, Bb)-4*np.convolve(A, Cc)
    e, d, c, bb, aa = r
    I = 12*aa*e-3*bb*d+c*c; J = 72*aa*c*e+9*bb*c*d-27*aa*d*d-27*e*bb*bb-2*c**3
    return 4*I**3-J*J
n = 64; ws = np.exp(2j*np.pi*np.arange(n)/n)
co = np.fft.fft([disc(w) for w in ws])/n
print('largest coefficient outside 4..20:', max(abs(co[:4]).max(), abs(co[21:]).max())/abs(co).max())
r = np.roots(co[4:21][::-1])
near1 = np.sort(abs(r-1))[:5]; print('distance of the zeros from 1 (five smallest):', near1)
res = np.array(sorted(r[np.argsort(abs(r-1))[4:]], key=lambda u: (abs(u), np.angle(u))))
print('12 residual zeros:'); print(np.round(res, 6))
print('smallest mutual distance', min(abs(res[i]-res[j]) for i in range(12) for j in range(i)), ' closed under w -> 1/conj w:', max(min(abs(1/np.conj(u)-res)) for u in res))
# critical values by Newton
def F(v):
    X, Y, w = v; P = np.array([1, w, w*w]); xs, ys = np.array([1/X, 1, X]), np.array([1/Y, 1, Y])
    g = lambda u, t: np.einsum('ijk,i,j,k', q, u, t, P)
    return np.array([g(xs, ys), g(xs*[-1, 0, 1], ys), g(xs, ys*[-1, 0, 1])])
found = []
for _ in range(6000):
    v = np.exp(rng.normal(0, .8, 3)+2j*np.pi*rng.random(3))
    ok = True
    for _ in range(60):
        f = F(v); Jm = np.zeros((3, 3), complex)
        for k in range(3):
            h = 1e-6*v[k]; u = v.copy(); u[k] += h; t = v.copy(); t[k] -= h; Jm[:, k] = (F(u)-F(t))/(2*h)
        try: dv = np.linalg.solve(Jm, f)
        except np.linalg.LinAlgError: ok = False; break
        v = v-dv
        if not np.all(np.isfinite(v)) or abs(v).max() > 1e4 or abs(v).min() < 1e-4: ok = False; break
        if abs(dv).max() < 1e-13*abs(v).max(): break
    if ok and abs(F(v)).max() < 1e-9 and abs(v[2]-1) > 1e-3 and all(abs(v[2]-u) > 1e-6 for u in found): found.append(v[2])
print('critical values found by Newton (w /= 1):', len(found), ' max distance to the zeros of Disc:', max(min(abs(u-res)) for u in found))
