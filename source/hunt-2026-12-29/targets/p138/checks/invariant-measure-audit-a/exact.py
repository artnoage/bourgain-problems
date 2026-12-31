# Exact integer tests (Python integers) of
#  (I)   A|Psi| <= (M/2+1) r w1^(M-2) w3^2 |D|            for all monomials with D != 0 (my second derivation)
#  (II)  the Case 2 statements of Section 3 of NOTE-INVARIANT-MEASURE.md: if w3 <= w1^(1/2)/(8r) then
#        |D| >= |sigma3| w1 (opposite signs) or >= w1^2 (equal signs), n1,n2 signs, |w1^M-w2^M| <= M|sigma3| w1^(M-1),
#        and A|Psi| <= 4 M w1^(M-1) |D|/w1 style bound (checked as: A|Psi|*w1 <= C*w1^M*|D| with C printed as max ratio)
#  letters: list of (n, sign), sign=+1 for u_n, -1 for conj u_n ; k_n = #(n,-)-#(n,+)
# Here <n> = max(1,|n|).
import itertools, random, sys
from math import isqrt
random.seed(20261231)

def br(n): return max(1, abs(n))

def reduce_letters(t):
    # t: list of (n, s); cancel (n,+),(n,-) pairs
    c = {}
    for n, s in t: c[n] = c.get(n, 0) + s
    out = []
    for n, v in c.items():
        out += [(n, 1 if v > 0 else -1)] * abs(v)
    return out

def data(t, M):
    red = reduce_letters(t)
    red.sort(key=lambda x: -br(x[0]))
    D = sum(s * n * n for n, s in t)
    P = sum(s * br(n) ** M for n, s in t)
    return red, D, P

def check_I(t, M, r):
    red, D, P = data(t, M)
    if D == 0 or not red: return None
    assert len(red) >= 3, (t, red)
    w1, w2, w3 = br(red[0][0]), br(red[1][0]), br(red[2][0])
    lhs = 2 * abs(P)
    rhs = (M + 2) * r * w1 ** (M - 2) * w3 ** 2 * abs(D)
    assert lhs <= rhs, ("I fails", t, M, r, lhs, rhs)
    return lhs / rhs

def rand_monomial(r, N):
    h = r // 2
    a = [random.randint(-N, N) for _ in range(h)]
    b = [random.randint(-N, N) for _ in range(h - 1)]
    last = sum(a) - sum(b)
    if abs(last) > N: return None
    return [(n, 1) for n in a] + [(n, -1) for n in b + [last]]

def rand_biased(r, N, small):
    # two big letters, others small
    h = r // 2
    signs = [1] * h + [-1] * h
    random.shuffle(signs)
    ns = [random.randint(-small, small) for _ in range(r - 1)]
    ns[0] = random.randint(-N, N)
    S = sum(s * n for s, n in zip(signs, ns))
    last = -signs[-1] * S
    if abs(last) > N: return None
    return list(zip(ns + [last], signs))

