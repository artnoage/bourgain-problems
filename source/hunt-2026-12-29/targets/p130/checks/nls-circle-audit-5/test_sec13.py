#!/usr/bin/env python3
"""Checks for Section 13.1/13.2 (numerical illustrations, not proofs)."""
import numpy as np, mpmath as mp
from test_theta import Sys   # small truncated normal form step
rng = np.random.default_rng(7)

print("--- law of s: density p_s(x) = (x/2) sum_k 2^k exp(-2^k x);  mixture must give exp(-t)")
def ps(x):
    return mp.mpf(x)/2*mp.nsum(lambda k: 2**k*mp.exp(-2**k*mp.mpf(x)), [0, 200], method='d')
def ps_direct(x):
    x = mp.mpf(x); t = mp.mpf(0); k = 0
    while True:
        a = mp.mpf(2)**k*x
        if a > 200: break
        t += mp.mpf(2)**k*mp.exp(-a); k += 1
    return x/2*t
for t in (0.01, 0.3, 1, 4):
    val = mp.quad(lambda x: 2/x*ps_direct(x), mp.linspace(t, 2*t, 9))
    print(t, mp.nstr(val, 15), mp.nstr(mp.exp(-t), 15))
print("E s =", mp.nstr(mp.quad(lambda x: x*ps_direct(x), [0.0001, 0.01, 0.1, 1, 3, 10, 40]), 8), "(exact 4/3)",
      " E s^(-1/2) =", mp.nstr(mp.gamma(1.5)*mp.mpf(1)/2/(1-1/mp.sqrt(2)), 8), "<= sqrt(pi) =", mp.nstr(mp.sqrt(mp.pi), 8))

print("--- Monte Carlo: gamma = s^{1/2} zeta, independence of s and zeta")
n = 2_000_000
S = rng.gamma(2.0, 1.0, n); U = 1-rng.random(n)
i = np.floor(-np.log2(U)).astype(int)
i = np.where(U > 2.0**(-i), i-1, i); i = np.where(U <= 2.0**(-i-1), i+1, i)
s = 2.0**(-i)*S; z2 = 2.0**i*U
print("range of |zeta|^2:", z2.min(), z2.max(), " mean", z2.mean(), "(3/4)", " corr(s,zeta2)", np.corrcoef(s, z2)[0, 1],
      " corr(log s, zeta2)", np.corrcoef(np.log(s), z2)[0, 1])
g2 = s*z2
for t in (0.05, 0.5, 2.0):
    print("P(|gamma|^2>t)", (g2 > t).mean(), np.exp(-t))
for x in (0.01, 0.1, 0.5):
    print("P(s<x)", (s < x).mean(), "<=", x)
for y in (2.5, 6., 12.):
    print("P(s>y)", (s > y).mean(), "<=", np.exp(1-y/2))

print("--- number of n' for which {n,±n+d} meets {n',±n'+d}")
worst = 0
for d in range(-6, 7):
    for sg in (1, -1):
        for n0 in range(-20, 21):
            A0 = {n0, sg*n0+d}
            c = sum(1 for m in range(-80, 81) if A0 & {m, sg*m+d})
            worst = max(worst, c)
print("maximum (text: at most three):", worst)

print("--- block sums T_b (weights <d>^-10), A enters only through the cutoff A^eps<n>^-1.1")
def draw_s(size):
    S = rng.gamma(2.0, 1.0, size); U = 1-rng.random(size)
    return 2.0**(-np.floor(-np.log2(U)))*S
Nmax = 2**15; D = 4
tot = []
for rep in range(40):
    off = Nmax+D+5
    ss = draw_s(2*off+1)
    nn = np.arange(-Nmax+1, Nmax)
    br = np.maximum(1, abs(nn))
    st = np.maximum(ss[nn+off], 1e-3*br**-1.1)
    T = np.zeros(len(nn))
    for d in range(-D, D+1):
        w = max(1, abs(d))**-10.0
        T += w*(np.sqrt(ss[nn+d+off]/st)+np.sqrt(ss[-nn+d+off]/st))
    b = np.floor(np.log2(br)).astype(int)
    tot.append([np.sum((T/br)[b == k]) for k in range(15)])
tot = np.array(tot)
print("block b, mean T_b, std T_b * 2^{b/2}/sqrt(b+7)")
for k in range(15):
    print(k, round(tot[:, k].mean(), 3), round(tot[:, k].std()*2**(k/2)/np.sqrt(k+7), 3))

print("--- Lemma 13.2: displacement of Theta relative to A^{1/2} tau_n a_n^{1/2}, random s (N=5)")
def disp(N, A, Mexp, s):
    Sy = Sys(N, 1.0, 1.0); n = Sy.n
    modes = np.arange(-N, N+1); br = np.maximum(1, abs(modes))
    a = A*s*br.astype(float)**(-Mexp)
    u = np.sqrt(a)*np.sqrt(rng.uniform(.5, 1, n))*np.exp(2j*np.pi*rng.random(n))
    q, DT, DX = Sy.theta(np.concatenate([u, u.conj()]), -1.0)
    ext = {int(m): float(x) for m, x in zip(modes, s)}
    tau = np.zeros(n)
    for idx, m in enumerate(modes):
        tot = 0
        for d in range(-2*N, 2*N+1):
            w = max(1, abs(d))**-10.0
            tot += w*(1+np.sqrt(ext.get(m+d, 0)/ext[m])+np.sqrt(ext.get(-m+d, 0)/ext[m]))
        tau[idx] = np.sqrt(A)/br[idx]*tot
    sq = np.sqrt(np.concatenate([a, a])); T = (DT-np.eye(2*n))*sq[None, :]/sq[:, None]
    r1 = np.abs(q[:n]-u)/np.sqrt(a)/tau/np.sqrt(A)
    r2 = np.abs(T).sum(1)[:n]/tau/np.sqrt(A)
    r0 = np.abs(q[:n]-u)/np.sqrt(a)*br/A      # what Lemma 3.6 without the refinement would need
    return r1.max(), r2.max(), r0.max(), abs(np.linalg.det(DT)-1)
for A in (1e-3, 1e-5):
    for rep in range(4):
        N = 5
        s = 10.0**rng.uniform(-4, 1, 2*N+1)
        print("A=%g" % A, "max displ/(A^{1/2} tau a^{1/2}) = %.3g, max row sum/(A^{1/2} tau) = %.3g, unrefined ratio = %.3g, |det-1| = %.1e" % disp(N, A, 8, s))
