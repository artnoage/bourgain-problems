"""Exact tests (rational arithmetic) of the combinatorial statements in Sections 0, 1, 5, 7 of the audited version of the note.
Groups: finite products of cyclic groups, elements = tuples. Everything is exhaustive or random with exact arithmetic."""
import itertools, random
from fractions import Fraction as Fr
from math import comb, floor

random.seed(12345)

class Grp:
    def __init__(s, mods): s.m = tuple(mods)          # modulus 0 stands for Z
    def add(s, a, b): return tuple((x+y) % m if m else x+y for x, y, m in zip(a, b, s.m))
    def neg(s, a): return tuple((-x) % m if m else -x for x, m in zip(a, s.m))
    def zero(s): return tuple(0 for _ in s.m)
    def rnd(s, R=3): return tuple(random.randrange(m) if m else random.randint(-R, R) for m in s.m)

def words(G, B):
    """dict n -> <n>"""
    res = {(): G.zero()}
    for b in B:
        new = {}
        for n, v in res.items():
            new[n+(0,)] = v
            new[n+(1,)] = G.add(v, b)
            new[n+(-1,)] = G.add(v, G.neg(b))
        res = new
    return res

def coeffs(G, B, rho):
    """Fourier coefficients of prod(1+rho Re b): dict chi -> sum (rho/2)^|n|"""
    c = {G.zero(): Fr(1)}
    h = rho/2
    for b in B:
        new = {}
        for chi, v in c.items():
            for g, w in ((chi, Fr(1)), (G.add(chi, b), h), (G.add(chi, G.neg(b)), h)):
                new[g] = new.get(g, 0) + v*w
        c = new
    return c

def W(G, B, rho): return coeffs(G, B, rho)[G.zero()]
def isQI(G, B): return W(G, B, Fr(1)) == 1

def wordset(G, B, r):
    return {v for n, v in words(G, B).items() if 1 <= sum(map(abs, n)) <= r}

groups = [Grp((2,)*5), Grp((3,)*4), Grp((4, 2, 2)), Grp((2, 3, 5)), Grp((6, 6)), Grp((0,)), Grp((0, 2)), Grp((0, 3))]

def test_01_02():
    cnt = 0
    for G in groups:
        for _ in range(60):
            B = [G.rnd() for _ in range(random.randint(1, 6))]
            rho = random.choice([Fr(1), Fr(1, 2), Fr(1, 3)])
            c = coeffs(G, B, rho); w = c[G.zero()]
            assert all(0 <= v <= w for v in c.values())            # (0.1)
            assert (w == 1) == isQI(G, B)
            for g in [G.zero(), B[0], G.neg(B[0]), G.rnd()]:       # (0.2) incl. gamma in B, gamma = 0
                w2 = W(G, B+[g], rho)
                assert w2 == w + rho/2*c.get(G.neg(g), 0) + rho/2*c.get(g, 0)
                assert w2 <= (1+rho)*w
                r = random.randint(1, 3)
                lhs = {G.add(g, v) for v in wordset(G, B, r)}
                assert lhs <= wordset(G, B+[g], r+1)
                cnt += 1
    print("(0.1),(0.2), translation inclusion: ok,", cnt, "cases")

def maximal_QI(G, A, start=()):
    """extend 'start' (QI) by elements of A greedily to a maximal B with start u B QI; returns B"""
    cur = list(start); B = []
    for a in A:
        if a in cur: continue
        if isQI(G, cur+[a]): cur.append(a); B.append(a)
    return B

def test_sec5():
    cnt = 0; nsum = 0
    for G in groups:
        for _ in range(40):
            A = list({G.rnd() for _ in range(random.randint(2, 9))}); random.shuffle(A)
            Ap = list({G.rnd() for _ in range(random.randint(2, 9))}); random.shuffle(Ap)
            M = maximal_QI(G, Ap)
            allw = set(words(G, M).values())
            assert set(Ap) <= allw and len(allw) <= 3**len(M) and len(Ap) <= 3**len(M)
            k = random.randint(0, min(3, len(M)))
            Bp = M[:k]
            rest = [a for a in A if a not in Bp]
            B = maximal_QI(G, rest, start=Bp)
            S = B+Bp
            allw = set(words(G, S).values())
            assert set(A) <= allw, (A, B, Bp)
            assert len(A) <= 3**(len(B)+len(Bp))
            # distinct sums
            sums = [G.add(b, bp) for b in B for bp in Bp]
            assert len(set(sums)) == len(sums)
            assert set(sums) <= wordset(G, S, 2) if S and sums else True
            nsum += len(sums); cnt += 1
    print("Section 5 (i): maximal QI sets, 3^|M| bound, distinct sums: ok,", cnt, "cases,", nsum, "sums")

def phi(t, q):
    if t <= q-1: return Fr(0)
    p = Fr(1)
    for i in range(q): p *= (t-i); p /= (i+1)
    return p

def test_kst():
    # convexity of phi_q (second differences on a fine rational grid) and the chain of inequalities in (ii)
    for q in range(1, 7):
        h = Fr(1, 7)
        for i in range(-14, 7*20):
            t = i*h
            assert phi(t-h, q) + phi(t+h, q) - 2*phi(t, q) >= 0
    for _ in range(4000):
        q = random.randint(1, 5)
        eta = Fr(random.randint(1, 20), 20)
        nA = random.randint(int(2*q/eta)+1, int(2*q/eta)+40)
        assert phi(eta*nA, q) >= (eta/2)**q*comb(nA, q)
    print("Section 5 (ii): convexity and lower bound for binomials: ok")

def test_order():
    # ordering by last letters: hypergraph with |{e subset B_k}| <= K|B_k| for all subsets -> at most rK with last letter b_k
    for _ in range(300):
        N = random.randint(2, 8); r = random.randint(1, 3)
        allE = [e for s in range(1, r+1) for e in itertools.combinations(range(N), s)]
        H = random.sample(allE, random.randint(1, min(len(allE), 3*N)))
        K = max(Fr(sum(1 for e in H if set(e) <= set(S)), len(S)) for s in range(1, N+1) for S in itertools.combinations(range(N), s))
        K = max(K, Fr(1))
        rem = set(range(N)); order = []
        while rem:
            inc = {v: sum(1 for e in H if set(e) <= rem and v in e) for v in rem}
            v = min(rem, key=lambda u: inc[u])
            assert inc[v] <= r*K
            order.append(v); rem.remove(v)
        order = order[::-1]; pos = {v: i for i, v in enumerate(order)}
        last = {}
        for e in H: last.setdefault(max(e, key=lambda u: pos[u]), []).append(e)
        L = floor(r*K)
        assert all(len(x) <= L for x in last.values())
    print("Section 7: ordering by last letters: ok")

test_01_02(); test_sec5(); test_kst(); test_order()
