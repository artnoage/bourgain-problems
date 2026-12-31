"""Test of Lemma 4.1, Proposition 4.2 and Lemma 2.2 for REAL scalars in cyclic groups.

Real functions f on Z with f(x+N) = (-1)^eps f(x), spanned by e((a+eps/2)x/N), a in Z_N
(eps = 0: the group D = K;  eps = 1: the coset D = x+K with 2x in K, x not in K).
The symmetry chi -> -chi is a -> -a-eps.  The induction of the paper is carried out for
A = D minus a symmetric family of cosets a = r mod q.  Norm = sup over x = 0..N-1.
"""
import numpy as np
from math import gcd
from t1_induction_cyclic import opnorm, cancel, build, sub, members_of

TOL = 1e-7


def projR(N, eps, members):
    """projection onto the span of the characters a in members, in the coordinates 0..N-1"""
    mem = np.array(sorted(members), dtype=int)
    z = np.arange(-N + 1, N)
    ker = np.exp(2j * np.pi * np.outer(z, mem + eps / 2) / N).sum(axis=1) / N if len(mem) else np.zeros(2 * N - 1)
    idx = np.arange(N)[:, None] - np.arange(N)[None, :] + N - 1
    return ker[idx]


def neg(c, eps):
    r, q = c
    return ((-r - eps) % q, q)


def complex_part(N, eps, h, q, cosets, fq, log):
    """E_(A') for A' = A cap (h+qZ): complex V', U' in the coordinates 0..N-1 (twisted by eps/2)"""
    res = build(N // q, sub(N, cosets, h, q), fq, log)
    if res is None:
        return None
    V1, U1 = res
    n1 = N // q
    x = np.arange(N)
    ph = np.exp(2j * np.pi * (h + eps / 2) * x / N)
    V = ph[:, None] * V1[x % n1, :]
    M = np.zeros((n1, N), complex)
    M[x % n1, x] = np.conj(ph) / q
    return V, U1 @ M


def realify(V, U):
    """Lemma 4.1(a): f -> P_A f, real space of dimension 2|A|"""
    VR = np.hstack([2 * V.real, -2 * V.imag])      # g = V(x+iy), f = 2 Re g
    UR = np.vstack([U.real, U.imag])               # real f: U f = U P_A f
    return VR, UR


def buildR(N, eps, cosets, fq, log):
    cosets = list(dict.fromkeys((r % q, q) for r, q in cosets))
    for c in cosets:
        assert neg(c, eps) in cosets, 'family is not symmetric'
    A = members_of(N, cosets)
    if not A:
        return None
    if not cosets:
        return np.eye(N), np.eye(N)                # Lemma 4.1(b)
    PA = projR(N, eps, A)
    assert np.abs(PA.imag).max() < TOL
    PA = PA.real
    small = [q for r, q in cosets if q < fq]
    Vs, Us = [], []
    if small:
        q = small[0]
        for h in range(q):
            h2 = (-h - eps) % q
            if h2 < h:
                continue
            V, U = None, None
            if h2 == h:
                res = sym_part(N, eps, h, q, cosets, fq, log)
            else:
                res = complex_part(N, eps, h, q, cosets, fq, log)
                res = realify(*res) if res is not None else None
            if res is None:
                continue
            Vs.append(res[0])
            Us.append(res[1])
        V, U = np.hstack(Vs), np.vstack(Us)
    else:
        done = []
        for c in cosets:
            if c in done:
                continue
            c2 = neg(c, eps)
            if c2 == c:
                res = sym_part(N, eps, c[0], c[1], done, fq, log)
            else:
                res = complex_part(N, eps, c[0], c[1], done, fq, log)
                res = realify(*res) if res is not None else None
            done += [c] if c2 == c else [c, c2]
            if res is None:
                continue
            Vs.append(res[0])
            Us.append(res[1])
        VB, UB = np.hstack(Vs), np.vstack(Us)
        P = np.eye(N) - PA
        assert np.abs(P @ VB - VB).max() < TOL and np.abs(UB @ VB - np.eye(VB.shape[1])).max() < TOL
        V, U = cancel(P, VB, UB, log)
        assert np.abs(np.imag(V)).max() < TOL and np.abs(np.imag(U)).max() < TOL
        V, U = V.real, U.real
    U = U @ PA
    assert V.shape[1] == len(A), (V.shape, len(A))
    assert np.abs(U @ V - np.eye(len(A))).max() < TOL and np.abs(PA @ V - V).max() < TOL
    return V, U


def sym_part(N, eps, h, q, cosets, fq, log):
    """symmetric coset h+qZ: again a space of the same kind with N/q and a new parity"""
    t = (2 * h + eps) // q
    assert (2 * h + eps) % q == 0
    e1 = t % 2
    shift = (t - e1) // 2                           # a = h + q b,  b' = b + shift
    n1 = N // q
    sc = [((r + shift) % qq, qq) for r, qq in sub(N, cosets, h, q)]
    res = buildR(n1, e1, sc, fq, log)
    if res is None:
        return None
    V1, U1 = res
    x = np.arange(N)
    sg = (-1.0) ** (e1 * (x // n1))
    V = sg[:, None] * V1[x % n1, :]
    M = np.zeros((n1, N))
    M[x % n1, x] = sg / q
    return V, U1 @ M


def runR(N, eps, cosets, fq):
    fam = []
    for c in cosets:
        for d in [(c[0] % c[1], c[1]), neg(c, eps)]:
            if d not in fam:
                fam.append(d)
    log = []
    V, U = buildR(N, eps, fam, fq, log)
    A = members_of(N, fam)
    M = opnorm(projR(N, eps, A))
    d = opnorm(U) * opnorm(V)
    print(f'N={N:5d} eps={eps} n={len(A):5d} family={fam} fq={fq} M={M:6.3f}  distortion bound={d:8.2f}'
          f'  cancellations={len(log)}', flush=True)
    return d


if __name__ == '__main__':
    for t in [1, 2, 4, 8]:
        runR(35 * t, 0, [(0, 7)], 7)
        runR(35 * t, 0, [(1, 7)], 5)
        runR(40 * t, 1, [(3, 40)], 7)
        runR(64 * t, 1, [(5, 32)], 7)
        runR(64 * t, 0, [(16, 32)], 7)          # B = -B, not a subgroup
        runR(144 * t, 0, [(1, 48), (8, 16)], 7)
        runR(144 * t, 1, [(1, 48), (0, 9)], 7)
        runR(120 * t, 0, [(1, 3), (0, 2), (7, 40)], 7)
        runR(120 * t, 1, [(1, 3), (1, 4), (7, 60)], 7)
