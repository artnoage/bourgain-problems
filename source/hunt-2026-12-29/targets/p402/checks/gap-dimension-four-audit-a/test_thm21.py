"""Examples for Theorem 2.1 and Lemma 2.4 (d=1,2 and the few-factor counterexamples in d=2,3,4). Evidence only."""
import numpy as np
rng = np.random.default_rng(11)
nX, nP = 400000, 1500

def cantor(n, base, digits, levels):
    """random elements of a self-similar set in [0,1]"""
    x = np.zeros(n)
    for j in range(1, levels+1): x += rng.choice(digits, size=n)/base**j
    return x
def rfractal(depth, m, base):
    """random fractal: in every interval keep m random children out of base; returns all left end points (uniform measure)"""
    pts = np.zeros(1)
    for j in range(1, depth+1):
        pts = np.concatenate([p+np.sort(rng.choice(base, m, replace=False))/base**j for p in pts])
    return pts

def J1(xi, u, X, M):
    """d=1 or complex d=2: mean over pairs of |mean_X exp(iM Re(conj(xi)u X))|"""
    out = np.empty(len(xi))
    for i in range(len(xi)):
        w = np.conj(xi[i])*u[i]
        out[i] = abs(np.exp(1j*M*np.real(w*X)).mean())
    return out.mean()

print("d=1: lattice example, X_j=1+m/n, nu=P uniform on Z/N, M=2 pi N^2 n^2 (coherent for k<=2)")
n, N = 13, 11
M = 2*np.pi*N*N*n**2
for k in range(1, 7):
    X = np.ones(nX)
    for _ in range(k): X = X*(1+rng.integers(0, n, nX)/n)
    xi, u = rng.integers(0, N, nP)/N, rng.integers(0, N, nP)/N
    print("   k=%d  J=%.4f  (kappa=log n/log M=%.2f; pairs with xi u=0: %.3f)" % (k, J1(xi, u, X, M), np.log(n)/np.log(M), 1-(1-1/N)**2))

print("d=1: nu,P = random fractals of dimension 1/4 (3 of 81 children), X_j=1+Cantor(1/3) of dimension 0.63")
for L in (2, 3):
    F1, F2 = rfractal(L, 3, 81), rfractal(L, 3, 81); M = 81.**L
    for k in (1, 2, 3, 5, 8):
        X = np.ones(nX)
        for _ in range(k): X = X*(1+cantor(nX, 3, [0, 2], 4*L))
        xi, u = rng.choice(F1, nP), rng.choice(F2, nP)
        print("   M=81^%d k=%d  J=%.4f   log J/log M=%.3f" % (L, k, J1(xi, u, X, M), np.log(J1(xi, u, X, M))/np.log(M)))

print("d=2 (complex numbers); nu on a segment direction 1, P on a segment of direction exp(i phi)")
seg = lambda n: rng.uniform(-1, 1, n)
laws = {
 "real scalars": lambda n: 1+cantor(n, 3, [0, 2], 16)+0j,
 "spiral e^{(1+2i)s}": lambda n: np.exp((1+2j)*cantor(n, 3, [0, 2], 16)),
 "vertical line 1+it": lambda n: 1+1j*(0.2+cantor(n, 3, [0, 2], 16)),
 "scalar times 4 random rotations": lambda n: (1+cantor(n, 3, [0, 2], 16))*1j**rng.integers(0, 4, n)}
for name, law in laws.items():
    for phi in (np.pi/2, 1.0):
        row = []
        for k in (1, 2, 3, 6):
            X = np.ones(nX, complex)
            for _ in range(k): X = X*law(nX)/1.5
            for M in (1e3, 1e5):
                xi, u = seg(nP)+0j, seg(nP)*np.exp(1j*phi)
                row.append(J1(xi, u, X, M))
        print("   %-32s phi=%.2f  J(k=1,2,3,6; M=1e3,1e5) =" % (name, phi), " ".join("%.3f" % r for r in row))

print("d=2: nu, P uniform on Gaussian lattices (Z/N)^2 cap disc, X_j in (1/n)Z[i], 1<=|X|<=2; M=2 pi N^2 n^2")
n, N = 5, 7
M = 2*np.pi*N*N*n**2
G = np.array([a+1j*b for a in range(-2*n, 2*n+1) for b in range(-2*n, 2*n+1) if n*n <= a*a+b*b <= 4*n*n])/n
Z = np.array([a+1j*b for a in range(-N, N+1) for b in range(-N, N+1) if a*a+b*b <= N*N])/N
for k in (1, 2, 3, 4, 6, 10):
    X = np.ones(nX, complex)
    for _ in range(k): X = X*rng.choice(G, nX)
    xi, u = rng.choice(Z, nP), rng.choice(Z, nP)
    print("   k=%d  J=%.4f" % (k, J1(xi, u, X, M)))

print("Lemma 2.4 with too few factors: l=d-1, B=B~=segment e_d; <e,X_1...X_l e> is constant, norms are not concentrated")
def conf_from(cols_in, cols_out, d):
    """conformal matrix mapping orthonormal cols_in to orthogonal cols_out of equal lengths"""
    r = np.linalg.norm(cols_out[:, 0]); A = cols_in; C = cols_out/r
    QA = np.linalg.svd(A)[0][:, A.shape[1]:]; QC = np.linalg.svd(C)[0][:, C.shape[1]:]
    return r*(np.column_stack([C, QC]) @ np.column_stack([A, QA]).T)
for d in (2, 3, 4, 5, 6):
    l = d-1; I = np.eye(d); e = I[:, d-1]; vals = []; norms = []
    for t in range(200):
        s = rng.uniform(0, 1, l)
        Xs = [None]*l
        # X_l e = e+s a_1 ; then W has dim 1, etc.; e_1 is reserved for X_1^T e = e+s v, v=e_1
        if l == 1:
            Xs[0] = conf_from(e[:, None], (e+s[0]*I[:, 0])[:, None], d)
            vals.append(e @ Xs[0] @ e); norms.append(np.linalg.norm(Xs[0], 2)); continue
        W = [I[:, 1]]                        # directions occurring in X_j...X_l e - e
        Xs[l-1] = conf_from(e[:, None], (e+s[l-1]*W[0])[:, None], d)
        for j in range(l-2, 0, -1):
            m = len(W); r = np.sqrt(1+s[j]**2)
            new = [I[:, i] for i in range(1, m+2)]   # m+1 directions orthogonal to e and e_1
            Xs[j] = conf_from(np.column_stack([e]+W), np.column_stack([e+s[j]*new[0]]+[r*w for w in new[1:]]), d)
            W = new
        Xs[0] = conf_from(e[:, None], (e+s[0]*I[:, 0])[:, None], d).T
        P = I
        for X in Xs: P = P @ X
        vals.append(e @ P @ e); norms.append([np.linalg.norm(X, 2) for X in Xs])
    print("   d=%d l=%d: <e,Xe> in [%.12f, %.12f], norms of the factors in [%.3f, %.3f]" % (d, l, min(vals), max(vals), np.min(norms), np.max(norms)))
