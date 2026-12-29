"""Exact checks for Lemma 4.1 of RESULT.md.
(1) Order identity |N_d N_d'| = |N_d||N_d'|/|N_lcm(d,d')| = |N_gcd(d,d')| for all q <= 3000 and all divisors d,d' of q.
    (N_d cap N_d' = N_lcm holds because g = 1 mod d and mod d' iff g = 1 mod lcm.)
    With N_d N_d' contained in N_gcd this gives N_d N_d' = N_gcd, hence P_d P_d' = P_gcd.
(2) Brute force: the set product N_d N_d' = N_gcd in G_q for a few small q, and trace(e_d) = |G_d|-inclusion-exclusion,
    sum_d trace(e_d) = |G_q|.
(3) The numerical inequality (p-1)^3 >= 8 p^2 for all primes 11 <= p < 10^6 and the product bound of Lemma 4.2,
    checked as integers: prod (p^(r-1)(p-1)/2)^3 >= q^2 for all q <= 200000 with all prime factors >= 11.
"""
from math import gcd
from itertools import product
def fac(n):
    f = {}; p = 2
    while p*p <= n:
        while n % p == 0: f[p] = f.get(p, 0)+1; n //= p
        p += 1
    if n > 1: f[n] = f.get(n, 0)+1
    return f
def order(q):
    o = q**3
    for p in fac(q): o = o//(p*p)*(p*p-1)
    return o
O = {q: order(q) for q in range(1, 3001)}
bad = 0; cnt = 0
for q in range(1, 3001):
    D = [d for d in range(1, q+1) if q % d == 0]
    for d in D:
        for e in D:
            g = gcd(d, e); l = d*e//g; cnt += 1
            if O[q]*O[q]*O[l] != 0 and (O[q]//O[d])*(O[q]//O[e]) != (O[q]//O[l])*(O[q]//O[g]): bad += 1
print("(1) pairs tested:", cnt, " failures:", bad)
def mul(x, y, q): a, b, c, d = x; A, B, C, D = y; return ((a*A+b*C) % q, (a*B+b*D) % q, (c*A+d*C) % q, (c*B+d*D) % q)
for q in (4, 6, 8, 9, 10, 12):
    G = [x for x in product(range(q), repeat=4) if (x[0]*x[3]-x[1]*x[2]) % q == 1 % q]
    assert len(G) == O[q]
    D = [d for d in range(1, q+1) if q % d == 0]
    N = {d: {x for x in G if all((x[i]-(1, 0, 0, 1)[i]) % d == 0 for i in range(4))} for d in D}
    ok = all({mul(x, y, q) for x in N[d] for y in N[e]} == N[gcd(d, e)] for d in D for e in D)
    print("(2) q =", q, " N_d N_d' = N_gcd for all d,d':", ok)
def mu_sum(d):                       # trace of e_d on L^2(G_q) = sum over subsets of primes of d of (-1)^|S| |G_{d/prod S}|
    ps = list(fac(d)); t = 0
    for m in range(1 << len(ps)):
        k = 1; s = 1
        for i, p in enumerate(ps):
            if m >> i & 1: k *= p; s = -s
        t += s*O[d//k]
    return t
print("(2) sum of traces of e_d equals |G_q| for all q<=3000:",
      all(sum(mu_sum(d) for d in range(1, q+1) if q % d == 0) == O[q] for q in range(1, 3001)))
sieve = bytearray([1])*(10**6); sieve[0:2] = b"\0\0"
for i in range(2, 1000):
    if sieve[i]: sieve[i*i::i] = bytearray(len(sieve[i*i::i]))
print("(3) (p-1)^3 >= 8p^2 for all primes 11<=p<10^6:", all((p-1)**3 >= 8*p*p for p in range(11, 10**6) if sieve[p]),
      "; fails for", [p for p in (2, 3, 5, 7) if (p-1)**3 < 8*p*p])
ok = True; n = 0
for q in range(11, 200001):
    if any(q % p == 0 for p in (2, 3, 5, 7)): continue
    f = fac(q); n += 1; b = 1
    for p, r in f.items(): b *= p**(r-1)*(p-1)//2
    if b**3 < q*q: ok = False
print("(3) bound prod p^(r-1)(p-1)/2 >= q^(2/3) for", n, "moduli q<=200000 with all prime factors >=11:", ok)
