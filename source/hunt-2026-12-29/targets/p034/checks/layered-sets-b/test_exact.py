r"""EXACT (integer arithmetic) test of the estimate of the coefficients of the products N^t in Section 5.4.

Gamma_1 = F_2^n, Gamma_2 = Z_M, x = (w_x, y_x), {y_x} quasi-independent in Z_M (= X quasi-independent modulo Gamma_1),
H_x = d independent vectors of F_2^n (m-free of type 2 for every m), d = 4 or 9, eps = +-1, t_x = +-1.
With s = sqrt(d) in N the function s * psi(S_x) = clip(sum_h eps_h h(g), -s, s) is an integer, so all Fourier coefficients of N^t are rational numbers with
denominator 2^n (4 s)^{|X|}. They are computed exactly with integer Walsh-Hadamard transforms (int64; the possible size of the numbers is checked first).

Compared, as fractions:  max_{chi != 0} |N^t^(chi)|   and   B = max_{I_0 != {}} 2^{-|I_0|} max_w |int w prod_{x in I_0} psi(S_x)|.
Also exactly: int N^t = 1; N^t^ = 0 on Gamma_1 \ {0}; sum in (0.2) <= 1; mean over t of int p^t N^t = (sqrt d/4) sum_x int min(|S_x|,|S_x|^2) >= sqrt d |X|/16.
Last part: the largest coefficient of psi(S) for one free set of type 2 as an exact binomial sum, d = s^2 up to 1600.
"""
import itertools
from fractions import Fraction as Fr
from math import comb
import numpy as np

rng = np.random.default_rng(1)

