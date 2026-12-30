"""Exact check (Gaussian rationals) of the algebra of Section 1:
  1.1  K_alpha, support, the three examples, S_alpha^2 = 1, conj, multiplication by invariant functions
  1.3  2Re(conj(u) B) = 2Re(res(A) e(k theta)), two inequalities (squared form not needed: checked in floats)
  1.4  formula (1.2) for |B|^2 as a trigonometric polynomial in theta
  L1.1 correction of a harmonic
  1.5  clusters (P), (C), (T): res and energies, with NON-resonant phases as well
Phases are taken as exp(i psi) = ((1-t^2) + 2 i t)/(1+t^2) with t rational, so everything is in Q(i).
"""
from fractions import Fraction as Fr
import random, itertools
random.seed(12345)

class G:                       # Gaussian rational
    __slots__ = ("x", "y")
    def __init__(s, x, y=0): s.x = Fr(x); s.y = Fr(y)
    def __add__(a, b): b = g(b); return G(a.x + b.x, a.y + b.y)
    __radd__ = __add__
    def __neg__(a): return G(-a.x, -a.y)
    def __sub__(a, b): b = g(b); return G(a.x - b.x, a.y - b.y)
    def __rsub__(a, b): return g(b) - a
    def __mul__(a, b): b = g(b); return G(a.x * b.x - a.y * b.y, a.x * b.y + a.y * b.x)
    __rmul__ = __mul__
    def conj(a): return G(a.x, -a.y)
    def n2(a): return a.x * a.x + a.y * a.y
    def inv(a): d = a.n2(); return G(a.x / d, -a.y / d)
    def __truediv__(a, b): return a * g(b).inv()
    def __eq__(a, b): b = g(b); return a.x == b.x and a.y == b.y
    def __repr__(a): return f"({a.x}+{a.y}i)"
def g(z): return z if isinstance(z, G) else G(z)
I = G(0, 1)

def rnd(): return Fr(random.randint(-30, 30), random.randint(1, 17))
def rndG(): return G(rnd(), rnd())
def unit():
    t = Fr(random.randint(-60, 60), random.randint(1, 23))
    return G((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t))
def dot(a, b): return bin(a & b).count("1") & 1
def Salpha(alpha, F, q):
    N = 1 << q
    K = [sum(Fr(alpha[c] * (-1) ** dot(a, c)) for c in range(N)) / N for a in range(N)]
    return [sum((K[a] * F[p ^ a] for a in range(N) if K[a] != 0), G(0)) for p in range(N)], K

q = 4; N = 1 << q
ok = True
def chk(c, name):
    global ok
    if not c: ok = False; print("FAILED", name)

# ---- 1.1
for trial in range(20):
    s = random.randint(1, N - 1)
    F = [rndG() for _ in range(N)]
    al = [-(-1) ** dot(s, c) for c in range(N)]
    SF, K = Salpha(al, F, q)
    chk(all(SF[p] == -F[p ^ s] for p in range(N)), "example 1"); chk(al[0] == -1, "alpha(0)")
    a, b = random.sample(range(1, N), 2)
    Gam = [0, a, b, a ^ b]
    # characters chi of H; non-trivial character chi0 of Gamma given by (chi0(a), chi0(b))
    for ca, cb in [(1, 0), (0, 1), (1, 1)]:
        chi0 = {0: 1, a: (-1) ** ca, b: (-1) ** cb, a ^ b: (-1) ** (ca + cb)}
        al = [1 if all((-1) ** dot(gm, c) == chi0[gm] for gm in Gam) else -1 for c in range(N)]
        SF, K = Salpha(al, F, q)
        chk(al[0] == -1, "alpha(0) ex 2")
        chk(all(K[x] == 0 for x in range(N) if x not in Gam), "support ex 2")
        chk(all(SF[p] == -F[p] + Fr(1, 2) * sum((chi0[gm] * F[p ^ gm] for gm in Gam), G(0)) for p in range(N)), "example 2")
        SSF, _ = Salpha(al, SF, q); chk(all(SSF[p] == F[p] for p in range(N)), "S^2 = 1")
        cSF, _ = Salpha(al, [z.conj() for z in F], q); chk(all(cSF[p] == SF[p].conj() for p in range(N)), "conj")
    al = [-1 if all(dot(gm, c) == 0 for gm in Gam) else 1 for c in range(N)]
    SF, K = Salpha(al, F, q)
    chk(al[0] == -1, "alpha(0) ex 3")
    chk(all(SF[p] == F[p] - Fr(1, 2) * sum((F[p ^ gm] for gm in Gam), G(0)) for p in range(N)), "example 3")
