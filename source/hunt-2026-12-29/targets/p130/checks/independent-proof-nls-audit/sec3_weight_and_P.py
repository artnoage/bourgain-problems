"""Section 3: (a) the weight gamma of 3.1 for a truncated kernel; (b) O- and R-part of the quartic coefficients P_m
(s = 2/5) for a random potential, truncations N = 8,12,16,20: do they stay bounded, as (3.4) claims?
(c) constants for the possible extension of Lemma 4 to kappa_* <= 1/60 (remark in the report)."""
import numpy as np
rng = np.random.default_rng(4)
c2 = 0.01
def Vmat(v, n):
    a = np.arange(1, n+1); A, B = np.meshgrid(a, a, indexing="ij"); m = len(v)
    out = np.zeros((n, n))
    for X, s in ((A+B, 1), (np.abs(A-B), -1)):
        ok = (X % 2 == 0) & (X//2 >= 1) & (X//2 < m); out[ok] += s*v[(X//2)[ok]]
    return out
def T_of(v, n):
    lam, T = np.linalg.eigh(np.diag(np.arange(1, n+1.)**2)+Vmat(v, n)); return T*np.sign(np.diag(T))
def gamma_of(tau, taup, th, n):
    K = 4*(tau+tau.T)+th*(taup+taup.T)
    assert K.sum(0).max() <= .5+1e-9 and K.sum(1).max() <= .5+1e-9, (K.sum(0).max(), K.sum(1).max())
    j = np.arange(1, n+1.); g = np.zeros(n)
    for _ in range(400):
        conv = np.convolve(np.r_[0, g], np.r_[0, g])[:n+1][1:]                       # b+b'=a
        corr = np.array([2*np.dot(g[:n-a], g[a:]) for a in range(1, n+1)])           # |b-b'|=a
        g = c2/j**2+K@g+conv+corr
    return g
for ks in (3e-4,):
    for N in (8, 12, 16, 20):
        n = 3*N; i = np.arange(n+1.); i[0] = np.inf; kap = i**-1.2; kap *= ks/kap.sum()
        Ts = np.array([T_of(kap*rng.choice([-1, 1], n+1), n) for _ in range(30)]+[T_of(kap*rng.uniform(-1, 1, n+1), n) for _ in range(30)])
        tau = np.abs(Ts-np.eye(n)).max(0)**.4
        # crude Lipschitz kernel: first order 2/|a^2-b^2|
        a = np.arange(1, n+1.); D = np.abs(a[:, None]**2-a[None]**2); np.fill_diagonal(D, np.inf)
        taup = (2/D)**.6; th = .1/ (taup.sum(1).max()*2)
        g = gamma_of(tau, taup, th, n)
        x = (np.arange(1200)+.5)*np.pi/1200; S = np.sqrt(2/np.pi)*np.sin(np.outer(np.arange(1, n+1), x))
        PSI = Ts[0].T @ S                                       # psi_j(x)
        psi = PSI[:N]; pp = (psi[:, None]*psi[None]).reshape(N*N, -1)
        P = np.abs((pp@pp.T)*np.pi/1200).reshape(N, N, N, N); P[P < 1e-13] = 0
        Ps = P**.4; gg = g[:N]
        O = np.einsum("ab,a,b->", Ps.sum(3).max(2), gg, gg)
        R = (np.einsum("jabc,a,b,c->j", Ps, gg, gg, gg)/gg).max()
        print(f"kappa_*={ks} N={N}: |gamma|_1={g.sum():.4f} (<=.08)  O-part/|gamma|_1^2={O/g.sum()**2:.2f}  R-part={R:.4f}   min j^2 gamma_j/c2={(np.arange(1,n+1)**2*g/c2).min():.3f}")
# (c)
def A1(s, b, K=200000):
    k = np.arange(1, K+1.); up = (4*k*(k+b))**-s; dn = k[k < b/2]; dn = (4*dn*(b-dn))**-s
    tail = 4**-s*K**(1-2*s)/(2*s-1)
    return up.sum()+dn.sum()+tail
s1, s2 = 2/3, 3/2
m1 = max((A1(s1, b), b) for b in list(range(1, 60))+[80, 120, 200, 400, 1000]); m2 = max((A1(s2, b), b) for b in range(1, 60))
print("sup_b sum_{a=b(2)} |a^2-b^2|^{-2/3} =", m1, "  |..|^{-3/2}:", m2, "  sum |..|^{-3/5}:", max((A1(.6, b), b) for b in list(range(1, 60))+[100, 1000]))
k = 1/60
q = (3*k)**.4*m1[0]**.6+(2*k/8)**.4; qp = (3*k)**.6*m2[0]**.4+(2*k/8)**.6
print("contraction factors at kappa_*=1/60: l^{2/5}:", q, " l^{3/5}:", qp, "  sum xhat^p <=", (3*k)**.4*m1[0]**.6/(1-q), " |x|_1 <=", (3*k/(8-2*k))/(1-3*k/(8-2*k)))
