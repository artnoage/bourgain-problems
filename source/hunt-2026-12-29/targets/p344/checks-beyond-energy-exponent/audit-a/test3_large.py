r"""Falsification test for Sections 3 and 5 (and for [N, Prop. 5.1]) with exact multi-scale arithmetic examples.

Example.  Wave of index m, labels g = sum_{j in S_D} d_j alpha^{-(j+1)h} in the coordinate D (D != m), digits d_j = 0..alpha^h-1,
all coefficients equal, all phases equal at 0, common large envelope.  S_D = set of the "active" scales (cells of length h in the
variable ell = log_alpha(1/r)).  Mass 1, so (number of caps) = alpha^2, i.e.  h * sum_D |S_D| = 2.

 * the peak set of |F_m| in the coordinate D is { digits of x_D in the cells of S_D vanish };
 * the phases contain d_j d_j' t alpha^{-(j+j'+2)h} (same D), so in the normal direction e_m the digits in the cells
   j+j', j+j'+1 (j,j' in S_D, some D) vanish:  A_m = union_D (S_D + S_D)   (sum of sets of intervals);
 * mean of |F_m|^2 at the scale ell near the peak: alpha^{2-x_m(ell)},  x_m(ell) = sum_D |S_{m,D} cap (0,ell)|;
 * U = common peak set of several waves of different index.  T_D = union_{m != D} S_{m,D}  union A_D;
   density at the scale ell: alpha^{-c(ell)}, c(ell) = sum_D |T_D cap (0,ell)|;   E = alpha^e |U|, e = c(infinity);
 * M_{m,D}(ell) = |S_{m,D} cap (0,ell)|   (label slabs of width r in the direction e_D have mass alpha^{-M}).

Everything is an integer multiple of h.  Tests, all with a general e in the place of 2 q_0 (so they do not use (4.5a)):
 (4.3a)  e >= q(2-x_m) + c
 (P51)   [N, Prop. 5.1] at the peak: e >= q(2-x_m(l')) + c(l') + (q-1) M_{m,D}(l')  for every active cell l' of S_{m,D}
 (LP)    my second derivation of Lemma 5.2: if x_m^b > x_m^a then  e >= q(2-x_m^a)+c^a+(q-1)(q/2) min_D M^a_{m,D},
         min over the D active in (l_a,l_b)
 (F2)    Case 2 of Prop. 3.3 with Lemma 3.4: max( e-q(2-x^b), e-q(2-x^b)+(2-q)(x^b-x^a)-(q-1) min_D M^a ) >= 2(x^b-x^a)+c^a
 (F1)    Case 1 of Prop. 3.3 (w=1/(n-2)): for V = R e_l and N = {1..n}\{l}:  c^b-c^a >= w sum(x^b-x^a), or the events at the peak
         (cells where e_l is active for ALL waves of N) have size  >= alpha^{w sum(x^b-x^a)+c^a}
 (F1-)   the same statement if the events are ignored: must FAIL for some examples (check that the test has power)
"""
import random
from fractions import Fraction as Fr
random.seed(344)


def sumset(S):
    r = set()
    for a in S:
        for b in S:
            r.add(a + b); r.add(a + b + 1)
    return r


res = {k: [0, None, 0] for k in ['4.3a', 'P51', 'LP', 'F2', 'F1', 'F1-']}


def rec(key, val, info):
    r = res[key]
    r[0] += 1
    if r[1] is None or val < r[1][0]:
        r[1] = (val, info)
    if val < 0:
        r[2] += 1


