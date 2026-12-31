"""(1) A(D^d), d=1,2: q = de la Vallee-Poussin weights on N^d (||q||_* <= 3^d) : the raw kernel sum q(k) e^{ik.x} has L^1 norm growing like (log N)^d
    (so hypothesis (ii) of Lemma 5 fails without localization), the localized kernel T of Section 5 has bounded L^1 norm.
(2) q with negative values and a non-analytic measure.
(3) ball B_2: H_N and a VP multiplier on A(B_2): (ii),(iii),(iv) via the law of <z,zeta> (uniform on the disc for m=2), and a full run of
    Lemma 5 for H_N on S_3 (line bundle over CP^1)."""
import numpy as np, itertools, math
rng = np.random.default_rng(11)

def psi1(A, k):
    k = np.asarray(k)
    return np.where(k <= 2 * A, k + 1, np.maximum(4 * A + 1 - k, 0)) / (A + 1)

def dyadic(a):
    return -1 if a == 0 else int(math.floor(math.log2(a)))

def best_box(q, al):
    T = np.argwhere(q >= al)
    from collections import Counter
    c = Counter(tuple(dyadic(int(x)) for x in t) for t in T)
    return c.most_common(1)[0]

print("(1)")
for d, Ns in ((1, (16, 64, 256, 1024, 4096)), (2, (8, 16, 32, 64, 128))):
    for N in Ns:
        v = np.minimum(1, np.maximum(0, 2 - np.arange(2 * N) / N))
        q = v if d == 1 else np.outer(v, v)
        n = q.size
        L = 8 * 2 * N
        def l1(c):
            sp = np.zeros((L,) * d, complex); sp[tuple(slice(0, s) for s in c.shape)] = c
            return np.abs(np.fft.ifftn(sp)).mean() * L ** d
        box, cnt = best_box(q, 0.5)
        A = [0 if b < 0 else 2 ** b for b in box]
        w = psi1(A[0], np.arange(2 * N))
        if d == 2: w = np.outer(w, psi1(A[1], np.arange(2 * N)))
        c = q * w
        print(f" d={d} N={N:5d} n={n:6d}: raw ||K||_1={l1(q):8.3f}   localized box {box} eps={cnt/n:.3f}: ||T||_1={l1(c):.3f}, max/n={c.sum()/n:.3f}, eta={(c**2).sum()/n:.3f}")

print("(2) q = VP(k) - 1.6*bump near 0 - ..., negative values present; mu = image measure on the antidiagonal added")
for N in (32, 64, 128, 256):
    k = np.arange(4 * N)
    v = np.minimum(1, np.maximum(0, 2 - k / N)); b = np.maximum(0, 1 - k / (N / 4))
    q = np.outer(v, v) - 1.6 * np.outer(b, b)
    line = (k[:, None] + k[None, :] == 3 * N).astype(float)       # transform of e^{i3Nt} on the diagonal, norm 1
    q = q + 0.7 * line
    Lam = np.abs(q) > 1e-12; n = Lam.sum(); tr = q.sum() / n
    box, cnt = best_box(q, tr / 2)
    A = [0 if bb < 0 else 2 ** bb for bb in box]
    c = q * np.outer(psi1(A[0], k), psi1(A[1], k))
    L = 4 * 4 * N
    sp = np.zeros((L, L), complex); sp[:4 * N, :4 * N] = c
    l1 = np.abs(np.fft.ifft2(sp)).mean() * L * L
    M = 9 + 1.6 + 0.7
    print(f" N={N:4d} n={n:6d} tau={tr:.3f} min q={q.min():.2f} M<={M:.1f} box={box} eps={cnt/n:.3f} ||T||_1={l1:.3f} (<= 16 M={16*M:.0f}) max|T|/n<={np.abs(c).sum()/n:.3f} eta={(c**2).sum()/n:.3f} >= (tau/2)^2 eps={(tr/2)**2*cnt/n:.4f}: {(c**2).sum()/n >= (tr/2)**2*cnt/n}")

print("(3) ball B_2")
def disc_L1(coef):                       # int over unit disc dA/pi of |sum coef_k w^k|
    K = len(coef); nr, na = 4 * K + 200, 6 * K + 64
    xg, wg = np.polynomial.legendre.leggauss(min(nr, 1200))
    s = (xg + 1) / 2; ws = wg / 2         # s=r^2 uniform on [0,1] under dA/pi
    r = np.sqrt(s); tot = 0
    for ri, wi in zip(r, ws):
        sp = np.zeros(na, complex); sp[:K] = coef * ri ** np.arange(K)
        tot += wi * np.abs(np.fft.ifft(sp) * na).mean()
    return tot
