"""Lemma 4.1 (words, Floquet covering) and Lemma 4.3 Steps 3-5 on examples (own script)."""
import numpy as np, itertools
rng = np.random.default_rng(11)

# ---- words: trace identities and max over words
def T(lam, eps, j): return np.array([[lam*np.exp(j*eps), -1], [1, 0]])
eps = 0.137
err = 0
for lam in np.linspace(0.4, 2, 60):
    beta = lam*(np.exp(eps)-1)
    for n in range(1, 8):
        T0, T1 = T(lam, eps, 0), T(lam, eps, 1)
        if lam < 2:
            t0 = np.arccos(lam/2); s = (n+1)*t0
            err = max(err, abs(np.trace(T1@np.linalg.matrix_power(T0, n))-(2*np.cos(s)+beta/np.sin(t0)*np.sin(s)) if t0 > 1e-6 else 0))
        if lam*np.exp(eps) < 2:
            t1 = np.arccos(lam*np.exp(eps)/2); s = (n+1)*t1
            err = max(err, abs(np.trace(T0@np.linalg.matrix_power(T1, n))-(2*np.cos(s)-beta/np.sin(t1)*np.sin(s))))
print('trace identities, max error', err)

# ---- Step 3/4: box C_R minus corners, periodic outside potential, five colours
def build(R, L, Vout, E):
    sites = [(a, b) for a in range(-L, L+1) for b in range(-L, L+1)]
    idx = {s: i for i, s in enumerate(sites)}
    A = np.zeros((len(sites),)*2)
    for (a, b), i in idx.items():
        for t in ((a+1, b), (a, b+1)):
            if t in idx: A[i, idx[t]] = A[idx[t], i] = 1
    inC = lambda s: max(abs(s[0]), abs(s[1])) <= R and not (abs(s[0]) == R and abs(s[1]) == R)
    C = [s for s in sites if inC(s)]; O = [s for s in sites if not inC(s)]
    ic = [idx[s] for s in C]; io = [idx[s] for s in O]
    Ho = A[np.ix_(io, io)]+np.diag([Vout(s) for s in O])-E*np.eye(len(O))
    Zt = E*np.eye(len(C))-A[np.ix_(ic, ic)]+A[np.ix_(ic, io)]@np.linalg.solve(Ho, A[np.ix_(io, ic)])
    return C, Zt

E = 0.0
worst = 0; jacerr = 0; monot = True; cnt = 0
for R in (3, 4, 5):
    # outside potential in (E-4,E), checkerboard-like with a gap at E (values -3.5/-0.5 plus noise)
    noise = {}
    def Vout(s):
        if s not in noise: noise[s] = rng.uniform(-0.05, 0.05)
        return (-3.6 if (s[0]+s[1]) % 2 else -0.4)+noise[s]
    C, Zt = build(R, R+7, Vout, E)
    col = np.array([(s[0]+2*s[1]) % 5 for s in C])
    Ind = np.array([(col == i).astype(float) for i in range(5)])
    def eigs(v): return np.linalg.eigh(np.diag(v@Ind)-Zt)
    for trial in range(400):
        v = rng.uniform(E-4, E+4, 5)
        lam, U = eigs(v)
        k = rng.integers(len(lam))
        if not (np.all(v-lam[k] >= E-4) and np.all(v-lam[k] <= E+4)):
            # choose k with |lam_k| small and shift
            k = np.argmin(np.abs(lam))
        vv = v-lam[k]
        if np.all(np.abs(vv-E) <= 4):
            psi = U[:, k]; m = (Ind@psi**2); worst = max(worst, m.max()); cnt += 1
        # Jacobian of X^(l) in Step 4 by finite differences
        def mfun(v): return np.linalg.eigvalsh(np.diag(v@Ind)-Zt)[k]
        def X(eta):
            b = np.concatenate([v[:4]+eta, [v[4]]]); s = -mfun(b); return b+s
        d = 1e-5; J = np.zeros((5, 4))
        for i in range(4):
            e = np.zeros(4); e[i] = d; J[:, i] = (X(e)-X(-e))/(2*d)
        psi = U[:, k]; p = Ind@psi**2
        gap = min(abs(lam[k]-lam[k-1]) if k > 0 else 9, abs(lam[k]-lam[k+1]) if k+1 < len(lam) else 9)
        if gap > 1e-2:
            for l in range(5): jacerr = max(jacerr, abs(abs(np.linalg.det(np.delete(J, l, 0)))-p[l]))
print('colour mass max %.4f (proof 247/248=%.4f), cases %d' % (worst, 247/248, cnt), ' |det DX^(l)|-p_l max error %.2e' % jacerr)

# ---- Step 4 as an algorithm: gappy set A around vbar, find zero with all v_i in A
def gappy(vbar, frac, levels=40):
    g = []
    for k in range(levels):
        d = 2.0**-k
        for s in (-1, 1):
            f = frac(k); u = rng.uniform(0, 1-f)
            lo, hi = sorted((vbar+s*d*(0.5+0.5*u), vbar+s*d*(0.5+0.5*(u+f)))); g.append((lo, hi))
    return g
found = 0; tot = 0
for R in (3, 4, 5):
    C, Zt = build(R, R+7, Vout, E)
    col = np.array([(s[0]+2*s[1]) % 5 for s in C]); Ind = np.array([(col == i).astype(float) for i in range(5)])
    lam = np.linalg.eigvalsh(-Zt)      # v* = -lam_k  gives H(v*) zero mode
    vs = [-x for x in lam if -4 < -x < -0.2]
    for vstar in vs[:12]:
        r = 0.05; vbar = vstar+rng.uniform(-r/2, r/2)
        G = gappy(vbar, lambda k: 0.2/(1+k)**0.5)
        k = np.argmin(np.abs(lam+vstar))
        ok = False
        for _ in range(4000):
            eta = rng.uniform(-r/4, r/4, 4); b = np.concatenate([vstar+eta, [vstar]])
            s = -np.linalg.eigvalsh(np.diag(b@Ind)-Zt)[k]; x = b+s
            if all(not any(lo < xi < hi for lo, hi in G) for xi in x): ok = True; break
        tot += 1; found += ok
print('Step 4: zero with all colours in the gappy set: %d of %d' % (found, tot))
