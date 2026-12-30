"""High-precision check of the commutator words X_k, Y_k, Z_k (Lemma 'words', Prop 'words')."""
from mpmath import mp, mpf, matrix, log, exp, floor, ceil, sqrt
mp.dps = 400

def mul(*Ms):
    R = matrix([[1, 0], [0, 1]])
    for M in Ms: R = R*M
    return R
def inv(M): return matrix([[M[1, 1], -M[0, 1]], [-M[1, 0], M[0, 0]]])
def comm(a, b): return mul(a, b, inv(a), inv(b))
def norm(M):
    a, b, c, d = M[0, 0], M[0, 1], M[1, 0], M[1, 1]
    s = a*a + b*b + c*c + d*d; det = a*d - b*c
    return sqrt((s + sqrt(abs(s*s - 4*det*det)))/2)
def logm(M):
    # logarithm of M close to 1 by series
    A = M - matrix([[1, 0], [0, 1]]); R = matrix(2, 2); P = matrix([[1, 0], [0, 1]])
    for n in range(1, 400):
        P = P*A; R = R + P*(mpf((-1)**(n + 1))/n)
        if norm(P) < mpf(10)**(-mp.dps + 5): break
    return R
T = {'X': matrix([[0, 1], [0, 0]]), 'Y': matrix([[0, 0], [1, 0]]), 'D': matrix([[1, 0], [0, -1]])}

def words(sig, K):
    X = {1: matrix([[1, sig], [0, 1]])}; Y = {1: matrix([[1, 0], [sig, 1]])}; Z = {}; c = {1: 1}; L = {1: 1}
    for k in range(2, K + 1):
        if k % 2 == 0:
            i, j = (k//2, k//2) if k % 4 == 2 else (k//2 - 1, k//2 + 1)
            assert i % 2 == 1 and j % 2 == 1
            Z[k] = comm(X[i], Y[j]); c[k] = c[i]*c[j]
        else:
            a, b = (k - 1)//2, (k + 1)//2
            i, j = (a, b) if a % 2 == 0 else (b, a)
            assert i % 2 == 0 and j % 2 == 1
            X[k] = comm(Z[i], X[j]); Y[k] = comm(Y[j], Z[i]); c[k] = 2*c[i]*c[j]
        L[k] = 2*(L[i] + L[j])
        assert 1 <= c[k] <= 2**(k - 1) and L[k] <= 10*k*k
        if k >= 3: assert L[k] <= 10*(k - 2)**2
    return X, Y, Z, c, L

for sig in [mpf(10)**-3, mpf(10)**-5]:
    K = 61
    X, Y, Z, c, L = words(sig, K)
    worst = 0
    for k in range(2, K + 1):
        for typ, fam in (('X', X), ('Y', Y), ('D', Z)):
            if k in fam:
                E = logm(fam[k])/(c[k]*sig**k) - T[typ]
                worst = max(worst, norm(E)/(k**3*sig))
    print('sigma', mp.nstr(sig, 3), ' sup_k ||E_k||/(k^3 sigma) =', mp.nstr(worst, 6), ' L_61=', L[61], ' c_61^(1/61)=', mp.nstr(mpf(c[61])**(mpf(1)/61), 6))

# Proposition 'words': construct h_X for given s, theta and check the relative error and the length
mp.dps = 1500
for s, yv in [(mpf(10)**-40, 32), (mpf(10)**-40, 45.3), (mpf(10)**-100, 33.7), (mpf(10)**-100, 60)]:
    mp.dps = int(-float(log(s)/log(10))*yv*1.2)+100
    s = mpf(10)**int(round(float(log(s)/log(10)))); th = s**mpf(yv)
    y = log(1/th)/log(1/s)
    ks = [k for k in range(int(ceil(mpf(16)/15*y)), int(floor(mpf(8)/7*y)) + 1) if k % 2 == 1]
    k = ks[0]
    X, Y, Z, c, L = words(mpf(10)**-3, k)          # only to get c_k, L_k
    sst = (th/c[k])**(mpf(1)/k); n = int(ceil(sst/s)); sig = n*s
    X, Y, Z, c, L = words(sig, k)
    eX = norm(X[k] - matrix([[1, th], [0, 1]]))/th; eY = norm(Y[k] - matrix([[1, 0], [th, 1]]))/th
    bound = 80*s**(-mpf(1)/8)*log(1/th)**2
    print(f's=1e{int(log(s)/log(10))} y={yv} k={k} n={mp.nstr(mpf(n),5)} rel.err X={mp.nstr(eX,4)} Y={mp.nstr(eY,4)} (need 1/120={mp.nstr(mpf(1)/120,3)})  length/bound={mp.nstr(n*L[k]/bound,4)}')
