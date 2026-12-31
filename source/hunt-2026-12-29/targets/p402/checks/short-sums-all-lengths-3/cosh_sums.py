"""Theorem 1, numerically: sup over X <= T <= X^(1/kappa) of |sum chi(D/X) D^{iT}| / sum chi(D/X), kappa = 1, 1/2, 1/3.
Evidence, no proof."""
from groups import *
import time
def chi(v):
    x = np.clip((v-1.5)/0.5, -1, 1)
    with np.errstate(divide="ignore", over="ignore"):
        return np.where(np.abs(x) < 1, np.exp(1-1/np.maximum(1-x*x, 1e-300)), 0)
def scan(D, X, T0, T1, dT=0.5, K=2048):
    """max over the grid T0, T0+dT, ... <= T1 of the normalised sum, and where"""
    w = chi(D/X); k = w > 0; w, u = w[k], np.log(D[k]/X)
    B = np.exp(1j*np.outer(np.arange(K)*dT, u))
    n = int((T1-T0)/dT)+1; best = (0, 0); edges = []
    tot = w.sum()
    starts = T0+np.arange(0, n, K)*dT
    for q in range(0, len(starts), K):
        st = starts[q:q+K]
        A = w[:, None]*np.exp(1j*np.outer(u, st))
        V = np.abs(B@A)/tot
        V[(st[None]+np.arange(K)[:, None]*dT) > T1] = 0
        j = np.unravel_index(np.argmax(V), V.shape)
        if V[j] > best[0]: best = (float(V[j]), float(st[j[1]]+j[0]*dT))
    return best, int(k.sum()), float(np.sqrt((w**2).sum())/tot), n
if __name__ == "__main__":
    o, o1 = (0.2+1.0j, 1.3), (-0.4+0.3j, 1.6)
    for name, S, Xs in (("A: 3 generators (exponent about 0.8)", example(3), [100, 300, 1000, 3000]), ("B: 8 generators (exponent about 1.2)", packing(8), [30, 100, 300, 1000, 3000])):
        Z, E, M, D = size(S, o, o1, 2*Xs[-1])
        print(name, "orbit points", len(D), flush=True)
        for X in Xs:
            row = []
            for kap in (1, 2, 3):
                lo, hi = (X**(kap-1) if kap > 1 else X**0.5), X**kap
                if hi > 3e7: continue
                t = time.time()
                b, N, rm, n = scan(D, X, lo, hi)
                row.append("T in [X^%s,X^%d]: %.4f at T=%.1f (random size %.4f)" % (kap-1 if kap > 1 else "1/2", kap, b[0], b[1], rm*np.sqrt(np.log(n))))
            print("  X=%d N=%d  " % (X, N)+";  ".join(row), flush=True)
