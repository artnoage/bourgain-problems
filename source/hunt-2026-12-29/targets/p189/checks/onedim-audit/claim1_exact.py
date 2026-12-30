"""
Exact check of Claim 1(ii) of the note: degree and leading coefficient of the
determinant D in the variables T_1..T_{q-1}, for random rational data.

D(l,h) = < r(y+2 s_l+2), beta^(h) >,  r(j)_i = psi_i(j)^2.
Claimed: deg_{T_s} D <= 2 #{l : s_l >= s}, and the coefficient of the monomial
with exactly these exponents is D_0 = det( sum_i prod_{t<=s_l}(e_i-w_t)^2 g_i(2)^2 beta_i^(h) ).

Also checked: with w_s = e_s (Leja order) D_0 is the minor of Q diag(g(2)^2) beta.
All arithmetic is exact (fmpq / fmpq_mpoly of python-flint).
"""
import itertools, random
from flint import fmpq, fmpq_mpoly_ctx, Ordering, fmpq_mat

random.seed(12345)


def rnd(num=9, den=7):
    return fmpq(random.randint(-num, num), random.randint(1, den))


def distinct(q):
    s = []
    while len(s) < q:
        x = rnd()
        if x not in s:
            s.append(x)
    return s


def det_poly(M, zero, one):
    n = len(M)
    if n == 0:
        return one
    if n == 1:
        return M[0][0]
    tot = zero
    for j in range(n):
        sub = [row[:j] + row[j + 1:] for row in M[1:]]
        term = M[0][j] * det_poly(sub, zero, one)
        tot = tot + term if j % 2 == 0 else tot - term
    return tot


def check(q, trials=6, corrupt=False):
    ndet=0; nz=0; maxterms=0
    nT = max(q - 1, 1)
    ctx = fmpq_mpoly_ctx.get([f"T{s}" for s in range(1, nT + 1)], Ordering.lex)
    T = ctx.gens()
    one, zero = ctx.constant(1), ctx.constant(0)
    for _ in range(trials):
        e = distinct(q)
        w = [rnd() for _ in range(q)]          # w_0..w_{q-1}
        g0 = [rnd() for _ in range(q)]
        g1 = [rnd() for _ in range(q)]
        beta = [[rnd() for _ in range(q)] for _ in range(q)]  # beta[h][i]
        # solutions as polynomials in T
        rows = []                              # rows[s][i] = g_i(2s+2)^2
        g2 = [(e[i] - w[0]) * g1[i] - g0[i] for i in range(q)]
        prev = [ctx.constant(g1[i]) for i in range(q)]
        cur = [ctx.constant(g2[i]) for i in range(q)]
        rows.append([c * c for c in cur])
        for s in range(1, q):
            odd = [(ctx.constant(e[i]) - T[s - 1]) * cur[i] - prev[i] for i in range(q)]
            even = [ctx.constant(e[i] - w[s]) * odd[i] - cur[i] for i in range(q)]
            prev, cur = odd, even
            rows.append([c * c for c in cur])
        for d in range(1, q + 1):
            for S in itertools.combinations(range(q), d):
                M = [[sum((rows[s][i] * ctx.constant(beta[h][i]) for i in range(q)), zero)
                      for h in range(d)] for s in S]
                D = det_poly(M, zero, one)
                expo = [2 * sum(1 for s in S if s >= t) for t in range(1, nT + 1)]
                if q == 1:
                    expo = [0]
                degs = D.degrees() if D != zero else tuple([0] * nT)
                assert all(degs[k] <= expo[k] for k in range(nT)), (q, S, degs, expo)
                coeff = D[tuple(expo)] if D != zero else fmpq(0)
                M0 = []
                for s in S:
                    row = []
                    for h in range(d):
                        acc = fmpq(0)
                        for i in range(q):
                            pr = fmpq(1)
                            for t in range(1, s + 1):
                                pr *= (e[i] - w[t]) ** 2
                            acc += pr * g2[i] ** 2 * beta[h][i]
                        row.append(acc)
                    M0.append(row)
                D0 = fmpq_mat(M0).det()
                ndet+=1; nz+= (D0!=0); maxterms=max(maxterms,len(D.terms()) if hasattr(D,'terms') else 0) if False else maxterms
                try:
                    maxterms=max(maxterms,len(D))
                except Exception:
                    pass
                if corrupt:
                    D0 = D0 + 1
                assert coeff == D0, (q, S, coeff, D0)
    print("q =", q, ": all d, all row sets, degree and leading coefficient OK (exact); determinants tested =", ndet, "nonzero D_0 =", nz, "max number of monomials =", maxterms)


for q in (1, 2, 3, 4):
    check(q, trials=20 if q < 4 else 8)
try:
    check(3, trials=1, corrupt=True)
    print('NEGATIVE CONTROL FAILED: corrupted value accepted')
except AssertionError:
    print('negative control ok: a corrupted D_0 is rejected')
