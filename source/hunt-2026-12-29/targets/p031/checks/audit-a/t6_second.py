"""Tests for the second derivations and an attempt to break Proposition 12.
(1) greedy version of Lemma 5 on the kernel of t2 (A(D^2), degree N=3*2^p, on Z_L).
(2) one-sided McGehee-Pigno-Smith test function: |F|<=C_1, spectrum in [lambda_N,oo), |F^(lambda_k) - 4^{-l} eps_k| <= 4^{-l}/2.
(3) D=2: minimal ||phi||_* over all phi with phi>=1 on T, supp phi in S, when T is spread over P+1 dyadic boxes of equal size (hyperbolic layer),
    versus one box: must grow with the number of boxes if Prop. 12 is true."""
import numpy as np, math, itertools, time
from scipy.optimize import linprog
import scipy.sparse as sp
rng = np.random.default_rng(3)

print("(1) greedy choice in Lemma 5")
def psi1(A, k): return np.where(k <= 2 * A, k + 1, np.maximum(4 * A + 1 - k, 0)) / (A + 1)
for p in (5, 7, 9, 11):
    A = 2 ** p; N = 3 * A; n = N + 1; j = np.arange(N + 1); c = psi1(A, j) * psi1(A, N - j); L = 16 * N
    s = np.zeros(L, complex); s[:N + 1] = c; aT = np.abs(np.fft.ifft(s) * L)
    B = max(1, aT.mean(), aT.max() / n); eta = min(1, (aT ** 2).mean() / n); t = eta * n / (2 * B); beta = eta / (2 * B)
    U = aT > t; V = np.zeros(L, bool); need = 1 + int(eta ** 2 * n // (8 * B ** 4)); got = 0
    fU = np.fft.fft(aT * U)
    for step in range(need):
        # int_{U_theta \ V}|T(theta,zeta)| = correlation of aT*U with 1-V ; choose the WORST theta that is still allowed by averaging: mean value
        val = np.fft.ifft(np.fft.fft((~V).astype(float)) * np.conj(fU)).real / L
        assert val.mean() >= beta / 2 - 1e-12 and val.max() >= beta / 2
        ok = np.flatnonzero(val >= beta / 2); th = rng.choice(ok); got += 1
        V |= np.roll(U, th)
    print(f"   N={N}: needed {need} points, found {got}, always average >= beta/2")

print("(2) one-sided MPS test function")
for trial in range(5):
    Nn = int(rng.integers(20, 85)); X = 600
    lam = np.sort(rng.choice(np.arange(0, X), Nn, replace=False))[::-1]
    eps = np.exp(2j * np.pi * rng.random(Nn)); L = 2 ** 17; x = 2 * np.pi * np.arange(L) / L
    blocks = []; a = 0; l = 0
    while a < Nn: blocks.append(range(a, min(Nn, a + 4 ** l))); a += 4 ** l; l += 1
    f = []; h = []
    for l, b in enumerate(blocks):
        sp_ = np.zeros(L, complex)
        for k in b: sp_[lam[k]] = eps[k] / 4 ** l
        fl = np.fft.ifft(sp_) * L; f.append(fl)
        a_ = np.fft.fft(np.abs(fl)) / L; hh = np.zeros(L, complex); hh[0] = a_[0]; hh[1:L // 2] = 2 * a_[1:L // 2]
        hl = np.fft.ifft(hh) * L; h.append(hl)
    F = f[0]
    for l in range(1, len(blocks)): F = F * np.exp(-h[l] / 4) + f[l]
    Fh = np.fft.fft(F) / L; C1 = 1 / (1 - math.exp(-.25))
    dev = max(abs(Fh[lam[k]] - eps[k] / 4 ** l) * 4 ** l for l, b in enumerate(blocks) for k in b)
    below = np.abs(Fh[:lam[-1]]).max() if lam[-1] > 0 else 0; neg = np.abs(Fh[L // 2:]).max()
    print(f"   N={Nn}: sup|F|={np.abs(F).max():.3f} <= {C1:.3f}; max 4^l|F^-4^-l eps| = {dev:.3f} <= 0.5; spectrum below lambda_N: {max(below, neg):.1e}")

print("(3) spreading over dyadic boxes, D=2")
def minnorm(T, S, N, dirs=16):
    L = 2 * N + 2; g = [q for q in itertools.product(range(L), repeat=2) if q <= tuple((-a) % L for a in q)]
    G = np.array(g); ks = np.array(list(itertools.product(range(N + 1), repeat=2)))
    ph = 2 * np.pi * (G @ ks.T) / L                       # mu^(k) real part; mu hermitian: mu(-x)=conj mu(x) -> transform real
    selfc = np.array([q == tuple((-a) % L for a in q) for q in g])
    # variables c_{l,j} >= 0, mu(x_l)=sum_j c e^{i th_j}; pair (x,-x) contributes 2 Re(mu e^{-ikx}); self-conjugate points: real part only
    cols = []; cost = []
    for j in range(dirs):
        th = 2 * np.pi * j / dirs
        cols.append(np.where(selfc[:, None], 1.0, 2.0) * np.cos(th - ph)); cost.append(np.where(selfc, 1.0, 2.0))
    A = np.vstack(cols).T; c = np.concatenate(cost)
    kt = [tuple(k) for k in ks]; it = [i for i, k in enumerate(kt) if k in T]; iz = [i for i, k in enumerate(kt) if k not in S]
    r = linprog(c, A_eq=A[iz], b_eq=np.zeros(len(iz)), A_ub=-A[it], b_ub=-np.ones(len(it)), bounds=(0, None), method="highs-ipm")
    return r.fun if r.status == 0 else None
def boxes(P, only=None):
    T, S = set(), set()
    for p in range(P + 1):
        if only is not None and p != only: continue
        a, b = 2 ** p, 2 ** (P - p)
        for x in range(a, 2 * a):
            for y in range(b, 2 * b): T.add((x, y))
        for x in range(math.ceil(a / 2), 3 * a):
            for y in range(math.ceil(b / 2), 3 * b): S.add((x, y))
    return T, S
for P in (0, 1, 2, 3):
    N = 3 * 2 ** P
    t0 = time.time(); T, S = boxes(P); v = minnorm(T, S, N)
    T1, S1 = boxes(P, only=P // 2); v1 = minnorm(T1, S1, N)
    print(f"   P={P}: {P+1} boxes, |T|={len(T)}, |S|={len(S)}: min ||phi||_* (grid) = {v:.4f};  single middle box: |T|={len(T1)}, |S|={len(S1)}: {v1:.4f}   ({time.time()-t0:.0f}s)", flush=True)
