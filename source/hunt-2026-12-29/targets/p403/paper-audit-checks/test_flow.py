"""Exact identities of the paper on a finite torus Z_N^2, stationary random field = translation orbits of a few
random configurations (NOT independent; the identities below are algebraic and need only stationarity).
All expectations are exact finite sums.  Double precision."""
import numpy as np, itertools, sys
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 0)
N = 3; d = 2; q = 0.8; lam = 1 - q
sites = list(itertools.product(range(N), repeat=d)); n = len(sites); idx = {s: i for i, s in enumerate(sites)}
dim = n * d
# Fourier matrix on scalar functions, unitary
ps = [tuple(2 * np.pi * k / N for k in s) for s in sites]
F = np.array([[np.exp(-1j * np.dot(p, x)) for x in sites] for p in ps]) / np.sqrt(n)
Fd = np.kron(F, np.eye(d))
def mult(sym):  # sym: function p-> d x d
    B = np.zeros((dim, dim), complex)
    for i, p in enumerate(ps):
        B[i*d:(i+1)*d, i*d:(i+1)*d] = sym(p)
    return Fd.conj().T @ B @ Fd
def symbol(M):
    B = Fd @ M @ Fd.conj().T
    off = B.copy()
    out = []
    for i in range(n):
        out.append(B[i*d:(i+1)*d, i*d:(i+1)*d].copy()); off[i*d:(i+1)*d, i*d:(i+1)*d] = 0
    assert np.abs(off).max() < 1e-9, np.abs(off).max()
    return out
xi = lambda p: np.exp(1j * np.array(p)) - 1
h = lambda p: np.sum(np.abs(xi(p))**2)
def Ks(p):
    v = xi(p); a = np.sum(np.abs(v)**2)
    return np.zeros((d, d)) if a < 1e-14 else np.outer(v, v.conj()) / a
S = lambda r: mult(lambda p: np.exp(-r*r*h(p)) * np.eye(d))
K = mult(Ks); I = np.eye(dim)
T = lambda L: K @ (I - S(L) @ S(L))
# random field
def rand_conf():
    b = []
    for _ in sites:
        G = rng.normal(size=(d, d)); Q, _r = np.linalg.qr(G)
        b.append(Q @ np.diag(q * rng.random(d)) @ Q.T)
    return b
def shift(b, y):
    return [b[idx[tuple((np.array(x) - np.array(y)) % N)]] for x in sites]
def bop(b):
    B = np.zeros((dim, dim))
    for i in range(n): B[i*d:(i+1)*d, i*d:(i+1)*d] = b[i]
    return B
confs = []; w = []
nb = 3; wb = rng.random(nb); wb /= wb.sum()
for a in range(nb):
    b = rand_conf()
    for y in sites:
        confs.append(bop(shift(b, y))); w.append(wb[a] / n)
w = np.array(w); m = len(confs)
E = lambda ops: sum(wi * o for wi, o in zip(w, ops))
inv = np.linalg.inv
def chk(name, A, B=0):
    print(f"{name:62s} err {np.abs(A-B).max():.2e}")
    assert np.abs(A-B).max() < 1e-7
# exact A on G
sw = np.sqrt(w)
Pm = np.outer(sw, sw)             # projection onto constants in L^2(Omega) (orthonormal coordinates)
Qm = np.eye(m) - Pm
big_b = np.zeros((m*dim, m*dim)); 
for i in range(m): big_b[i*dim:(i+1)*dim, i*dim:(i+1)*dim] = confs[i]
KQ = np.kron(Qm, K); emb = np.kron(sw.reshape(-1, 1), I)
calA = emb.T @ big_b @ inv(np.eye(m*dim) - KQ @ big_b) @ emb
symbol(calA)
evB = np.linalg.eigvalsh((I - calA + (I - calA).conj().T) / 2)
print("spectrum of cB in", evB.min(), evB.max(), " lambda =", lam)
def objs(L):
    TL = T(L); SL = S(L)
    D = [b @ inv(I - TL @ b) for b in confs]; M = E(D); W = [x - M for x in D]
    return TL, SL, D, M, W