def h_psi(A, m, kmax):
    p = np.array([1.0]); b = np.ones(2 * A + 1)
    for _ in range(2 * m): p = np.convolve(p, b)
    k = np.arange(len(p)); N = np.array([math.comb(int(x) + m - 1, m - 1) for x in k], float)
    out = np.zeros(kmax); ps = p / N / (A + 1.0) ** m
    out[:min(kmax, len(ps))] = ps[:kmax]; return out
for N in (8, 32, 64, 128):
    k = np.arange(2 * N); w = k + 1.0
    q = np.minimum(1, np.maximum(0, 2 - k / N)); n = w.sum()
    A = N // 2
    ps = h_psi(A, 2, 2 * N)
    raw = disc_L1(q * w); loc = disc_L1(q * ps * w)
    eta = (q ** 2 * ps ** 2 * w).sum() / n
    full = h_psi(A, 2, 8 * A + 1)            # full kernel h_{A,2}, degree 8A
    print(f" VP on A(B_2): N={N:4d} n={n:.0f}: raw L1={raw:.3f}, localized L1={loc:.3f}, max/n={(q*ps*w).sum()/n:.3f}, eta={eta:.4f};  h_A (full): L1={disc_L1(full*(np.arange(8*A+1)+1.0)):.3f} <= 64")

def ball_run(N):
    n = N + 1
    B = max(1, n / (N / 2 + 1)); eta = 1.0          # int |K_N| = (N+1)/(N/2+1), int |K_N|^2 = N+1
    t = eta * n / (2 * B); beta = eta / (2 * B); kap = beta / 4
    Nth = 1 + int(eta * n // (4 * B * B))
    g = rng.normal(size=(Nth, 2)) + 1j * rng.normal(size=(Nth, 2)); th = g / np.linalg.norm(g, axis=1)[:, None]
    umax = 1 - (t / n) ** (2 / N)                    # |<theta,zeta>|^2=1-u, (N+1)(1-u)^{N/2}>t
    nu, na = 48, 48
    xg, wg = np.polynomial.legendre.leggauss(nu); u = (xg + 1) / 2 * umax; wu = wg / 2 * umax
    ph = np.exp(2j * np.pi * np.arange(na) / na)
    Z = []; W = []; OM = []; vals = []
    for k in range(Nth):
        a = th[k]; b = np.array([-np.conj(a[1]), np.conj(a[0])])
        ze = (np.sqrt(1 - u)[:, None, None] * a + np.sqrt(u)[:, None, None] * ph[None, :, None] * b).reshape(-1, 2)
        we = np.repeat(wu / na, na)
        ip = np.abs(ze.conj() @ th.T) ** N * n > t
        ip[:, k] = True
        keep = ip.sum(1) == 1
        tk = (ze.conj() @ a) ** N * n                # T(theta_k, zeta)
        Z.append(ze[keep]); W.append(we[keep]); OM.append(np.conj(tk[keep]) / np.abs(tk[keep])); vals.append((np.abs(tk) * we * keep).sum())
    vals = np.array(vals)
    K = np.flatnonzero(vals >= kap)
    def ev(k, z): return ((z @ Z[k].conj().T) ** N * n) @ (W[k] * OM[k])
    G = np.array([np.abs(ev(k, th[K])) for k in K]); dg = np.diag(G).copy(); off = G.sum(0) - dg
    good = off <= dg / 2
    R = np.flatnonzero(good)
    G2 = G[np.ix_(R, R)]; d2 = np.diag(G2); s2 = G2.sum(0) - d2
    g = rng.normal(size=(4000, 2)) + 1j * rng.normal(size=(4000, 2)); zz = np.vstack([g / np.linalg.norm(g, axis=1)[:, None], th[K]])
    S = sum(np.abs(ev(K[k], zz)) for k in R).max()
    print(f" H_N on S_3, N={N}: n={n}, B={B:.3f}, N_theta={Nth}, mean int_A_k|T|={vals.mean():.3f} (beta/2={beta/2:.3f}), |K|={len(K)}, dim F={len(R)} = {len(R)/n:.4f} n, distance bound (sampled) {S/ (d2-s2).min():.2f} (text 16B^2/eta={16*B*B:.0f})")
for N in (100, 400, 1600):
    ball_run(N)
