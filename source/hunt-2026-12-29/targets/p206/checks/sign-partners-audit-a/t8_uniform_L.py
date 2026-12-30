"""Claim in Lemma 6.1(2): the positivity constant for spec h in {S_1=-1} or {S_1=+1} does not depend on L.
Small analogue: P = 81, primes p = 1 mod 4, S_1 = S_p for |n|<=L, g (period P) for |n|>L, theta_0 with zero set |t|<=1/(100p).
lambda_min(L) is computed for many L (Lanczos), and compared with the L-independent lower bound given by the residue set R mod pP.
"""
import os
os.environ['OMP_NUM_THREADS'] = '1'
import numpy as np, scipy.fft as sf, scipy.sparse.linalg as sla, sys
P = 81
def setup(p, k):
    N = p*P*k; t = np.arange(N)/N; ta = np.where(t > 0.5, t-1, t); n = np.arange(N); na = np.where(n > N//2, n-N, n)
    leg = np.array([1]+[1 if pow(a, (p-1)//2, p) == 1 else -1 for a in range(1, p)])
    dP = np.minimum(n % P, P-n % P)
    x = np.clip((np.abs(ta)-1/(100*p))*100*p, 0, 1); th = x*x*(3-2*x)
    return N, na, n, leg[n % p], np.where(8*dP <= P, -1, 1), dP, th
def lam(th, V):
    N = th.size; Vh = V.astype(float)
    # operator on complex L2_V; shift: use 1-theta-type trick: largest eigenvalue of P_V (1-theta) P_V
    op = lambda f: sf.ifft(sf.fft((1-th)*sf.ifft(sf.fft(f)*Vh))*Vh)
    A = sla.LinearOperator((N, N), matvec=op, dtype=complex)
    ev = sla.eigsh(A, k=1, which='LA', return_eigenvectors=False, tol=1e-9, maxiter=20000)
    return 1-ev[0]
for p, k in ((13, 16), (17, 16), (29, 16), (37, 16)):
    N, na, n, Sp, g, dP, th = setup(p, k)
    # non-residue r_*
    rs = next(a for a in range(2, p) if pow(a, (p-1)//2, p) != 1)
    Rplus = (n % p == 1) & (8*dP > P); Rminus = (n % p == rs) & (8*dP <= P)
    lbQ = lam(th, ~Rplus); lbH = lam(th, ~Rminus)
    row = []
    for L in (0, 5, 50, 200, 1000, 4000, N//8, N//4, N//2):
        S1 = np.where(np.abs(na) <= L, Sp, g)
        assert np.all(S1[Rplus] == 1) and np.all(S1[Rminus] == -1)
        row.append((L, lam(th, S1 == -1), lam(th, S1 == 1)))
    print(f'p={p} N={N}: L-independent lower bounds {lbQ:.3e} (Q), {lbH:.3e} (H)')
    print('    L, lambda_min on {S1=-1}, on {S1=+1}: '+'; '.join(f'{L}: {a:.3e}, {b:.3e}' for L, a, b in row), flush=True)
