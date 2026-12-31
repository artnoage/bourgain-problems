r"""Exact integer tests of Remarks 2 and 3 of NOTE-SETS-OF-SMALL-DOUBLING.md, and of an example for the
hypothesis "(|H_j|) is bounded or tends to infinity" in Corollary 3.

Remark 2.  Lambda_0 = union_j (16^j + {1,2,...,2^(j-1)}).  For the blocks 1..5 (15 elements) all relations with
           coefficients -1,0,1 are enumerated, q(A') is computed for ALL 2^15 - 1 nonempty subsets A', and
           |A'| <= q(A')^2, q(A') >= |I|, q(A') >= max |A'_j| are checked.  Then the translates.
Remark 3.  a_1 = 0, b_j = 10(a_j+j), a_{j+1} = 10 b_j; elements 3^(b_j) + 3^(a_j+k), 1 <= k <= j.
           (i) direct: all 3^6 relations for j <= 3 with full integers;
           (ii) number of relations for j <= J by an exact digit/carry recursion (J up to 9);
           (iii) every inequality of the text, exactly for i <= 2 and by exponents for all i <= 12.
Example.   y_j = 3^(10 j); H_j = {0} except at the places j_k = a_k + k, where H_{j_k} = {3^(a_k+i): 1 <= i <= k}.
"""
import itertools
import sys
from fractions import Fraction

import numpy as np

sys.set_int_max_str_digits(0)


# ---------------------------------------------------------------- Remark 2
def remark2(J=5):
    el, block = [], []
    for j in range(1, J + 1):
        for i in range(j):
            el.append(16 ** j + 2 ** i)
            block.append(j)
    n = len(el)
    assert len(set(el)) == n and 0 not in el
    # all n in {-1,0,1}^n with sum 0, by meet in the middle on sums; only supports are kept
    h = n // 2

    def half(idx):
        sums = {}
        for v in itertools.product((-1, 0, 1), repeat=len(idx)):
            s = sum(c * el[i] for c, i in zip(v, idx))
            m = 0
            for c, i in zip(v, idx):
                if c:
                    m |= 1 << i
            sums.setdefault(s, set()).add(m)
        return sums

    A, B = half(range(h)), half(range(h, n))
    supp = set()
    for s, ms in A.items():
        if -s in B:
            for m1 in ms:
                for m2 in B[-s]:
                    if m1 | m2:
                        supp.add(m1 | m2)
    bad = np.zeros(1 << n, dtype=bool)          # contains the support of a relation
    for m in supp:
        bad[m] = True
    for i in range(n):
        idx = np.arange(1 << n)
        w = idx[(idx >> i) & 1 == 1]
        bad[w] |= bad[w ^ (1 << i)]
    q = np.zeros(1 << n, dtype=np.int64)
    size = np.array([bin(m).count("1") for m in range(1 << n)])
    q[~bad] = size[~bad]
    for i in range(n):                          # maximum over subsets
        w = np.arange(1 << n)
        w = w[(w >> i) & 1 == 1]
        q[w] = np.maximum(q[w], q[w ^ (1 << i)])
    masks = [sum(1 << i for i in range(n) if block[i] == j) for j in range(1, J + 1)]
    allm = np.arange(1 << n)
    parts = np.stack([size[allm & m] for m in masks])
    I = (parts > 0).sum(0)
    mx = parts.max(0)
    ne = allm > 0
    assert (q[ne] >= I[ne]).all() and (q[ne] >= mx[ne]).all() and (size[ne] <= q[ne] ** 2).all()
    ratio = (size[ne] / q[ne] ** 2).max()
    print(f"Remark 2: blocks 1..{J}, {n} elements, {len(supp)} supports of relations; all {(1 << n) - 1} subsets: "
          f"|A'| <= q^2, q >= |I|, q >= max|A'_j| hold; max |A'|/q^2 = {ratio:.3f}; "
          f"max |A'|/q = {(size[ne] / q[ne]).max():.3f}; q(all) = {q[-1]}")
    # translates
    for K in range(1, 9):
        L0 = {16 ** j + 2 ** i for j in range(1, 40) for i in range(j)}
        for j in range(K, 39):
            lo, hi = 16 ** j, 16 ** j + 2 ** K - 1
            assert hi < 16 ** (j + 1)
            cnt = sum(1 for e in L0 if lo <= e <= hi)
            assert cnt >= K and all(16 ** j + 2 ** i in L0 for i in range(K))
    print("Remark 2: translates 16^j + [0,2^K) for K <= 8, K <= j <= 38: disjoint, each with at least K elements")
    # inequalities of the text
    for j in range(1, 200):
        s = sum(16 ** i + 2 ** (i - 1) for i in range(1, j))
        assert s <= Fraction(16 ** j, 15) + 2 ** (j - 1) < 16 ** j
        assert 2 ** j < 16 ** j
    print("Remark 2: the inequalities of the proof for j < 200")


