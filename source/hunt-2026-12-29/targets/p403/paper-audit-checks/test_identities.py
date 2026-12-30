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
L, L2 = 0.4, 0.8    # small scales so that nothing is trivially small on the 3x3 torus
TL, SL, D, M, W = objs(L); TL2, SL2, D2, M2, W2 = objs(L2)
# Lemma 3.1
for i in range(m):
    ev = np.linalg.eigvalsh((D[i] + D[i].conj().T)/2); assert ev.min() > -1e-10 and ev.max() < q/lam + 1e-10
    ev = np.linalg.eigvalsh(q*K - SL@K@D[i]@K@SL); assert ev.min() > -1e-10
# Lemma 3.3
Pi = TL2 - TL
for i in range(m):
    assert np.abs(D2[i] - D[i] - D[i]@Pi@D2[i]).max() < 1e-9
A = inv(I - M @ Pi); As = A.conj().T
Gam = [Pi + Pi @ x @ Pi for x in D2]
NN = [x @ g @ x for x, g in zip(W, Gam)]; EN = E(NN); No = [x - EN for x in NN]
chk("(change2)", np.array([D2[i] - A@M - A@W[i]@As - A@NN[i]@As for i in range(m)]))
chk("(change3)", np.array([W2[i] - A@W[i]@As - A@No[i]@As for i in range(m)]))
print("max |W_L|, |W_L'|, |N deg|:", max(np.linalg.norm(x, 2) for x in W), max(np.linalg.norm(x, 2) for x in W2), max(np.linalg.norm(x, 2) for x in No))
# Lemma 6.1
H, mu = HL(L, M); H2, mu2 = HL(L2, M2)
def CE(Lx, Dx, Wx, Mx, Hx):
    X = np.kron(Qm, K @ S(Lx))
    DD = np.zeros((m*dim, m*dim), complex); WW = np.zeros((m*dim, m*dim), complex)
    for i in range(m):
        DD[i*dim:(i+1)*dim, i*dim:(i+1)*dim] = Dx[i]; WW[i*dim:(i+1)*dim, i*dim:(i+1)*dim] = Wx[i]
    R = inv(np.eye(m*dim) - X @ DD @ X)
    C = emb.T @ (DD + DD @ X @ R @ X @ DD) @ emb
    QH = np.kron(Qm, Hx)
    Y = X @ WW @ QH @ WW @ emb
    Y3 = X @ WW @ QH @ WW @ QH @ WW @ emb
    return C, R, Y, Y3
C1, R1, Y1, Y31 = CE(L, D, W, M, H); C2, R2, Y2, Y32 = CE(L2, D2, W2, M2, H2)
Ct1, Ct2 = Ctilde(W, M, H), Ctilde(W2, M2, H2)
chk("Lemma 6.1(a) at L", calA, C1 @ (I - TL @ calA)); chk("Lemma 6.1(a) at L'", calA, C2 @ (I - TL2 @ calA))
chk("Lemma 6.1(b) at L", C1 - Ct1, Y1.conj().T @ R1 @ Y1); chk("Lemma 6.1(b) at L'", C2 - Ct2, Y2.conj().T @ R2 @ Y2)
# Lemma 7.2
Pih = Pi @ A; Hpp = As @ H2 @ A; Hh = Pih + Hpp
N3 = [x @ Pih @ (x + y) @ Pih @ x for x, y in zip(W, NN)]; N4 = [x @ Pih @ y @ Pih @ x for x, y in zip(W, NN)]
chk("Lemma 7.2(a) N", np.array([NN[i] - W[i]@Pih@W[i] - N3[i] for i in range(m)]))
chk("Lemma 7.2(a) N3", np.array([N3[i] - W[i]@Pih@W[i]@Pih@W[i] - N4[i] for i in range(m)]))
Sig = Ct1 - M; What = [x + y for x, y in zip(W, No)]
Sigh = EN + E([x@Hpp@x for x in What]) + E([x@Hpp@x@Hpp@x for x in What])
DL = Ct2 - Ct1 - Ct2 @ Pi @ Ct1
chk("Lemma 7.2(b)", DL, A @ (Sigh - Sig - Sigh @ Pih @ Sig))
N3o = [x - E(N3) for x in N3]
Est = E([x@Hpp@x@Hpp@x for x in What]) - E([x@Hpp@x@Hpp@x for x in W])
dH = Hh - H
rhs = E([x@dH@x for x in W]) + E([x@dH@x@Hh@x for x in W]) + E([x@H@x@dH@x for x in W]) + E(N4) \
    + E([x@Hpp@y for x, y in zip(N3o, W)]) + E([y@Hpp@x for x, y in zip(N3o, W)]) + E([x@Hpp@x for x in No]) + Est
