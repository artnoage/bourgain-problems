"""Lemma 11: explicit CRT data (exact integers). Dirichlet solution for V = lam*mu, lam*mu^2 (floating point, illustration only)."""
import math, random
import numpy as np
from sympy import primerange, nextprime
from numba import njit, prange
random.seed(5)

def crt(res):
    x, M = 0, 1
    for a, n in res:
        t = ((a-x)*pow(M, -1, n)) % n
        x += M*t; M *= n
    return x % M, M

def data(K, m):
    A = K**m; S = [K**i for i in range(1, m+1)]; Z = [j for j in range(1, A+1) if j not in S]; z = 4*m
    qs = []; q = A
    for j in Z:
        q = nextprime(q); qs.append(q)
    small = list(primerange(2, z+1))
    res = [((-j) % (q*q), q*q) for j, q in zip(Z, qs)]
    res += [((1 if K % p == 0 else 0), p*p) for p in small]
    x, Q = crt(res)
    return A, S, Z, z, qs, small, x, Q

print('--- Lemma 11: exact checks of the congruences and of the size of Q')
for K, m in [(4, 1), (4, 2), (5, 1), (6, 2), (4, 3), (12, 1), (7, 2)]:
    A, S, Z, z, qs, small, x0, Q = data(K, m)
    ok = True
    for _ in range(200):
        x = x0+Q*random.randrange(10**30)
        ok &= all((x+j) % (q*q) == 0 for j, q in zip(Z, qs))
        ok &= all((x+s) % q != 0 for s in S for q in qs)
        ok &= all((x+s) % p != 0 for s in S for p in small)
    lq = math.log(Q)
    print(f'K={K} m={m}: A={A} |Z|={len(Z)} log Q={lq:.1f} <= log 2^(16m+4A^2)={math.log(2)*(16*m+4*A*A):.1f} <= K^(3m)={K**(3*m)}: ', ok,
          lq <= math.log(2)*(16*m+4*A*A) <= K**(3*m), 'Q>A:', Q > A)

print('--- K=4, m=1: number of l<T with x+4 squarefree, N=10^10 (exact factor test by all primes <= 10^5)')
A, S, Z, z, qs, small, x0, Q = data(4, 1)
N = 10**10; T = (N-A-x0)//Q+1
ps = list(primerange(2, 10**5+1))
good = 0; largep = 0
for l in range(T):
    y = x0+Q*l+4
    bad = [p for p in ps if y % (p*p) == 0]
    if not bad: good += 1
    else: assert min(bad) > z and not set(bad) & set(qs)
print('  Q =', Q, 'T =', T, 'good =', good, ' T/2 =', T/2, ' product over p not dividing Q of (1-1/p^2)*T =',
      T*np.prod([1-1/p**2 for p in ps if Q % p]))

print('--- Dirichlet solution')
def mobius(n):
    mu = np.ones(n+1, dtype=np.int8); sq = np.ones(n+1, dtype=bool); rem = np.ones(n+1, dtype=np.float64)
    for p in primerange(2, int(n**.5)+1):
        mu[p::p] *= -1; rem[p::p] *= p; sq[p*p::p*p] = False
    idx = np.arange(n+1)
    big = (rem < idx-0.5) & sq
    mu[big] *= -1; mu[~sq] = 0; mu[0] = 0
    return mu
NN = 3*10**6
mu = mobius(NN)
assert [int(v) for v in mu[1:21]] == [1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0, -1, 1, 1, 0, -1, 0, -1, 0]
print('  Mertens M(10^6) =', int(mu[1:10**6+1].astype(int).sum()), '(known value 212)')

@njit(parallel=True)
def run(V, Es, marks):
    n = marks[-1]; out = np.zeros((len(Es), len(marks))); w = np.zeros((len(Es), len(marks)))
    for e in prange(len(Es)):
        E = Es[e]; a = 0.0; b = 1.0; L = 0.0; mx = 0.0; j = 0; worst = -1e300
        for i in range(1, n+1):
            a, b = b, (E-V[i])*b-a
            r2 = a*a+b*b
            lr = L+0.5*math.log(r2)
            d = mx-lr-2*math.log(i)
            if d > worst: worst = d
            if lr > mx: mx = lr
            if r2 > 1e200 or r2 < 1e-200:
                r = math.sqrt(r2); a /= r; b /= r; L += math.log(r)
            if i == marks[j]:
                out[e, j] = lr; w[e, j] = worst; j += 1
    return out, w
marks = np.array([10**3, 10**4, 10**5, 10**6, NN])
rng = np.random.default_rng(1)
for name, V in [('mu', mu.astype(float)), ('mu^2', (mu != 0).astype(float)), ('0.3 mu', .3*mu)]:
    Es = np.sort(rng.uniform(-1.98, 1.98, 256))
    L, w = run(V, Es, marks)
    print(' V=%-7s' % name, ' min_E log R/n at n=10^3..3*10^6:', np.round((L/marks).min(0), 5), ' median:', np.round(np.median(L/marks, axis=0), 5),
          ' max_{E,a<b<=n} log(R(a)/(b^2 R(b))):', np.round(w.max(0), 3))
