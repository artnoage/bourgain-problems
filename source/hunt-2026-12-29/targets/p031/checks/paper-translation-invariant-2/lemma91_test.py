"""
Section 9 and the converse of Theorem 1.2: combinatorial steps, exact integer arithmetic (tau only in floating point with a margin).
(1) Step 1 of Lemma 9.1: (9.1), |Z| <= (6z/b) N, |D_i| <= (1/q0 + 2/b) N, B = disjoint union of D n Z and the B_i; sqrt k < bq ==> D is b-sparse.
(2) Step 2: Q <= q0^l, moduli of D_i n D^h, quotient 1 or >= q0, "empty or equal".
(3) proof of (b): the sets A_I.   (4) Lemma 8.1(a) and the converse: |1_Lambda - d| <= s+1, Z is max(z,2)-sparse.
"""
import random, math
from math import gcd, isqrt
random.seed(11)
def lcm(a, b): return a*b//gcd(a, b)
def tau(j, k): return math.sqrt(k)*math.asin(math.sqrt(j/k))
def sparsity(S, k):
    t = sorted(tau(j, k) for j in S); m = 0; i = 0
    for a in range(len(t)):
        while t[a]-t[i] > 1+1e-12: i += 1
        m = max(m, a-i+1)
    return m
c = [0]*4
for _ in range(4000):
    k = random.choice([random.randint(1, 60), random.randint(60, 4000)]); q = random.randint(1, 12); b = random.randint(2, 12); p = random.randrange(q)
    D = [j for j in range(k+1) if j % q == p]
    if not D: continue
    if k < (b*q)**2: assert sparsity(D, k) <= b; c[0] += 1; continue
    N = len(D); assert q*N >= k-q and 2*q*N >= k and 4*N*N >= b*b*k
    assert math.pi/2*math.sqrt(k)+1 <= 3*math.sqrt(k)
    l = random.randint(0, 3); q0 = random.randint(2, 9); qi = [random.randint(q0, 40) for _ in range(l)]
    Z = [j for j in range(k+1) if random.random() < .5/math.sqrt(k)]; z = max(1, sparsity(Z, k)); assert len(Z)*b <= 6*z*N
    DI = []
    for r in qi: a = random.randrange(r); DI.append([j for i, j in enumerate(D) if i % r == a]); assert q0*b*len(DI[-1]) <= (b+2*q0)*N
    A = set(D)-set(Z)-set().union(*map(set, DI)) if DI else set(D)-set(Z); B = set(D)-A; parts = [set(D) & set(Z)]; seen = set(Z)
    for d in DI: parts.append(set(d)-seen); seen |= set(d)
    assert sum(map(len, parts)) == len(B) and set().union(*parts) == B; c[0] += 1
for _ in range(20000):
    l = random.randint(1, 5); q0 = random.randint(2, 12); q = random.randint(1, 9); qi = [random.choice([1, 2, 3, 4, 6, 12, 35, 60, 97, random.randint(1, 500)]) for _ in range(l)]
    Q = 1; steps = 0
    while True:
        bad = [r for r in qi if 2 <= r//gcd(r, Q) < q0]
        if not bad: break
        Q = lcm(Q, bad[0]); steps += 1
    assert steps <= l and Q <= q0**l and all(r//gcd(r, Q) == 1 or r//gcd(r, Q) >= q0 for r in qi)
    for r in qi:
        h, a = random.randrange(Q), random.randrange(r)                 # D = Z*q (shift 0): D^h = q(h+QZ), D_i = q(a+rZ)
        ok = (h-a) % gcd(r, Q) == 0; m = lcm(r*q, Q*q); assert m == Q*q*(r//gcd(r, Q))
        if ok and Q*r < 4000:
            I = [x for x in range(lcm(Q, r)) if x % Q == h and x % r == a]; assert len(I) == 1
        if r//gcd(r, Q) == 1 and ok: assert all((h+Q*i-a) % r == 0 for i in range(5))
    c[1] += 1
for _ in range(3000):
    k = random.randint(1, 300); t = random.randint(0, 4); s = max(t, 1); J = range(k+1)
    C = [(random.randrange(20), random.choice([0, 1, 2, 3, 4, 6, 9])) for _ in range(t)]; e = [random.choice([1, -1]) for _ in range(t)]
    inn = lambda j, C1: (j == C1[0]) if C1[1] == 0 else (j-C1[0]) % C1[1] == 0
    d = [sum(x for x, C1 in zip(e, C) if inn(j, C1)) for j in J]
    Lam = [int(random.random() < .5) if d[j] not in (0, 1) else d[j] ^ int(random.random() < .3/math.sqrt(k)) for j in J]
    Z = {j for j in J if Lam[j] != d[j]}
    if Z: assert max(abs(Lam[j]-d[j]) for j in J) <= s+1
    A = {}
    for j in J:
        if j not in Z: A.setdefault(frozenset(i for i in range(t) if inn(j, C[i])), set()).add(j)
    U = [S for I, S in A.items() if sum(e[i] for i in I) == 1]; got = set().union(*U) if U else set()
    assert got == {j for j in J if Lam[j]} - Z and all(sum(e[i] for i in I) in (0, 1) for I in A) and len(U) <= 2**t; c[2] += 1
    om = lambda x: 2*math.sqrt(max(x*(k-x)/k, 0)); z = 0
    for x4 in range(0, 8*k+1): x = x4/8; w = om(x); z = max(z, sum(1 for j in Z if abs(j-x) <= w+1e-9))
    assert sparsity(Z, k) <= max(z, 2)+0; c[3] += 1
print("cases:", c, "- no violation")