def nMn(M):  # multiplier n^* M n * 1
    sy = symbol(M)
    out = {}
    for i, p in enumerate(ps):
        out[i] = np.trace(Ks(p) @ sy[i])
    return out
def scal(f):  # multiplier with scalar symbol f[i]
    B = np.zeros((dim, dim), complex)
    for i in range(n): B[i*d:(i+1)*d, i*d:(i+1)*d] = f[i] * np.eye(d)
    return Fd.conj().T @ B @ Fd
def HL(L, M):
    mu = nMn(M); s2 = [np.exp(-2*L*L*h(p)) for p in ps]
    return scal({i: s2[i] / (1 - s2[i]*mu[i]) for i in range(n)}) @ K, mu
def Ctilde(W, M, H):
    return M + E([x @ H @ x for x in W]) + E([x @ H @ x @ H @ x for x in W])

"""Own second derivation of the comparison of scales: infinitesimal change of scale.
d/ds Ct - Ct Tdot Ct = - Sig Tdot Sig + terms with at least four factors W."""
s0 = 0.45
def Ct_of(s):
    TL, SL, D, M, W = objs(s); H, mu = HL(s, M)
    return Ctilde(W, M, H)
def At_of(s):
    C = Ct_of(s); return inv(I + C @ T(s)) @ C
def deriv(f, s, e=2e-3):   # 6th order central differences
    return (45*(f(s+e)-f(s-e)) - 9*(f(s+2*e)-f(s-2*e)) + (f(s+3*e)-f(s-3*e))) / (60*e)
TL, SL, D, M, W = objs(s0); H, mu = HL(s0, M)
kap = [4*s0*h(p)*np.exp(-2*s0*s0*h(p)) for p in ps]
Td = scal({i: kap[i] for i in range(n)}) @ K
chk("dT/ds = kappa K", deriv(T, s0), Td)
WTW = [x @ Td @ x for x in W]; EWTW = E(WTW); WTWo = [x - EWTW for x in WTW]
nu = nMn(EWTW); s2 = [np.exp(-2*s0*s0*h(p)) for p in ps]
eta = {i: s2[i]/(1-s2[i]*mu[i]) for i in range(n)}
chk("dM/ds = M Td M + E[W Td W]", deriv(lambda s: objs(s)[3], s0), M@Td@M + EWTW)
G = scal({i: eta[i]**2*nu[i] for i in range(n)}) @ K
Hd = scal({i: -kap[i]*(1+2*mu[i]*eta[i]) + eta[i]**2*nu[i] for i in range(n)}) @ K
chk("dH/ds = (-kappa(1+2 mu eta)+eta^2 nu) K", deriv(lambda s: HL(s, objs(s)[3])[0], s0), Hd)
Ct = Ctilde(W, M, H); Sig = Ct - M
lhs = deriv(Ct_of, s0) - Ct @ Td @ Ct
rhs = -Sig@Td@Sig + E([x@G@x for x in W]) + E([x@G@x@H@x for x in W]) + E([x@H@x@G@x for x in W]) \
  + E([y@H@x@H@x for x, y in zip(W, WTWo)]) + E([x@H@y@H@x for x, y in zip(W, WTWo)]) + E([x@H@x@H@y for x, y in zip(W, WTWo)])
chk("dCt/ds - Ct Td Ct = (at least four factors W)", lhs, rhs)
chk("dAt/ds = (1+Ct T)^-1 (...) (1+T Ct)^-1", deriv(At_of, s0), inv(I+Ct@TL) @ rhs @ inv(I+TL@Ct))
print("size of rhs %.3e, of Ct Td Ct %.3e" % (np.linalg.norm(rhs, 2), np.linalg.norm(Ct@Td@Ct, 2)))
