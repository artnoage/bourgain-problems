# Test of (4.4): lower bounds (local maxima) for the best constant in
#   || sup_m |sum_j z_j m(j) e(jx/h)| ||_{L^2(x mod h), prob} <= C h^{1/4+eps} ||z||_2
# family (i): m(j) = prod_{p|h} W_p(c_p j + a_p), a_p arbitrary  (= M(j+s), s mod h, by CRT)
# family (ii): odd p: 1, indicator, shifted character; factor at 2: any function of modulus <= sqrt2 and period (8,h)
import numpy as np, itertools, sys
from sympy import factorint, primerange
rng = np.random.default_rng(3)
def Wp(p, coeffs):
    n = np.arange(p, dtype=np.int64); v = np.zeros(p, dtype=np.int64)
    for c in coeffs: v = (v*n + c) % p
    cnt = np.bincount(v, minlength=p).astype(float)
    F = np.fft.fft(cnt).conj()/np.sqrt(p); F[0] = 0
    return F
def masks_i(h, polys):
    j = np.arange(h); M = np.ones(h, dtype=complex)
    for p in factorint(h):
        w = Wp(p, polys[p]); c = pow(h//p, -1, p) if p > 1 else 1   # the slopes that occur in Section 4.6
        M *= w[(c*j) % p]
    return np.array([np.roll(M, -s) for s in range(h)])
def masks_ii(h):
    j = np.arange(h); lists = []
    for p,e in factorint(h).items():
        if p == 2: continue
        chi = np.array([0]+[1 if pow(a,(p-1)//2,p)==1 else -1 for a in range(1,p)], dtype=float)
        L = [np.ones(h)]
        for a in range(p):
            L.append(((j+a)%p != 0).astype(float)); L.append(chi[(j+a)%p])
        lists.append(L)
    out = [np.ones(h)]
    for L in lists: out = [u*v for u in out for v in L]
    return np.array(out, dtype=complex)
def norm_lower(h, masks, two=1, it=60, starts=6):
    # two = (8,h): the factor at two is optimised exactly: sup = sqrt2 * sum over classes mod two of |partial sums|
    best = 0; j = np.arange(h); x = np.arange(h)
    E = np.exp(2j*np.pi*np.outer(x, j)/h)/np.sqrt(h)
    for st in range(starts):
        z = rng.normal(size=h) + 1j*rng.normal(size=h)
        if st == 1: z = np.ones(h, dtype=complex)
        if st == 2: z = np.zeros(h, dtype=complex); z[0] = 1; z += .01*rng.normal(size=h)
        z /= np.linalg.norm(z); old = 0
        for _ in range(it):
            tot = np.zeros((len(masks), h)); parts = []
            for r in range(two):
                sel = (j % two == r)
                P = np.fft.ifft(masks*(z*sel)[None,:], axis=1)*h/np.sqrt(h)
                parts.append(P); tot += np.abs(P)
            idx = tot.argmax(axis=0)
            A = masks[idx, :]*E
            if two > 1:
                ph = np.zeros((h, h), dtype=complex)
                for r in range(two):
                    v = parts[r][idx, x]; u = np.where(np.abs(v)>1e-14, np.conj(v)/np.maximum(np.abs(v),1e-14), 1)
                    ph[:, j % two == r] = u[:,None]
                A = A*ph*np.sqrt(2)
            # power steps on the linearised operator
            for __ in range(3):
                y = A@z; z = A.conj().T@y; z /= np.linalg.norm(z)
            val = np.linalg.norm(A@z)
            if val < old*(1+1e-7): break
            old = val
        best = max(best, val)
    return best
print("family (i), quadratic P_p (squares)")
for h in [11,13,17,19,23,29,31,37,41,43,47,53,61,71,83,97,101, 11*13, 11*17, 13*17, 11*23, 13*19]:
    ps = {p:[1,0,0] for p in factorint(h)}
    v = norm_lower(h, masks_i(h, ps)); print(h, dict(factorint(h)), "norm>= %.3f  ratio h^(1/4): %.3f" % (v, v/h**.25))
print("family (i), random cubic P_p")
for h in [29,31,37,41,43,47,53,61,71,83,97,101, 29*31]:
    ps = {p:[int(rng.integers(1,p))]+[int(rng.integers(0,p)) for _ in range(3)] for p in factorint(h)}
    v = norm_lower(h, masks_i(h, ps), starts=4 if h<300 else 2, it=40 if h<300 else 15); print(h, "norm>= %.3f  ratio h^(1/4): %.3f" % (v, v/h**.25))
print("family (ii)")
for h in [8,9,12,15,16,21,24,25,27,32,33,35,36,40,45,48,49,60,63,64,72,75,81,99,105,120,121,125,128,144]:
    m = masks_ii(h); two = np.gcd(8,h)
    v = norm_lower(h, m, two=int(two), it=30, starts=3)
    print(h, dict(factorint(h)), "norm>= %.3f  ratio h^(1/4): %.3f" % (v, v/h**.25))
