"""Step 5 of NOTE-SETS-OF-SMALL-DOUBLING.md in exact arithmetic (Gaussian rationals).

G = Z_4 (cyclic) or Z_4 x Z_2.  Letters X = {0,..,k-1}.  Kernels T_w are trigonometric polynomials of degree 1 in each w_x,
with Gaussian rational coefficients, T_w >= 0, sum_g T_w(g) = 1.  All integrands have degree at most 2 in every variable, so
integrals over the torus are equal to averages over the 4th roots of unity: every number below is exact.

Checked for every instance:
 (1) T_w >= 0, total mass 1, and a(chi,n) computed from its definition = the coefficient that was put in;
 (2) sum_n |a(chi,n)|^2 <= 1                                                                    (3.2)
 (3) nu^t computed from its definition as the law of y+s-s' is a probability vector
 (4) nu^t^(chi) = sum_n |a(chi,n)|^2 N^t^(chi,n)  for all chi                                      (3.8)
 (5) N^t^(chi,n) computed from the definition = 4^{-|n|} t^n int conj(chi) prod Psi_x^{(n_x)}, 0 for n not in {-1,0,1}^{X'}  (3.6)
 (6) max_{chi != 0} |nu^t^(chi)| <= max_{(chi,n) != 0} |N^t^(chi,n)|
 (7) second derivation: nu^t(g) = |G|^{-1} h(g,1), h = N^t * rho on G x T^X, rho^ = |a|^2
 (8) average over t of t_x * int b dnu^t = |a(b,e_x)|^2/4 * int b conj(Psi_x)  for all b and x in X'   (Step 6)
Psi_x are arbitrary functions with |Psi_x| <= 1 (the identities do not use the special form psi(S_x)).
"""
import itertools, random, sys
from fractions import Fraction as Fr

class C:
    __slots__ = ("re", "im")
    def __init__(s, re=0, im=0):
        s.re = Fr(re); s.im = Fr(im)
    def __add__(s, o):
        o = o if isinstance(o, C) else C(o)
        return C(s.re + o.re, s.im + o.im)
    __radd__ = __add__
    def __neg__(s): return C(-s.re, -s.im)
    def __sub__(s, o):
        o = o if isinstance(o, C) else C(o)
        return C(s.re - o.re, s.im - o.im)
    def __mul__(s, o):
        o = o if isinstance(o, C) else C(o)
        return C(s.re * o.re - s.im * o.im, s.re * o.im + s.im * o.re)
    __rmul__ = __mul__
    def conj(s): return C(s.re, -s.im)
    def abs2(s): return s.re * s.re + s.im * s.im
    def __eq__(s, o):
        o = o if isinstance(o, C) else C(o)
        return s.re == o.re and s.im == o.im
    def __repr__(s): return f"({s.re}+{s.im}i)"

I4 = [C(1), C(0, 1), C(-1), C(0, -1)]          # powers of i

def upow(e, n):                                 # (i^e)^n
    return I4[(e * n) % 4]

def rand_disc(rng, scale):
    """random Gaussian rational with |re|+|im| <= scale"""
    a = Fr(rng.randint(-6, 6), 12); b = Fr(rng.randint(-6, 6), 12)
    return C(a * scale, b * scale), (abs(a) + abs(b)) * scale

