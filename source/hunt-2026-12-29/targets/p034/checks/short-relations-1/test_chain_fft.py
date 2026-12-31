"""
Numerical check of 2.2 - 2.5 for larger sets, by FFT on finite groups G = prod Z_{m_i}.
For random A (rejected until it has no relation of length <= 2k in the sense of the text) and random eps, omega:
  - uniqueness: at most one S with |S|<=k represents chi (exhaustive over all words of length <= k)
  - f_0^{<=} = 1, |f_chi^{<=}| <= theta, formula (2.2)
  - Re int p R = sum Re(eps_a w_a conj f_a)  (conjugation/sign check, by direct integration)
  - the lower bound theta*sum y_a - |A|^{3/4} vartheta_act, with vartheta_act = (sum|f^>|^4)^{1/4}
  - mean over trials of sum |f^>|^4 against the right side of (2.1)
  - the resulting ratio  Re int p dnu / ||p||_inf  against kappa/160 with kappa = theta K^{1/2}
"""
import numpy as np, itertools, math, sys
rng = np.random.default_rng(12345)

def grid_values(A, mods):
    """array (len(A), |G|) of values a(x)"""
    axes = [np.arange(m) for m in mods]
    X = np.meshgrid(*axes, indexing="ij")
    X = [x.ravel() for x in X]
    out = []
    for a in A:
        ph = sum((a[i] * X[i] % mods[i]) / mods[i] for i in range(len(mods)))
        out.append(np.exp(2j * np.pi * ph))
    return np.array(out)

def coeffs(f, mods):
    """hat f(chi) = mean f(x) conj(chi(x))"""
    return np.fft.fftn(f.reshape(mods)) / f.size

def neg(a, mods): return tuple((-v) % m for v, m in zip(a, mods))
def add(a, b, mods): return tuple((u + v) % m for u, v, m in zip(a, b, mods))

def short_words(A, mods, k):
    """dict chi -> dict S -> list of sign tuples, all S with |S| <= k"""
    zero = tuple(0 for _ in mods)
    rep = {}
    def rec(start, S, sg, chi):
        rep.setdefault(chi, {}).setdefault(S, []).append(sg)
        if len(S) == k: return
        for j in range(start, len(A)):
            rec(j + 1, S + (j,), sg + (1,), add(chi, A[j], mods))
            rec(j + 1, S + (j,), sg + (-1,), add(chi, neg(A[j], mods), mods))
    rec(0, (), (), zero)
    return rep

def has_short_relation(A, mods, k):
    """is there m in {-2..2}^A, sum m_a a = 0, some m_a a != 0, sum|m_a| <= 2k ?  (meet in the middle)
    m = u - v with u,v words; it is enough to compare the elements reached with length <= k by coefficient vectors in {-2..2}."""
    zero = tuple(0 for _ in mods)
    half = {}
    def rec(start, m, L, chi):
        half.setdefault(chi, []).append((m, L))
        if L == k: return
        for j in range(start, len(A)):
            for c in (-2, -1, 1, 2):
                if L + abs(c) <= k:
                    ca = tuple((c * v) % q for v, q in zip(A[j], mods))
                    rec(j + 1, m + ((j, c),), L + abs(c), add(chi, ca, mods))
    rec(0, (), 0, zero)
    # m = u - v, |u|,|v| <= k:  every m with |m|<=2k and |m_a|<=2 splits as u - v with |u|,|v|<=k (coefficients may be split)
    for chi, lst in half.items():
        for (u, _), (v, _) in itertools.combinations(lst, 2):
            m = {}
            for j, c in u: m[j] = m.get(j, 0) + c
            for j, c in v: m[j] = m.get(j, 0) - c
            if any(abs(c) > 2 for c in m.values()): continue
            if any(any((c * x) % q for x, q in zip(A[j], mods)) for j, c in m.items() if c):
                return True
    return False

def random_A(mods, N, k):
    size = int(np.prod(mods))
    while True:
        A = set()
        # greedy: add random elements, keep "no relation of length <= 2k"
        tries = 0
        L = []
        while len(L) < N and tries < 4000:
            tries += 1
            a = tuple(int(rng.integers(m)) for m in mods)
            if not any(a) or a in L: continue
            if not has_short_relation(L + [a], mods, k): L.append(a)
        if len(L) == N: return L
        return L

