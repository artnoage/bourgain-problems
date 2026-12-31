"""
Exact test of (2.1) for small sets.

f_chi = int conj(chi) prod_a (1 + theta Re(w_a a)) = sum_{n in {-1,0,1}^A, <n>=chi} (theta/2)^{|n|} w^n , w = eps*omega.
Hence, with t = theta/2,
  E sum_chi |f_chi^{>k}|^4 = sum_chi sum_{m in Z^A} ( sum_{n1+n2=m, <n1>=<n2>=chi, |n1|,|n2|>k} t^{|n1|+|n2|} )^2 ,
a polynomial in t with nonnegative INTEGER coefficients. The coefficients are computed exactly.
The right side is evaluated with mpmath (50 digits) by exact summation over the finite group.

Two right sides:
  RHS  (text)   = exp( F_A(3 e^2 th^2) + (9/4) e^4 th^4 |A| - 4k )
  RHS2 (audit)  = exp( (3/2) F_A(2 e^2 th^2) + (3/8) e^4 th^4 |A| - 4k )
Claim: LHS <= RHS2 <= RHS.
"""
import itertools, random, sys
from collections import defaultdict
from mpmath import mp, mpf, exp, log, cos, pi
mp.dps = 40

def words(A, mods):
    """yield (code tuple n, chi) for n in {-1,0,1}^A ; mods[i]=0 means the factor Z"""
    r = len(mods)
    for n in itertools.product((-1, 0, 1), repeat=len(A)):
        chi = []
        for i in range(r):
            v = sum(c * a[i] for c, a in zip(n, A) if c)
            if mods[i]:
                v %= mods[i]
            chi.append(v)
        yield n, tuple(chi)

def lhs_poly(A, mods, k):
    """dict degree -> integer coefficient of E sum |f^{>k}|^4 in t=theta/2"""
    groups = defaultdict(list)
    N = len(A)
    for n, chi in words(A, mods):
        L = sum(map(abs, n))
        if L > k:
            code = 0
            for c in n:
                code = code * 5 + (c + 1)
            groups[chi].append((code, L))
    total = defaultdict(int)
    for chi, lst in groups.items():
        sq = defaultdict(lambda: defaultdict(int))
        for c1, l1 in lst:
            for c2, l2 in lst:
                sq[c1 + c2][l1 + l2] += 1
        for m, poly in sq.items():
            it = list(poly.items())
            for d1, v1 in it:
                for d2, v2 in it:
                    total[d1 + d2] += v1 * v2
    return total

def F(A, mods, tau, M=2048):
    """log int exp(tau sum Re a). For a factor Z use the M-th roots of unity (M large: error below e^{-M..})"""
    rng = [range(m if m else M) for m in mods]
    s = mpf(0); cnt = 0
    dens = [m if m else M for m in mods]
    # exact cosines by table
    for x in itertools.product(*rng):
        S = mpf(0)
        for a in A:
            ph = sum(mpf(a[i] * x[i] % dens[i]) / dens[i] for i in range(len(mods)))
            S += cos(2 * pi * ph)
        s += exp(tau * S); cnt += 1
    return log(s / cnt)

def has_zero(A, mods):
    return any(all((v % m == 0) if m else v == 0 for v, m in zip(a, mods)) for a in A)

random.seed(1)
tests = []
def rnd(mods, N, B=6):
    while True:
        A = set()
        while len(A) < N:
            a = tuple(random.randrange(m) if m else random.randint(-B, B) for m in mods)
            if any(a):
                A.add(a)
        A = sorted(A)
        if not has_zero(A, mods):
            return A

# special sets: order 2, order 3, pairs a,-a, relations of all kinds
tests += [("F2^2 all nonzero", [(0,1),(1,0),(1,1)], (2,2)),
          ("F2^3 all nonzero", [t for t in itertools.product((0,1),repeat=3) if any(t)], (2,2,2)),
          ("F3 all nonzero (a,-a)", [(1,),(2,)], (3,)),
          ("F3^2: 5 elements", [(0,1),(0,2),(1,0),(1,1),(2,1)], (3,3)),
          ("Z4: 1,2,3", [(1,),(2,),(3,)], (4,)),
          ("Z6: 1..5", [(i,) for i in range(1,6)], (6,)),
          ("Z7: 1..6", [(i,) for i in range(1,7)], (7,)),
          ("Z: 1..6", [(i,) for i in range(1,7)], (0,)),
          ("Z: +-1,+-2,+-3", [(-3,),(-2,),(-1,),(1,),(2,),(3,)], (0,)),
          ("Z: 1,2,4,8,16", [(1,),(2,),(4,),(8,),(16,)], (0,)),
          ("Z2 x Z4", [(1,0),(0,1),(1,1),(0,2),(1,2),(0,3)], (2,4)),
          ("one element order 2", [(1,)], (2,)),
          ("one element order 3", [(1,)], (3,)),
          ("one element infinite order", [(1,)], (0,))]
for mods, Ns in [((2,2,2,2),(5,6)), ((3,3),(5,6)), ((4,2),(5,6)), ((12,),(5,6)), ((5,5),(6,)), ((0,),(5,6)), ((2,0),(5,))]:
    for N in Ns:
        for rep in range(2):
            A = rnd(mods, N)
            tests.append((f"random {mods} N={N}", A, mods))

worst = (mpf(0), None); worst2 = (mpf(0), None); worst12=(mpf(0),None)
nchecks = 0
for name, A, mods in tests:
    N = len(A)
    M = 256 if 0 in mods else 0
    Fcache = {}
    for th in ("0.05", "0.1", "0.15", "0.2", "0.2123"):
        theta = mpf(th)
        t1sq = 3 * exp(2) * theta**2           # theta_1^2
        assert t1sq < 1
        F1 = F(A, mods, t1sq, M=256)
        F2 = F(A, mods, 2 * exp(2) * theta**2, M=256)
        Fcache[th] = (F1, F2)
    for k in range(0, min(N, 5) + 1):
        poly = lhs_poly(A, mods, k)
        for th in Fcache:
            theta = mpf(th); t = theta / 2
            L = sum(mpf(c) * t**d for d, c in poly.items())
            F1, F2 = Fcache[th]
            R1 = exp(F1 + mpf(9)/4 * exp(4) * theta**4 * N - 4*k)
            R2 = exp(mpf(3)/2 * F2 + mpf(3)/8 * exp(4) * theta**4 * N - 4*k)
            nchecks += 1
            if L / R1 > worst[0]: worst = (L / R1, (name, th, k))
            if L / R2 > worst2[0]: worst2 = (L / R2, (name, th, k))
            if R2 / R1 > worst12[0]: worst12 = (R2 / R1, (name, th, k))
            if L > R1 or L > R2 or R2 > R1 * (1 + mpf(10)**(-30)):
                print("VIOLATION", name, A, th, k, L, R1, R2)
    print(name, "ok", flush=True)
print("checks", nchecks)
print("max LHS/RHS  =", mp.nstr(worst[0], 12), worst[1])
print("max LHS/RHS2 =", mp.nstr(worst2[0], 12), worst2[1])
print("max RHS2/RHS =", mp.nstr(worst12[0], 12), worst12[1])