chk("Lemma 7.2(c)", Sigh - Sig, rhs)
sg = symbol(dH); sEN = symbol(EN); s2 = [np.exp(-2*L*L*h(p)) for p in ps]; s2p = [np.exp(-2*L2*L2*h(p)) for p in ps]
err = 0
for i, p in enumerate(ps):
    if h(p) < 1e-12: err = max(err, np.abs(sg[i]).max()); continue
    sig = s2[i] - s2p[i]; mup = mu[i] / (1 - sig*mu[i]); nEN = np.trace(Ks(p) @ sEN[i])
    g = s2p[i]**2 * nEN / ((1-sig*mu[i])**4 * (1-s2p[i]*mu2[i]) * (1-s2p[i]*mup))
    err = max(err, np.abs(sg[i] - g*Ks(p)).max()); assert -1e-12 <= g.real <= lam**-6 * s2p[i]**2 * np.linalg.norm(sEN[i], 2) + 1e-12
print(f"{'Lemma 7.2(d), (gformula)':62s} err {err:.2e}"); assert err < 1e-9
# own formula: D_L = (1+C'Pi)E - E'(1-Pi C) - E' Pi E
E1, E2 = C1 - Ct1, C2 - Ct2
chk("own: cD_L=(1+C'Pi)E - E'(1-Pi C) - E'Pi E", DL, (I + C2@Pi)@E1 - E2@(I - Pi@C1) - E2@Pi@E1)
print("  sizes: |D_L|=%.3e, |E_L|=%.3e, |E_L'|=%.3e" % (np.linalg.norm(DL, 2), np.linalg.norm(E1, 2), np.linalg.norm(E2, 2)))
# (A-Atilde), (A-allp)
At = inv(I + Ct1 @ TL) @ Ct1; At2 = inv(I + Ct2 @ TL2) @ Ct2
chk("(A-Atilde)", calA - At, inv(I + Ct1@TL) @ E1 @ (I - TL@calA)); chk("(A-allp)", calA - At, (I - At@TL) @ E1 @ (I - TL@calA))
chk("(Phi)", At2 - At, inv(I + Ct2@TL2) @ DL @ inv(I + TL@Ct1))
# Lemma 10.8
EW = lambda k: E([np.linalg.multi_dot([W[i]] + [H, W[i]]*(k-1)) for i in range(m)])
E4 = EW(4) - EW(2)@H@EW(2); E5 = EW(5) - EW(2)@H@EW(3) - EW(3)@H@EW(2)
chk("Lemma 10.8 (six factors)", E1, E4 + E5 + Y31.conj().T @ R1 @ Y31)
# (Rstep), (fi)
Rk = [inv(I - TL@b) for b in confs]; Rk2 = [inv(I - TL2@b) for b in confs]
chk("(Rstep)", np.array([Rk2[i] - Rk[i]@(I + Pi@D2[i]) for i in range(m)]))
Xi = E([x@Pi@y for x, y in zip(W, W2)])
chk("M_{i+1}=M_i+M_i Pi M_{i+1}+Xi", M2, M + M@Pi@M2 + Xi)
chk("(fi)", np.array([(I + TL@M)@(I + Pi@D2[i]) - (I + TL2@M2) - ((I + TL@M)@Pi@W2[i] - TL@Xi) for i in range(m)]))
print("all identities verified")
