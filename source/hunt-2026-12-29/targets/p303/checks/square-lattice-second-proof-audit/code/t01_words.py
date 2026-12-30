"""Check of R1: words, transition table (1.3), signs of (x,y), Lemma 1.1, W against a direct torus integral."""
import numpy as np, sys, collections
from auditlib import *
rng = np.random.default_rng(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
nc = int(sys.argv[2]) if len(sys.argv) > 2 else 30
ALLOWED = {  # (type, letter, x, y) -> (type, x, y)     table (1.3) with (x,y) intrinsic
}
def step(x, y, g, l):
    if l == 's' and g == 1: return x/2, y+x/2, 2
    if l == 's' and g == 2: return 2*x, y+x, 1
    if l == 'e' and g == 1: return x-y/2, y/2, 2
    if l == 'e' and g == 2: return x-y, 2*y, 1
cnt = collections.Counter(); bad = 0
for n in range(nc):
    C = haar(rng); K = Coin(C)
    if K.r+2*len(K.ins) != 16: print('level count', K.r, len(K.ins)); bad += 1; continue
    cnt[K.r] += 1
    xy = K.f_at_mid()
    X = [round(2*a[0])/2 for a in xy]; Y = [round(2*a[1])/2 for a in xy]
    err = max(max(abs(a[0]-b), abs(a[1]-c)) for a, b, c in zip(xy, X, Y))
    ok = True
    for i in range(K.r):
        j = (i+1) % K.r
        nx = step(X[i], Y[i], K.g[i], K.letter[j])
        if (nx[0], nx[1], nx[2]) != (X[j], Y[j], K.g[j]): ok = False
    nN = K.type.count('N'); nG = K.type.count('G')
    Js = np.array([a[2] for a in xy])
    iN = [i for i in range(K.r) if K.type[i] == 'N']; iG = [i for i in range(K.r) if K.type[i] == 'G']
    # Lemma 1.1
    N1 = [i for i in iN if X[i] == 1]; N2 = [i for i in iN if X[i] == -1]
    G1 = [i for i in iG if Y[i] == 1]; G2 = [i for i in iG if Y[i] == -1]
    l11 = len(N1) == len(N2) == len(G1) == len(G2) == 1
    if l11:
        l11 = (np.argmax(Js.real) == N1[0] and np.argmin(Js.real) == N2[0] and np.argmax(Js.imag) == G1[0] and np.argmin(Js.imag) == G2[0]
               and Js[N1[0]].real > 0 > Js[N2[0]].real and Js[G1[0]].imag > 0 > Js[G2[0]].imag)
        order = [t for t in [('N1' if i in N1 else 'N2' if i in N2 else 'G1' if i in G1 else 'G2' if i in G2 else '') for i in range(K.r)] if t]
        k = order.index('N1'); order = order[k:]+order[:k]
        l11 = l11 and order == ['N1', 'G1', 'N2', 'G2']
    # direct check of W at an interior point
    w = 0.55*np.exp(1.1j); ray = Ray(K.q, w); ww = W_direct(C, w)
    g2, g3 = g23(K.q, np.array([w])); L = lattice(g2[0], g3[0]); fw = nearest(L, ray.f[-1]/(ray.t[-1]*w))
    e2 = abs(fw/KAPPA0-ww)
    flag = ok and l11 and err < 1e-7 and e2 < 1e-9 and nN == 2 and nG == 2
    if not flag:
        bad += 1; print(n, 'r', K.r, K.word(), 'step', ok, 'L1.1', l11, 'err', err, 'W', e2, nN, nG)
print('coins', nc, 'bad', bad, 'r distribution', dict(cnt))
