"""Audit test 4.
(A) Lemma 5(ii): |I(H)| <= C rho^{-d} w^{d/2} (rho/sigma)^{1/2} Q(nu)^{1/2} Q(P)^{1/2} for all p1+p2=d; the largest observed ratio must stay
    bounded when rho -> 0.  Measures: point masses in the tubes V^(w), W^(w), among them arithmetic progressions (nearly extremal).
(B) the two cases in the proof of [C, Lemma 1] (isotropic vector in S near v(x0), or small functional)."""
import numpy as np
rng = np.random.default_rng(4022)
def orth(n): return np.linalg.qr(rng.normal(size=(n, n)))[0]
def Q(X, m, rho):
    k = np.floor(X/rho).astype(np.int64); _, inv = np.unique(k, axis=0, return_inverse=True); inv = inv.ravel()
    return np.sum(np.bincount(inv, weights=m)**2)
def I(M, X, a, H, U, b):
    s = 0
    for i in range(0, len(X), 500): s += a[i:i+500]@np.exp(1j*M*(X[i:i+500]@H@U.T))@b
    return abs(s)
def pts(B, perp, w, kind, N, step):
    k = B.shape[1]
    if kind == 0: c = rng.uniform(-1, 1, size=(N, k))                       # spread
    elif kind == 1:                                                        # progression in the first direction, spread in the others
        n = max(2, int(1/step)); c = rng.uniform(-1, 1, size=(N, k)); c[:, 0] = step*rng.integers(-n//2, n//2 + 1, size=N)
    else:                                                                  # progression, few points in the other directions
        n = max(2, int(1/step)); c = np.zeros((N, k)); c[:, 0] = step*rng.integers(-n//2, n//2 + 1, size=N)
        if k > 1: c[:, 1:] = rng.integers(0, 2, size=(N, k-1))*.3
    e = rng.uniform(-1, 1, size=(N, perp.shape[1])); e *= w/np.sqrt(max(1, perp.shape[1]))*(rng.random() < .7)
    return c@B.T + e@perp.T
print('(A) worst ratio |I|/bound')
for d, p1 in [(2, 1), (3, 1), (3, 2), (4, 2), (4, 1), (5, 3), (5, 2)]:
    line = []
    for rho in (.05, .02, .01, .005, .002):
        M = 1/rho; worst = 0
        for trial in range(60):
            w = rho**rng.uniform(.5, 1); O1, O2 = orth(d), orth(d); V, Vp, W, Wp = O1[:, :p1], O1[:, p1:], O2[:, :d-p1], O2[:, d-p1:]
            r = min(p1, d-p1); s = np.zeros((p1, d-p1)); sig = rho**rng.uniform(0, 1); s[0, 0] = sig
            for i in range(1, r): s[i, i] = sig*rng.random()*rng.integers(0, 2)
            # H with P_V H P_W given, other blocks random
            H = V@s@W.T + (rng.normal(size=(d, d)) - V@V.T@rng.normal(size=(d, d))@W@W.T*0)*0
            G = rng.normal(size=(d, d))*.3; H = H + G - V@V.T@G@W@W.T
            st = np.sqrt(2*np.pi*rho/sig); kind = trial % 3; N = 3000
            X = pts(V, Vp, w, kind, N, st); U = pts(W, Wp, w, kind, N, st); a = np.ones(N)/N; b = np.ones(N)/N
            if kind and rng.random() < .5: H = V@s@W.T      # pure rank one phase: coherent sum
            val = I(M, X, a, H, U, b)
            bd = rho**(-d)*w**(d/2)*(rho/sig)**.5*np.sqrt(Q(X, a, rho)*Q(U, b, rho)); worst = max(worst, val/bd)
        line.append('%g: %.3g' % (rho, worst))
    print(' d=%d p1=%d p2=%d   ' % (d, p1, d-p1), '  '.join(line))
print('(B) [C, Lemma 1]')
def V_(x): return np.concatenate([x, [x@x, 1.]])
def form(d):
    B = np.zeros((d+2, d+2)); B[:d, :d] = -2*np.eye(d); B[d, d+1] = B[d+1, d] = 1; return B
from scipy.linalg import expm
for d in (3, 5, 7):
    BF = form(d); line = []
    for w in (1e-3, 1e-4, 1e-5, 1e-6, 1e-8):
        r2 = 0; n1 = n2 = 0; diam = 0
        for trial in range(400):
            k = rng.integers(2, d+1); x0 = rng.uniform(-.5, .5, size=d)
            # S spanned by a vector near v(x0) and by vectors that are nearly 'tangent' at x0 (small functional) or arbitrary
            T = np.vstack([np.eye(d), 2*x0[None, :], np.zeros((1, d))])@orth(d)[:, :k-1]; T = T + 10**rng.uniform(-6, 0)*rng.normal(size=T.shape)
            v = V_(x0); r = rng.normal(size=d+2); v0 = v + w*r/np.linalg.norm(r)*rng.random(); S = np.linalg.qr(np.column_stack([v0, T]))[0]
            f = S.T@BF@v; nf = np.linalg.norm(f); l0 = S@(S.T@v)
            if nf <= w**.25: n1 += 1; continue
            n2 += 1; u = S@f/nf; c = [u@BF@u, 2*l0@BF@u, l0@BF@l0]; rt = np.roots(c) if abs(c[0]) > 1e-14 else np.array([-c[2]/c[1]])
            rt = rt[np.isreal(rt)].real; t = rt[np.argmin(abs(rt))]; l1 = l0 + t*u; x1 = l1[:d]/l1[-1]
            r2 = max(r2, np.linalg.norm(x1 - x0)/w**.75)
        line.append('%g: %.3g (%d/%d)' % (w, r2, n1, n2))
    print(' d=%d |x1-x0|/w^{3/4}:' % d, '  '.join(line))
