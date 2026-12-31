"""Full run of Lemma 5 + Section 5 for X=A(D^2), E_N = homogeneous polynomials of degree N (Lambda={(j,N-j)}, q=1, M=1, tau=1).
|T(z,zeta)| depends only on u-u' (u=arg z1-arg z2), so everything lives on the circle; the circle is replaced by the cyclic
group Z_L (Lemma 5 applies there literally: compact space, uniform probability measure)."""
import numpy as np, sys
rng = np.random.default_rng(7)

def psi1(A, k):                       # psi_{A,1}(k) = coefficient of w^k in (1+..+w^{2A})^2/(A+1)
    k = np.asarray(k)
    return np.where(k <= 2 * A, k + 1, np.maximum(4 * A + 1 - k, 0)) / (A + 1)

def run(p, over=16, text_constants=True):
    A = 2 ** p; N = 3 * A; n = N + 1
    j = np.arange(N + 1)
    c = psi1(A, j) * psi1(A, N - j)              # T = sum_j c_j (z1 zb1)^j (z2 zb2)^{N-j}
    L = over * N
    spec = np.zeros(L, complex); spec[:N + 1] = c
    t = np.fft.ifft(spec) * L                    # t(x_m) = sum c_j e^{2 pi i j m/L}
    absT = np.abs(t)
    B = max(1.0, absT.mean(), absT.max() / n)
    eta = min(1.0, (absT ** 2).mean() / n)
    # localization of the text: number of a with a_1,a_2 in [2^p,2^{p+1})
    loc = np.sum((j >= A) & (j < 2 * A) & (N - j >= A) & (N - j < 2 * A)) / n
    print(f"p={p} N={N} n={n}: ||T||_1={absT.mean():.4f} (bound C_1^2=16), max|T|/n={absT.max()/n:.4f}, eta={eta:.4f}, eps(loc)={loc:.4f}; text lower bound for eta: (1/4)*eps={loc/4:.4f}")
    thr = eta * n / (2 * B); beta = eta / (2 * B)
    U = absT > thr
    I = (absT * U).mean()
    assert I >= beta - 1e-12 and U.mean() <= B / thr + 1e-12 and U.mean() <= 2 * B * B / (eta * n) + 1e-12
    Nth = 1 + int(np.floor(eta * n / (4 * B * B)))
    good = []
    for trial in range(200 if p <= 9 else 20):
        th = rng.integers(0, L, Nth)
        cover = np.zeros(L, int)
        Uidx = np.flatnonzero(U)
        for a in th:
            cover[(Uidx + a) % L] += 1
        val = np.array([ (absT[Uidx] * (cover[(Uidx + a) % L] == 1)).sum() / L for a in th])
        good.append((val.sum() / Nth, th, val, cover))
    mean = np.mean([g[0] for g in good])
    print(f"   N_theta={Nth}, mean over theta of (1/N)sum int_A_k|T| = {mean:.4f} >= beta/2 = {beta/2:.4f} : {mean >= beta/2}")
    best = max(good, key=lambda g: g[0]); assert best[0] >= beta / 2
    _, th, val, cover = best
    kappa = beta / 4
    K = np.flatnonzero(val >= kappa)
    assert len(K) >= Nth * beta / (4 * B)
    That = np.fft.fft(t)
    def xk(k):
        a = th[k]; Uidx = np.flatnonzero(U)
        z = (Uidx + a) % L; keep = cover[z] == 1
        g = np.zeros(L, complex)
        v = t[(z[keep] - a) % L]                 # T(zeta,theta)=t(zeta-theta); T(theta,zeta)=conj
        Tth = np.conj(v)                         # T(theta_k,zeta)
        g[z[keep]] = np.conj(Tth) / np.abs(Tth)  # omega_k
        return np.fft.ifft(That * np.fft.fft(g)) / L   # x_k(z)= mean_zeta t(z-zeta) omega_k(zeta)
    Kuse = K if len(K) <= 1500 else rng.choice(K, 1500, replace=False)
    X = np.array([xk(k) for k in Kuse])
    ck = np.array([X[i][th[k]] for i, k in enumerate(Kuse)])
    assert np.all(ck.real >= kappa - 1e-9) and np.max(np.abs(ck.imag)) < 1e-9
    tot = np.abs(X).sum(0).max(); assert tot <= B + 1e-9
    G = np.abs(X[:, th[Kuse]])                   # |x_l(theta_k)|, l row, k column
    diag = np.diag(G).copy(); off = G.sum(0) - diag
    pr = kappa / (4 * B)
    # random thinning as in the text and also with larger p
    for pp in ([pr] if text_constants else []) + [0.05, 0.1, 0.2, 0.5, 1.0]:
        bestR = None
        for _ in range(200):
            R = rng.random(len(Kuse)) < pp
            s = G[R].sum(0) - np.where(R, diag, 0)
            ok = R & (s <= kappa / 2)
            if bestR is None or ok.sum() > bestR.sum():
                bestR = ok
        R = bestR
        if R.sum() == 0:
            print(f"   p={pp:.4g}: empty"); continue
        s = G[R].sum(0) - np.where(R, diag, 0)
        low = (diag - s)[R].min(); up = np.abs(X[R]).sum(0).max()
        # coefficients of x_k must live on degree N monomials: check spectrum
        sp = np.abs(np.fft.fft(X[R], axis=1)) / L
        assert sp[:, N + 1:].max() < 1e-9
        print(f"   p={pp:.4g}: |R'|={R.sum()} (needed p|K|/2={pr*len(Kuse)/2:.2f}), dim F/n={R.sum()/n:.5f}, distance bound up/low={up/low:.3f} (text: 16B^2/eta={16*B*B/eta:.1f}); eta^3/(2048B^6)={eta**3/(2048*B**6):.2e}")
    print(f"   |K|={len(K)} >= N beta/(4B)={Nth*beta/(4*B):.2f}, max_z sum|x_k(z)|={tot:.3f} <= B={B:.3f}")

for p in [3, 5, 7, 9, 11, 13]:
    run(p)