def one(n, rank, G, tot, style):
    """rank waves m = 0..rank-1 in R^n, coordinates D = 0..n-1"""
    S = {}
    for m in range(rank):
        cells = [(D, j) for D in range(n) if D != m for j in range(G)]
        if style == 0:
            ch = random.sample(cells, tot)
        elif style == 1:      # blocks: whole intervals of scales in random directions
            ch = set()
            while len(ch) < tot:
                D = random.choice([d for d in range(n) if d != m]); j = random.randrange(G); L = random.randrange(1, 4)
                for i in range(L):
                    if j + i < G and len(ch) < tot:
                        ch.add((D, j + i))
        else:                 # same digit set in several directions
            ch = set(); J = list(range(G)); random.shuffle(J)
            for j in J:
                dirs = [d for d in range(n) if d != m]; random.shuffle(dirs)
                for D in dirs[:random.randrange(1, n)]:
                    if len(ch) < tot:
                        ch.add((D, j))
        while len(ch) < tot:          # style 2 can run out of scales: fill up, so that (number of caps) = alpha^2 exactly
            ch.add(random.choice(cells))
        assert len(ch) == tot
        for D in range(n):
            S[m, D] = {j for (d, j) in ch if d == D}
    h = Fr(2, tot)
    A = {m: set().union(*[sumset(S[m, D]) for D in range(n) if S[m, D]]) for m in range(rank)}
    T = {D: set().union(*[S[m, D] for m in range(rank) if m != D], A.get(D, set())) for D in range(n)}
    top = max(max(t) for t in T.values() if t) + 1
    cnt = lambda s, l: sum(1 for j in s if j < l)
    c = [h * sum(cnt(T[D], l) for D in range(n)) for l in range(top + 1)]
    x = {m: [h * sum(cnt(S[m, D], l) for D in range(n)) for l in range(top + 1)] for m in range(rank)}
    M = {(m, D): [h * cnt(S[m, D], l) for l in range(top + 1)] for m in range(rank) for D in range(n)}
    e = c[top]
    q0 = Fr(n - 1, n - 2)
    info = (n, rank, tot, {k: sorted(v) for k, v in S.items() if v})
    for q in (q0 - Fr(1, 100), q0):
        for m in range(rank):
            for l in range(top + 1):
                rec('4.3a', e - q * (2 - x[m][l]) - c[l], (info, m, l))
            for D in range(n):
                for l in S[m, D]:
                    rec('P51', e - q * (2 - x[m][l]) - c[l] - (q - 1) * M[m, D][l], (info, m, D, l))
            for la in range(min(top, G) + 1):
                for lb in range(la + 1, min(top, G) + 1):
                    xa, xb = x[m][la], x[m][lb]
                    act = [M[m, D][la] for D in range(n) if any(la <= j < lb for j in S[m, D])]
                    if not act:
                        continue
                    Mn = min(act)
                    rec('LP', e - q * (2 - xa) - c[la] - (q - 1) * q / 2 * Mn, (info, m, la, lb))
                    rec('F2', max(e - q * (2 - xb), e - q * (2 - xb) + (2 - q) * (xb - xa) - (q - 1) * Mn)
                        - 2 * (xb - xa) - c[la], (info, m, la, lb))
    w = Fr(1, n - 2)
    for l in range(n):
        N = [m for m in range(n) if m != l]
        if max(N) >= rank:
            continue
        for la in range(top):
            for lb in range(la + 1, top + 1):
                rhs = w * sum(x[m][lb] - x[m][la] for m in N)
                rec('F1-', c[lb] - c[la] - rhs, None)
                ev = [w * sum(x[m][lb] - x[m][lp] for m in N) + c[lp] for lp in range(la, lb) if all(lp in S[m, l] for m in N)]
                rec('F1', max([c[lb] - c[la] - rhs] + [v - rhs - c[la] for v in ev]), (info, l, la, lb))


for n in (4, 5, 6):
    for rank in (1, n - 1, n):
        for style in (0, 1, 2):
            for it in range({4: 3000, 5: 1200, 6: 400}[n]):
                G = random.randrange(3, 9)
                tot = random.randrange(2, min(10, (n - 1) * G))
                one(n, rank, G, tot, style)
for k, (num, mn, badc) in res.items():
    print(f'{k:5s} checks {num:8d}  min(rhs-lhs) = {mn[0]}   violations {badc}')
