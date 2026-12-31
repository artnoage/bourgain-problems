"""Test E: the finite combinatorial lemma of arXiv:2601.10459v3 (label l:algorithm, TeX l. 935), all 256 subsets S of {0,1}^3.
A public machine review (Pith, 3 Aug 2026) says that the case |S|=5 is unresolved.  Exhaustive check:
E1 for every S with |S|=4 a one-point T works; for |S|>=5 a T with |T|<=|S|-4 works (colouring algorithm of the paper).
E2 exact count of the solutions of the congruences (face sums = 0 mod p, a_w != 0 exactly on S) for p=2,3,5,7,
   compared with the bound (p-1) if |S|=4 and (p-1)^(|S|-4) if |S|>=5.
"""
from itertools import combinations, product
V = list(product((0, 1), repeat=3))
faces = [[w for w in V if w[i] == j] for i in range(3) for j in (0, 1)]

def closes(S, T):
    green = set(T); S = set(S); ch = True
    while ch:
        ch = False
        for F in faces:
            m = [w for w in F if w in S and w not in green]
            if len(m) == 1:
                green.add(m[0]); ch = True
    return green >= S

bad = []; table = {}
for n in range(0, 9):
    for S in combinations(V, n):
        k = next(k for k in range(n + 1) if any(closes(S, T) for T in combinations(S, k)))
        table.setdefault(n, set()).add(k)
        lim = 0 if n < 4 else 1 if n == 4 else n - 4
        if k > lim: bad.append((n, S, k))
print('E1 minimal |T| that occurs, by |S|:', {n: sorted(v) for n, v in table.items()})
print('E1 violations of the lemma:', bad)

sgn = {w: (-1) ** sum(w) for w in V}
for p in (2, 3, 5, 7):
    cnt = {}
    # solve by brute force through the 4 free values of the null space
    for vals in product(range(p), repeat=4):
        # free vertices 000,100,010,001 ; the others follow from the faces
        a = dict(zip([(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)], vals))
        a[(1, 1, 0)] = None
        def solve(face, u):
            s = sum(sgn[w] * a[w] for w in face if w != u)
            a[u] = (-s * sgn[u]) % p
        solve([w for w in V if w[2] == 0], (1, 1, 0))
        solve([w for w in V if w[1] == 0], (1, 0, 1))
        solve([w for w in V if w[0] == 0], (0, 1, 1))
        solve([w for w in V if w[2] == 1], (1, 1, 1))
        if all(sum(sgn[w] * a[w] for w in F) % p == 0 for F in faces):
            S = frozenset(w for w in V if a[w])
            cnt[S] = cnt.get(S, 0) + 1
    worst = {}
    for S, c in cnt.items():
        n = len(S)
        if n:
            b = (p - 1) if n == 4 else (p - 1) ** (n - 4) if n > 4 else 0
            worst[n] = max(worst.get(n, 0), c / b if b else float('inf'))
    print('E2 p=%d: number of solutions %d (p^4=%d); max count/bound by |S|: %s' % (p, sum(cnt.values()), p ** 4, {k: round(v, 3) for k, v in sorted(worst.items())}))
