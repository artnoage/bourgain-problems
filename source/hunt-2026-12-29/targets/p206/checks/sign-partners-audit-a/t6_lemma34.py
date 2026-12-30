"""Own test of Lemma 3.4 with a real orbit space: Y = T, Y' = T, Phi(t,y') = (t, N t + y'), P = 27 (s=1, 2s=2).
All conditions on n mod P are checked on P-fibres; the exception at frequency (0,0) is checked by the global mean.
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np, itertools
from fluxlib import lemma32, lemma33
rng = np.random.default_rng(3)
P, s = 27, 1
def run(N, seed):
    rng = np.random.default_rng(seed)
    w, d = 0.10/P, 0.11/P
    c = lambda y: 0.2+0.01*np.sin(2*np.pi*y)
    dT = lambda a: np.abs((a+0.5) % 1-0.5)
    def level(t, y):                              # F^(i) = {level <= i}
        l1 = np.maximum((dT(t-c(y))-w)/d, 0)
        l2 = np.maximum(np.maximum((dT(t-0.71)-w)/d, (dT(y-0.5)-0.2)/0.05), 0)
        return np.minimum(l1, l2)
    # nu_P(F^(3)) by fine sampling
    uu, yy = np.meshgrid(np.linspace(0, 1/P, 400, endpoint=False), np.linspace(0, 1, 400, endpoint=False), indexing='ij')
    cnt = sum((level(uu+j/P, yy) <= 3).astype(int) for j in range(P)); nu3 = cnt.max()
    assert nu3 <= 2*s
    # grid on T x Y'
    nf, ny = 27*8, 7
    Ng = P*nf*4; nfib = Ng//P
    t = np.arange(Ng)/Ng; yp = np.arange(ny)/ny
    T_, YP = np.meshgrid(t, yp, indexing='ij'); Y_ = (N*T_+YP) % 1
    lev = level(T_, Y_)
    mu = np.clip((lev-2)/0.8, 0, 1); mu = mu*mu*(3-2*mu)
    g = sum(rng.normal()*np.cos(2*np.pi*(rng.integers(-40, 40)*T_+rng.integers(-2, 3)*YP+rng.random())) for _ in range(12))*0.01
    phi = g*mu; phi -= phi.sum()/mu.sum()*mu
    assert abs(phi.mean()) < 1e-16 and np.abs(phi[lev <= 2]).max() == 0
    lam = np.sqrt(np.abs(phi).max())
    # cover of the orbit space by boxes, product partition of unity (triangular hat functions; smoothness irrelevant for the algebra)
    nu_, nv_ = 48, 60
    Jcache = {}
    def data(J):
        if J not in Jcache: Jcache[J] = (lemma32(P, s, J), lemma33(P, s, J))
        return Jcache[J]
    def sheets(a, b, r):                          # J = {j : sheet j of the closed box meets F^(r)}, check contained in F^(r+1)
        us = (a+np.linspace(-1, 1, 21))/(nu_*P); ys = (b+np.linspace(-1, 1, 21))/nv_
        U, V = np.meshgrid(us, ys, indexing='ij'); J = []
        for j in range(P):
            l = level(U+j/P, V)
            if l.min() <= r:
                assert l.max() <= r+1, (a, b, j, l.min(), l.max())
                J.append(j)
        assert len(J) <= 2*s
        return tuple(J)
    F = phi.reshape(P, nfib, ny); LEV = lev.reshape(P, nfib, ny)
    phib = F.mean(0)
    u = np.arange(nfib)/Ng; Yf = Y_.reshape(P, nfib, ny)[0]
    def active(i, k):
        x = u[i]*nu_*P; y = Yf[i, k]*nv_
        a0, b0 = int(np.floor(x)), int(np.floor(y)); fa, fb = x-a0, y-b0
        return [(a0+da, b0+db, (fa if da else 1-fa)*(fb if db else 1-fb)) for da in (0, 1) for db in (0, 1)]
    J1 = {}; J2 = {}
    def key(a, b): return (a, b % nv_)
    A1 = np.zeros((P, nfib, ny)); A2 = np.zeros_like(A1)
    err = dict(spec=0., sumA=0., vanish=0., boundA=0., boundB=0.)
    j = np.arange(P); W = np.exp(-2j*np.pi*np.outer(j, j)/P)/P
    r = np.minimum(j, P-j); evens = np.isin(j, np.mod(2*np.arange(-s, s+1), P))
    neg = {0: r <= s, 1: evens, 2: (r > 0) & (r <= 2*s)}
    total = np.zeros_like(F); betas = set()
    # the numbering of the sheets over box (a,b): sheet j contains (u + j/P, y) with u near a/(nu_ P) (a may be nu_: then u in [.,1/P) is still the point itself)
    for i in range(nfib):
        for k in range(ny):
            act = active(i, k); al1 = np.zeros(P); al2 = np.zeros(P)
            for a, b, om in act:
                kk = key(a, b)
                if kk not in J2: J2[kk] = sheets(a, b, 2)
                x1, x2 = data(J2[kk])[1]; al1 += om*x1; al2 += om*x2
            assert abs(np.mean(al1*al2)-1) < 1e-10
            A1[:, i, k] = phib[i, k]*al1/lam; A2[:, i, k] = lam*al2
            psi = F[:, i, k]-phib[i, k]*al1*al2
            total[:, i, k] += A1[:, i, k]*A2[:, i, k]
            fA, fB = W@A1[:, i, k], W@A2[:, i, k]
            err['spec'] = max(err['spec'], np.abs(fA[neg[2]]).max()/lam, np.abs(fB[~neg[2] & (r > 0)]).max()/lam, abs(fB[0]-lam)/lam)
            fr = LEV[:, i, k] <= 1
            for a, b, om in act:
                kk = key(a, b); betas.add(kk)
                if kk not in J1: J1[kk] = sheets(a, b, 1)
                B0, B1, L0, L1, _ = data(J1[kk])[0]
                assert np.abs(psi[list(J1[kk])]).max(initial=0) < 1e-13
                for q, (Bv, Lm) in enumerate(((B0, L0), (B1, L1))):
                    A = om*(Lm@psi)/lam; B = lam*Bv
                    total[:, i, k] += A*B
                    err['spec'] = max(err['spec'], np.abs((W@A)[neg[q]]).max()/lam, np.abs((W@B)[~neg[q]]).max()/lam)
                    err['vanish'] = max(err['vanish'], np.abs(A[fr]).max(initial=0), np.abs(B[fr]).max(initial=0))
                    err['boundA'] = max(err['boundA'], np.abs(A).max()/lam); err['boundB'] = max(err['boundB'], np.abs(B).max()/lam)
            err['vanish'] = max(err['vanish'], np.abs(A1[fr, i, k]).max(initial=0), np.abs(A2[fr, i, k]).max(initial=0))
    err['sumA'] = np.abs(total-F).max()/np.abs(phi).max()
    print(f'N={N}: nu_P(F3)={nu3}, #boxes used={len(betas)}, #J={len(Jcache)}; first pair: mean A = {A1.mean():.1e} (must be 0), mean B/lam = {A2.mean()/lam:.6f}; '
          + ', '.join(f'{k}={v:.2e}' for k, v in err.items()), flush=True)
for N in (27, 27*3, 27*8, 27*100): run(N, N)