# ---------------------------------------------------------------- Remark 3
def seq(J):
    a, b = [None, 0], [None]
    for j in range(1, J + 1):
        b.append(10 * (a[j] + j))
        a.append(10 * b[j])
    return a, b


def relations_direct(J):
    a, b = seq(J)
    el = [3 ** b[j] + 3 ** (a[j] + k) for j in range(1, J + 1) for k in range(1, j + 1)]
    cnt = 0
    for v in itertools.product((-1, 0, 1), repeat=len(el)):
        if sum(c * e for c, e in zip(v, el)) == 0:
            cnt += 1
    return len(el), cnt


def relations_digits(J, a, b):
    """Number of n in {-1,0,1}^{(j,k)} with sum n_jk (3^b_j + 3^(a_j+k)) = 0, exactly, if b_j > a_j + j.
    Exponents are processed in increasing order; state = (carry, partial sums c_1..c_J).  Between two exponents
    e < e' the current value must be divisible by 3^(e'-e); as its modulus is far below that for a long gap, only
    0 survives there.  All of this is exact integer arithmetic; equal exponents and interlaced blocks are allowed."""
    ev = sorted([(a[j] + k, 0, j) for j in range(1, J + 1) for k in range(1, j + 1)]
                + [(b[j], 1, j) for j in range(1, J + 1)])
    zero = (0,) * (J + 1)
    states = {(0, zero): 1}
    prev = ev[0][0]
    for e, kind, j in ev:
        gap = e - prev
        new = {}
        for (carry, c), num in states.items():
            if gap <= 40:
                if carry % 3 ** gap:
                    continue
                carry //= 3 ** gap
            else:
                assert abs(carry) < 3 ** 40
                if carry:
                    continue
            if kind == 0:
                for d in (-1, 0, 1):
                    s = (carry + d, c[:j] + (c[j] + d,) + c[j + 1:])
                    new[s] = new.get(s, 0) + num
            else:
                s = (carry + c[j], c[:j] + (0,) + c[j + 1:])
                new[s] = new.get(s, 0) + num
        states, prev = new, e
    return sum(num for (carry, c), num in states.items() if carry == 0)


def cross_check(trials=400, seed=1):
    """Random small exponents (blocks may collide): digit recursion against direct enumeration."""
    import random
    rnd = random.Random(seed)
    with_rel = 0
    for _ in range(trials):
        J = rnd.choice((2, 3))
        a, b = [None], [None]
        for j in range(1, J + 1):
            a.append(rnd.randrange(0, 8))
            b.append(a[j] + j + rnd.randrange(1, 5))
        el = [3 ** b[j] + 3 ** (a[j] + k) for j in range(1, J + 1) for k in range(1, j + 1)]
        direct = sum(1 for v in itertools.product((-1, 0, 1), repeat=len(el)) if sum(c * x for c, x in zip(v, el)) == 0)
        assert direct == relations_digits(J, a, b)
        with_rel += direct > 1
    return trials, with_rel