def run(mods, N, k, theta, trials=12, force=None):
    A = force if force else random_A(mods, N, k)
    N = len(A)
    V = grid_values(A, mods)
    G = V.shape[1]
    two = np.array([all((2 * v) % m == 0 for v, m in zip(a, mods)) for a in A])
    rep = short_words(A, mods, k)
    uniq = all(len(d) == 1 for d in rep.values())
    # right side of (2.1)
    S = V.real.sum(axis=0)
    def F(tau): return math.log(np.mean(np.exp(tau * (S - S.max())))) + tau * S.max()
    t1 = 3 * math.e**2 * theta**2
    rhs = math.exp(F(t1) + t1**2 * N / 4 - 4 * k)
    rhs2 = math.exp(1.5 * F(2 * math.e**2 * theta**2) + 3/8 * math.e**4 * theta**4 * N - 4 * k)
    # [[A]] by Monte Carlo
    nm = [np.abs((np.exp(2j*np.pi*rng.random(N)) @ V)).max() for _ in range(40)]
    d = np.mean(nm)**2 / N; K = N / d
    m4 = []; worst = [0.0]*4; ratios = []; deltas = []
    for _ in range(trials):
        w = np.exp(2j*np.pi*rng.random(N)); eps = rng.choice([-1, 1], N)
        h = (w[:, None] * V).real
        R = np.prod(1 + theta * eps[:, None] * h, axis=0)
        assert R.min() >= 0
        f = coeffs(R, mods)
        fs = np.zeros(mods, dtype=complex)
        for chi, dct in rep.items():
            val = 0
            for Sset, sgl in dct.items():
                pre = (theta/2)**len(Sset) * np.prod([eps[j] for j in Sset]) if Sset else 1.0
                for sg in sgl:
                    val += pre * np.prod([w[j] if s == 1 else np.conj(w[j]) for j, s in zip(Sset, sg)]) if Sset else 1.0
            fs[chi] = val
        fg = f - fs
        zero = tuple(0 for _ in mods)
        # (2.2), f_0^<= = 1, |f_chi^<=| <= theta
        e0 = abs(fs[zero] - 1)
        fa = np.array([fs[a] for a in A])
        form = np.where(two, theta * eps * w.real, 0.5 * theta * eps * w)
        e1 = np.abs(fa - form).max()
        tmp = np.abs(fs).copy(); tmp[zero] = 0
        e2 = tmp.max() / theta
        p = (eps * w) @ V
        lhsI = np.mean(p * R).real
        rhsI = sum((eps[j] * w[j] * np.conj(f[A[j]])).real for j in range(N))
        e3 = abs(lhsI - rhsI)
        y = np.where(two, w.real**2, 0.5)
        vth = (np.abs(fg)**4).sum()**0.25
        assert lhsI >= theta * y.sum() - N**0.75 * vth - 1e-9
        m4.append((np.abs(fg)**4).sum())
        worst = [max(worst[0], e0), max(worst[1], e1), max(worst[2], e2), max(worst[3], e3)]
        Z = f[zero].real
        tmp = np.abs(f).copy(); tmp[zero] = 0
        deltas.append(tmp.max() / Z)
        ratios.append(lhsI / Z / np.abs(p).max())
    kap = theta * math.sqrt(K)
    print(f"G={mods if len(mods)<5 else str(mods[0])+'^'+str(len(mods))} |A|={N} (order2: {two.sum()}) k={k} th={theta}: unique={uniq}; "
          f"err f0={worst[0]:.1e} (2.2)={worst[1]:.1e} max|f<=|/th={worst[2]:.3f} conj={worst[3]:.1e}; "
          f"E sum|f>|^4={np.mean(m4):.3e} max={np.max(m4):.3e} RHS(2.1)={rhs:.3e} RHS2={rhs2:.3e}; d~{d:.2f} K~{K:.2f} "
          f"kappa={kap:.3f} kappa/160={kap/160:.2e} min ratio={min(ratios):.3e} max coeff/theta={max(deltas)/theta:.2f}", flush=True)
    if np.mean(m4) > rhs or np.mean(m4) > rhs2: print("   !!! (2.1) violated on average")
    if not uniq: print("   !!! uniqueness violated")

run((2,)*14, 24, 2, 0.10)
run((2,)*16, 30, 2, 0.15)
run((2,)*16, 60, 1, 0.20)
run((3,)*9, 24, 2, 0.15)
run((3,)*9, 40, 1, 0.20)
run((4,)*7, 24, 2, 0.15)
run((6,)*5, 14, 2, 0.15)
run((2**16,), 16, 2, 0.15)
run((2**16,), 60, 1, 0.20)
run((3**10,), 16, 2, 0.15)
run((2,2,2,2,1024), 20, 2, 0.15)
run((2**17,), 10, 3, 0.18)
run((2,)*16, 18, 3, 0.18)
