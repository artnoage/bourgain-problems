"""Independent numerical experiment (evidence only, not proof) for Theorem 3 / Proposition 5.1 of RESULT.md.

Schottky group  Gamma_1 = <A,B> < SL_2(Z),  A = [[2,3],[1,2]],  B = [[5,24],[1,5]].
A maps the exterior of [-3,-1] into [1,3];  B maps the exterior of [-6,-4] into [4,6].
The four closed intervals are disjoint, so Gamma_1 is free, convex cocompact, without parabolics;
Gamma = {+-1} Gamma_1 is of the type of the sheet.

Transfer operator on functions F : union of the intervals -> L^2(G_q):
   (L_s F)(x) = sum_{a admissible at x} |a'(x)|^s  R(a^{-1}) F(a x),        R = right translation.
It is discretised by Chebyshev collocation (K nodes per interval), which converges exponentially.

L^2(G_q) = sum over m in Z/q of Ind(chi_m) (chi_m = character of the lower unipotent group U).
For m a unit, Ind(chi_m) contains only new representations, and every new representation of level q
occurs for m = 1 or for m = one of the other classes of units modulo squares.
So the spectral radius on E_q^q is the maximum over the 2^omega(q) classes of units.
Functions on U\\G_q are functions on primitive row vectors mod q.
"""
import sys, time, math, itertools
import numpy as np

GEN = {0: (2, 3, 1, 2), 1: (5, 24, 1, 5)}
def inv(g): a, b, c, d = g; return (d, -b, -c, a)
LET = [GEN[0], GEN[1], inv(GEN[0]), inv(GEN[1])]      # letter i, inverse letter (i+2)%4
CEN = [2.0, 5.0, -2.0, -5.0]                           # interval of letter i: [cen-1,cen+1]

def cheb(K):
    k = np.arange(K); x = np.cos((2*k+1)*np.pi/(2*K)); w = (-1.0)**k*np.sin((2*k+1)*np.pi/(2*K))
    return x, w
def lagr(y, x, w):
    D = y[:, None]-x[None, :]; hit = np.abs(D) < 1e-15; D[hit] = 1.0
    M = w[None, :]/D; M = M/M.sum(1, keepdims=True)
    for i in np.where(hit.any(1))[0]: M[i] = hit[i]
    return M
def weights(s, K):
    """W[j][i] : K x K matrix, x in interval j, letter i admissible (i != j^-1)"""
    x, w = cheb(K); W = {}
    for j in range(4):
        X = CEN[j]+x
        for i in range(4):
            if i == (j+2) % 4: continue
            a, b, c, d = LET[i]
            Y = (a*X+b)/(c*X+d)
            W[j, i] = (np.abs(c*X+d)**(-2.0*s))[:, None]*lagr(Y-CEN[i], x, w)
    return W
def trivial_matrix(s, K):
    W = weights(s, K); M = np.zeros((4*K, 4*K), dtype=complex)
    for (j, i), m in W.items(): M[j*K:(j+1)*K, i*K:(i+1)*K] = m
    return M
def rad0(s, K): return max(abs(np.linalg.eigvals(trivial_matrix(s, K))))
def find_delta(K):
    lo, hi = 0.05, 0.95
    for _ in range(60):
        mid = (lo+hi)/2
        if rad0(mid, K) > 1: lo = mid
        else: hi = mid
    return (lo+hi)/2

def factor(n):
    f = []; p = 2
    while n > 1:
        if n % p == 0:
            r = 0
            while n % p == 0: n //= p; r += 1
            f.append((p, r))
        p += 1
    return f