print("1.1 examples:", ok)

# ---- 1.3 / 1.4 : trigonometric polynomials in theta stored as dict freq -> coefficient, at every site p
def polymul(P, Q):
    R = {}
    for m, x in P.items():
        for n, y in Q.items(): R[m + n] = R.get(m + n, G(0)) + x * y
    return R
def polyconj(P): return {-m: x.conj() for m, x in P.items()}
def polyadd(*Ps):
    R = {}
    for P in Ps:
        for m, x in P.items(): R[m] = R.get(m, G(0)) + x
    return R
def eqpoly(P, Q): return all(P.get(m, G(0)) == Q.get(m, G(0)) for m in set(P) | set(Q))
def twoRe(P): return polyadd(P, polyconj(P))

for trial in range(6):
    nI = 3
    As, Bs, ks = [], [], []
    for it in range(1, nI + 1):
        al = [-1] + [random.choice([1, -1]) for _ in range(N - 1)]
        A = [rndG() for _ in range(N)]
        SA, _ = Salpha(al, A, q)
        As.append(A); Bs.append([z.conj() for z in SA]); ks.append(5 ** it)
        u = [unit() for _ in range(N)]
        for p in range(N):
            res = u[p].conj() * A[p] + u[p] * SA[p]
            lhs = twoRe({5 ** it: u[p].conj() * A[p], -5 ** it: u[p].conj() * SA[p].conj()})
            chk(eqpoly(lhs, twoRe({5 ** it: res})), "(1.1)")
    for p in range(N):
        B = {}
        for A, Ah, k in zip(As, Bs, ks): B[k] = A[p]; B[-k] = Ah[p]
        lhs = polymul(B, polyconj(B))
        R = {0: g(sum(A[p].n2() + Ah[p].n2() for A, Ah in zip(As, Bs)))}
        for i in range(nI):
            R = polyadd(R, twoRe({2 * ks[i]: As[i][p] * Bs[i][p].conj()}))
            for j in range(i):
                R = polyadd(R, twoRe({ks[i] - ks[j]: As[i][p] * As[j][p].conj() + Bs[i][p].conj() * Bs[j][p]}))
                R = polyadd(R, twoRe({ks[i] + ks[j]: As[i][p] * Bs[j][p].conj() + Bs[i][p].conj() * As[j][p]}))
        chk(eqpoly(lhs, R), "(1.2)")
print("1.3, 1.4:", ok)
# distinctness of k_i, 2k_i, k_i +- k_j
ks = [5 ** i for i in range(1, 60)]
al = ks + [2 * k for k in ks] + [ks[i] - ks[j] for i in range(len(ks)) for j in range(i)] + [ks[i] + ks[j] for i in range(len(ks)) for j in range(i)]
chk(len(al) == len(set(al)) and min(al) > 0, "distinct frequencies"); print("distinct frequencies (59 waves):", len(al) == len(set(al)))

