"""
Experiment B2.  Lemma 13.4/13.5 for complex e: zeros zeta(e) of the cluster function F(.,e) = w^T M_Lambda(.,e) u  versus
theta_s(e) = s (i/2pi)(w(e)-lhat(e)) + a(e),  w(e) = int log(e-s) dnu(s).   Prediction: zeta_s(e) - theta_s(e) = real constant.
"""
import numpy as np, sys
sys.path.insert(0, '.')
import expA
from expA import *
lam, eps, phi = 2.0, 0.15, 0.9
q, p = F[15], F[14]
evs = []
nth = 40
for j in range(nth):
    th = (j+0.5)/nth/q
    H = np.diag(v(th+np.arange(q)*p/q)) + np.diag(np.ones(q-1), 1) + np.diag(np.ones(q-1), -1); H[0, -1] += 1; H[-1, 0] += 1
    evs.append(np.linalg.eigvalsh(H))
ev = np.sort(np.concatenate(evs))
def wfun(z):                       # Im z > 0
    return np.log(z-ev).mean()
def Wfun(e, e0):                   # holomorphic branch near e0 (path e0 -> e)
    w, _ = W(np.array([e0, (e0+e)/2, e]), 0.1, nx=1024)
    im = np.unwrap(w.imag); return w.real[-1]+1j*im[-1]
def theta(sg, e, e0):
    Wc = Wfun(e, e0); Ws = np.conj(Wfun(np.conj(e), e0))
    return 1j/tp*(wfun(e)-Wc) if sg > 0 else -1j/tp*(wfun(e)-Ws)
def M(z, e, a, b):
    A = np.eye(2, dtype=complex); lg = 0.0
    for k in range(a, b+1):
        A = np.array([[e-v(z+k*om), -1], [1, 0]])@A; s = abs(A).max(); A = A/s; lg += np.log(s)
    return A, lg
# eigenpairs of a long box, centred
Nbox = 401; c = 200
rng = np.random.default_rng(11)
cases = []
for trial in range(4000):
    th = rng.random()
    H = np.diag(v(th+(np.arange(121)-60)*om)) + np.diag(np.ones(120), 1) + np.diag(np.ones(120), -1)
    e, psi = np.linalg.eigh(H); k = np.argmax(abs(psi[60]))
    if abs(psi[60, k]) > 0.8: cases.append((th, e[k]))
    if len(cases) >= 16: break
m = 24
for th0, e0 in cases:
    R = (2*m, 4*m); Lp = (-4*m, -2*m)
    MR, _ = M(th0, e0, *R); ML, _ = M(th0, e0, *Lp)
    wv = np.linalg.svd(MR)[0][:, 0].real; uv = np.linalg.svd(ML)[2][0].real
    def Fc(z, e):
        A, lg = M(z, e, Lp[0], R[1]); return wv@A@uv, lg
    def newton(z, e):
        for _ in range(60):
            h = 1e-7; f0, l0 = Fc(z, e); f1, l1 = Fc(z+h, e); f2, l2 = Fc(z-h, e)
            d = (f1*np.exp(l1-l0)-f2*np.exp(l2-l0))/(2*h); dz = f0/d
            if abs(dz) > 0.02: dz *= 0.02/abs(dz)
            z = z-dz
            if abs(dz) < 1e-14: break
        return z
    z0 = newton(th0, e0)
    # follow the zero along a path in the upper half plane
    pts = [e0+0.02j*np.exp(1j*t) for t in np.linspace(-1.2, 1.2, 4)]+[e0+0.004j, e0+0.05j, e0+0.05+0.05j]
    out = {+1: [], -1: []}
    for e in pts:
        z = z0
        for s in np.linspace(0, 1, 21)[1:]: z = newton(z, e0+s*(e-e0))
        for sg in (1, -1): out[sg].append(z-theta(sg, e, e0))
    spread = {sg: np.ptp(np.real(out[sg]))+np.ptp(np.imag(out[sg])) for sg in out}
    sg = min(spread, key=spread.get)
    h = np.array(out[sg])
    print("theta0=%.4f e0=%.4f: type %+d; Re h = %.6f, spread %.1e; max|Im h| = %.1e   (other type: spread %.1e)" % (th0, e0, sg, h.real.mean() % 1, np.ptp(h.real), abs(h.imag).max(), spread[-sg]))
