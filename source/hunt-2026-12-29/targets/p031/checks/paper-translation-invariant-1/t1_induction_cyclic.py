"""Test of Lemma 2.2 and Proposition 3.2 (complex scalars) in cyclic groups.

The induction of the paper is carried out literally for sets A = Z_N minus cosets.
G = Z_N, dual group = Z_N, chi_a(x) = e(ax/N).  E_A is a subspace of l_infty^N.
build(N, cosets) returns matrices V (N x n) and U (n x N) with
   range V = E_A,  U V = 1,  U = U P_A.
So V : l_infty^n -> E_A is an isomorphism with the inverse U|E_A, and
   d(E_A, l_infty^n) <= ||U|| ||V||   (norms = maximal absolute row sums).
All numbers are floating point: this is evidence, not proof.
"""
import sys
import numpy as np
from math import gcd
from scipy.optimize import linprog

rng = np.random.default_rng(1)


def opnorm(A):
    return np.abs(A).sum(axis=1).max() if A.size else 0.0


def proj(N, members):
    """convolution with sum of the characters in members (matrix N x N)"""
    ind = np.zeros(N)
    ind[np.array(sorted(members), dtype=int)] = 1.0
    ker = np.fft.ifft(ind)               # (1/N) sum_a e(ax/N)
    idx = (np.arange(N)[:, None] - np.arange(N)[None, :]) % N
    return ker[idx]


def members_of(N, cosets):
    s = set(range(N))
    for r, q in cosets:
        s -= set(range(r % q, N, q))
    return s


def vertex_sigma(absT, N, m, mu, info):
    """extreme point of the polytope of Lemma 2.2, Step 1; returns sigma or None"""
    th = 1 / (2 * mu ** 2)
    c = rng.normal(size=N)
    res = linprog(c, A_ub=np.vstack([-np.ones((1, N)), absT]),
                  b_ub=np.concatenate([[-th * N], np.full(m, th * mu)]),
                  bounds=[(0, 1)] * N, method='highs-ds')
    x = res.x
    ones = np.where(x > 1 - 1e-9)[0]
    frac = np.where((x > 1e-9) & (x < 1 - 1e-9))[0]
    info['frac'] = len(frac)
    info['ones'] = len(ones)
    assert len(frac) <= m + 1, 'more than m+1 fractional coordinates'
    if len(ones) >= m:
        return ones[:m]
    return None


def greedy_sigma(P, m):
    """used only if m > N/(6 mu^2): choose m columns with small |P| row sums"""
    N = P.shape[0]
    load = np.zeros(N)
    aP = np.abs(P)
    sig = []
    free = np.ones(N, bool)
    for _ in range(m):
        cand = np.where(free)[0]
        if len(cand) > 400:
            cand = rng.choice(cand, 400, replace=False)
        vals = (load[:, None] + aP[:, cand]).max(axis=0)
        j = cand[np.argmin(vals)]
        sig.append(j)
        free[j] = False
        load += aP[:, j]
    return np.array(sig)


def cancel(P, VB, UB, log):
    """Lemma 2.2: P projection in l_infty^N with the range Y = VB l_infty^m.
    Returns V, U for ker P."""
    N, m = VB.shape
    nu, nv = opnorm(UB @ P), opnorm(VB)
    mu = max(opnorm(P), nu * nv)
    T = UB @ P / nu                       # ||T P|| <= 1 on Y, ||T^-1|| <= nu nv <= mu
    info = {}
    regime = m <= N / (6 * mu ** 2)
    sigma = vertex_sigma(np.abs(T), N, m, mu, info) if regime else None
    if regime:
        assert sigma is not None, 'fewer than m ones although m <= N/(6 mu^2)'
    else:
        sigma = greedy_sigma(P, m)
    half = opnorm(P[:, sigma])
    if regime:
        assert half <= 0.5 + 1e-9
    if half >= 1:
        raise RuntimeError('no good sigma, half=%.2f' % half)
    I = np.eye(N)
    R = np.zeros((N, N))
    R[sigma, sigma] = 1
    v = R @ (I - P)
    vs = v[np.ix_(sigma, sigma)]
    q = np.zeros((N, N), complex)
    q[sigma, :] = np.linalg.solve(vs, v[sigma, :])
    p = P @ (I - q)
    assert np.abs(p @ q).max() < 1e-8 and np.abs(q @ p).max() < 1e-8
    assert np.abs(p @ p - p).max() < 1e-8 and np.abs(q @ q - q).max() < 1e-8
    rest = np.setdiff1d(np.arange(N), sigma)
    # l_infty^(N-m) = ker R -> ker q -> ker p -> ker P
    V = (I - q)[:, rest]
    pV = p @ V
    Js = np.zeros((N, m))
    Js[sigma, np.arange(m)] = 1
    V = Js @ (UB @ pV) + (V - pV)
    V = V - P @ V
    # ker P -> ker p -> ker q -> ker R
    U = (I - p) @ (I - P)
    qU = q @ U
    U = VB @ qU[sigma, :] + (U - qU)
    U = U[rest, :]
    log.append(dict(N=N, m=m, mu=mu, half=half, regime=regime, np_=opnorm(p), nq=opnorm(q),
                    dist=opnorm(U) * opnorm(V), **info))
    return V, U


