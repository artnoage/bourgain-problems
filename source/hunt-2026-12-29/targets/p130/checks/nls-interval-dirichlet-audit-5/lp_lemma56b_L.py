"""Linear programming check of Lemma 5.6(b) of NOTE-NLS-DIRICHLET-WITHOUT-PARAMETERS.audited.md (the terms P_0 in the system S_n, e = emptyset).

x = m_n = 1 (scale free).  A term of P_0 has at least six letters; nu = |kappa| >= 4 of them are weak
(a_j < 2^{-0.99 xm}), the others only satisfy a_j <= A = 2^{-0.99 m0}.  Size of a letter of mode j in S_n: a_j^{1/2} if j is
close at n, u_n(j)^{1/2} if j is far at n.  We maximise
      E = sum of log2(sizes) - log2 u_{n,h} + S_*(x) + 0.03 x  ,    h = mode of minimal unit
over all types, modes and actions; Lemma 5.6(b) needs E <= 0.
Momentum: the largest of the modes of the k-letters occurs twice (up to a factor r).
Configurations for (h, partner): kappa/kappa, kappa/extra, extra/kappa, extra/extra.   For |kappa| = 4: xm <= 2.1 m0.
"""
import itertools
import numpy as np
from scipy.optimize import linprog

qM = 1e-7
g = 1e-4
mu = 1e-3
bnd = 1.01 + g
cu = 1.01 + 2 * g
iXM, iM0, OFF = 0, 1, 2


def solve(nu, extra, pair, piece, m0max=None, x_over_m0=None):
    n = nu + extra
    NV = OFF + 2 * n                     # l_j = M log2|j| and al_j = log2 a_j (free apart from a_j = A j^-M)

    def lin(const=0.0, l=None, a=None, **kw):
        v = np.zeros(NV + 1)
        v[NV] = const
        for k, c in kw.items():
            v[{'xm': iXM, 'm0': iM0}[k]] += c
        for j, c in (l or {}).items():
            v[OFF + j] += c
        return v

    weak = [True] * nu + [False] * extra
    TYPES = 'cqf'
    base = [lin(xm=1) - lin(const=1 / (1 + mu)), lin(const=1 / (1 + mu)) - lin(xm=1), lin(m0=1) - lin(xm=1), lin(m0=-1)]
    if nu == 4:
        base += [lin(xm=1) - lin(m0=2.1)]
    if x_over_m0:
        base += [lin(m0=x_over_m0) - lin(const=1), lin(const=1) - lin(m0=x_over_m0)]
    T = lin(m0=0.6, const=1.13) if piece == 0 else lin(const=1.43)
    best = (-1e9, None, None)
    for ty in itertools.product(TYPES, repeat=n):
        # symmetric letters: keep sorted order inside the blocks that are not singled out
        singled = set(pair)
        k_rest = [ty[j] for j in range(nu) if j not in singled]
        e_rest = [ty[j] for j in range(nu, n) if j not in singled]
        if k_rest != sorted(k_rest) or e_rest != sorted(e_rest):
            continue
        cons = list(base)
        fs = lin()
        for j, t in enumerate(ty):
            a = lin(m0=-0.99, l={j: -1})
            cons.append(-lin(l={j: 1}))
            cons.append(lin(l={j: 1}) - lin(const=3 / qM))
            if weak[j]:
                cons.append(a - lin(xm=-0.99))
            thr = lin(const=-bnd, l={j: -qM})
            if t == 'c':
                cons.append(thr - a)
                u, b = lin(const=-cu, l={j: -qM}), a
            else:
                cons.append(a - thr)
                if t == 'q':
                    u = lin(const=-1.01, l={j: -qM})
                    cons.append(lin(const=-1.6) - u)
                else:
                    u = lin(const=-1.6)
                    cons.append(lin(const=-1.01, l={j: -qM}) - u)
                b = u
            fs = fs + 0.5 * b
            if j == pair[0]:
                uh = u
        if pair[0] != pair[1]:
            cons.append(lin(l={pair[0]: 1}) - lin(l={pair[1]: 1}))
        obj = fs - uh + T
        A = np.array([c[:NV] for c in cons])
        b = np.array([-c[NV] for c in cons])
        sc = np.ones(NV)
        sc[OFF:] = 1e2
        res = linprog(-obj[:NV] * sc, A_ub=A * sc, b_ub=b, bounds=[(None, None)] * NV, method='highs')
        if res.status == 0:
            val = -res.fun + obj[NV]
            if val > best[0]:
                best = (val, ty, res.x * sc)
    return best


if __name__ == '__main__':
    for nu, extra in ((4, 2), (6, 0)):
        pairs = [(0, 1)] + ([(0, nu), (nu, 0), (nu, nu + 1)] if extra else [])
        for pair in pairs:
            for piece in (0, 1):
                b = solve(nu, extra, pair, piece)
                print("|kappa|=%d extra=%d (h,partner)=%s piece %d: max E/x = %.6f at x/m0 = %.4f types %s"
                      % (nu, extra, pair, piece, b[0], 1 / b[2][1] if b[2][1] > 1e-9 else float('inf'), ''.join(b[1])))
    print("E/m0 for |kappa|=4 as a function of x/m0 (without the restriction xm <= 2.1 m0 the sign changes at 2.1166):")
    for y in (1.001, 1.5, 2.0, 2.05, 2.1, 2.1021):
        v = max(solve(4, 2, p, pc, x_over_m0=y)[0] for p in [(0, 1), (0, 4), (4, 0), (4, 5)] for pc in (0, 1))
        print("   x/m0 = %.4f : max E = %.5f m0" % (y, v * y))
