# Test of (2.2): the actions |u_n(t)|^2 are the same for the flow of H and for the flow of the frozen Hamiltonian H^kappa on {M=kappa}.
import numpy as np, itertools
from fractions import Fraction as F
from math import factorial
from scipy.integrate import solve_ivp
import lemma21 as L
from collections import defaultdict

def frozen_poly(N, r):
    """frozen expansion of (1/2pi) int |u|^{2r}: dict (k,a,m)->coef with a = power of M (algorithm of Lemma 2.1)"""
    modes = list(range(-N, N+1)); d = len(modes); zero = (0,)*d
    al = list(L.comps(r, d)); by = defaultdict(list)
    for a in al: by[sum(n*x for n, x in zip(modes, a))].append(a)
    fam = {}
    for lst in by.values():
        for a in lst:
            for b in lst:
                k = tuple(x-y for x, y in zip(a, b)); m = tuple(min(x, y) for x, y in zip(a, b))
                c = F(factorial(r)**2)
                for x in a: c /= factorial(x)
                for x in b: c /= factorial(x)
                m0 = tuple(0 if (kk, mm) == (0, 1) else mm for kk, mm in zip(k, m)); fam[(k, m0)] = c
    out = defaultdict(F)
    def unit(i, j):
        v = [0]*d; v[i] = j; return tuple(v)
    for (k, m0), c in fam.items():
        t = r-sum(map(abs, k))//2-sum(m0); W = [i for i in range(d) if k[i] or m0[i]]
        p = {}
        for j in range(1, t+1):
            q = {(1, zero): F(1)} if j == 1 else {(0, unit(i, j)): F(1) for i in range(d)}
            for i in W: q = L.padd(q, {(0, unit(i, j)): F(1)}, -1)
            p[j] = q
        e = [{(0, zero): F(1)}]
        for s in range(1, t+1):
            acc = {}
            for j in range(1, s+1): acc = L.padd(acc, L.pmul(e[s-j], p[j]), F((-1)**(j-1), s))
            e.append(acc)
        for (a, m), v in L.pmul(e[t], {(0, m0): c}).items(): out[(k, a, m)] += v
    return {k: v for k, v in out.items() if v}

def rhsH(N, fc):
    modes = np.arange(-N, N+1); K = 8*(N+1)*len(fc)
    x = 2*np.pi*np.arange(K)/K; Ex = np.exp(1j*np.outer(x, modes))
    def rhs(t, y):
        u = y[:len(modes)]+1j*y[len(modes):]
        U = Ex@u; a = np.abs(U)**2
        nl = sum(c*a**(j+1) for j, c in enumerate(fc))*U
        g = modes**2*u+Ex.conj().T@nl/K
        du = -1j*g
        return np.concatenate([du.real, du.imag])
    return rhs
def rhsK(N, fc, kap):
    modes = np.arange(-N, N+1); d = len(modes)
    terms = defaultdict(float)
    for j, c in enumerate(fc):
        r = j+2                                   # F(y) = sum c_j y^{j+2}/(j+2)
        for (k, a, m), v in frozen_poly(N, r).items():
            terms[(k, m)] += float(v)*c/r*kap**a
    lst = [(np.array(k), np.array(m), v) for (k, m), v in terms.items() if v]
    A = np.array([np.maximum(k, 0)+m for k, m, v in lst]); B = np.array([np.maximum(-k, 0)+m for k, m, v in lst]); V = np.array([v for *_, v in lst])
    assert not any((kk, mm) == (0, 1) for k, m, v in lst for kk, mm in zip(k, m))
    def rhs(t, y):
        u = y[:d]+1j*y[d:]; ub = u.conj()
        pu = np.ones((d, 12), complex); pb = np.ones((d, 12), complex)
        for p in range(1, 12): pu[:, p] = pu[:, p-1]*u; pb[:, p] = pb[:, p-1]*ub
        PU = np.prod(pu[np.arange(d), A], axis=1); g = modes**2*u
        for n in range(d):
            sel = B[:, n] > 0
            if not sel.any(): continue
            Bs = B[sel].copy(); c = Bs[:, n].copy(); Bs[:, n] -= 1
            g[n] += np.sum(V[sel]*c*PU[sel]*np.prod(pb[np.arange(d), Bs], axis=1))
        du = -1j*g
        return np.concatenate([du.real, du.imag])
    return rhs
rng = np.random.default_rng(0)
for N in (1, 2, 3):
    for fc in ([1.0], [1.0, 1.0], [-0.7, 0.4, 0.9]):
        d = 2*N+1; u0 = rng.normal(size=d)+1j*rng.normal(size=d); kap = 0.8; u0 *= np.sqrt(kap/np.sum(np.abs(u0)**2))
        y0 = np.concatenate([u0.real, u0.imag]); T = 5.0
        s1 = solve_ivp(rhsH(N, fc), (0, T), y0, method="DOP853", rtol=1e-12, atol=1e-13).y[:, -1]
        s2 = solve_ivp(rhsK(N, fc, kap), (0, T), y0, method="DOP853", rtol=1e-12, atol=1e-13).y[:, -1]
        I1 = s1[:d]**2+s1[d:]**2; I2 = s2[:d]**2+s2[d:]**2; I0 = np.abs(u0)**2
        ph = np.angle((s1[:d]+1j*s1[d:])/(s2[:d]+1j*s2[d:]))
        print(f"N={N} f={fc}: max|I_H-I_kappa|={np.abs(I1-I2).max():.2e}, movement of actions {np.abs(I1-I0).max():.2e}, spread of the relative phase {np.abs(np.exp(1j*(ph-ph[0]))-1).max():.1e}")
