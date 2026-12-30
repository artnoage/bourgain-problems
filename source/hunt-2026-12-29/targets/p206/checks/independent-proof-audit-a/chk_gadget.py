"""Lemma 2.1: sample of the Gaussian gadget (one realisation of G), statistics along (C1),(C2),(C3).
G(y) = 2^{-(m-1)/2} sum_{nu in {1}x{0,1}^{m-1}} g_nu cos(2 pi nu y)+g'_nu sin(2 pi nu y)."""
import numpy as np, sys
rng = np.random.default_rng(5)
m = int(sys.argv[1]) if len(sys.argv) > 1 else 22
b1 = (m-1)//2; b2 = m-1-b1
C = (rng.normal(size=(2**b1, 2**b2))-1j*rng.normal(size=(2**b1, 2**b2)))*2**(-(m-1)/2)
C = C.astype(np.complex64)
def kron(ph):  # ph: n x b -> n x 2^b
    n, b = ph.shape
    out = np.ones((n, 1), np.complex64)
    for i in range(b):
        z = np.exp(2j*np.pi*ph[:, i]).astype(np.complex64)[:, None]
        out = np.concatenate([out, out*z], axis=1)
    return out
def G(Y):
    res = np.empty(len(Y))
    for s in range(0, len(Y), 2000):
        y = Y[s:s+2000]
        A = kron(y[:, 1:1+b1]); B = kron(y[:, 1+b1:])
        # ordering of kron must only be consistent (random coefficients)
        res[s:s+2000] = np.real(np.exp(2j*np.pi*y[:, 0])*np.einsum('ij,ij->i', A@C, B))
    return res
K = 5; nw = 6000
y = rng.random(m)
yy = y.copy(); yy[0] += .5
print('m =', m, ' G(y+e1/2)+G(y) =', G(np.array([y, yy])).sum())
def tests(X):
    """X: nw x n Gaussian values; compare with iid N(0,1) through tanh"""
    n = X.shape[1]; T = np.tanh(X)
    Z = np.tanh(rng.normal(size=(400000, n)))
    out = {}
    out['mean |t|'] = (np.abs(T).mean(), np.abs(Z).mean())
    out['max_i t_i'] = (T.max(1).mean(), Z.max(1).mean())
    out['|sum t|'] = (np.abs(T.sum(1)).mean(), np.abs(Z.sum(1)).mean())
    out['max offdiag corr'] = (np.abs(np.corrcoef(T.T)-np.eye(n)).max(), 0.0)
    out['mean'] = (np.abs(T.mean(0)).max(), 0.0)
    return out
def show(name, X):
    print(name, ' n =', X.shape[1])
    for k, (a, b) in tests(X).items(): print('    %-18s config %.4f   iid %.4f   diff %.4f' % (k, a, b, a-b))
print('sampling noise ~', 1/np.sqrt(nw))
v = rng.integers(0, K, (nw, m))
X = np.stack([G(y+j*v/K) for j in range(1, K)], 1); show('(C1)', X)
s = rng.integers(0, K, (nw, m))
X = np.stack([G(y+(s+j*v)/K) for j in range(K)], 1); show('(C3)', X)
inv = {1: 1, 2: 3, 3: 2, 4: 4}
def C2(s0, j1, j2):
    v = rng.integers(0, K, (nw, m)); v2 = inv[j2]*(s0-j1*v) % K
    P = [G(y+j*v/K) for j in range(1, K)]+[G(y+(j1*v+j*v2)/K) for j in range(1, K) if j != j2]
    return np.stack(P, 1)
s0 = rng.integers(0, K, m)
exc = max(np.prod(np.abs(np.cos(np.pi*c*s0[1:]/K))) for c in range(1, K))
print('typical s: max_c prod|cos| = %.2e, threshold 2^{-m/8} = %.2e' % (exc, 2**(-m/8)))
for (j1, j2) in ((1, 1), (1, 4), (2, 3)): show('(C2) j1=%d j2=%d, s typical' % (j1, j2), C2(s0, j1, j2))
show('(C2) j1=1 j2=4, s = 0 (exceptional)', C2(np.zeros(m, int), 1, 4))
# exceptional set: proportion for various m
for mm in (8, 16, 32, 64):
    S = rng.integers(0, K, (200000, mm))
    pr = np.max([np.prod(np.abs(np.cos(np.pi*c*S[:, 1:]/K)), 1) for c in range(1, K)], 0)
    print('m=%d: proportion of Exc_5: %.5f   bound K 2^{m/8-(m-1)/2} = %.5f' % (mm, (pr > 2**(-mm/8)).mean(), K*2**(mm/8-(mm-1)/2)))