def wht(a):
    """exact Walsh-Hadamard transform along axis 0 (no normalisation)"""
    a = a.copy(); n = a.shape[0]; h = 1
    while h < n:
        b = a.reshape((n // (2 * h), 2, h) + a.shape[1:])
        a = np.stack([b[:, 0] + b[:, 1], b[:, 0] - b[:, 1]], axis=1).reshape(a.shape)
        h *= 2
    return a

def parity_table(n):
    N = 1 << n; p = np.zeros(N, dtype=np.int64)
    for i in range(n): p[1 << i: 1 << (i + 1)] = 1 - p[: 1 << i]
    return p

def is_qi(ys, M):
    return not any(any(e) and sum(a * b for a, b in zip(e, ys)) % M == 0 for e in itertools.product((-1, 0, 1), repeat=len(ys)))

def find_qi(r, M, avoid2=False):
    for _ in range(300):
        c = sorted(rng.choice(np.arange(1, M), size=r, replace=False).tolist())
        if avoid2 and any(2 * y % M == 0 for y in c): continue
        if is_qi(c, M): return c
    c = [2 ** j for j in range(r)]
    assert is_qi(c, M)
    return c

def free_set(n, d):
    while True:
        span = {0}; H = []
        while len(H) < d:
            a = int(rng.integers(1, 1 << n))
            if a in span: break
            span |= {v ^ a for v in span}; H.append(a)
        if len(H) == d: return H

def structured(d):
    a = [1 << i for i in range(d)]; b = [1 << (d + i) for i in range(d)]
    return [a, b] + [[a[i] ^ b[(i + k) % d] for i in range(d)] for k in range(d)]

def overlap(H, K):
    c = {}
    for h in H:
        for k in K: c[h ^ k] = c.get(h ^ k, 0) + 1
    return max(c.values())

def analyse(n, s, ys, M, fibres, reps=2, mean=False):
    N = 1 << n; r = len(ys); par = parity_table(n); g = np.arange(N)
    assert N * (6 * s) ** r < 2 ** 62
    raw = []; num = []
    for H in fibres:
        eps = rng.choice([-1, 1], size=len(H)); v = np.zeros(N, dtype=np.int64)
        for c, h in zip(eps, H): v += int(c) * (1 - 2 * par[g & h])
        w = int(rng.integers(0, N)); sg = 1 - 2 * par[g & w]
        raw.append(v * sg); num.append(np.clip(v, -s, s) * sg)
    B = Fr(0)
    for k in range(1, r + 1):
        for I in itertools.combinations(range(r), k):
            P = np.ones(N, dtype=np.int64)
            for x in I: P = P * num[x]
            B = max(B, Fr(int(np.abs(wht(P)).max()), N * (2 * s) ** k))
    m = {0: Fr(1)}
    for y in ys:
        q = {}
        for k, c in m.items():
            for sh, f in ((0, Fr(1)), (y, Fr(1, 2)), (-y, Fr(1, 2))): q[(k + sh) % M] = q.get((k + sh) % M, 0) + c * f
        m = q
    sum02 = max(m.values()); den = N * (4 * s) ** r; worst = Fr(0); ok = True
    def product(t):
        A = np.zeros((N, M), dtype=np.int64); A[:, 0] = 1
        for x in range(r): A = 4 * s * A + t[x] * num[x][:, None] * (np.roll(A, ys[x], axis=1) + np.roll(A, -ys[x], axis=1))
        return A
    for rep in range(reps):
        t = [int(c) for c in rng.choice([-1, 1], size=r)] if rep else [1] * r
        C = wht(product(t))
        if int(C[0, 0]) != den: ok = False                       # int N^t = 1
        C[0, 0] = 0
        if np.abs(C[:, 0]).max() != 0: ok = False                # zero on Gamma_1 \ {0}
        worst = max(worst, Fr(int(np.abs(C).max()), den))
    res = dict(B=B, worst=worst, exact_ok=ok, sum02=sum02)
    if mean:                                                      # t in {+-1}^X is enough if 2 y_x != 0
        assert all(2 * y % M for y in ys)
        tot = 0
        for t in itertools.product((1, -1), repeat=r):
            A = product(t)
            tot += sum(t[x] * int((raw[x] * A[:, (-ys[x]) % M]).sum()) for x in range(r))
        lhs = Fr(tot, 2 ** r * den); rhs = Fr(sum(int((raw[x] * num[x]).sum()) for x in range(r)), 4 * s * N)
        res['mean_ok'] = (lhs == rhs) and rhs >= Fr(s * r, 16)
    return res

if __name__ == '__main__':
    total = bad = 0
    print('random free fibres; X quasi-independent modulo Gamma_1, M = 2^|X| (M = 8 for |X| <= 3): the tightest possible case')
    for n, s in ((8, 2), (10, 3)):
        for r in range(1, 10):
            M = max(8, 2 ** r); hi = Fr(0); hb = Fr(0); s02 = Fr(0); allok = True; ratio = Fr(0)
            for rep in range(12 if r <= 6 else 4):
                q = analyse(n, s, find_qi(r, M), M, [free_set(n, s * s) for _ in range(r)])
                total += 1; bad += q['worst'] > q['B'] or not q['exact_ok'] or q['sum02'] > 1
                hi = max(hi, q['worst']); hb = max(hb, q['B']); s02 = max(s02, q['sum02']); allok &= q['exact_ok']; ratio = max(ratio, q['worst'] / q['B'])
            print(f"  Gamma_1=F_2^{n} d={s*s} |X|={r} M={M}: max coefficient {hi} = {float(hi):.5f}; B = {float(hb):.5f}; largest quotient {float(ratio):.5f}; "
                  f"(0.2)-sum <= {s02}; int N = 1 and zero on Gamma_1\\0: {allok}", flush=True)
    print('structured fibres {a_i}, {b_i}, {a_i + b_(i+k)}')
    for s, rs in ((2, range(1, 7)), (3, range(1, 6))):
        d = s * s; fam = structured(d); fam = [H for H in fam if len(set(H)) == d]
        for r in rs:
            M = max(8, 2 ** r); Hs = fam[:r]
            q = analyse(2 * d, s, find_qi(r, M), M, Hs, reps=1)
            ov = max([overlap(Hs[i], Hs[j]) for i in range(r) for j in range(i)], default=0)
            total += 1; bad += q['worst'] > q['B'] or not q['exact_ok'] or q['sum02'] > 1
            print(f"  d={d} |X|={r} M={M} largest overlap {ov}: max coefficient {float(q['worst']):.5f} <= B = {float(q['B']):.5f}; int N = 1 etc.: {q['exact_ok']}", flush=True)
    print('mean over t of int p^t N^t, exact identity and lower bound')
    mb = mt = 0
    for n, s in ((8, 2), (10, 3)):
        for r in range(1, 7):
            M = 2 ** r + 1 if r > 1 else 5
            for rep in range(4):
                q = analyse(n, s, find_qi(r, M, True), M, [free_set(n, s * s) for _ in range(r)], reps=1, mean=True); mt += 1; mb += not q['mean_ok']
    print('  cases', mt, 'failures', mb)
    print('examples', total, 'violations', bad)
    # negative control: X with a relation modulo Gamma_1
    A = {0: Fr(1)}
    for y in (1, 2, 3):
        q = {}
        for k, c in A.items():
            for sh, f in ((0, Fr(1)), (y, Fr(1, 4)), (-y, Fr(1, 4))): q[(k + sh) % 16] = q.get((k + sh) % 16, 0) + c * f
        A = q
    print('negative control, relation y_3 = y_1 + y_2, psi(S_x) = 1: int N =', A[0])
    # one free set of type 2: all coefficients of psi(S), eps = 1 (for real signs this is no restriction), w = sum of j elements of H, by symmetry only j matters:
    # coefficient_j = 2^{-d} sum_i C(d,i) K_j(i) clip(d - 2i, -s, s) / (s C(d,j)), K_j = Krawtchouk polynomials (integers)
    print('one free set of type 2, |I_0| = 1: max over ALL w of |int w psi(S)|, exact, and times sqrt(d)')
    for s in (2, 3, 4, 5, 6, 8, 10, 14, 20, 28, 40):
        d = s * s; f = [comb(d, i) * max(-s, min(s, d - 2 * i)) for i in range(d + 1)]
        K0 = [1] * (d + 1); K1 = [d - 2 * i for i in range(d + 1)]; best = Fr(0); arg = None
        for j in range(1, d + 1):
            c = abs(Fr(sum(a * b for a, b in zip(f, K1)), comb(d, j) * s * 2 ** d))
            if c > best: best, arg = c, j
            K0, K1 = K1, [((d - 2 * i) * K1[i] - (d - j + 1) * K0[i]) // (j + 1) for i in range(d + 1)]
        print(f"  d={d}: {float(best):.5f} at |w| = {arg}   x sqrt d = {float(best) * s:.4f}", flush=True)