def main():
    # exhaustive r=4, r=6 for small N
    for M in (4, 6, 8, 10, 12):
        worst = 0; cnt = 0
        for N in (12,):
            for a in range(-N, N + 1):
                for b in range(a, N + 1):
                    for c in range(-N, N + 1):
                        d = a + b - c
                        if d < c or abs(d) > N: continue
                        q = check_I([(a, 1), (b, 1), (c, -1), (d, -1)], M, 4)
                        if q is not None: cnt += 1; worst = max(worst, q)
        print("exhaustive r=4 N=12 M=%d: %d monomials, max lhs/rhs = %.4f" % (M, cnt, worst))
    for M in (6, 8):
        worst = 0; cnt = 0; N = 6
        R = range(-N, N + 1)
        for a in itertools.combinations_with_replacement(R, 3):
            sa = sum(a)
            for b in itertools.combinations_with_replacement(R, 3):
                if sum(b) != sa: continue
                q = check_I([(n, 1) for n in a] + [(n, -1) for n in b], M, 6)
                if q is not None: cnt += 1; worst = max(worst, q)
        print("exhaustive r=6 N=6 M=%d: %d monomials, max lhs/rhs = %.4f" % (M, cnt, worst))
    for r in (4, 6, 8, 12):
        for M in (6, 8, 11 if False else 10, 20):
            worst = 0; cnt = 0
            for _ in range(60000):
                N = random.choice((5, 20, 100, 1000, 10 ** 5))
                t = rand_monomial(r, N) if random.random() < .4 else rand_biased(r, N, random.choice((1, 2, 5, max(1, isqrt(N)))))
                if t is None: continue
                q = check_I(t, M, r)
                if q is not None: cnt += 1; worst = max(worst, q)
            print("random r=%d M=%d: %d monomials, max lhs/rhs = %.4f" % (r, M, cnt, worst))
    # Case 2
    for r in (4, 6, 8, 12):
        for M in (6, 8, 20):
            cnt = 0; opp = 0; eq = 0; worst = 0.0; worstD = 1e9
            tries = 0
            while cnt < 20000 and tries < 2000000:
                tries += 1
                W = random.choice((64 * r * r, 100 * r * r, 1000 * r * r, 10 ** 7))
                n1 = random.randint(64 * r * r, W + 10) * random.choice((1, -1))
                lim = isqrt(abs(n1) // (64 * r * r))  # w3 <= w1^(1/2)/(8r)  <=> 64 r^2 w3^2 <= w1
                h = r // 2
                signs = [1] * h + [-1] * h
                random.shuffle(signs)
                ns = [n1] + [random.randint(-lim, lim) for _ in range(r - 2)]
                S = sum(s * n for s, n in zip(signs, ns))
                n2 = -signs[-1] * S
                t = list(zip(ns + [n2], signs))
                red, D, P = data(t, M)
                if len(red) < 3 or not any(True for _ in red): continue
                w = [br(x[0]) for x in red]
                w1, w2, w3 = w[0], w[1], w[2]
                if 64 * r * r * w3 * w3 > w1: continue
                m1, e1 = red[0]; m2, e2 = red[1]
                s3 = sum(e * n for n, e in red[2:]); 
                Q3 = sum(n * n for n, e in red[2:])
                assert 8 * abs(s3) * 8 * abs(s3) <= w1 and 64 * r * Q3 <= w1
                assert w2 >= 1
                if e1 == -e2:
                    opp += 1
                    assert m1 * m2 > 0
                    assert s3 != 0 or D == e1 * (m1 * m1 - m2 * m2) + sum(e * n * n for n, e in red[2:])
                    if s3 == 0:
                        # then m1=m2, impossible after reduction
                        raise AssertionError(("sigma3=0 with opposite signs", t))
                    assert abs(D) >= abs(s3) * w1, (t, D, s3, w1)
                    assert abs(w1 ** M - w2 ** M) <= M * abs(s3) * w1 ** (M - 1)
                    # |Psi| <= M|s3| w1^(M-1) + r w3^M, and r w3^M <= w1^(M-1)
                    assert r * w3 ** M <= w1 ** (M - 1)
                    assert abs(P) <= (M + 1) * abs(s3) * w1 ** (M - 1)
                    worst = max(worst, abs(P) * w1 / (w1 ** (M - 1) * abs(D)))
                else:
                    eq += 1
                    assert m1 * m2 < 0
                    assert abs(D) >= w1 * w1
                    worst = max(worst, abs(P) * w1 / (w1 ** (M - 1) * abs(D)))
                worstD = min(worstD, abs(D) / w1)
                cnt += 1
            print("case 2 r=%d M=%d: %d (opp %d, eq %d); max |Psi|A w1/(w1^(M-1)|D|)=%.3f (M+1=%d), min |D|/w1=%.3f" % (r, M, cnt, opp, eq, worst, M + 1, worstD))
main()
