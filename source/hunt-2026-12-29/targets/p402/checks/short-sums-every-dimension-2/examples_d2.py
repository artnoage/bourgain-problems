"""d=2, numerical examples (no proof).
(1) Proposition 2: for a group with limit set on a line the double integral of Theorem 1 with the a, beta of Section 4 does not decay;
    for a Zariski dense group near it, it is >= (1/2) nu(W) mu(S^{(rho)}), rho=1/(4T).
(2) The sums of Corollaries 3 and 4 for the same groups, X=T^kappa: maximum over a window of T (they become small in both cases)."""
import numpy as np, math
def setup(G):
    A = np.array([[a, b, 0.] for (a, b), _ in G]); R2 = np.array([r*r for _, r in G])
    n = len(G)
    for i in range(n):
        for j in range(i): assert np.linalg.norm(A[i]-A[j]) > G[i][1]+G[j][1]
    return A, R2
def inv(A, R2, j, P):
    v = P-A[j]; return A[j]+R2[j]*v/np.sum(v*v, -1, keepdims=True)
def ps(A, R2, n):
    """Patterson-Sullivan measure on words of length n: masses m(jw)=|s_j'(x_w)|^delta m(w); delta by bisection"""
    k = len(R2)
    def it(delta, n):
        X = [A[j:j+1].copy() for j in range(k)]; M = [np.ones(1) for _ in range(k)]
        tot = []
        for _ in range(n):
            X2, M2 = [], []
            for j in range(k):
                x = np.concatenate([X[i] for i in range(k) if i != j]); m = np.concatenate([M[i] for i in range(k) if i != j])
                v2 = np.sum((x-A[j])**2, -1)
                X2.append(inv(A, R2, j, x)); M2.append(m*(R2[j]/v2)**delta)
            X, M = X2, M2; tot.append(sum(m.sum() for m in M))
        return X, M, tot[-1]/tot[-2]
    lo, hi = .01, 2.
    for _ in range(40):
        mid = (lo+hi)/2
        if it(mid, 6)[2] > 1: lo = mid
        else: hi = mid
    X, M, _ = it(lo, n); x = np.concatenate(X); m = np.concatenate(M); return lo, x, m/m.sum()
def elements(A, R2, lmin):
    k = len(R2); lev = [(A[j:j+1].copy(), A[j:j+1].copy(), R2[j:j+1].copy(), np.array([j]), [(j,)]) for j in range(k)]
    P, Q, L = [], [], []
    # words j w: p_{jw}=s_j(p_w), q_{jw}=q_w', lambda by (5.3) with v=s_j: lambda_j lambda_w |p_w-a_j|^{-2}
    cur = [(A[j:j+1].copy(), R2[j:j+1].copy()) for j in range(k)]
    # keep also the images of o
    o = np.array([.13, .21, .9]); curO = [inv(A, R2, j, o[None]) for j in range(k)]
    outL, outO = [], []
    while sum(len(c[0]) for c in cur):
        for j in range(k): outL.append(cur[j][1]); outO.append(curO[j])
        new, newO = [], []
        for j in range(k):
            p = np.concatenate([cur[i][0] for i in range(k) if i != j]); l = np.concatenate([cur[i][1] for i in range(k) if i != j]); oo = np.concatenate([curO[i] for i in range(k) if i != j])
            l2 = R2[j]*l/np.sum((p-A[j])**2, -1); ok = l2 > lmin
            new.append((inv(A, R2, j, p[ok]), l2[ok])); newO.append(inv(A, R2, j, oo[ok]))
        cur, curO = new, newO
    L = np.concatenate(outL); O = np.concatenate(outO)
    ch = (np.sum((O[:, :2]-o[:2])**2, -1)+O[:, 2]**2+o[2]**2)/(2*O[:, 2]*o[2])
    return L, ch
def chi(v): return np.where((v > .5) & (v < 3), np.exp(-1/np.maximum((v-.5)*(3-v), 1e-12)), 0.)
line = [((-1.5, 0.), .6), ((-.3, 0.), .5), ((.75, 0.), .45), ((1.7, 0.), .4)]
G1 = line
G2 = line+[((.3, 1.), .45)]
G3 = [((1., 0.), .55), ((-.5, .87), .55), ((-.5, -.87), .55), ((.1, .05), .3), ((1.2, 1.1), .5)]
for name, G in (('limit set on a line (alpha=0)', G1), ('line + one disc', G2), ('generic, 5 discs', G3)):
    A, R2 = setup(G); d, x, m = ps(A, R2, 9 if len(G) == 5 else 10)
    print(name, ': delta = %.3f, %d atoms' % (d, len(x)))
    # (1) S = x-axis, x_1=0, circle {(0,cos,sin)}: |x-w|^2=|x|^2+1 on S
    phi = np.linspace(math.pi/6, 5*math.pi/6, 400); w = np.stack([0*phi, np.cos(phi), np.sin(phi)], -1); nu = np.full(400, 2*math.pi/30/400)
    row = []
    for T in (10., 100., 1000., 10000.):
        rho = 1/(4*T); on = np.abs(x[:, 1]) < rho
        y = x[on]; my = m[on]
        if len(y) > 6000: idx = np.random.default_rng(0).choice(len(y), 6000, p=my/my.sum()); y = y[idx]; my = np.full(6000, my.sum()/6000)
        I = 0
        for a in range(0, 400, 50):
            D = .5*np.log(np.sum((y[:, None]-w[None, a:a+50])**2, -1)); B = .5*np.log(y[:, 0]**2+1)
            I += np.sum(my[:, None]*nu[None, a:a+50]*np.exp(1j*T*(D-B[:, None])))
        row.append('T=%g: mu(S^rho)=%.3f, |I|=%.4f >= %.4f' % (T, my.sum(), abs(I), .5*nu.sum()*my.sum()))
        assert abs(I) >= .5*nu.sum()*my.sum()
    print('  (1)', '; '.join(row))
    L, ch = elements(A, R2, 3e-7 if d < 1.2 else 3e-6)
    for kap in (.6, .8, 1.):
        r = []
        for T in (100., 1000., 10000., 100000.):
            X = T**kap
            if X*3e-7*(1 if d < 1.2 else 10) > .3: continue
            l = L[(X*L > .5) & (X*L < 3)]; c = ch[(ch/X > .5) & (ch/X < 3)]
            Ts = np.linspace(T, 1.1*T, 60)
            s3 = [abs(np.sum(chi(X*l)*np.exp(1j*t*np.log(l))))/np.sum(chi(X*l)) for t in Ts]
            s4 = [abs(np.sum(chi(c/X)*np.exp(1j*t*np.log(c))))/np.sum(chi(c/X)) for t in Ts]
            r.append('T=%g: n=%d, rms %.3f / %.3f' % (T, len(l), np.sqrt(np.mean(np.square(s3))), np.sqrt(np.mean(np.square(s4)))))
        print('  (2) kappa=%.1f (Cor.3/Cor.4, relative size)' % kap, '; '.join(r))