def run(orders, k, kprime, rng, dense):
    G = list(itertools.product(*[range(o) for o in orders]))
    nG = len(G)
    def chi_val(c, g):                          # character c at g; orders divide 4
        e = sum(ci * gi * (4 // o) for ci, gi, o in zip(c, g, orders))
        return I4[e % 4]
    sub = lambda a, b: tuple((x - y) % o for x, y, o in zip(a, b, orders))
    neg = lambda a: tuple((-x) % o for x, o in zip(a, orders))
    zero = tuple(0 for _ in orders)
    Z = list(itertools.product([-1, 0, 1], repeat=k))
    # coefficients a(chi,n), a(-chi,-n) = conj a(chi,n), total l1 norm of the nonconstant part <= 1
    a = {}
    pairs = [(c, n) for c in G for n in Z if c != zero]
    rng.shuffle(pairs)
    pairs = pairs[:dense]
    raw = {}
    tot = Fr(0)
    for (c, n) in pairs:
        mc, mn = neg(c), tuple(-x for x in n)
        if (c, n) in raw: continue
        z, m = rand_disc(rng, 1)
        if (mc, mn) == (c, n):
            z = C(z.re, 0); m = abs(z.re)
            raw[(c, n)] = z; tot += m
        else:
            raw[(c, n)] = z; raw[(mc, mn)] = z.conj(); tot += 2 * m
    if tot == 0: tot = Fr(1)
    for key, z in raw.items():
        a[key] = z * C(1 / tot)
    a[(zero, tuple([0] * k))] = C(1)
    grid = list(itertools.product(range(4), repeat=k))
    def mono(w, n):                             # w^n, w given by exponents of i
        return I4[sum(wi * ni for wi, ni in zip(w, n)) % 4]
    # T_w(g) = |G|^{-1} sum a(chi,n) w^{-n} chi(g)
    T = {}
    for w in grid:
        for g in G:
            v = C(0)
            for (c, n), z in a.items():
                v = v + z * mono(w, tuple(-x for x in n)) * chi_val(c, g)
            v = v * C(Fr(1, nG))
            assert v.im == 0 and v.re >= 0
            T[w, g] = v.re
        assert sum(T[w, g] for g in G) == 1
    # (1): a(chi,n) = int w^n T_w^(chi) dw
    That = {(w, c): sum((C(T[w, g]) * chi_val(c, g).conj() for g in G), C(0)) for w in grid for c in G}
    acomp = {}
    for c in G:
        for n in Z:
            acomp[c, n] = sum((mono(w, n) * That[w, c] for w in grid), C(0)) * C(Fr(1, len(grid)))
            assert acomp[c, n] == a.get((c, n), C(0))
    # (2)
    for c in G:
        assert sum(acomp[c, n].abs2() for n in Z) <= 1
    # Psi_x, |Psi_x| <= 1
    Xp = list(range(kprime))
    unit = [C(Fr(3, 5), Fr(4, 5)), C(Fr(-4, 5), Fr(3, 5)), C(Fr(5, 13), Fr(-12, 13)), C(1), C(0, 1), C(0, -1), C(-1), C(Fr(-8, 17), Fr(-15, 17))]
    Psi = {(x, y): rng.choice(unit) * C(Fr(rng.randint(0, 6), 6)) for x in Xp for y in G}
    half = Fr(1, 2)
    def N(t, y, w):
        p = Fr(1)
        for x in Xp:
            p *= 1 + half * (I4[(t[x] + w[x]) % 4] * Psi[x, y]).re
        return p
    # autocorrelation kernel R_w(r) = int sum_{s-s'=r} T_{wW}(s) T_W(s') dW
    R = {}
    for w in grid:
        acc = {r: Fr(0) for r in G}
        for W in grid:
            wW = tuple((p + q) % 4 for p, q in zip(w, W))
            for s in G:
                for sp in G:
                    acc[sub(s, sp)] += T[wW, s] * T[W, sp]
        for r in G:
            R[w, r] = acc[r] / len(grid)
    avg = {}
    tgrid = list(itertools.product(range(4), repeat=kprime))
    maxratio = Fr(0)
    tests = tgrid
    for t in tests:
        Nt = {(y, w): N(t, y, w) for y in G for w in grid}
        assert min(Nt.values()) >= 0
        # (5)
        Nhat = {}
        for c in G:
            for n in Z:
                v = sum((chi_val(c, y).conj() * mono(w, tuple(-q for q in n)) * C(Nt[y, w]) for y in G for w in grid), C(0)) \
                    * C(Fr(1, nG * len(grid)))
                if any(n[x] != 0 for x in range(kprime, k)):
                    assert v == 0
                else:
                    z = C(0)
                    for y in G:
                        q = chi_val(c, y).conj()
                        for x in Xp:
                            if n[x] == 1: q = q * Psi[x, y]
                            elif n[x] == -1: q = q * Psi[x, y].conj()
                        z = z + q
                    z = z * C(Fr(1, nG * 4 ** sum(map(abs, n)))) * I4[sum(t[x] * n[x] for x in Xp) % 4]
                    assert v == z
                Nhat[c, n] = v
        assert Nhat[zero, tuple([0] * k)] == 1
        for c in G:
            if c != zero: assert Nhat[c, tuple([0] * k)] == 0
        # (3) nu^t from the definition
        nu = {g: Fr(0) for g in G}
        for y in G:
            for w in grid:
                for r in G:
                    g = tuple((p + q) % o for p, q, o in zip(y, r, orders))
                    nu[g] += Nt[y, w] * R[w, r]
        for g in G:
            nu[g] = nu[g] / (nG * len(grid))
            assert nu[g] >= 0
        assert sum(nu.values()) == 1
        # (4)
        nuhat = {}
        for c in G:
            lhs = sum((C(nu[g]) * chi_val(c, g).conj() for g in G), C(0))
            rhs = sum((C(acomp[c, n].abs2()) * Nhat[c, n] for n in Z), C(0))
            assert lhs == rhs, (c, lhs, rhs)
            nuhat[c] = lhs
        # (6)
        d2 = max(Nhat[c, n].abs2() for c in G for n in Z if (c, n) != (zero, tuple([0] * k)))
        e2 = max(nuhat[c].abs2() for c in G if c != zero)
        assert e2 <= d2
        if d2 > 0: maxratio = max(maxratio, e2 / d2)
        # (7) h(g,1) = int N^t(g-r, omega^{-1}) d rho(r,omega), rho = law of (s-s', w'/w), (s,w),(s',w') independent with law tau
        if t == tests[0] or t == tests[-1]:
            for g in G:
                h = Fr(0)
                for w1 in grid:
                    for w2 in grid:
                        om_inv = tuple((p - q) % 4 for p, q in zip(w1, w2))
                        for s in G:
                            for sp in G:
                                if T[w1, s] == 0 or T[w2, sp] == 0: continue
                                h += T[w1, s] * T[w2, sp] * Nt[sub(g, sub(s, sp)), om_inv]
                h /= len(grid) ** 2
                assert h / nG == nu[g]
        for c in G:
            for x in Xp:
                avg[c, x] = avg.get((c, x), C(0)) + I4[t[x]] * nuhat[neg(c)]
    # (8)
    for b in G:
        for x in Xp:
            ex = tuple(1 if j == x else 0 for j in range(k))
            lhs = avg[b, x] * C(Fr(1, len(tgrid)))
            integral = sum((chi_val(b, y) * Psi[x, y].conj() for y in G), C(0)) * C(Fr(1, nG))
            rhs = C(acomp[b, ex].abs2() / 4) * integral
            assert lhs == rhs
    return maxratio

if __name__ == "__main__":
    rng = random.Random(20261231)
    cnt = 0
    for orders, k, kp, dense, reps in [((4,), 1, 1, 9, 12), ((4,), 2, 2, 12, 5), ((4,), 2, 1, 20, 5), ((4, 2), 1, 1, 14, 8), ((2, 2), 2, 2, 14, 4)]:
        best = Fr(0)
        for _ in range(reps):
            best = max(best, run(orders, k, kp, rng, dense)); cnt += 1
        print("G =", "x".join(f"Z_{o}" for o in orders), " letters", k, " |X'|", kp, " instances", reps,
              " max |nu^|^2/max|N^|^2 =", float(best), flush=True)
    print("instances:", cnt, "- all identities hold exactly")
