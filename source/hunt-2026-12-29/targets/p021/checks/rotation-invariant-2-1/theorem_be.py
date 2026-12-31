# Theorem B, Theorem E and Corollary 13: numerical illustrations (double precision; no proof).
import numpy as np
np.set_printoptions(linewidth=150, precision=3, suppress=True)

def w(s, n):
    n = np.asarray(n, float)
    if s == 0: return ((n == 0) | (n == 1)).astype(float)
    a, b, c = 2.0**(s-1), 2.0**s, 2.0**(s+1)
    return np.where((n > a) & (n <= b), (n-a)/(b-a), np.where((n > b) & (n < c), (c-n)/(c-b), 0.0))

def l1cols(A, over=8):
    G = max(256, 1 << int(np.ceil(np.log2(over*A.shape[0]))))
    return np.abs(np.fft.fft(A, n=G, axis=0)).mean(axis=0)

# ---------- Theorem B on X^psi: psi = |n| (X = l^infty) and psi = log(1+n^2) (X = H^infty)
I = 40; P = 2.0**np.arange(I)
def DE(y):
    y = np.asarray(y, float)[:, None]; s = 1/(1+y/P)
    D = np.concatenate([np.ones((len(y), 1)), np.sqrt(P[1:])*(1-s[:, 1:])], axis=1)
    E = np.concatenate([s[:, :1], s[:, :-1]/np.sqrt(P[1:])], axis=1)
    return D, E
def alpha(psi, i, s):
    n = np.arange(0, 2**(s+1)+1); ww = w(s, n); D, E = DE(psi(n))
    return l1cols((ww*D[:, i])[:, None]*E).sum()
for name, psi in (('psi = |n|', lambda n: n), ('psi = log(1+n^2)', lambda n: np.log1p(n.astype(float)**2))):
    A = np.array([[alpha(psi, i, s) for s in range(0, 15)] for i in range(0, 9)])
    print(name, ': alpha_i(s), rows i = 0..8, columns s = 0..14'); print(A)
    print('number of s <= 14 with alpha_i(s) >= 1/6 for i = 0..8:', (A >= 1/6).sum(axis=1), '\n')

# ---------- Corollary 13 without a bound on the number of orbits: E(n) = u(n)u(n)^T, 0 <= n <= 2^K, E(n) = 0 for n > 2^K
def step(x):
    x = np.clip(x, 0, 1); f = lambda t: np.where(t > 0, np.exp(-1/np.maximum(t, 1e-300)), 0.0)
    return f(x)/(f(x)+f(1-x))
print('K, sup_i sum_j ||nu_ij||, max |E(n)^2-E(n)|, r_top on 0..2^(K-1), dim X_K, |J_K|')
for K in range(3, 14):
    M = 2**K
    n = np.arange(-2*M, M+1); a = (M+1-n).astype(float)                         # a = 1 at n = 2^K
    la = np.log2(np.maximum(a, 1))
    H = [np.ones_like(a)]+[np.sin(np.pi/2*step(la-i)) for i in range(0, K-1)]     # partition of the identity in the scale of log2 a
    C = [np.cos(np.pi/2*step(la-i)) for i in range(0, K-1)]+[np.ones_like(a)]
    # u_0 = C_0, u_i = H_i*C_i, u_top = H_{K-1}
    u = np.array([H[i]*C[i] for i in range(0, K)])
    neg = np.where(n >= 0, 1.0, 1-step(-n/M))                                     # smooth cut-off for n < 0 (not seen by H^infty)
    nor = (u**2).sum(axis=0)
    S = max(sum(l1cols((u[i]*u[j]*neg)[:, None])[0] for j in range(K)) for i in range(K))
    top = u[K-1][(n >= 0) & (n <= M//2)]
    err = np.abs(nor[n >= 0]-1).max()
    print('%2d   %.3f   %.1e   [%.3f, %.3f]   %d   %d' % (K, S, err, top.min(), top.max(), M+1, K))

# ---------- Corollary 13 with cyclic groups: blocks H^infty(D; l^infty(Z_d)), E_m(n) = circulant idempotent = projection onto characters A_n of Z_d
rng = np.random.default_rng(3); worst = 9
for d in range(1, 13):
    for _ in range(200):
        A = rng.integers(0, 2, d)
        row = np.fft.ifft(A)
        if A.any(): worst = min(worst, np.abs(row).sum())
print('\nleast row norm of a circulant idempotent != 0 (must be >= 1):', round(worst, 6))

# ---------- the condition n' < N in (i) cannot be dropped: psi = |n|, X = l^infty, but r_i(n) >= c for all n in [2^i, 2^(i+1)]
m = []
for i in range(1, 21):
    nn = np.unique(np.linspace(2**i, 2**(i+1), 200).astype(int)); D, E = DE(nn.astype(float)); m.append((D[:, i]*E.sum(axis=1)).min())
print('\npsi = |n|: min of r_i(n) over 2^i <= n <= 2^(i+1), i = 1..20:', np.round(m, 3))
