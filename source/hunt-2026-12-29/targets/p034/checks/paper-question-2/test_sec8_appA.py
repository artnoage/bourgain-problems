"""Section 8 (Lemma 8.1) and Appendix A (Rider's theorem).

Section 8, exact: the greedy set E is quasi-independent, E cap A_s generates <A_s>, and (8.2) with the
exact value of D = max |A'|/log|<A'>| over the initial segments (integer coefficients |c_a|).

Appendix A: an explicit functional J of the kind used in the proof. For a function d on T^A put
J(F) = int_W int_G F(w,x) d(w_a conj(a(x))) dx dw. J is tau_t-invariant, |J(F)| <= ||F||_* if
sup_w int_G |d(w conj a(x))| dx <= 1, and phi_chi(m) = d^(m) 1{sum m_a a = chi}. We take
d = Prod(1 + Re eta_a)/c_A, c_A = max_w int_G Prod(1 + Re(w_a conj a(x))) dx, so alpha = 1/(2 c_A), and
check for random b: (A.2), (A.3), the formula for l_b(a), the total variation of l_b on G (<= 1),
|l_b(a) - theta alpha^2 b_a| <= theta^2 and the final inequality. The sets contain a and -a, and
elements of order 2. Since the coefficients of c_A in w are nonnegative, the maximum c_A is at w = 1.
"""
import cmath
import itertools
import math
import random

import numpy as np

from abgroup import AbGroup


def section8(rng):
    bad = cases = 0
    for orders in [[2, 2, 2, 2], [4, 4], [8, 2], [9, 3], [12, 2], [6, 6], [3, 3, 3], [4, 2, 2], [36], [30]]:
        g = AbGroup(orders)
        N = g.exponent
        for _ in range(30):
            n = rng.randint(1, min(g.size - 1, 14))
            A = rng.sample(range(1, g.size), n)
            c = sorted((rng.choice([1, 1, 2, 3, 5, 8, 100]) for _ in range(n)), reverse=True)
            E, sub = [], frozenset({0})
            for i, a in enumerate(A):
                if a not in sub:
                    E.append(i)
                    sub = g.join(sub, a)
            D = max(k / math.log(len(g.span(A[:k]))) for k in range(1, n + 1))
            ok = sum(c[i] for i in E) >= sum(c) / (D * math.log(N)) - 1e-9
            for k in range(1, n + 1):
                ok &= g.span(A[i] for i in E if i < k) == g.span(A[:k])
            if len(E) <= 7:
                for ns in itertools.product((-1, 0, 1), repeat=len(E)):
                    if any(ns):
                        x = 0
                        for s, i in zip(ns, E):
                            if s:
                                x = g.add_table[x][A[i] if s == 1 else g.neg[A[i]]]
                        ok &= x != 0
            cases += 1
            bad += not ok
    print(f"Section 8: greedy set, (8.2), quasi-independence: {cases} cases, failures: {bad}")


def appendix(rng):
    nprng = np.random.default_rng(3)
    bad = cases = 0
    worst_tv, worst_err, sets_with_neg, sets_with_two = 0.0, 0.0, 0, 0
    for orders in [[5], [8], [12], [4, 2], [2, 2, 2], [6, 2], [9], [7], [3, 3], [16], [15]]:
        g = AbGroup(orders)
        chars = np.array([[cmath.exp(1j * g.char_value(a, x)) for x in range(g.size)] for a in range(g.size)])
        for _ in range(12):
            n = rng.randint(1, min(7, g.size - 1))
            A = rng.sample(range(1, g.size), n)
            if rng.random() < 0.6 and g.neg[A[0]] not in A and n < 7:
                A.append(g.neg[A[0]])
            n = len(A)
            sets_with_neg += any(g.neg[a] in A and g.neg[a] != a for a in A)
            sets_with_two += any(g.neg[a] == a for a in A)
            prod = np.ones(g.size)
            for a in A:
                prod = prod * (1 + chars[a].real)
            cA = prod.mean()
            alpha = 1 / (2 * cA)
            theta = alpha ** 2 / 2
            ms = list(itertools.product((-1, 0, 1), repeat=n))
            target = []
            for m in ms:
                x = 0
                for s, a in zip(m, A):
                    if s:
                        x = g.add_table[x][a if s == 1 else g.neg[a]]
                target.append(x)
            size = np.array([sum(map(abs, m)) for m in ms])
            sig = np.array([sum(m) for m in ms])
            dhat = 2.0 ** (-size) / cA
            # (A.2): sum over m of |phi_chi(m)|^2 <= 1
            sq = np.zeros(g.size)
            np.add.at(sq, target, dhat ** 2)
            ok = bool((sq <= 1 + 1e-12).all())
            for _ in range(4):
                b = np.exp(2j * np.pi * nprng.random(n))
                bm = np.array([np.prod([bb ** s for bb, s in zip(b, m)]) for m in ms])
                k = 0.5 * theta ** size * bm * (1 - 1j * (1j ** (sig % 4)))
                for i in range(n):
                    e = tuple(int(t == i) for t in range(n))
                    ok &= abs(k[ms.index(e)] - theta * b[i]) < 1e-12
                    ok &= abs(k[ms.index(tuple(-t for t in e))]) < 1e-12
                ok &= bool((np.abs(k[size >= 2]) <= theta ** 2 + 1e-15).all())
                l = np.zeros(g.size, dtype=complex)  # l[chi] = l_b(chi)
                np.add.at(l, target, k * dhat ** 2)
                tv = np.abs(l @ chars.conj()).mean()  # total variation of the measure on G
                worst_tv = max(worst_tv, tv)
                ok &= tv <= 1 + 1e-12
                err = max(abs(l[a] - theta * alpha ** 2 * b[i]) for i, a in enumerate(A))
                worst_err = max(worst_err, err / theta ** 2)
                ok &= err <= theta ** 2 + 1e-15
                c = np.conj(b) * nprng.random(n)
                p = c @ chars[A]
                ok &= np.abs(p).max() >= alpha ** 4 / 4 * np.abs(c).sum() - 1e-12
            cases += 1
            bad += not ok
    print(f"Appendix A: {cases} sets ({sets_with_neg} contain a and -a, {sets_with_two} an element of order 2), failures: {bad}, "
          f"largest total variation {worst_tv:.4f}, largest error/theta^2 {worst_err:.4f}")
    # ||K_b||_1 <= 1 by Monte Carlo for theta = 1/2 (extreme case)
    worst = 0
    for n in (1, 2, 4, 8):
        w = np.exp(2j * np.pi * nprng.random((200000, n)))
        R = np.prod(1 + w.real, axis=1)
        Ri = np.prod(1 + (1j * w).real, axis=1)
        worst = max(worst, np.abs(0.5 * (R - 1j * Ri)).mean())
    print(f"||K_b||_1 for theta = 1/2 (Monte Carlo), largest value: {worst:.4f}")


if __name__ == "__main__":
    r = random.Random(42)
    section8(r)
    appendix(r)