# ---- Lemma 1.1
for trial in range(20):
    s = random.randint(1, N - 1)
    u = [unit() for _ in range(N)]
    R = [rndG() if random.random() < .6 else G(0) for _ in range(N)]
    D = []
    for p in range(N):
        w = u[p] * u[p ^ s]; sig = w - w.conj()
        if sig == 0: R[p] = G(0); R[p ^ s] = G(0)
    for p in range(N):
        w = u[p] * u[p ^ s]; sig = w - w.conj()
        D.append(G(0) if (R[p] == 0 and R[p ^ s] == 0) else (R[p] * u[p ^ s].conj() + u[p] * R[p ^ s]) / sig)
    al = [-(-1) ** dot(s, c) for c in range(N)]
    SD, _ = Salpha(al, D, q)
    chk(all(u[p].conj() * D[p] + u[p] * SD[p] == -R[p] for p in range(N)), "Lemma 1.1")
print("Lemma 1.1:", ok)

# ---- 1.5 clusters
for trial in range(60):
    u = [unit() for _ in range(N)]
    def cot(z): return z.x / z.y
    def tan(z): return z.y / z.x
    # pair
    a, b = random.sample(range(N), 2)
    A = [G(0)] * N; A[a] = u[a]; A[b] = u[a].conj()
    al = [-(-1) ** dot(a ^ b, c) for c in range(N)]
    SA, _ = Salpha(al, A, q)
    res = [u[p].conj() * A[p] + u[p] * SA[p] for p in range(N)]
    w = u[a] * u[b]
    chk(res[a] == 0 and res[b] == w.conj() - w and all(res[p] == 0 for p in range(N) if p not in (a, b)), "pair")
    chk(all(SA[p] == 0 for p in range(N) if p not in (a, b)), "pair support")
    # 4-clusters
    while True:
        a1, a2, a3 = random.sample(range(N), 3); a4 = a1 ^ a2 ^ a3
        S = [a1, a2, a3, a4]
        if len(set(S)) == 4 and all(u[x].x != 0 and u[x].y != 0 for x in S): break
    Gam = [a1 ^ x for x in S]
    chk(set(Gam) == {x ^ y for x in Gam for y in Gam}, "Gamma group")
    e, f = Gam[1], Gam[2]
    for ca, cb in [(1, 0), (0, 1), (1, 1)]:
        chi0 = {0: 1, e: (-1) ** ca, f: (-1) ** cb, e ^ f: (-1) ** (ca + cb)}
        al = [1 if all((-1) ** dot(gm, c) == chi0[gm] for gm in Gam) else -1 for c in range(N)]
        A = [G(0)] * N
        for x in S: A[x] = I * chi0[a1 ^ x] * G(cot(u[x]), 1)
        SA, _ = Salpha(al, A, q)
        kap = sum(cot(u[x]) for x in S) / 4
        res = [u[p].conj() * A[p] + u[p] * SA[p] for p in range(N)]
        chk(all(res[x] == 2 * I * chi0[a1 ^ x] * u[x] * kap for x in S), "cot res")
        chk(all(res[p] == 0 and SA[p] == 0 for p in range(N) if p not in S), "cot support")
        chk(all(A[x].n2() == 1 + cot(u[x]) ** 2 for x in S), "cot energy")
    al = [-1 if all(dot(gm, c) == 0 for gm in Gam) else 1 for c in range(N)]
    A = [G(0)] * N
    for x in S: A[x] = G(1, tan(u[x]))
    SA, _ = Salpha(al, A, q)
    kap = sum(tan(u[x]) for x in S) / 4
    res = [u[p].conj() * A[p] + u[p] * SA[p] for p in range(N)]
    chk(all(res[x] == -2 * I * u[x] * kap for x in S), "tan res")
    chk(all(res[p] == 0 and SA[p] == 0 for p in range(N) if p not in S), "tan support")
    chk(all(A[x].n2() == 1 + tan(u[x]) ** 2 for x in S), "tan energy")
print("1.5 clusters:", ok)
print("ALL EXACT CHECKS PASSED" if ok else "SOME CHECK FAILED")
