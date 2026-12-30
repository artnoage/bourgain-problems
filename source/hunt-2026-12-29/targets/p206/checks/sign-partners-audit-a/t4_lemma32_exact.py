"""Exact check (mod a prime ell = 1 mod 3P) of the key step of Lemma 3.2:
   dim { (p0,p1) : p0 B1 = p1 B0 on J^c } = 1,  p0 of degree <= s, p1 even frequencies 2r', |r'|<=s.
Rank mod ell <= rank in characteristic 0, so rank = 4s+1 mod ell proves dim = 1 over C (since (B0,B1) is always a solution).
Also checks: B0,B1 vanish on Z/P exactly on J; the supports of the Fourier transforms.
"""
import numpy as np, numba as nb, sys, time
rng = np.random.default_rng(7)

def is_prime(n):
    if n < 2: return False
    for q in (2,3,5,7,11,13,17,19,23,29,31,37):
        if n % q == 0: return n == q
    d, r = n-1, 0
    while d % 2 == 0: d//=2; r+=1
    for a in (2,3,5,7,11,13,17,19,23,29,31,37):
        x = pow(a,d,n)
        if x in (1,n-1): continue
        for _ in range(r-1):
            x = x*x % n
            if x == n-1: break
        else: return False
    return True

def find_prime(m, start=2**30):
    k = start//m
    while True:
        k += 1
        if is_prime(k*m+1): return k*m+1

def root_of_unity(m, ell):       # primitive m-th root, m = 3^a
    for a in range(2, 1000):
        w = pow(a, (ell-1)//m, ell)
        if pow(w, m//3, ell) != 1: return w

@nb.njit(cache=True)
def rank_mod(A, ell):
    A = A.copy(); n, m = A.shape; r = 0
    for c in range(m):
        piv = -1
        for i in range(r, n):
            if A[i, c] != 0: piv = i; break
        if piv < 0: continue
        if piv != r:
            for j in range(c, m):
                t = A[piv, j]; A[piv, j] = A[r, j]; A[r, j] = t
        # inverse by Fermat
        x = A[r, c]; e = ell-2; inv = 1
        while e:
            if e & 1: inv = inv*x % ell
            x = x*x % ell; e >>= 1
        for j in range(c, m): A[r, j] = A[r, j]*inv % ell
        for i in range(r+1, n):
            f = A[i, c]
            if f:
                for j in range(c, m): A[i, j] = (A[i, j]-f*A[r, j]) % ell
        r += 1
        if r == n: break
    return r

def check(P, s, J, free, ell, w3):
    # w3 = primitive 3P-th root ; omega = w3^3 = e(1/P); points in units of 1/(3P)
    J = sorted(J); zpts = [3*f for f in J]+[3*g+1 for g in free]
    assert len(zpts) == 2*s and len(set(zpts)) == 2*s
    pw = np.empty(3*P, dtype=np.int64); pw[0] = 1
    for i in range(1, 3*P): pw[i] = pw[i-1]*w3 % ell
    j = np.arange(P)
    B0 = pw[(-3*s*j) % (3*P)].copy(); B1 = pw[(-6*s*j) % (3*P)].copy()
    for z in zpts:
        B0 = B0*((pw[(3*j) % (3*P)]-pw[z % (3*P)]) % ell) % ell
        B1 = B1*((pw[(6*j) % (3*P)]-pw[(2*z) % (3*P)]) % ell) % ell
    assert set(np.nonzero(B0 == 0)[0]) == set(J) and set(np.nonzero(B1 == 0)[0]) == set(J)
    Jc = np.array([a for a in range(P) if a not in set(J)])
    r = np.arange(-s, s+1)
    M0 = pw[(3*np.outer(Jc, r)) % (3*P)]*B1[Jc][:, None] % ell
    M1 = pw[(6*np.outer(Jc, r)) % (3*P)]*B0[Jc][:, None] % ell
    M = np.concatenate([M0, (-M1) % ell], axis=1)
    # Fourier supports of B0,B1 on Z/P
    if P <= 243:
        F = pw[(-3*np.outer(np.arange(P), np.arange(P))) % (3*P)]
        h0 = np.zeros(P, dtype=np.int64); h1 = np.zeros(P, dtype=np.int64)
        for a in range(P):
            h0 = (h0+F[:, a]*B0[a]) % ell; h1 = (h1+F[:, a]*B1[a]) % ell
        S0 = {int(x) % P for x in r}; S1 = {int(2*x) % P for x in r}
        assert set(np.nonzero(h0)[0]) <= S0 and set(np.nonzero(h1)[0]) <= S1
    return rank_mod(M, ell), M.shape

for e in (3, 4, 5, 6, 7):
    P = 3**e; s = P//16
    ell = find_prime(3*P); w3 = root_of_unity(3*P, ell)
    tests = []
    for size in sorted({0, 1, min(2, 2*s), s, 2*s-1, 2*s}):
        tests.append(('random', sorted(rng.choice(P, size, replace=False).tolist())))
        tests.append(('interval', list(range(size))))
        step = 3 if 3*size <= P else 1
        tests.append(('multiples of 3', [step*i for i in range(size)]))
    t = time.time(); ok = True
    for nm, J in tests:
        for mode in ('spread', 'clumped', 'random'):
            nfree = 2*s-len(J)
            if mode == 'spread': free = sorted({int(i*P/max(nfree, 1)) for i in range(nfree)})
            elif mode == 'clumped': free = list(range(nfree))
            else: free = sorted(rng.choice(P, nfree, replace=False).tolist())
            if len(free) != nfree: continue
            rk, sh = check(P, s, J, free, ell, w3)
            if rk != 4*s+1: ok = False; print('  FAIL', P, s, nm, len(J), mode, rk)
    print(f'P={P} s={s} ell={ell}: kernel dimension 1 (rank 4s+1={4*s+1}) in all tests: {ok}   [{time.time()-t:.1f}s, {len(tests)} sets J]', flush=True)
