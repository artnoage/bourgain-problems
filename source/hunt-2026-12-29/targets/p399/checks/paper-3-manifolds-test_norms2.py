"""Case (4) with larger T; pure phases removed. Compare with C T^{-1/4} (log T)^{1/2}."""
import numpy as np
def run(z1, r1, s0, z2, r2, r0, L1, L2, T, n):
    xg, wg = np.polynomial.legendre.leggauss(n)
    s = s0+xg*L1; r = r0+xg*L2; ws = wg*L1; wr = wg*L2
    x = z1+r1*np.exp(1j*s/r1); y = z2+r2*np.exp(1j*r/r2); p = z1+r1*np.exp(1j*s0/r1); q = z2+r2*np.exp(1j*r0/r2)
    P = np.log(np.abs((x[:,None]-y[None,:])*(p-q)/((x[:,None]-q)*(p-y[None,:]))))
    K = np.sqrt(ws)[:,None]*np.exp(1j*T*P)*np.sqrt(wr)[None,:]
    v = np.random.default_rng(0).normal(size=n)+0j; v /= np.linalg.norm(v)
    for _ in range(150):
        w = K.conj().T@(K@v); nn = np.linalg.norm(w); v = w/nn
    return np.sqrt(nn), np.abs(P).max()*T
p, q = (1+1j)/np.sqrt(2), (1-1j)/np.sqrt(2); z2 = np.sqrt(2)
s0 = np.angle(p); r0 = np.angle(q-z2)
prev = None
for T, n in [(1e3,500),(4e3,700),(1.6e4,1200),(6.4e4,2400),(2.56e5,5000)]:
    v, ph = run(0,1.0,s0,z2,1.0,r0,.35,.35,T,n)
    print(f"T={T:9.0f} n={n} max phase {ph:9.1f} norm={v:.5f}  norm*T^(1/4)={v*T**.25:.4f}  norm*T^(1/4)/sqrt(log T)={v*T**.25/np.sqrt(np.log(T)):.4f}", "" if prev is None else f" local exponent {np.log(prev/v)/np.log(4):.3f}")
    prev = v
