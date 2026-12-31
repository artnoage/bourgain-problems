"""max_u r_Sigma(u) / d^{a/2} for structured families with small pairwise overlaps (Theorem 3.2 as used in Lemma 4.1).
Elements of F_2^n are Python integers (xor), elements of Z^n / Z_q^n are tuples hashed through random linear maps to Z_p (p a large prime, checked for injectivity
on the relevant sums only statistically; a collision could only INCREASE the counts)."""
import itertools, collections, random, math
random.seed(3)
P = (1 << 61) - 1

def max_r(Hs, pattern, signs, group):
    """pattern: list of slot numbers per set; signs: list of lists"""
    N = {0: 1}
    for H, k, sg in zip(Hs, pattern, signs):
        # counts of signed sums of k distinct elements
        M = collections.Counter()
        for tup in itertools.permutations(H, k):
            if group == 2:
                v = 0
                for h in tup: v ^= h
            else:
                v = sum(s * h for s, h in zip(sg, tup)) % P
            M[v] += 1
        new = collections.Counter()
        for a, c in N.items():
            for b, e in M.items():
                new[(a ^ b) if group == 2 else (a + b) % P] += c * e
        N = new
    return max(N.values())

def overlap(H1, H2, group):
    best = 0
    for s in (1, -1):
        c = collections.Counter(((a ^ b) if group == 2 else (s * b - a) % P) for a in H1 for b in H2)
        best = max(best, max(c.values()))
    return best

def fam(d, group):
    if group == 2:
        a = [1 << i for i in range(d)]; b = [1 << (d + i) for i in range(d)]
        ab = [x ^ y for x, y in zip(a, b)]; ab1 = [a[i] ^ b[(i + 1) % d] for i in range(d)]
        aa = [a[i] ^ a[(i + 1) % d] ^ b[0] for i in range(d - 1)] + [b[1] ^ a[0]]
    else:
        a = [random.randrange(P) for _ in range(d)]; b = [random.randrange(P) for _ in range(d)]
        ab = [(x + y) % P for x, y in zip(a, b)]; ab1 = [(x - y) % P for x, y in zip(a, b)]
        aa = [(a[i] + a[(i + 1) % d]) % P for i in range(d - 1)] + [(b[1] + a[0]) % P]
    return dict(a=a, b=b, ab=ab, ab1=ab1, aa=aa)

tests = [(('a', 'b'), (1, 1)), (('a', 'aa'), (1, 1)), (('a', 'b'), (2, 2)), (('a', 'aa'), (2, 2)), (('ab', 'ab1'), (2, 2)), (('a', 'b', 'ab'), (1, 1, 1)), (('a', 'b', 'ab'), (2, 1, 1)),
         (('a', 'b', 'ab', 'ab1'), (1, 1, 1, 1)), (('a', 'a'), (2, 2)), (('a', 'a'), (1, 1))]
for group in (2, 0):
    print('group', 'F_2^n' if group == 2 else 'generic torsion free (types infinity)')
    for names, pat in tests:
        a = sum(pat); row = []; ovs = []
        for d in (6, 12, 24, 48):
            if d ** a > 6e6: continue
            F = fam(d, group); Hs = [F[n] for n in names]
            best = 0
            for sg in itertools.product((1, -1), repeat=a):
                if sg[0] == -1: continue
                if group == 2 and any(s == -1 for s in sg): continue
                it = iter(sg); signs = [[next(it) for _ in range(k)] for k in pat]
                best = max(best, max_r(Hs, pat, signs, group))
            ovs.append(max(overlap(Hs[i], Hs[j], group) for i in range(len(Hs)) for j in range(i)))
            row.append(f"d={d}: {best}/{d ** (a / 2):.0f}={best / d ** (a / 2):.3f}")
        print('  ', names, pat, 'overlaps', ovs, ' ', '  '.join(row))
