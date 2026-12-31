# Numerical test of Lemma 6: M(exp(i(theta_c+w))) = a(w)+b(w) Log(-iw), b(0) = -(det E) Pi/(2 pi sqrt|det Hess vartheta|)
# (this is the author's  b(0,p) = -pi J(0,p) det E  written without Morse coordinates, for det N > 0)
import numpy as np, sys
from coins import *
from mz import M
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 5)

def hess(C, cz):
    """Hessian of vartheta (eigenphase z = e^{i vartheta(k)} ) at a critical zero, and the projection Pi"""
    k = cz['k']; th0 = cz['theta']
    X = np.diag(np.exp(1j*k))@C
    w, v = np.linalg.eig(X)
    i = int(np.argmin(abs(w-np.exp(-1j*th0)))); 
    q, _ = np.linalg.qr(v[:, [i]]); Pi = q@q.conj().T
    # Hess from (3.2): Delta = -2i e^{i Theta}(sin Theta - sum r_j sin phi_j); vartheta: theta-derivative 3/2 K - 3/2 lam
    K = np.cos(cz['Theta']); s = cz['sig']
    # F = sin Theta - sum r sin phi =0 -> F_theta dtheta + 1/2 F_kk =0; F_kk = + sum sigma_j xi_j^2 ; xi=(-k1-k2,k1,k2)
    Q = np.array([[s[0]+s[1], s[0]], [s[0], s[0]+s[2]]])
    return -Q/(1.5*(K-cz['lam'])), Pi

worst = 0; typ = {}
for t in range(8):
    C0 = haar(rng)
    H = [rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)) for _ in range(1)][0]; H = (H+H.conj().T)/2
    for p in (0.0, 0.03):
        w_, v_ = np.linalg.eigh(H); C = C0@(v_@np.diag(np.exp(1j*p*w_))@v_.conj().T)
        cz = critical_zeros(C, 3000)
        ths = np.array([c['theta'] for c in cz])
        for idx in rng.choice(len(cz), 3, replace=False):
            c = cz[idx]
            gap = min([abs(np.angle(np.exp(1j*(c['theta']-x)))) for j, x in enumerate(ths) if j != idx])
            if gap < 0.02: continue
            Hs, Pi = hess(C, c)
            ev = np.linalg.eigvalsh(Hs); eps = np.sign(ev)
            dE = np.exp(-1j*np.pi*(eps[0]+eps[1])/4)
            b_pred = -dE*Pi/(2*np.pi*np.sqrt(abs(np.linalg.det(Hs))))
            es = gap*1e-3*np.array([1, 2, 4, 8.])
            Ms = np.array([M(np.exp(1j*(c['theta']+1j*e)), C, tol=1e-11) for e in es])
            A = np.array([[1, np.log(e), e, e*np.log(e)] for e in es])
            sol = np.linalg.solve(A, Ms.reshape(4, 9)).reshape(4, 3, 3)
            err = np.max(abs(sol[1]-b_pred))/np.max(abs(b_pred))
            # Lemma 7: compression of a(0,0) to the complement of Pi has real part >= 1/2
            a0 = sol[0]; u, sv, vh = np.linalg.svd(np.eye(3)-Pi); W = u[:, :2]
            low = np.linalg.eigvalsh(W.conj().T@(a0+a0.conj().T)@W).min()
            kind = 'saddle' if eps[0]*eps[1] < 0 else ('min' if eps[0] > 0 else 'max')
            typ[kind] = typ.get(kind, 0)+1
            worst = max(worst, err)
            print("coin %d p=%.2f %-6s gap %.3f  |b_pred| %.4f  rel.err %.1e   2Re a22 >= %.4f" % (t, p, kind, gap, np.max(abs(b_pred)), err, low))
print("types", typ, " worst relative error of b(0,p):", worst)