def remark3():
    print("Remark 3: (elements, relations including n = 0), direct, j <= 1,2,3:", [relations_direct(J) for J in (1, 2, 3)])
    for J in range(1, 10):
        a, b = seq(J)
        r = relations_digits(J, a, b)
        assert r == 1
        # hypotheses named in the text
        for j in range(1, J + 1):
            assert (a[j] + j) - b[j] == -9 * (a[j] + j)                       # log_3(N_j / y_j) -> -infinity
            if j < J:
                assert b[j + 1] - b[j] >= 9 * b[j]                            # y_{j+1}/y_j -> infinity
    print("Remark 3: exactly one relation (n = 0) among the first J blocks, J = 1..9 (up to 45 elements)")
    t, w = cross_check()
    assert w > 20
    print(f"  control: for {t} random choices of small exponents the recursion agrees with direct enumeration; {w} of these sets have relations n != 0")
    # inequalities; exact for i <= 2
    a, b = seq(13)
    for i in (1, 2):
        assert i <= b[i] and a[i] + i <= b[i]
        assert i * 3 ** b[i] + Fraction(3, 2) * 3 ** (a[i] + i) <= 3 ** (3 * b[i])
    # by exponents: i <= 3^b_i, so i 3^b_i <= 3^(2 b_i); (3/2) 3^(a_i+i) <= 3^(1 + b_i); sum <= 3^(2b_i) + 3^(b_i+1) <= 2*3^(2b_i) <= 3^(3b_i)
    for i in range(1, 13):
        assert i <= b[i] and a[i] + i <= b[i] and b[i] + 1 <= 2 * b[i] and 2 * b[i] + 1 <= 3 * b[i]
    # sum_{i<j} 3^(3 b_i) < 3^(a_j)/2: the sum is at most 2*3^(3 b_{j-1}) and a_j - 3 b_{j-1} = 7 b_{j-1} >= 70
    for j in range(2, 14):
        assert a[j] == 10 * b[j - 1] and 4 < 3 ** min(7 * b[j - 1], 50)
        for i in range(1, j - 1):
            assert 3 * b[i] + 1 <= 3 * b[i + 1]
    # 3^b_j < 2*3^(a_j+j) is false
    for j in range(1, 14):
        assert b[j] - (a[j] + j) >= 9
    # 3^(a+k) - sum_{1<=l<k} 3^(a+l) > 3^(a+k)/2 >= (3/2) 3^a, divided by 3^a
    for k in range(1, 60):
        s = 3 ** k - sum(3 ** l for l in range(1, k))
        assert s > Fraction(3 ** k, 2) >= Fraction(3, 2)
    print("Remark 3: every inequality of the text holds (exactly for i <= 2, by exponents for i <= 12, j <= 13)")


# ---------------------------------------------------------------- example for Corollary 3
def example():
    r"""y_j = 3^(10 j) for all j >= 1; j_k = a_k + k; H_{j_k} = {3^(a_k+i): 1<=i<=k}, H_j = {0} otherwise.
    Hypotheses: N_j = 3^j, so log N_j / j = log 3 < 10 log 3 = log|y_j| / j.  (|H_j|) is neither bounded nor -> infinity.
    Lambda is contained in the union of {3^(10 j)} and of the set of Remark 3; both are quasi-independent."""
    a, b = seq(8)
    jk = [None] + [a[k] + k for k in range(1, 9)]
    for k in range(1, 9):
        assert 10 * jk[k] == b[k]                           # y_{j_k} = 3^(b_k): block k is block k of Remark 3
        assert max(a[k] + i for i in range(1, k + 1)) == jk[k]   # H_{j_k} in [-3^{j_k}, 3^{j_k}]
        if k < 8:
            assert jk[k] < jk[k + 1]
    print("Example: blocks at j_k =", jk[1:5], "... are the blocks of Remark 3; |H_j| = 1 for all other j. "
          "So the set is a union of two quasi-independent sets, a Sidon set, and limsup |H_j| = infinity.")


if __name__ == "__main__":
    remark2(5)
    remark3()
    example()
    print("ALL ASSERTIONS PASSED")
