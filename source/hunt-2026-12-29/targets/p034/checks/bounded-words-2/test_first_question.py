"""First question: two explicit sets of integers without (S), tested against the conclusions of Theorem 1, Corollaries 2 and 3.

Lam*  = {3^j + 3^i : j >= 2, 0 <= i < log_2 j}                     violates all three conclusions for every r >= 1, D >= 2
Lam_1 = union over k >= 1 of {3^(k^2) + 1, ..., 3^(k^2) + k}       violates Theorem 1 and Corollary 2, but not Corollary 3
"""
import itertools, math


def lam_star(jmax):
    return [(j, i, 3 ** j + 3 ** i) for j in range(2, jmax) for i in range(j) if 2 ** i < j]


def word_values(B, r):
    out = set()
    for k in range(1, r + 1):
        for S in itertools.combinations(B, k):
            for sg in itertools.product((1, -1), repeat=k):
                out.add(sum(a * b for a, b in zip(sg, S)))
    return sorted(out)


def in_nbhd(e, W, N):
    import bisect
    i = bisect.bisect_left(W, e - N)
    return i < len(W) and W[i] <= e + N


# 1. brute force for m = 4: N = 40, A = {0..40}, B = {3^4, ..., 3^15}
m = 4; N = (3 ** m - 1) // 2; t = m * m; J = list(range(m, t)); B = [3 ** j for j in J]
A = range(N + 1); assert len({a + b for a in A for b in A}) == 2 * N + 1 <= 2 * len(A)
assert all(abs(sum(a * b for a, b in zip(n, B[:7]))) > 2 * N for n in itertools.product((-1, 0, 1), repeat=7) if any(n))
assert all(b % 3 ** m == 0 for b in B) and 2 * N < 3 ** m
L = lam_star(t + 3); checked = 0; worst = None
for r in (1, 2, 3):
    W = word_values(B, r); E = [(j, i, e) for j, i, e in L if in_nbhd(e, W, N)]
    assert all(any(jj == j for jj, _, _ in E) for j in J)
    for size in range(0, int(math.log(N + 1)) + 1):
        for I in itertools.combinations(J, size):
            W0 = word_values([3 ** j for j in I], r)
            exc = [(j, i) for j, i, e in E if not in_nbhd(e, W0, N)]
            assert len([1 for j, i in exc if j in J]) == sum(sum(1 for i in range(j) if 2 ** i < j) for j in J if j not in I)
            assert len(exc) >= math.log2(m) * (len(J) - size)
            checked += 1
print("1. m = 4, r = 1, 2, 3: %d sets B_0 with |B_0| <= log|A| tested, exceptional elements >= log_2(m) |B - B_0| always" % checked)

# 2. counts for Lam*, m = 2^k
print("2. m, t = m^2 | min exceptional/|B-B_0| | |Lam n ([B]_r+A-A)| / (|B| + log^2|A|) | count of Cor. 3 / (t + m^2)")
for k in range(2, 12):
    m = 2 ** k; cnt = 0; j = m
    while j < m * m:                                                  # j in (2^(c-1), 2^c] has c values of i
        c = max(1, (j - 1).bit_length()); top = min(m * m - 1, 2 ** c); cnt += c * (top - j + 1); j = top + 1
    if k <= 4:
        assert cnt == sum(1 for jj, _, _ in lam_star(m * m) if jj >= m)
        s = lam_star(m * m); NN = (3 ** m - 1) // 2
        assert all(3 ** i <= NN for jj, i, _ in s if jj >= m)
    lA = m * math.log(3) - math.log(2) + math.log1p(3.0 ** -m) if m < 600 else m * math.log(3) - math.log(2)
    assert cnt >= (m * m - m) * k
    print("   %5d  %9d   %3d   %.3f   %.3f" % (m, m * m, k, cnt / (m * m - m + lA ** 2), cnt / (2 * m * m)))

# 3. Lam_1
def digits(n):
    d = []
    while n:
        c = n % 3
        if c == 2:
            c = -1
        d.append(c); n = (n - c) // 3
    return d
els = [(k, i, 3 ** (k * k) + i) for k in range(1, 21) for i in range(1, k + 1)]
lens = [len(digits(e)) for _, _, e in els]
for t in range(1, 400):
    assert sum(1 for x in lens if x <= t) <= t
print("3. Lam_1: at most t elements with n_j = 0 for j >= t, t = 1..399 (so the conclusion of Corollary 3 holds with C = 1)")
for NN in (3, 5, 8):
    ks = range(NN, NN + 6); BB = [3 ** (k * k) for k in ks]
    assert 2 * NN < 3 ** (NN * NN)
    for r in (1, 2):
        W = word_values(BB, r); LL = [(k, e) for k, i, e in els]
        E = [(k, e) for k, e in LL if in_nbhd(e, W, NN)]
        assert len([1 for k, e in E if k in ks]) >= NN * len(BB)
        for size in (0, 1, 2):
            for I in itertools.combinations(ks, size):
                W0 = word_values([3 ** (k * k) for k in I], r)
                exc = [(k, e) for k, e in E if not in_nbhd(e, W0, NN)]
                assert len(exc) >= NN * (len(BB) - size)
print("   A = {0..N}, B = {3^(k^2): N <= k < N+n}: at least N |B - B_0| exceptional elements for every B_0 (tested N = 3, 5, 8, r = 1, 2)")