class Vecs:
    def __init__(self, q):
        self.q = q; f = factor(q); self.f = f
        a = np.repeat(np.arange(q, dtype=np.int64), q); b = np.tile(np.arange(q, dtype=np.int64), q)
        ok = np.ones(q*q, bool)
        for p, r in f: ok &= ~((a % p == 0) & (b % p == 0))
        a = a[ok]; b = b[ok]; self.a = a; self.b = b; self.n = len(a)
        lut = np.full(q*q, -1, np.int64); lut[a*q+b] = np.arange(self.n); self.lut = lut
        c = np.zeros_like(a); d = np.zeros_like(a)
        for p, r in f:
            pr = p**r; co = q//pr; e = co*pow(co, -1, pr) % q       # idempotent
            invt = np.zeros(pr, np.int64)
            for u in range(pr):
                if u % p: invt[u] = pow(u, -1, pr)
            ap = a % pr; bp = b % pr; ua = ap % p != 0
            dp = np.where(ua, invt[ap], 0); cp = np.where(ua, 0, (-invt[bp]) % pr)
            c = (c+e*cp) % q; d = (d+e*dp) % q
        assert np.all((a*d-b*c) % q == 1 % q)
        self.c = c; self.d = d
    def act(self, s):
        """sigma(v) s = l(kappa) sigma(v s)"""
        q = self.q; A, B, C, D = [x % q for x in s]
        a, b, c, d = self.a, self.b, self.c, self.d
        a1 = (a*A+b*C) % q; b1 = (a*B+b*D) % q; c1 = (c*A+d*C) % q; d1 = (c*B+d*D) % q
        i = self.lut[a1*q+b1]; c2 = c[i]; d2 = d[i]
        k = ((c1-c2)*d2-(d1-d2)*c2) % q
        assert np.all((c2+k*a1-c1) % q == 0) and np.all((d2+k*b1-d1) % q == 0)
        return i, k

def unit_classes(q):
    """representatives of units modulo squares"""
    reps = []; f = factor(q); choices = []
    for p, r in f:
        nr = next(u for u in range(2, p) if pow(u, (p-1)//2, p) == p-1); choices.append((1, nr))
    for ch in itertools.product(*choices):
        m = 0
        for (p, r), u in zip(f, ch):
            pr = p**r; co = q//pr; m = (m+u*co*pow(co, -1, pr)) % q
        reps.append(m)
    return reps

def newradius(q, s, K, V, parity, n1, n2, rng, dtype=np.complex128):
    """spectral radius estimate of L_s on the new part, restricted to functions with f(-g)=parity*f(g)"""
    W = weights(s, K); W = {k: v.astype(dtype) for k, v in W.items()}
    acts = [V.act(inv(LET[i])) for i in range(4)]
    im, km = V.act((-1, 0, 0, -1))
    best = 0.0
    for m in unit_classes(q):
        ph = [np.exp(2j*np.pi*((m*k) % q)/q).astype(dtype) for _, k in acts]
        phm = np.exp(2j*np.pi*((m*km) % q)/q).astype(dtype)
        F = (rng.standard_normal((4, K, V.n))+1j*rng.standard_normal((4, K, V.n))).astype(dtype)
        F = F+parity*F[:, :, im]*phm[None, None, :]
        F /= np.linalg.norm(F); lg = 0.0; lg1 = None
        for it in range(1, n2+1):
            H = [F[i][:, acts[i][0]]*ph[i][None, :] for i in range(4)]
            F2 = np.zeros_like(F)
            for (j, i), w in W.items(): F2[j] += w@H[i]
            if it % 10 == 0: F2 = 0.5*(F2+parity*F2[:, :, im]*phm[None, None, :])
            nr = np.linalg.norm(F2); lg += math.log(nr); F = F2/nr
            if it == n1: lg1 = lg
        best = max(best, math.exp((lg-lg1)/(n2-n1)))
    return best

if __name__ == "__main__":
    K = 8
    for k in (6, 8, 10, 12): print("K =", k, " delta =", "%.12f" % find_delta(k))
    delta = find_delta(12)
    M = trivial_matrix(delta, 12); ev = sorted(np.abs(np.linalg.eigvals(M)), reverse=True)
    print("trivial representation, |eigenvalues| at s=delta:", ["%.4f" % e for e in ev[:4]], flush=True)
    rng = np.random.default_rng(7)
    qs = [int(x) for x in sys.argv[1].split(",")]; bs = [float(x) for x in sys.argv[2].split(",")]
    for q in qs:
        t = time.time(); V = Vecs(q)
        small = V.n < 700000
        for b in bs:
            out = []
            for par in (1, -1):
                out.append(newradius(q, delta+1j*b, K if small else 6, V, par, 40 if small else 25, 120 if small else 60, rng,
                                     np.complex128 if small else np.complex64))
            print("q=%6d = %-14s |G_q|=%12d  b=%.1f  spectral radius on new functions: even %.4f  odd %.4f   (%.0fs)"
                  % (q, "*".join("%d^%d" % f if f[1] > 1 else str(f[0]) for f in V.f), V.n*q, b, out[0], out[1], time.time()-t), flush=True)
