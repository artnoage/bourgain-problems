"""Audit B: tests of Lemma 1.1(c) in the two forms used in Section 4: L p-sphere, B (p+2)-sphere (Lemma 4.2(iii)) or (p+1)-sphere
(Lemma 4.3), and of the example which shows that Lemma 4.2 needs (R) or (L).  No part of a proof."""
import numpy as np
rng = np.random.default_rng(11)
def R(v): return np.eye(len(v)) - 2*np.outer(v, v)/(v@v)
def vv(x): return np.concatenate([x, [x@x, 1.]])
def Dx(x, h): return np.concatenate([h, [2*x@h, 0.]])
def orth(A): return np.linalg.qr(A)[0]
def compl(Q): return np.linalg.svd(Q.T)[2][Q.shape[1]:].T
def dist(u, Q): return np.linalg.norm(u-Q@(Q.T@u))
def S(y, x, U): return np.column_stack([vv(y)]+[Dx(y, U[:, j]) for j in range(U.shape[1])]+[vv(x)])
def rO(m): return np.linalg.qr(rng.normal(size=(m, m)))[0]
worst = {}
for p in (1, 2, 3, 4):
    d = 2*p+2
    for j in (p+1, p+2):
        if j >= d: continue
        for trial in range(4000):
            while True:
                x, y = rng.uniform(-1, 1, d), rng.uniform(-1, 1, d)
                if np.linalg.norm(x-y) > .4: break
            U = orth(rng.normal(size=(d, j))); W = compl(U)
            sg = 10.**rng.uniform(-3, 0); eps = sg*10.**rng.uniform(-9, -2)
            Q = U@rO(j)
            v1 = np.sqrt(1-sg**2)*Q[:, 0]+sg*W@orth(rng.normal(size=(d-j, 1)))[:, 0]
            cols = [v1]+[Q[:, i] for i in range(1, p)]
            V = orth(np.column_stack(cols))
            nz = lambda M: orth(M+eps*rng.uniform(0, 1)*rng.normal(size=M.shape)/np.sqrt(M.size))
            L, B = nz(orth(S(y, x, V))), nz(orth(S(y, x, U)))
            e = max(dist(vv(q), M) for q in (x, y) for M in (L, B)); e = max(e, 1e-15)
            u, s, vt = np.linalg.svd(L-B@(B.T@L)); f = L@vt[0]
            S1 = L@vt[1:].T                                  # L cap f^perp, dim p+1
            assert S1.shape[1] == p+1
            key = (p, j-p); worst[key] = max(worst.get(key, 0), max(dist(vv(x), S1), dist(vv(y), S1))/(e/sg))
print("Lemma 1.1(c): max dist(v, S_1)*sigma/eps for (p, j-p):", {k: round(v, 2) for k, v in worst.items()})
# Example: S_E a (p+2)-sphere, x,y in S_E, n(y), t(x) its normal p-planes at y and x: then R_{x-y}n(y)=t(x) for ALL x,y.
m = 0.
for p in (1, 2, 3):
    d = 2*p+2
    E = orth(rng.normal(size=(d, p+3))); c = rng.normal(size=d); rad = 1.3          # S_E: the round sphere of radius rad in c+E (dim p+2)
    def pt():
        a = rng.normal(size=p+3); return c+rad*E@(a/np.linalg.norm(a))
    def normal(q):                                                                     # normal space of S_E at q
        T = compl(np.column_stack([compl(E), (q-c)/np.linalg.norm(q-c)]))
        return compl(orth(T))
    for _ in range(200):
        x, y = pt(), pt(); n, t = normal(y), normal(x)
        assert n.shape[1] == p
        a = orth(R(x-y)@n); m = max(m, np.linalg.norm(a@a.T-t@t.T, 2))
print("normal bundle of a (p+2)-sphere: max d(R_{x-y}n(y), t(x)) =", m)
