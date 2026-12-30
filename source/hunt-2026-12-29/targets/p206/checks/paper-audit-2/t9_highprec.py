"""Lemma 2.3, P=27, R={10..17}, nu=4, L=20, zero set one arc of length 3.9/27: smallest eigenvalue in 80-digit arithmetic
(inverse iteration with a Cholesky factor).  In double precision it cannot be distinguished from 0."""
import mpmath as mp, sys, time
mp.mp.dps = 80
P, R, r = 27, set(range(10, 18)), mp.mpf(39) / 540
def theta(t):
    d = abs((t + mp.mpf(1) / 2) % 1 - mp.mpf(1) / 2); return min(mp.mpf(1), max(mp.mpf(0), 20 * (d - r)))
def smallest(k, L, off=mp.mpf(0)):
    N = P * k; th = [theta(mp.mpf(i) / N + off) for i in range(N)]
    S = [q for q in range(N) if (q % P) not in R or min(q, N - q) <= L]
    # real form: symmetric theta (off=0) -> even and odd functions; use the cosine/sine kernels directly
    c = [mp.fsum(th[i] * mp.cospi(mp.mpf(2) * i * q / N) for i in range(N)) / N for q in range(N)]
    n = len(S); A = [[c[(S[a] - S[b]) % N] for b in range(n)] for a in range(n)]
    # Cholesky
    G = [[mp.mpf(0)] * n for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            s = A[i][j] - mp.fdot(G[i][:j], G[j][:j])
            if i == j:
                if s <= 0: return n, None
                G[i][i] = mp.sqrt(s)
            else: G[i][j] = s / G[j][j]
    GT = [[G[i][j] for i in range(n)] for j in range(n)]
    v = [mp.mpf(1) / (1 + i) for i in range(n)]; lam = None
    for it in range(8):
        y = []
        for i in range(n): y.append((v[i] - mp.fdot(G[i][:i], y)) / G[i][i])
        x = [mp.mpf(0)] * n
        for i in range(n - 1, -1, -1): x[i] = (y[i] - mp.fdot(GT[i][i + 1:], x[i + 1:])) / G[i][i]
        nr = mp.sqrt(mp.fdot(x, x)); lam = mp.sqrt(mp.fdot(v, v)) / nr; v = [a / nr for a in x]
    return n, lam
for L in (13, 20):
    for k in (5, 6, 7, 9, 12, 15, 18):
        t0 = time.time(); n, lam = smallest(k, L)
        print("L=%d N1=%d dim=%d smallest eigenvalue: %s  (%.0fs)" % (L, P * k, n, "0 (singular)" if lam is None else mp.nstr(lam, 5), time.time() - t0), flush=True)