def sub(N, cosets, h, q):
    """cosets of Z_N intersected with h + qZ, written in the group Z_(N/q)"""
    out = []
    for r, qi in cosets:
        g = gcd(qi, q)
        if (r - h) % g:
            continue
        qq = qi // g
        # h + q a = r mod qi  <=>  (q/g) a = (r-h)/g mod qq
        a = ((r - h) // g * pow(q // g, -1, qq)) % qq if qq > 1 else 0
        out.append((a, qq))
    return out


def embed(N, h, q, V1, U1):
    """E_(A') in C(Z_(N/q)) -> E_(h+qA') in C(Z_N)"""
    n1 = N // q
    x = np.arange(N)
    ph = np.exp(2j * np.pi * h * x / N)
    V = ph[:, None] * V1[x % n1, :]
    # projection onto E_(h+qZ_N), read off on 0..n1-1:  g(y) = mean over the fibre of conj(ph) f
    M = np.zeros((n1, N), complex)
    M[x % n1, x] = np.conj(ph) / q
    return V, U1 @ M


def build(N, cosets, fq, log):
    cosets = list(dict.fromkeys((r % q, q) for r, q in cosets))
    A = members_of(N, cosets)
    if not A:
        return None
    if not cosets:
        return np.eye(N, dtype=complex), np.eye(N, dtype=complex)
    small = [q for r, q in cosets if q < fq]
    if small:
        q = small[0]
        Vs, Us = [], []
        for h in range(q):
            res = build(N // q, sub(N, cosets, h, q), fq, log)
            if res is None:
                continue
            V, U = embed(N, h, q, *res)
            Vs.append(V)
            Us.append(U)
        V, U = np.hstack(Vs), np.vstack(Us)
    else:
        Vs, Us, done = [], [], []
        for r, q in cosets:
            res = build(N // q, sub(N, done, r, q), fq, log)
            done.append((r, q))
            if res is None:
                continue
            V, U = embed(N, r, q, *res)
            Vs.append(V)
            Us.append(U)
        VB, UB = np.hstack(Vs), np.vstack(Us)
        # UB acts on E_B; the parts are B_i = D_i minus the earlier cosets
        P = np.eye(N) - proj(N, A)
        V, U = cancel(P, VB, UB, log)
    PA = proj(N, A)
    U = U @ PA
    assert V.shape[1] == len(A)
    assert np.abs(U @ V - np.eye(len(A))).max() < 1e-7, 'U V != 1'
    assert np.abs(PA @ V - V).max() < 1e-7, 'range of V is not in E_A'
    return V, U


def run(N, cosets, fq, show=True):
    log = []
    V, U = build(N, cosets, fq, log)
    A = members_of(N, cosets)
    M = np.abs(np.fft.ifft(np.isin(np.arange(N), list(A)).astype(float))).sum()
    d = opnorm(U) * opnorm(V)
    reg = sum(e['regime'] for e in log)
    if show:
        print(f'N={N:5d} n={len(A):5d} cosets={cosets} fq={fq} M={M:6.3f}  distortion bound={d:8.2f}'
              f'  cancellations={len(log)} (in the range m<=N/(6mu^2): {reg})', flush=True)
    return M, d, log


if __name__ == '__main__':
    print('--- one coset removed, growing N, index 7 and index about 50')
    for N in [70, 140, 280, 560, 1120]:
        run(N, [(0, 7)], 7)
    for N in [100, 200, 400, 800, 1600]:
        run(N, [(3, 50)], 7)
    print('--- one point removed')
    for N in [16, 64, 256, 1024]:
        run(N, [(0, N)], 7)
    print('--- two cosets with large indices, inside the range of the lemma')
    for t in [1, 2]:
        run(768 * t, [(0, 256), (0, 384)], 7)
        run(768 * t, [(0, 256), (64, 384)], 7)
    print('--- two and three cosets with large indices, sigma chosen greedily')
    for t in [1, 2, 4, 6]:
        run(288 * t, [(0, 32), (0, 48)], 7)
        run(288 * t, [(0, 32), (0, 48), (0, 36)], 7)
        run(288 * t, [(0, 32), (4, 48), (2, 36)], 7)
    print('--- small and large indices together')
    for t in [1, 2, 4]:
        run(360 * t, [(0, 2), (0, 3), (1, 5)], 7)
        run(360 * t, [(0, 2), (1, 3), (5, 12), (7, 40)], 13)
        run(360 * t, [(0, 8), (0, 9), (1, 10)], 11)
    print('--- range of the lemma itself (LP vertex), one coset')
    for N, q in [(300, 6), (600, 12), (1200, 100)]:
        M, d, log = run(N, [(0, q)], 6)
        print('     ', {k: (round(v, 3) if isinstance(v, float) else v) for k, v in log[-1].items()})
