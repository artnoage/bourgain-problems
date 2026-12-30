"""Exact check of the second derivation (Gram determinant) of one stage of Lemma 2.

R = q x q matrix with rows (psi_i(y+2s+2)^2)_i, s = 0..q-1, as polynomials in ALL new variables
w_0, T_1, w_1, ..., T_{q-1}, w_{q-1} (rational coefficients).  beta = q x d matrix (rational;
orthonormality is not needed for the identities).
Checked with exact arithmetic (fmpq_mpoly of python-flint):
  (1) W := det((R beta)^T (R beta)) = sum over all row sets S of D_S^2          (Cauchy-Binet)
  (2) deg_v D_S <= 2d and deg_v W <= 4d for every one of the 2q-1 variables v
  (3) coefficient of prod_s T_s^{2 #(l: s_l >= s)} in D_S equals D_{0,S}, as a POLYNOMIAL in w_0..w_{q-1}
"""
import itertools
import random
import sys

from flint import Ordering, fmpq, fmpq_mpoly_ctx

random.seed(20261230)


def rnd(num=4, den=3):
    return fmpq(random.randint(-num, num), random.randint(1, den))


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


def run(q, trials, dmax):
    names = ['w0'] + [x for s in range(1, q) for x in ('T%d' % s, 'w%d' % s)]
    ctx = fmpq_mpoly_ctx.get(names, Ordering.lex)
    gens = ctx.gens()
    w = [gens[0]] + [gens[2 * s] for s in range(1, q)]
    T = [None] + [gens[2 * s - 1] for s in range(1, q)]
    zero, one = ctx.constant(0), ctx.constant(1)
    minors = grams = 0
    biggest = 0
    for _ in range(trials):
        e = []
        while len(e) < q:
            x = rnd()
            if x not in e:
                e.append(x)
        g0 = [rnd() for _ in range(q)]
        g1 = [rnd() for _ in range(q)]
        E = [ctx.constant(x) for x in e]
        prev = [ctx.constant(x) for x in g1]
        cur = [(E[i] - w[0]) * ctx.constant(g1[i]) - ctx.constant(g0[i]) for i in range(q)]
        g2 = cur[:]
        rows = [[c * c for c in cur]]
        for s in range(1, q):
            odd = [(E[i] - T[s]) * cur[i] - prev[i] for i in range(q)]
            even = [(E[i] - w[s]) * odd[i] - cur[i] for i in range(q)]
            prev, cur = odd, even
            rows.append([c * c for c in cur])
        for d in range(1, dmax + 1):
            beta = [[ctx.constant(rnd()) for _h in range(d)] for _i in range(q)]
            Rb = [[sum((rows[s][i] * beta[i][h] for i in range(q)), zero) for h in range(d)] for s in range(q)]
            total = zero
            for S in itertools.combinations(range(q), d):
                DS = det_poly([Rb[s] for s in S], zero, one)
                degs = DS.degrees() if DS != zero else (0,) * len(gens)
                assert max(degs) <= 2 * d
                expo = {s: 2 * sum(1 for sl in S if sl >= s) for s in range(1, q)}
                for s in range(1, q):
                    assert degs[2 * s - 1] <= expo[s]
                # coefficient of the top monomial in T, as a polynomial in w
                coeff = zero
                for mon, c in DS.to_dict().items():
                    if all(mon[2 * s - 1] == expo[s] for s in range(1, q)):
                        mm = list(mon)
                        for s in range(1, q):
                            mm[2 * s - 1] = 0
                        coeff = coeff + ctx.from_dict({tuple(mm): c})
                M0 = []
                for sl in S:
                    row = []
                    for h in range(d):
                        acc = zero
                        for i in range(q):
                            pr = g2[i] * g2[i] * beta[i][h]
                            for t in range(1, sl + 1):
                                pr = pr * (E[i] - w[t]) * (E[i] - w[t])
                            acc = acc + pr
                        row.append(acc)
                    M0.append(row)
                D0 = det_poly(M0, zero, one)
                assert coeff == D0
                assert coeff != D0 + one          # negative control
                total = total + DS * DS
                biggest = max(biggest, len(DS))
                minors += 1
            G = [[sum((Rb[s][h] * Rb[s][k] for s in range(q)), zero) for k in range(d)] for h in range(d)]
            W = det_poly(G, zero, one)
            assert W == total
            assert W != total + one               # negative control
            assert max(W.degrees()) <= 4 * d
            grams += 1
            print('  q=%d d=%d ok, terms in W: %d' % (q, d, len(W)), flush=True)
    print('q =', q, ': identities (1)-(3) exact; minors tested =', minors, ', Gram determinants =', grams,
          ', most terms in a minor =', biggest, flush=True)


run(1, 5, 1)
run(2, 10, 2)
run(3, 2, 2)
if len(sys.argv) > 1:
    run(3, 1, 3)
