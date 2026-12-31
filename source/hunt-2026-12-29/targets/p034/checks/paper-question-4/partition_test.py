"""Exact test of the partition in the proof of Corollary 11.2 (auditor 4).
L = 2r^2+1; inner part of block m for shift u: u+Lm+r <= j < u+L(m+1)-r.
Only exact integers are used.
"""
import itertools, sys

def vectors(positions, r):
    """all integer vectors on `positions` with l1-norm <= r, as dicts"""
    positions = list(positions)
    def rec(k, left):
        if k == len(positions):
            yield ()
            return
        for n in range(-left, left+1):
            for rest in rec(k+1, left-abs(n)):
                yield (n,)+rest
    return rec(0, r)

def block(u, L, j):
    return (j-u)//L

def inner(u, L, r, j):
    s = (j-u) % L
    return r <= s < L-r

def count_bad(r):
    L = 2*r*r+1
    ok = True
    for j in range(0, 5*L):
        bad = sum(1 for u in range(L) if not inner(u, L, r, j))
        ok &= (bad == 2*r)
    return L, ok, L-2*r

def coverage(r, M):
    """every J in {0..M}, 1<=|J|<=r, has a good shift u"""
    L = 2*r*r+1
    n = 0
    for s in range(1, r+1):
        for J in itertools.combinations(range(M+1), s):
            n += 1
            if not any(all(inner(u, L, r, j) for j in J) for u in range(L)):
                return n, False, J
    return n, True, None

def Bm(q, r, u, m):
    L = 2*r*r+1
    pos = [j for j in range(max(0, u+L*m+r), u+L*(m+1)-r)]
    S = set()
    for v in vectors(pos, r):
        S.add(sum(n*q**j for n, j in zip(v, pos)))
    return S, pos

def uniqueness_bounds(q, r, mmax):
    """for all shifts u and blocks m=-1..mmax: min gap of B_m and max of the lower blocks (exact)"""
    L = 2*r*r+1
    worst = None
    for u in range(L):
        lower = 0            # sum over m'<m of max |x-x'|
        for m in range(-1, mmax+1):
            S, pos = Bm(q, r, u, m)
            assert 0 in S and all(-x in S for x in S)
            assert len(S) <= (2*r+1)**L
            if len(S) > 1:
                T = sorted(S)
                gap = min(b-a for a, b in zip(T, T[1:]))
                e = u+L*m+r
                # claims of the text
                if e >= 0:
                    assert gap >= q**e and all(x % q**e == 0 for x in T), (q, r, u, m)
                assert max(T) <= r*q**(u+L*(m+1)-r-1)
                assert gap > lower, ("not unique", q, r, u, m, gap, lower)
                ratio = None if lower == 0 else gap/lower
                if ratio is not None and (worst is None or ratio < worst[0]):
                    worst = (ratio, u, m)
                lower += 2*max(T)
    return worst

def direct_uniqueness(q, r, blocks):
    """complete enumeration of all sums over the given blocks for all u"""
    L = 2*r*r+1
    tot = 0
    for u in range(L):
        sums = {0}
        size = 1
        for m in blocks:
            S, _ = Bm(q, r, u, m)
            size *= len(S)
            sums = {a+b for a in sums for b in S}
        assert len(sums) == size, (q, r, u)
        tot += size
    return tot

def cover_numbers(q, r, M):
    """every a in D_r(q) with positions <= M lies in some D^u, and its block decomposition is correct"""
    L = 2*r*r+1
    A = {}
    for v in vectors(range(M+1), r):
        a = sum(n*q**j for j, n in enumerate(v))
        A.setdefault(a, v)          # one fixed representation, as in the text
    for a, v in A.items():
        J = [j for j, n in enumerate(v) if n]
        us = [u for u in range(L) if all(inner(u, L, r, j) for j in J)]
        assert us, (a, v)
        u = us[0]
        x = {}
        for j in J:
            x[block(u, L, j)] = x.get(block(u, L, j), 0)+v[j]*q**j
        assert sum(x.values()) == a and len(x) <= r
        for m, xm in x.items():
            S, _ = Bm(q, r, u, m)
            assert xm in S
    return len(A)

if __name__ == "__main__":
    print("1. every j is outside of the inner parts for exactly 2r shifts; size of the inner part")
    for r in range(1, 8):
        print("   r=%d  L=%d  exactly 2r: %s  inner size %d" % ((r,)+count_bad(r)))
    print("2. coverage: every J with |J|<=r has a good shift")
    for r, M in ((1, 40), (2, 60), (3, 80), (4, 45)):
        print("   r=%d  J in {0..%d}: number of J, ok, bad J:" % (r, M), coverage(r, M))
    print("3. gaps against lower blocks (exact), smallest ratio gap/lower over all u, m")
    for r, qs, mm in ((1, (2, 3, 4, 5, 10), 4), (2, (2, 3, 4, 5, 7), 3), (3, (2, 3), 1)):
        for q in qs:
            print("   r=%d q=%d:" % (r, q), uniqueness_bounds(q, r, mm))
    print("4. complete enumeration of all sums over blocks (number of sums, all different)")
    print("   r=1 q=2 blocks -1..4:", direct_uniqueness(2, 1, range(-1, 5)))
    print("   r=1 q=3 blocks -1..4:", direct_uniqueness(3, 1, range(-1, 5)))
    print("   r=2 q=2 blocks -1..1:", direct_uniqueness(2, 2, range(-1, 2)))
    print("   r=2 q=3 blocks -1..1:", direct_uniqueness(3, 2, range(-1, 2)))
    print("5. numbers a in D_r(q): fixed representation, shift, decomposition")
    for q, r, M in ((2, 1, 30), (2, 2, 20), (3, 2, 20), (2, 3, 12), (5, 2, 15)):
        print("   q=%d r=%d positions<=%d: %d numbers ok" % (q, r, M, cover_numbers(q, r, M)))
