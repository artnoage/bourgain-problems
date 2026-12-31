r"""Exact tests of examples from the literature that are proposed for the note.

1. Rudin's set 3^(4M) + 3^(M+j), 0 <= j < M = 2^m: quasi-independent (all 3^15 relations for m <= 3 by meet in the middle);
   the exact power of 3 which divides an element is 3^(M+j), and these exponents are pairwise different.
   The same for the set of Remark 3 of the note.
2. The example for the hypothesis "bounded or tends to infinity" of Corollary 3:
   y_j = 3^(4j), N_j = 3^(2j), H_j = {3^(j+i): 0 <= i < j} if j is a power of 2, H_j = {0} otherwise.
3. Kahane's matrices A_nu (arXiv:0709.4383, Section 2): columns quasi-independent, N_nu = 2^(nu-1)(2+nu) columns, nu <= 3.
"""
import itertools


def val3(n):
    v = 0
    while n % 3 == 0:
        n //= 3
        v += 1
    return v


def zero_relations(el):
    """number of n in {-1,0,1}^k with sum n_i el_i = 0, exact, meet in the middle"""
    h = len(el) // 2

    def sums(part):
        cur = {0: 1}
        for e in part:
            new = {}
            for s, c in cur.items():
                for d in (-1, 0, 1):
                    new[s + d * e] = new.get(s + d * e, 0) + c
            cur = new
        return cur

    A, B = sums(el[:h]), sums(el[h:])
    return sum(c * B.get(-s, 0) for s, c in A.items())


def rudin():
    el, exps = [], []
    for m in range(0, 7):
        M = 2 ** m
        for j in range(M):
            el.append(3 ** (4 * M) + 3 ** (M + j))
            exps.append(M + j)
            assert val3(el[-1]) == M + j
        assert 2 * M - 1 - 4 * M == -2 * M - 1
    assert len(set(exps)) == len(exps)
    r = zero_relations(el[:15])
    assert r == 1
    print("Rudin's set: valuations M+j pairwise different (m <= 6); exactly one relation (n = 0) among the 15 elements with m <= 3")
    a, b = [None, 0], [None]
    ex = []
    for j in range(1, 40):
        b.append(10 * (a[j] + j))
        a.append(10 * b[j])
        for k in range(1, j + 1):
            assert a[j] + k < b[j]
            ex.append(a[j] + k)
    assert len(set(ex)) == len(ex)
    for j in (1, 2):
        for k in range(1, j + 1):
            assert val3(3 ** b[j] + 3 ** (a[j] + k)) == a[j] + k
    print("Remark 3 of the note: exponents a_j+k pairwise different and < b_j (j < 40): the two-line proof applies")


def hypothesis_example(J=70):
    sizes, inE, inY = [], 0, 0
    Y = {3 ** (4 * j) + 1 for j in range(1, J)}          # y_j + 0 is counted with H_j = {0}; see below
    for j in range(1, J):
        y, N = 3 ** (4 * j), 3 ** (2 * j)
        power = j & (j - 1) == 0
        H = [3 ** (j + i) for i in range(j)] if power else [0]
        assert all(abs(h) <= N for h in H)
        sizes.append(len(H))
        if power:                                         # block of Rudin's set with M = j
            assert all(y + h == 3 ** (4 * j) + 3 ** (j + i) for i, h in enumerate(H))
            inE += len(H)
        else:
            assert [y + h for h in H] == [3 ** (4 * j)]
            inY += 1
    print(f"example: log N_j / j = 2 log 3 < 4 log 3 = log y_j / j; |H_j| = j for j = 1,2,4,...,64 and 1 otherwise "
          f"(max {max(sizes)}, min {min(sizes)}); {inE} elements in Rudin's set, {inY} in {{3^(4j)}}")


def kahane():
    A = [[1]]                                             # nu = 0
    for nu in range(1, 4):
        n = len(A)
        top = [A[r] + A[r] + [1 if r == s else 0 for s in range(n)] for r in range(n)]
        bot = [A[r] + [-x for x in A[r]] + [0] * n for r in range(n)]
        A = top + bot
        cols = list(zip(*A))
        assert len(cols) == 2 ** (nu - 1) * (2 + nu) and all(x in (-1, 0, 1) for c in cols for x in c)
        big = 10 ** 3                                     # columns -> integers, injective on the relevant range
        el = [sum(x * big ** i for i, x in enumerate(c)) for c in cols]
        assert zero_relations(el) == 1
        print(f"Kahane's matrix nu = {nu}: {len(cols)} quasi-independent columns in {{-1,0,1}}^{len(A)}")


if __name__ == "__main__":
    rudin()
    hypothesis_example()
    kahane()
    print("ALL ASSERTIONS PASSED")
