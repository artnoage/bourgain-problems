"""Independent check of the exponents in Lemma 8.1 of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md by linear programming.

Scale-free version: all quantities are log2 divided by x = m_n; additive constants and powers of r are dropped (they
are covered by (5.2)).  Unknowns:
   xm = m_{n-1}/x, xp = m_{n'}/x, m0 = m_0/x, S = S'(xp), U = log2 of the unit of supp(m) at n',
   l_j = M*log2|j|/x >= 0 for the k-letters that are followed.
We maximise   E + T = -S + U - u_n(h) + sum f_j + T ,   T = one of the two linear pieces of S_*(x).
Lemma 8.1 needs E + S_*(x) <= -0.05 + (small corrections 0.0006 from (8.1)).

nu = 4 or 6 kappa-letters (weak: a_j < 2^{-0.99 xm}); three configurations:
   C1  h (minimal unit at n) is a kappa-letter, its momentum partner is a kappa-letter (h'=h allowed: two letters of mode h)
   C2  h is a kappa-letter, the partner is a letter of a mirrored pair (h',-h'), which need NOT be weak (may be active)
   C3  h belongs to a mirrored pair (h,-h), not weak; all nu kappa-letters are additional
No case distinction from the text is used; each function is linear on a type cell, all cells are enumerated.
"""
import itertools, sys
import numpy as np
from scipy.optimize import linprog

qM = 1e-7
g = 1e-4
mu = 1e-3
bnd = 1.01 + g
cu = 1.01 + 2 * g

iXM, iXP, iM0, iS, iU = 0, 1, 2, 3, 4
OFF = 5


def solve(nu, conf, Sname, piece, qM=qM, verbose=False):
    nlet = nu + (1 if conf in ('C2', 'C3') else 0)      # a mirrored pair is one l-variable, counted twice in the sum
    NV = OFF + nlet

    def lin(const=0.0, l=None, **kw):
        v = np.zeros(NV + 1)
        v[NV] = const
        for k, c in kw.items():
            v[{'xm': iXM, 'xp': iXP, 'm0': iM0, 'S': iS, 'U': iU}[k]] += c
        if l:
            for j, c in l.items():
                v[OFF + j] += c
        return v

    def letter(j, tp, t, weak):
        cons = []
        a = lin(m0=-0.99, l={j: -1})
        if weak:
            cons.append(a - lin(xm=-0.99))
        cons.append(lin(l={j: 1}) - lin(xp=3 / qM))
        thr_p = lin(xp=-bnd, l={j: -qM})
        if tp == 'c':
            cons.append(thr_p - a)
            up = lin(xp=-cu, l={j: -qM})
        else:
            cons.append(a - thr_p)
            if tp == 'q':
                up = lin(xp=-1.01, l={j: -qM})
                cons.append(lin(xp=-1.6) - up)
            else:
                up = lin(xp=-1.6)
                cons.append(lin(xp=-1.01, l={j: -qM}) - up)
        thr = lin(const=-bnd, l={j: -qM})
        if t == 'c':
            cons.append(thr - a)
            u = lin(const=-cu, l={j: -qM})
        else:
            cons.append(a - thr)
            if t == 'q':
                u = lin(const=-1.01, l={j: -qM})
                cons.append(lin(const=-1.6) - u)
            else:
                u = lin(const=-1.6)
                cons.append(lin(const=-1.01, l={j: -qM}) - u)
        if tp == 'c' and t == 'c':
            f = lin()
        elif tp == 'c':
            return None
        elif t == 'c':
            f = 0.5 * (a - up)
        else:
            f = 0.5 * (u - up)
        return cons, up, u, f

    TYPES = [(tp, t) for tp in 'cqf' for t in 'cqf' if not (tp == 'c' and t != 'c')]
    base = [lin(xm=1) - lin(const=1 / (1 + mu)), lin(const=1 / (1 + mu)) - lin(xm=1),
            lin(xp=1) - lin(xm=1), lin(m0=1) - lin(xp=1), lin(m0=-1), lin(U=1) - lin(xp=-1.01)]
    if Sname == 'E':
        base += [lin(m0=1.2, xp=1.12) - lin(S=1), lin(xp=1.72) - lin(S=1)]
    else:
        base += [lin(m0=0.98, xp=1.59998) - lin(S=1)]
    if nu == 4:
        base += [lin(xm=1) - lin(m0=2.1)]
    for j in range(nlet):
        base.append(-lin(l={j: 1}))
    T = lin(m0=0.6, const=1.1) if piece == 0 else lin(const=1.4)

    # index 0 is always h
    if conf == 'C1':
        weights = [1] * nu
        weak = [True] * nu
        partner = 1
        rest_from = 2
        lead = 2
    elif conf == 'C2':
        weights = [1, 2] + [1] * (nu - 1)
        weak = [True, False] + [True] * (nu - 1)
        partner = 1
        rest_from = 2
        lead = 2
    else:
        weights = [2] + [1] * nu
        weak = [False] + [True] * nu
        partner = None
        rest_from = 1
        lead = 1
    best = (-1e9, None, None)
    count = feas = 0
    for head in itertools.product(TYPES, repeat=lead):
        for rest in itertools.combinations_with_replacement(TYPES, nlet - lead):
            ty = head + rest
            cons = list(base)
            fs = lin()
            ok = True
            for j, (tp, t) in enumerate(ty):
                r = letter(j, tp, t, weak[j])
                if r is None:
                    ok = False
                    break
                c, up, u, f = r
                cons += c
                cons.append(lin(U=1) - up)
                fs = fs + weights[j] * f
                if j == 0:
                    uh = u
            if not ok:
                continue
            count += 1
            if partner is not None:
                cons.append(lin(l={0: 1}) - lin(l={partner: 1}))
            obj = lin(S=-1, U=1) - uh + fs + T
            A = np.array([c[:NV] for c in cons])
            b = np.array([-c[NV] for c in cons])
            sc = np.ones(NV)
            sc[OFF:] = 1e2
            res = linprog(-obj[:NV] * sc, A_ub=A * sc, b_ub=b, bounds=[(None, None)] * NV, method='highs')
            if res.status == 0:
                feas += 1
                val = -res.fun + obj[NV]
                if val > best[0]:
                    best = (val, ty, res.x * sc)
            elif res.status == 3:
                print('unbounded', ty)
    return best, count, feas


if __name__ == '__main__':
    from concurrent.futures import ProcessPoolExecutor
    jobs = [(nu, conf, Sname, piece) for nu in (4, 6) for conf in ('C1', 'C2', 'C3') for Sname in 'EV' for piece in (0, 1)]
    with ProcessPoolExecutor(8) as ex:
        res = list(ex.map(solve, *zip(*jobs)))
    worst = {}
    for (nu, conf, Sname, piece), (best, count, feas) in zip(jobs, res):
        v = best[0]
        xm, xp, m0 = best[2][:3]
        print("nu=%d %s S_%s piece %d: cells %5d feasible %5d  max(E+S_*)/x = %.6f  at m0/x=%.4f x'/x^-=%.4f types %s"
              % (nu, conf, Sname, piece, count, feas, v, m0, xp / xm, ' '.join(a + b for a, b in best[1])))
        worst[nu] = max(worst.get(nu, -9), v)
    for nu in worst:
        print("nu=%d: worst value %.6f ; Lemma 8.1 needs <= -0.03 (text: -0.05+0.0006)" % (nu, worst[nu]))
