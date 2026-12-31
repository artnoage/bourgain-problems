"""Exact tests of combinatorial facts used in Sections 6, 7 (integers and finite groups).

q(A) = size of a largest quasi-independent subset (coefficients -1,0,1), computed exactly by branch and bound.
Checks
  (i)   |A| <= 3^q(A)   (every A), more precisely A is contained in {sum n_b b : n in {-1,0,1}^B} for every MAXIMAL
        quasi-independent B in A;
  (ii)  Corollary 3(b): B quasi-independent in {a+jd: 1<=j<=L}  =>  2^|B| <= 1+|B|^2 L ;
  (iii) Corollary 3(a): 2^q <= |W| in a finite group W;
  (iv)  q depends on translations (Lambda is not translation invariant), 0 never counted.
"""
import itertools, random, math, sys
random.seed(1)

class Grp:
    def __init__(s, mods):  # mods: tuple, 0 means Z
        s.m = tuple(mods)
    def red(s, v): return tuple((x % m) if m else x for x, m in zip(v, s.m))
    def add(s, u, v): return s.red(tuple(a+b for a, b in zip(u, v)))
    def neg(s, u): return s.red(tuple(-a for a in u))
    def zero(s): return tuple(0 for _ in s.m)

def extend(G, sums, x):
    """sums = {sum n_b b} for a quasi-independent B; x can be added iff x not in sums and -x not in sums and x != 0.
    (sums is symmetric).  returns new set of sums or None"""
    if x in sums: return None
    nx = G.neg(x)
    return sums | {G.add(s, x) for s in sums} | {G.add(s, nx) for s in sums}

def q_exact(G, A):
    A = list(dict.fromkeys(A))
    best = 0; bestB = []
    def rec(i, B, sums):
        nonlocal best, bestB
        if len(B) > best: best = len(B); bestB = B[:]
        if i == len(A) or len(B) + len(A) - i <= best: return
        ns = extend(G, sums, A[i])
        if ns is not None:
            B.append(A[i]); rec(i+1, B, ns); B.pop()
        rec(i+1, B, sums)
    rec(0, [], {G.zero()})
    return best, bestB

def is_qi(G, B):
    for n in itertools.product((-1, 0, 1), repeat=len(B)):
        if any(n):
            s = G.zero()
            for c, b in zip(n, B):
                if c == 1: s = G.add(s, b)
                elif c == -1: s = G.add(s, G.neg(b))
            if s == G.zero(): return False
    return True

def greedy(G, A):
    B = []; sums = {G.zero()}
    for a in A:
        ns = extend(G, sums, a)
        if ns is not None: B.append(a); sums = ns
    return B, sums

if __name__ == "__main__":
    # sanity of q_exact versus definition
    for mods in [(0,), (7,), (2,2,2), (4,3), (0,2)]:
        G = Grp(mods)
        for _ in range(40):
            A = list({G.red(tuple(random.randint(-6, 6) for _ in mods)) for _ in range(6)})
            q, B = q_exact(G, A)
            assert is_qi(G, B)
            brute = max(len(S) for r in range(len(A)+1) for S in itertools.combinations(A, r) if is_qi(G, S))
            assert brute == q, (mods, A, q, brute)
    print("q_exact agrees with brute force")
    # (i)
    cnt = 0; worst = 0
    for mods in [(0,), (0,0), (15,), (2,2,2,2), (4,4), (3,3,3), (0,2)]:
        G = Grp(mods)
        for _ in range(60):
            A = list({G.red(tuple(random.randint(-9, 9) for _ in mods)) for _ in range(random.randint(2, 12))})
            random.shuffle(A)
            B, sums = greedy(G, A)         # maximal quasi-independent set
            assert all(a in sums for a in A)
            q, _ = q_exact(G, A)
            assert len(A) <= 3**q
            worst = max(worst, len(A)/3**q); cnt += 1
    print("(i) A in [B] for maximal B and |A| <= 3^q(A):", cnt, "sets, max ratio |A|/3^q =", round(worst, 4))
    # extremal example for (i): A = {sum n_i 3^i} : |A| = 3^m, but q larger than m
    G = Grp((0,))
    for L in [3, 4, 5, 6, 8, 10, 12, 14]:
        q, B = q_exact(G, [(j,) for j in range(1, L+1)])
        m = q
        assert 2**q <= 1 + q*q*L
        print("interval 1..%d: q = %d, example %s, 2^q = %d <= 1+q^2 L = %d" % (L, q, [b[0] for b in B], 2**q, 1+q*q*L))
    # (ii) random progressions a + jd in various groups
    for mods in [(0,), (0,0), (30,), (0,4)]:
        G = Grp(mods)
        for _ in range(40):
            a = tuple(random.randint(-20, 20) for _ in mods); d = tuple(random.randint(-5, 5) for _ in mods)
            L = random.randint(1, 12)
            P = [G.red(tuple(x + j*y for x, y in zip(a, d))) for j in range(1, L+1)]
            q, B = q_exact(G, P)
            assert 2**q <= 1 + q*q*L
    print("(ii) 2^q <= 1+q^2 L on random progressions: ok")
    # (iii)
    for mods in [(8,), (2,2,2), (3,3), (2,4), (12,), (5,3)]:
        G = Grp(mods); W = list(itertools.product(*[range(m) for m in mods]))
        q, B = q_exact(G, W); assert 2**q <= len(W)
        print("group", mods, "order", len(W), "q(W) =", q, " log2|W| = %.2f" % math.log2(len(W)))
    # (iv) translation dependence
    G = Grp((0,)); A = [(-1,), (0,), (1,), (2,)]
    print("(iv) q{-1,0,1,2} =", q_exact(G, A)[0], "; q of the translate {99,...,102} =", q_exact(G, [(x[0]+100,) for x in A])[0])
