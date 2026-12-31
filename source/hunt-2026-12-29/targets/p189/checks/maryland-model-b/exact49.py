"""Exact test of (4.3), (4.7), (4.8), (4.9) in Section 4 (own code of the auditor).
Finite 'lattice' x=0..N-1 (D=1), a RATIONAL real orthogonal matrix phi[y][x] in place of the eigenfunctions,
rational energies E_y, rational weights W, truncation radius r, nonlinearity exponent p, order K.
All polynomials are elements of Q(i)[a_0..,abar_0..]; every identity is checked as an identity of polynomials.
"""
import sys, random, itertools
from fractions import Fraction
from sympy import ring, QQ_I, QQ, Matrix, Rational, eye, I

def cayley(N, rng, size=3):
    A = Matrix(N, N, lambda i, j: 0)
    for i in range(N):
        for j in range(i+1, N):
            v = Rational(rng.randint(-size, size), rng.randint(2, 7))/(1+abs(i-j))
            A[i, j] = v; A[j, i] = -v
    Q = (eye(N) - A)*(eye(N) + A).inv()
    assert (Q*Q.T - eye(N)).is_zero_matrix
    return Q

def run(N, p, K, r, seed, lam=Rational(3, 5), verbose=True):
    rng = random.Random(seed)
    phi = cayley(N, rng)          # phi[y,x] : mode y at site x
    E = [Rational(rng.randint(-10**6, 10**6), rng.randint(1, 10**3)) for _ in range(N)]
    W = [Rational(rng.randint(-20, 20), rng.randint(1, 5)) for _ in range(N)]
    names = [f"a{y}" for y in range(N)] + [f"b{y}" for y in range(N)]   # b = abar
    Rg, *gens = ring(names, QQ_I)
    a, b = gens[:N], gens[N:]
    c = lambda v: QQ_I.from_sympy(v)
    im = QQ_I.from_sympy(I)

    def star(F):        # exchange a and abar, coefficients unchanged
        G = Rg.zero
        d = {}
        for mon, co in F.items():
            d[mon[N:] + mon[:N]] = co
        return Rg.from_dict(d)
    def conj(F):        # complex conjugation: exchange and conjugate coefficients
        d = {}
        for mon, co in F.items():
            d[mon[N:] + mon[:N]] = QQ_I(co.x, -co.y)
        return Rg.from_dict(d)
    def norm(F):        # sum of |coefficients|; all coefficients are real or purely imaginary here
        s = Rational(0)
        for co in F.values():
            assert co.x == 0 or co.y == 0
            s += abs(Rational(co.x.numerator, co.x.denominator)) + abs(Rational(co.y.numerator, co.y.denominator))
        return s

    u = [sum((a[y]*c(phi[y, x]) for y in range(N)), Rg.zero) for x in range(N)]
    P = [sum((u[x]**(p+1)*conj(u[x])**p*c(phi[y, x]) for x in range(N)), Rg.zero) for y in range(N)]
    # flow:  i a' = E a + lam P  ->  a' = -i(E a + lam P)
    def flow(F):
        s = Rg.zero
        for y in range(N):
            da = F.diff(a[y]); db = F.diff(b[y])
            v = a[y]*c(E[y]) + P[y]*c(lam)
            if da: s += da*(v*(-im))
            if db: s += db*(conj(v)*im)
        return s
    # N_W and (4.3)
    NW = sum((a[y]*b[y]*c(W[y]) for y in range(N)), Rg.zero)
    dNW = flow(NW)
    def Im(F): return (F - conj(F))*c(-I/2)
    G = [sum((b[y]*c((W[y]-W[x])*phi[y, x]) for y in range(N)), Rg.zero) for x in range(N)]
    rhs43 = sum((u[x]**p*conj(u[x])**p*Im(G[x]*u[x]) for x in range(N)), Rg.zero)*c(2*lam)
    assert dNW == rhs43, "(4.3) fails"
    # truncation
    near = lambda x, y: abs(x-y) < r
    w = [sum((a[y]*c(phi[y, x]) for y in range(N) if near(x, y)), Rg.zero) for x in range(N)]
    Gb = [sum((b[y]*c((W[y]-W[x])*phi[y, x]) for y in range(N) if near(x, y)), Rg.zero) for x in range(N)]
    Pb = [sum((w[x]**(p+1)*conj(w[x])**p*c(phi[y, x]) for x in range(N) if near(x, y)), Rg.zero) for y in range(N)]
    J1 = [w[x]**p*conj(w[x])**p*Im(Gb[x]*w[x])*c(2*lam) for x in range(N)]
    J = sum(J1, Rg.zero)
    osc = [max(abs(W[y]-W[z]) for y in range(N) if near(x, y) for z in range(N) if near(x, z)) for x in range(N)]
    C2 = max([sum(abs(phi[y, x]) for y in range(N)) for x in range(N)] + [sum(abs(phi[y, x]) for x in range(N)) for y in range(N)])
    Usum = Rg.zero; JK1 = Rg.zero; Esum = Rg.zero
    nmon = 0
    for x in range(N):
        Jj = J1[x]
        assert norm(Jj) <= 2*abs(lam)*C2**(2*p+2)*osc[x], "bound of J_1"
        kappa_loc = None
        for j in range(1, K+1):
            qj = p*j+1
            # properties of J_j
            assert star(Jj) == -Jj, "antisymmetry"
            for mon in Jj:
                assert sum(mon[:N]) == qj and sum(mon[N:]) == qj, "bidegree"
                assert mon[:N] != mon[N:], "resonant monomial"
                for y in range(N):
                    if mon[y] or mon[N+y]: assert abs(y-x) < (2*j-1)*r, "support"
            d = {}; fmin = None
            for mon, co in Jj.items():
                k = [mon[y]-mon[N+y] for y in range(N)]
                f = sum(k[y]*E[y] for y in range(N))
                assert f != 0
                assert 0 < sum(abs(v) for v in k) <= 2*qj
                d[mon] = co*(-im)/c(f)
                fmin = abs(f) if fmin is None else min(fmin, abs(f))
            Uj = Rg.from_dict(d)
            nmon += len(Uj)
            assert star(Uj) == Uj, "U symmetric"
            if fmin is not None: assert norm(Uj) <= norm(Jj)/fmin
            Jn = Rg.zero; Ej = Rg.zero
            for y in range(N):
                da = Uj.diff(a[y]); db = Uj.diff(b[y])
                if da:
                    Jn += da*Pb[y]; Ej += da*(P[y]-Pb[y])
                if db:
                    Jn -= db*conj(Pb[y]); Ej -= db*conj(P[y]-Pb[y])
            Jn = Jn*(-im)*c(lam); Ej = Ej*(-im)*c(lam)
            assert norm(Jn) <= 2*qj*abs(lam)*C2**(2*p+2)*norm(Uj), "(4.8) second"
            assert flow(Uj) == -Jj + Jn + Ej, "one step identity"
            Usum += Uj; Esum += Ej
            Jj = Jn
        assert star(Jj) == -Jj
        JK1 += Jj
    lhs = flow(NW + Usum)
    rhs = JK1 + (dNW - J) + Esum
    assert lhs == rhs, "(4.9) fails"
    if verbose:
        print(f"N={N} p={p} K={K} r={r} seed={seed}: (4.3), antisymmetry, supports, degrees, (4.8), (4.9) exact OK; "
              f"{nmon} monomials in the U_j, {len(rhs)} monomials in (4.9), W={W}", flush=True)

if __name__ == "__main__":
    run(4, 1, 1, 2, 1)
    run(4, 1, 2, 2, 2)
    run(5, 1, 2, 2, 3)
    run(4, 1, 2, 3, 4)
    run(3, 1, 3, 2, 5)
    run(4, 2, 1, 2, 6)
    run(3, 2, 2, 2, 7)
