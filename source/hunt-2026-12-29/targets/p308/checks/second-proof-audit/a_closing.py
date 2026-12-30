"""Independent test of Section 2 (Lemma 2.1) and of the formula for mu (Lemma 8.1).
Random graphs, random ports, random f.  mpmath-free, double precision."""
import numpy as np
rng = np.random.default_rng(12345)

def sysmat(A, V, sig, E):
    return A + np.diag(V - E - 1j*sig)

def Smat(L, sig):
    P = np.where(sig > 0)[0]
    G = np.linalg.inv(L)
    g = np.sqrt(sig[P])
    S = np.eye(len(P)) + 2j*(g[:, None]*G[np.ix_(P, P)]*g[None, :])
    return P, G, S

def Q(S, f):
    d = (f[:, None]-f[None, :])**2
    return 0.5*np.sum(np.abs(S)**2*d)

maxerr = dict(unit=0, Qform=0, M=0)
worst = -1e9
maxratio = 0
for trial in range(3000):
    n = rng.integers(3, 12)
    A = np.triu((rng.random((n, n)) < 0.4).astype(float), 1); A = A+A.T
    E = rng.normal()
    V = rng.normal(size=n)*rng.choice([0.3, 1, 5])
    sig = np.where(rng.random(n) < 0.6, rng.exponential(size=n)*rng.choice([1e-2, 1, 10]), 0.0)
    x = rng.integers(n)
    s = 10**rng.uniform(-3, 1); sig[x] = s
    if np.sum(sig > 0) < 3: continue
    f = rng.random(n)
    L = sysmat(A, V, sig, E)
    P, G, S = Smat(L, sig)
    maxerr['unit'] = max(maxerr['unit'], np.abs(S.conj().T@S-np.eye(len(P))).max())
    q = 1/G[x, x]; xi = V[x]-1j*s; zeta = xi-q
    if zeta.imag < 1e-9: continue
    Qf = Q(S, f[P])
    Mx = sum(4*sig[j]*s*abs(G[j, x])**2*(f[j]-f[x])**2 for j in P if j != x)
    ix = list(P).index(x)
    Mx2 = sum(abs(S[a, ix])**2*(f[P[a]]-f[x])**2 for a in range(len(P)))
    maxerr['M'] = max(maxerr['M'], abs(Mx-Mx2))
    # random discrete/absolutely continuous law varpi: mixture of 40 atoms (a probability law)
    atoms = xi.real + rng.standard_cauchy(40)*s*rng.choice([0.2, 1, 3])
    wts = rng.dirichlet(np.ones(40))
    # Q'(v)
    tot = 0
    for v, w in zip(atoms, wts):
        V2 = V.copy(); V2[x] = v; sig2 = sig.copy(); sig2[x] = 0
        P2, G2, S2 = Smat(sysmat(A, V2, sig2, E), sig2)
        tot += w*Q(S2, f[P2])
    mu = q**2/s*(np.sum(wts/(atoms-zeta))-1/q)
    gap = tot-(Qf+abs(mu)*Mx)
    worst = max(worst, gap/(1e-300+abs(mu)*Mx+1e-12))
    maxratio = max(maxratio, (tot-Qf)/(abs(mu)*Mx+1e-300))
print('errors', maxerr, ' max (lhs-rhs)/scale', worst, ' max (int Q - Q)/(|mu|M)', maxratio)
